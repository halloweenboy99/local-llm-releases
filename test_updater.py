"""End-to-end tests for updater.py, run as a subprocess against a
local HTTP server playing the release address. Run: python3 test_updater.py
"""
import hashlib
import http.server
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = ["app.py", "updater.py", "test_app.py", "test_updater.py",
         "SETUP.md", "START HERE.txt", "README-v2.9.md", "run.bat",
         "close-app-tab.ps1", "config.json", "version.txt"]

state = {"corrupt": False}
serve = {}


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        import urllib.parse
        name = urllib.parse.unquote(self.path.rsplit("/", 1)[-1])
        if name in serve:
            data = serve[name]
            self.send_response(200)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *a):
        pass


def build_release(version, corrupt=False):
    serve.clear()
    manifest = {"version": version, "files": {}}
    for name in FILES:
        content = (f"fake {name} for v{version}\n").encode()
        if name == "version.txt":
            content = (version + "\n").encode()
        if corrupt and name == "app.py":
            manifest["files"][name] = "0" * 64
        else:
            manifest["files"][name] = hashlib.sha256(content).hexdigest()
        serve[name] = content
    serve["release.json"] = json.dumps(manifest).encode()


def run_updater(home_folder, work_folder):
    env = dict(os.environ)
    env["HOME"] = str(home_folder)
    env["USERPROFILE"] = str(home_folder)
    return subprocess.run(
        [sys.executable, str(work_folder / "updater.py"),
         str(work_folder)],
        env=env, capture_output=True, text=True, timeout=60)


def main():
    tmp = Path(tempfile.mkdtemp(prefix="llmupd-"))
    parent = tmp / "apps"
    home = tmp / "home"
    orig = parent / "local-llm-v2.8"
    orig.mkdir(parents=True)
    home.mkdir(parents=True)
    shutil.copyfile(HERE / "updater.py", orig / "updater.py")
    (orig / "version.txt").write_text("2.8")
    (orig / "app.py").write_text("old app")
    (orig / "launcher-home.txt").write_text("home")

    server = http.server.HTTPServer(("127.0.0.1", 0), H)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{port}/release.json"
    (orig / "config.json").write_text(json.dumps(
        {"update_url": url, "log_keep_days": 7,
         "models": {"coding": "my-model"}}))

    # --- logs: old one goes, fresh one stays (keep 7 days) ---
    logs = home / ".lmstudio" / "server-logs"
    logs.mkdir(parents=True)
    old_log = logs / "old.log"
    old_log.write_text("old")
    os.utime(old_log, (time.time() - 10 * 86400,) * 2)
    new_log = logs / "new.log"
    new_log.write_text("new")

    # --- release v2.9 available: sibling appears, verified, config carried
    build_release("2.9")
    r = run_updater(home, orig)
    assert r.returncode == 0, r.stderr
    sib = parent / "local-llm-v2.9"
    assert sib.is_dir(), "v2.9 sibling missing"
    assert (sib / "app.py").read_text() == "fake app.py for v2.9\n"
    carried = json.loads((sib / "config.json").read_text())
    assert carried["models"]["coding"] == "my-model", "config not carried"
    assert (parent / "local-llm-latest.txt").read_text().strip() == "local-llm-v2.9"
    assert not old_log.exists() and new_log.exists(), "log cleanup wrong"
    print("update + carry-over + log cleanup OK")

    # --- corrupt release v3.0: nothing changes
    build_release("3.0", corrupt=True)
    r = run_updater(home, orig)
    assert r.returncode == 0, r.stderr
    assert not (parent / "local-llm-v3.0").exists(), "corrupt release installed!"
    assert not (parent / "local-llm-v3.0.tmp").exists(), "staging left behind"
    assert (parent / "local-llm-latest.txt").read_text().strip() == "local-llm-v2.9"
    print("corrupt release rejected OK")

    # --- cleanup: broken folder deleted, only newest healthy extra kept
    for v, broken in (("2.7", False), ("2.6", False), ("2.5", True)):
        d = parent / f"local-llm-v{v}"
        d.mkdir()
        (d / "app.py").write_text("x")
        if broken:
            (d / "broken.txt").write_text("broken")
    build_release("2.9")  # same version: no update, cleanup only
    r = run_updater(home, orig)
    assert r.returncode == 0, r.stderr
    assert not (parent / "local-llm-v2.5").exists(), "broken folder kept"
    assert not (parent / "local-llm-v2.7").exists(), "older than the restore point kept"
    assert not (parent / "local-llm-v2.6").exists(), "old extra not deleted"
    # the restore point is the previous version (2.8, the starter folder)
    assert (parent / "local-llm-restore.txt").read_text().strip() == "local-llm-v2.8"
    bat = (parent / "RESTORE-PREVIOUS-VERSION.bat").read_text()
    assert "local-llm-v2.8" in bat and "run.bat" in bat
    assert orig.is_dir() and sib.is_dir(), "home/active folder deleted!"
    print("cleanup OK")

    # --- keep-everything: log_keep_days null deletes nothing
    # (the ACTIVE folder's config governs — that's the v2.9 sibling)
    (sib / "config.json").write_text(json.dumps(
        {"update_url": url, "log_keep_days": None, "models": {}}))
    ancient = logs / "ancient.log"
    ancient.write_text("ancient")
    os.utime(ancient, (time.time() - 365 * 86400,) * 2)
    r = run_updater(home, orig)
    assert r.returncode == 0, r.stderr
    assert ancient.exists(), "keep-everything was ignored"
    print("keep-everything OK")

    # --- automatic backup: refreshed at every start, in Documents
    import zipfile
    zb = home / "Documents" / "LocalLLM-backup.zip"
    assert zb.exists(), "automatic backup missing"
    names = zipfile.ZipFile(zb).namelist()
    assert "app.py" in names and "config.json" in names, names
    print("automatic backup + restore helpers OK")

    # --- repair: damage the active copy, same-version release fixes it
    (sib / "app.py").write_text("damaged!")
    build_release("2.9")
    r = run_updater(home, orig)
    assert r.returncode == 0, r.stderr
    assert (sib / "app.py").read_text() == "fake app.py for v2.9\n", "repair failed"
    kept = json.loads((sib / "config.json").read_text())
    assert kept.get("log_keep_days") is None, "repair lost the user's config"
    print("self-repair OK")

    server.shutdown()
    shutil.rmtree(tmp, ignore_errors=True)
    print("ALL UPDATER TESTS PASSED")


if __name__ == "__main__":
    main()
