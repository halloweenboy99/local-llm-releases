"""Local LLM — launch-time updater (run by run.bat before the app starts).

What it does, in order, all quietly and never raising:
  1. Deletes LM Studio server logs older than the user's chosen
     retention (config.json "log_keep_days"; null = keep everything).
     Server logs can contain prompt text, so this is a privacy
     cleanup as much as a disk one. Conversations are never touched.
  2. Backs the setup up automatically: a zip of the app + settings
     (never the models) in the user's Documents folder, refreshed at
     every start. One rolling backup — it never piles up.
  3. If config.json has an "update_url", fetches the release manifest
     (a small JSON file: version + a SHA-256 fingerprint per file).
     If the release is newer than the active version, downloads the
     files into a NEW folder beside this one, verifies every file's
     fingerprint, copies the active config.json into it (settings and
     model picks carry over), and points local-llm-latest.txt at it.
     It also REPAIRS: if the active folder IS the current release but
     a file is missing or damaged, it downloads a clean copy and
     swaps it in. Any failure — no network, a fingerprint mismatch,
     anything — leaves the current version untouched.
  4. Keeps exactly ONE restore point: the previous healthy version.
     When a newer restore point exists, older ones are deleted, as
     are broken folders. Writes local-llm-restore.txt naming the
     restore point, and a RESTORE-PREVIOUS-VERSION.bat beside the
     version folders that goes back to it in one click — it works
     even if the app itself will not start.

The update source is a public read-only file list. Nothing about
the user is sent — the fetch is a plain GET with no data attached.
"""

import hashlib
import json
import shutil
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
POINTER = PARENT / "local-llm-latest.txt"
RESTORE_POINTER = PARENT / "local-llm-restore.txt"
RESTORE_BAT = PARENT / "RESTORE-PREVIOUS-VERSION.bat"
FETCH_TIMEOUT = 5
BACKUP_FILES = ["app.py", "updater.py", "test_app.py", "test_updater.py",
                "SETUP.md", "START HERE.txt", "run.bat",
                "close-app-tab.ps1", "config.json", "version.txt",
                "launcher-home.txt"]


