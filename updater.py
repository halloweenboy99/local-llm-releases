"""Local LLM — launch-time updater (run by run.bat before the app starts).

What it does, in order, all quietly and never raising:
  1. Deletes LM Studio server logs older than the user's chosen
     retention (config.json "log_keep_days"; null = keep everything).
     Server logs can contain prompt text, so this is a privacy
     cleanup as much as a disk one. Conversations are never touched.
  2. If config.json has an "update_url", fetches the release manifest
     (a small JSON file: version + a SHA-256 fingerprint per file).
     If the release is newer than the active version, downloads the
     files into a NEW folder beside this one, verifies every file's
     fingerprint, copies the active config.json into it (settings and
     model picks carry over), and points local-llm-latest.txt at it.
     Any failure — no network, a fingerprint mismatch, anything —
     leaves the current version untouched and it launches as usual.
  3. Tidies old version folders: the original folder and the active
     one are never deleted; of the rest, only the newest (the
     fallback) is kept.

The update source is a public read-only file list. Nothing about
the user is sent — the fetch is a plain GET with no data attached.
"""

import hashlib
import json
import shutil
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
POINTER = PARENT / "local-llm-latest.txt"
FETCH_TIMEOUT = 5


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
    except Exception:
        pass
    return HERE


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


def _release_verified(folder, manifest):
    try:
        return all(
            (folder / n).exists()
            and hashlib.sha256((folder / n).read_bytes()).hexdigest() == h
            for n, h in manifest["files"].items())
    except Exception:
        return False


def cleanup_versions(extra_keep=None):
    """Keep the launcher-home folder, the folder whose run.bat started
    this (extra_keep), this folder, the active folder, and the newest
    other healthy version (the fallback). Broken folders and older
    versions are deleted, as is stale staging."""
    try:
        folders = []
        for p in PARENT.iterdir():
            if (p.is_dir() and p.name.startswith("local-llm-v")
                    and (p / "app.py").exists()):
                folders.append((_vtuple(p.name[len("local-llm-v"):]), p))
        folders.sort(key=lambda t: t[0], reverse=True)
        keep = {HERE, active_folder()}
        if extra_keep:
            keep.add(Path(extra_keep))
        for _, p in folders:
            if (p / "launcher-home.txt").exists():
                keep.add(p)
        extras = []
        for _, p in folders:
            if p in keep:
                continue
            if (p / "broken.txt").exists():
                shutil.rmtree(p, ignore_errors=True)
            else:
                extras.append(p)
        for p in extras[1:]:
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


def check_update(cfg):
    url = (cfg.get("update_url") or "").strip()
    if not url:
        return
    try:
        manifest = json.loads(_get(url).decode("utf-8"))
        newv = str(manifest["version"])
        if _vtuple(newv) <= _vtuple(_folder_version(active_folder())):
            return
        dest_name = "local-llm-v" + newv
        dest = PARENT / dest_name
        ok = dest.is_dir() and _release_verified(dest, manifest)
        if not ok:
            staging = PARENT / (dest_name + ".tmp")
            shutil.rmtree(staging, ignore_errors=True)
            if _download_release(manifest, url, staging):
                src_cfg = active_folder() / "config.json"
                if src_cfg.exists():
                    shutil.copyfile(src_cfg, staging / "config.json")
                shutil.rmtree(dest, ignore_errors=True)
                staging.rename(dest)
                ok = True
            else:
                shutil.rmtree(staging, ignore_errors=True)
        if ok:
            POINTER.write_text(dest_name, encoding="utf-8")
    except Exception:
        pass


def main():
    cfg = read_config(active_folder()) or read_config(HERE)
    try:
        cleanup_logs(cfg.get("log_keep_days", 7))
    except Exception:
        pass
    try:
        check_update(cfg)
    except Exception:
        pass
    cleanup_versions(sys.argv[1] if len(sys.argv) > 1 else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