def _get(url, timeout=FETCH_TIMEOUT):
    req = urllib.request.Request(url, headers={"User-Agent": "local-llm-updater"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _vtuple(v):
    try:
        return tuple(int(x) for x in str(v).split("."))
    except Exception:
        return (0,)


def _folder_version(folder):
    try:
        return (folder / "version.txt").read_text(encoding="utf-8").strip()
    except Exception:
        return "0"


def read_config(folder):
    try:
        return json.loads((folder / "config.json").read_text(encoding="utf-8"))
    except Exception:
        return {}


def active_folder():
    try:
        name = POINTER.read_text(encoding="utf-8").strip()
        cand = PARENT / name
        if (name and cand.is_dir() and (cand / "app.py").exists()
                and not (cand / "broken.txt").exists()):
            return cand
        if name and not cand.is_dir():
            POINTER.unlink(missing_ok=True)
    except Exception:
        pass
    return HERE


def version_folders():
    out = []
    try:
        for p in PARENT.iterdir():
            if (p.is_dir() and p.name.startswith("local-llm-v")
                    and (p / "app.py").exists()):
                out.append((_vtuple(p.name[len("local-llm-v"):]), p))
    except Exception:
        pass
    out.sort(key=lambda t: t[0], reverse=True)
    return out


def restore_point():
    """The newest healthy version folder that is not the active
    one — the single restore point — or None."""
    act = active_folder()
    for _, p in version_folders():
        if p != act and not (p / "broken.txt").exists():
            return p
    return None


def _sibling_url(manifest_url, filename):
    import urllib.parse
    return (manifest_url.rsplit("/", 1)[0] + "/"
            + urllib.parse.quote(filename))


def _download_release(manifest, manifest_url, dest):
    dest.mkdir(parents=True, exist_ok=True)
    for name, want in manifest["files"].items():
        data = _get(_sibling_url(manifest_url, name), timeout=30)
        if hashlib.sha256(data).hexdigest() != want:
            return False
        (dest / name).write_bytes(data)
    return True


def _release_verified(folder, manifest, skip=()):
    try:
        return all(
            (folder / n).exists()
            and hashlib.sha256((folder / n).read_bytes()).hexdigest() == h
            for n, h in manifest["files"].items() if n not in skip)
    except Exception:
        return False


def auto_backup():
    """One rolling backup zip in Documents: app + settings, never
    the models. Refreshed at every start; restore = unzip anywhere
    and double-click run.bat."""
    try:
        src = active_folder()
        docs = Path.home() / "Documents"
        docs.mkdir(parents=True, exist_ok=True)
        dest = docs / "LocalLLM-backup.zip"
        tmp = docs / "LocalLLM-backup.zip.tmp"
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
            for name in BACKUP_FILES:
                f = src / name
                if f.exists():
                    z.write(f, arcname=name)
            for f in src.glob("README-*.md"):
                z.write(f, arcname=f.name)
        tmp.replace(dest)
    except Exception:
        pass


def write_restore_helpers():
    """Name the restore point in local-llm-restore.txt and keep a
    one-click RESTORE-PREVIOUS-VERSION.bat beside the folders. The
    .bat lives OUTSIDE every version folder, so it still works when
    the app itself will not start."""
    try:
        rp = restore_point()
        if rp is None:
            RESTORE_POINTER.unlink(missing_ok=True)
            RESTORE_BAT.unlink(missing_ok=True)
            return
        RESTORE_POINTER.write_text(rp.name + "\n", encoding="utf-8")
        act = active_folder()
        lines = ["@echo off",
                 "rem Made by Local LLM. One click goes back to the "
                 "previous version.",
                 f"echo Going back to the previous version ({rp.name})..."]
        if act != rp:
            lines.append(f'echo broken>"%~dp0{act.name}\\broken.txt"')
        lines.append('del "%~dp0local-llm-latest.txt" >nul 2>&1')
        lines.append(f'start "" "%~dp0{rp.name}\\run.bat"')
        lines.append("exit")
        RESTORE_BAT.write_text("\r\n".join(lines) + "\r\n",
                               encoding="utf-8")
    except Exception:
        pass


def cleanup_versions(extra_keep=None):
    """Keep the active folder, the folder whose run.bat started this
    (it is still running), and the ONE restore point. Broken folders,
    older versions and stale staging are deleted."""
    try:
        act = active_folder()
        rp = restore_point()
        keep = {act, HERE}
        if rp:
            keep.add(rp)
        if extra_keep:
            keep.add(Path(extra_keep))
        for _, p in version_folders():
            if p not in keep:
                shutil.rmtree(p, ignore_errors=True)
        for p in PARENT.iterdir():
            if p.is_dir() and p.name.endswith(".tmp") and p.name.startswith("local-llm-v"):
                shutil.rmtree(p, ignore_errors=True)
    except Exception:
        pass


def cleanup_logs(keep_days):
    """Delete LM Studio server-log files older than keep_days.
    keep_days None = keep everything. Conversations are not logs
    and are never touched."""
    if keep_days is None:
        return
    try:
        logs = Path.home() / ".lmstudio" / "server-logs"
        if not logs.is_dir():
            return
        cutoff = time.time() - float(keep_days) * 86400
        for f in logs.iterdir():
            try:
                if f.is_file() and f.stat().st_mtime < cutoff:
                    f.unlink()
            except Exception:
                pass
    except Exception:
        pass


def _install_release(manifest, url, dest):
    """Download the release into staging, carry the active config
    over, and swap it into dest. True only when the result verifies."""
    staging = PARENT / (dest.name + ".tmp")
    shutil.rmtree(staging, ignore_errors=True)
    if not _download_release(manifest, url, staging):
        shutil.rmtree(staging, ignore_errors=True)
        return False
    src_cfg = active_folder() / "config.json"
    if src_cfg.exists():
        try:
            shutil.copyfile(src_cfg, staging / "config.json")
        except Exception:
            pass
    old = PARENT / (dest.name + ".old")
    shutil.rmtree(old, ignore_errors=True)
    try:
        if dest.exists():
            dest.rename(old)
        staging.rename(dest)
    except Exception:
        shutil.rmtree(staging, ignore_errors=True)
        return False
    shutil.rmtree(old, ignore_errors=True)
    return True


def check_update(cfg):
    url = (cfg.get("update_url") or "").strip()
    if not url:
        return
    try:
        manifest = json.loads(_get(url).decode("utf-8"))
        newv = str(manifest["version"])
        act = active_folder()
        curv = _vtuple(_folder_version(act))
        if _vtuple(newv) > curv:
            dest = PARENT / ("local-llm-v" + newv)
            ok = dest.is_dir() and _release_verified(dest, manifest, skip=("config.json",))
            if not ok:
                ok = _install_release(manifest, url, dest)
            if ok:
                POINTER.write_text(dest.name + "\n", encoding="utf-8")
        elif _vtuple(newv) == curv and not _release_verified(act, manifest, skip=("config.json",)):
            # Same version but a file is missing or damaged: repair
            # by swapping in a clean, verified copy.
            _install_release(manifest, url, act)
    except Exception:
        pass


def main():
    cfg = read_config(active_folder()) or read_config(HERE)
    try:
        cleanup_logs(cfg.get("log_keep_days", 7))
    except Exception:
        pass
    auto_backup()
    try:
        check_update(cfg)
    except Exception:
        pass
    cleanup_versions(sys.argv[1] if len(sys.argv) > 1 else None)
    write_restore_helpers()
    return 0


if __name__ == "__main__":
    sys.exit(main())
