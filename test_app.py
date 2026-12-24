"""Mock test: fake LM Studio + fake SearXNG, exercises the real pipeline."""
import json, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import app

CALLS = []
PAYLOADS = []
UNLOADS = []
LOADS = []
CHECKER_MODE = {"verdict": "revise", "detail": "ok", "detail_n": 0}
FAIL_BIG = {"count": 0}
INITIAL_LOADED = {"minicpm5-15b": [{"id": "minicpm5-15b",
                                    "config": {"context_length": 16384}}]}
LOADED = json.loads(json.dumps(INITIAL_LOADED))


def reset_state():
    CALLS.clear(); PAYLOADS.clear(); UNLOADS.clear(); LOADS.clear()
    LOADED.clear(); LOADED.update(json.loads(json.dumps(INITIAL_LOADED)))
    FAIL_BIG["count"] = 0
    CHECKER_MODE.update({"verdict": "revise", "detail": "ok", "detail_n": 0})

class FakeLM(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if "/api/v1/models" in self.path:  # native API: stateful loaded map
            payload = {"models": [{"key": k, "loaded_instances": v}
                                  for k, v in LOADED.items()]}
        else:  # OpenAI-compatible model list
            payload = {"data": [{"id": "qwen3.8-27b"}, {"id": "qwen3-32b-abliterated"},
                                {"id": "minicpm5-15b"}]}
        body = json.dumps(payload).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
    def do_POST(self):
        req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path.endswith("/unload"):
            UNLOADS.append(req["instance_id"])
            for k in list(LOADED):
                LOADED[k] = [i for i in LOADED[k] if i["id"] != req["instance_id"]]
                if not LOADED[k]:
                    del LOADED[k]
            body = b"{}"
            self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers()
            self.wfile.write(body); return
        if self.path.endswith("/load"):
            LOADS.append((req["model"], req.get("context_length")))
            if FAIL_BIG["count"] > 0 and req.get("context_length") == 24576:
                FAIL_BIG["count"] -= 1
                body = b"{}"
                self.send_response(500); self.send_header("Content-Length", str(len(body))); self.end_headers()
                self.wfile.write(body); return
            LOADED[req["model"]] = [{"id": req["model"],
                                     "config": {"context_length": req.get("context_length")}}]
            body = b"{}"
            self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers()
            self.wfile.write(body); return
        CALLS.append(req["model"])
        PAYLOADS.append(req)
        system = req["messages"][0]["content"]
        finish = "stop"
        reasoning = None
        if "setup helper" in system:
            text = "Helper reply: set Max Concurrent Predictions to 1."
        elif "strict reviewer" in system:
            user = req["messages"][1]["content"]
            if "give ONLY your verdict" in user:
                # v2.0 step 1: verdict only
                mode = CHECKER_MODE["verdict"]
                if mode == "length":
                    text = ""
                    reasoning = "looping verdict thinking"
                    finish = "length"
                elif mode == "pass":
                    text = "VERDICT: PASS"
                elif mode == "reverse":
                    text = "VERDICT: REVERSE"
                elif mode == "garbled":
                    text = "It looks mostly fine to me, no major complaints."
                else:
                    text = "VERDICT: REVISE"
            else:
                # v2.0 step 2 (problems list) or the legacy single-pass check
                CHECKER_MODE["detail_n"] += 1
                if CHECKER_MODE["detail"] == "length_always" or (
                        CHECKER_MODE["detail"] == "length_once"
                        and CHECKER_MODE["detail_n"] == 1):
                    text = ""
                    reasoning = "looping detail thinking"
                    finish = "length"
                elif "List the specific problems" in user:
                    text = "1. Wrong path.\n2. Unsafe flag."
                elif CHECKER_MODE["detail"] == "reverse_text":
                    text = "VERDICT: REVERSE\n1. Wrong path."
                else:
                    text = "VERDICT: REVISE\n1. Wrong path."
        elif "TRIGGER_CRLF" in req["messages"][1]["content"]:
            # Model emits Windows line endings (live case, Dec 23, 2026).
            text = "Script:\r\n```bash\r\n#!/bin/bash\r\necho hi\r\n```"
        elif "corrected final" in req["messages"][1]["content"]:
            text = "Fixed.\n```bash\necho ok\n```"
        elif "TRIGGER_LENGTH_EMPTY" in req["messages"][1]["content"]:
            # Cut off while still thinking: no answer text at all (live case).
            text = ""
            reasoning = "long unfinished thinking ... the tail of the reasoning"
            finish = "length"
        elif "TRIGGER_LENGTH" in req["messages"][1]["content"]:
            text = "Partial answer that got cut"
            finish = "length"
        else:
            text = "Draft.\n```bash\necho draft\n```"
        message = {"content": text}
        if reasoning is not None:
            message["reasoning_content"] = reasoning
        body = json.dumps({"choices": [{"message": message,
                                        "finish_reason": finish}]}).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)

class FakeSearch(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        body = json.dumps({"results": [{"title": "T", "url": "https://example.com",
                                        "content": "snippet"}]}).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)

lm = ThreadingHTTPServer(("127.0.0.1", 0), FakeLM)
sx = ThreadingHTTPServer(("127.0.0.1", 0), FakeSearch)
threading.Thread(target=lm.serve_forever, daemon=True).start()
threading.Thread(target=sx.serve_forever, daemon=True).start()

cfg = {"lm_studio_url": f"http://127.0.0.1:{lm.server_port}/v1",
       "searxng_url": f"http://127.0.0.1:{sx.server_port}",
       "models": app.guess_models(app.list_models(
           {"lm_studio_url": f"http://127.0.0.1:{lm.server_port}/v1"}))}
assert cfg["models"] == {"coding": "qwen3.8-27b", "unlocked": "qwen3-32b-abliterated",
                         "checker": "minicpm5-15b"}, cfg["models"]

# Coding + search: generator -> checker(REVISE) -> generator revise
app.JOBS["t1"] = {"status": "running"}
app.run_pipeline("t1", cfg, "coding", True, "write a pi check script")
job = app.JOBS["t1"]
assert job["status"] == "done", job
assert CALLS == ["qwen3.8-27b", "minicpm5-15b", "minicpm5-15b", "qwen3.8-27b"], CALLS
assert job["revised"] and "Fixed" in job["final"] and job["sources"][0]["url"].endswith("example.com")
assert "bash block" in job["static_check"] or "shellcheck" in job["static_check"]
# v1.1: the generator stage must eject the (pretend-loaded) checker first
assert "minicpm5-15b" in UNLOADS, UNLOADS
# v1.8: the app must NEVER load a model explicitly - JIT loads only
# (every explicit-load live run cliffed; no JIT load ever did)
assert LOADS == [], LOADS
# v2.0: two-step check - verdict call (1024 budget since v2.1) then problems call (6000),
# both carrying repeat_penalty; generator calls carry neither cap nor penalty;
# a clean run means no fallback and no note
assert "Unsafe flag" in job["review"], job
checker_payloads = [p for p in PAYLOADS if p["model"] == "minicpm5-15b"]
assert checker_payloads[0].get("max_tokens") == 1024, checker_payloads[0]
assert checker_payloads[1].get("max_tokens") == 6000, checker_payloads[1]
assert all(p.get("repeat_penalty") == 1.15 for p in checker_payloads), checker_payloads
gen_payloads = [p for p in PAYLOADS if p["model"] == "qwen3.8-27b"]
assert all("max_tokens" not in p and "repeat_penalty" not in p
           for p in gen_payloads), gen_payloads
assert job["check_note"] == "", job

# Unlocked must never call the coding model
reset_state()
app.JOBS["t2"] = {"status": "running"}
app.run_pipeline("t2", cfg, "unlocked", False, "hello")
assert app.JOBS["t2"]["status"] == "done", app.JOBS["t2"]
assert "qwen3.8-27b" not in CALLS and CALLS[0] == "qwen3-32b-abliterated", CALLS
assert LOADS == [], LOADS
# v1.1: a context-length cutoff must surface as a plain stopped-short report
app.JOBS["t3"] = {"status": "running"}
app.run_pipeline("t3", cfg, "coding", False, "TRIGGER_LENGTH please")
job3 = app.JOBS["t3"]
assert job3["status"] == "stopped", job3
assert "STOPPED SHORT" in job3["stopped_message"] and "generator" in job3["stopped_message"], job3
assert "cut" in job3["final"], job3

# v1.2: cut off mid-thought (empty answer) -> show the reasoning tail, labeled
app.JOBS["t4"] = {"status": "running"}
app.run_pipeline("t4", cfg, "coding", False, "TRIGGER_LENGTH_EMPTY please")
job4 = app.JOBS["t4"]
assert job4["status"] == "stopped", job4
assert "never got out of its thinking" in job4["final"], job4
assert "tail of the reasoning" in job4["final"], job4

# v1.7/v1.8: a run ejects EVERYTHING first - even a correctly loaded
# instance and an unrelated model - and still never loads explicitly.
reset_state()
LOADED["qwen3.8-27b"] = [{"id": "qwen3.8-27b", "config": {"context_length": 24576}}]
LOADED["qwen3-32b-abliterated"] = [{"id": "qwen3-32b-abliterated",
                                    "config": {"context_length": 16384}}]
app.JOBS["t6"] = {"status": "running"}
app.run_pipeline("t6", cfg, "coding", False, "write a pi check script")
assert app.JOBS["t6"]["status"] == "done", app.JOBS["t6"]
assert "qwen3-32b-abliterated" in UNLOADS, UNLOADS
assert "qwen3.8-27b" in UNLOADS, UNLOADS
assert LOADS == [], LOADS

# v2.0: PASS fast path - one checker call total, no detail request, no revision
reset_state()
CHECKER_MODE["verdict"] = "pass"
app.JOBS["t7"] = {"status": "running"}
app.run_pipeline("t7", cfg, "coding", False, "write a pi check script")
job7 = app.JOBS["t7"]
assert job7["status"] == "done", job7
assert CALLS == ["qwen3.8-27b", "minicpm5-15b"], CALLS
assert job7["review"] == "VERDICT: PASS" and not job7["revised"], job7
assert job7["check_note"] == "", job7

# v2.0: garbled verdict -> legacy single-pass fallback (noted) -> REVISE -> revision
reset_state()
CHECKER_MODE["verdict"] = "garbled"
app.JOBS["t8"] = {"status": "running"}
app.run_pipeline("t8", cfg, "coding", False, "write a pi check script")
job8 = app.JOBS["t8"]
assert job8["status"] == "done", job8
assert CALLS == ["qwen3.8-27b", "minicpm5-15b", "minicpm5-15b", "qwen3.8-27b"], CALLS
assert "verdict-only step" in job8["check_note"], job8
assert job8["review"].startswith("VERDICT: REVISE") and job8["revised"], job8

# v2.0: problems list loops on both attempts -> stopped, naming the checker,
# exactly 3 checker calls (verdict + detail + one retry, never more)
reset_state()
CHECKER_MODE["detail"] = "length_always"
app.JOBS["t9"] = {"status": "running"}
app.run_pipeline("t9", cfg, "coding", False, "write a pi check script")
job9 = app.JOBS["t9"]
assert job9["status"] == "stopped", job9
assert "checker" in job9["stopped_message"], job9
assert CALLS.count("minicpm5-15b") == 3, CALLS

# v2.0: problems list hits the budget once -> retry succeeds, note explains
reset_state()
CHECKER_MODE["detail"] = "length_once"
app.JOBS["t10"] = {"status": "running"}
app.run_pipeline("t10", cfg, "coding", False, "write a pi check script")
job10 = app.JOBS["t10"]
assert job10["status"] == "done", job10
assert CALLS.count("minicpm5-15b") == 3, CALLS
assert "Wrong path" in job10["review"] and "re-run" in job10["check_note"], job10

# v2.1: verdict step says REVERSE (the live typo) -> normalized to REVISE ->
# problems step runs and the revision pass fires
reset_state()
CHECKER_MODE["verdict"] = "reverse"
app.JOBS["t11"] = {"status": "running"}
app.run_pipeline("t11", cfg, "coding", False, "write a pi check script")
job11 = app.JOBS["t11"]
assert job11["status"] == "done", job11
assert CALLS == ["qwen3.8-27b", "minicpm5-15b", "minicpm5-15b", "qwen3.8-27b"], CALLS
assert job11["review"].startswith("VERDICT: REVISE") and job11["revised"], job11

# v2.1: legacy fallback review TEXT says REVERSE -> the revision gate itself
# tolerates it and the revision still runs
reset_state()
CHECKER_MODE["verdict"] = "garbled"
CHECKER_MODE["detail"] = "reverse_text"
app.JOBS["t12"] = {"status": "running"}
app.run_pipeline("t12", cfg, "coding", False, "write a pi check script")
job12 = app.JOBS["t12"]
assert job12["status"] == "done", job12
assert job12["review"].startswith("VERDICT: REVERSE"), job12
assert job12["revised"], job12

# v2.1: CRLF model output is cleaned on arrival - no \r in draft or final
reset_state()
CHECKER_MODE["verdict"] = "pass"
app.JOBS["t13"] = {"status": "running"}
app.run_pipeline("t13", cfg, "coding", False, "TRIGGER_CRLF write a script")
job13 = app.JOBS["t13"]
assert job13["status"] == "done", job13
assert "\r" not in job13["draft"] and "\r" not in job13["final"], job13

# v2.2: auto_save_picks fills empty picks and writes config.json, never
# overwrites a saved pick, and fails silently when LM Studio is unreachable
import tempfile, pathlib
_tmp_cfg = pathlib.Path(tempfile.mkdtemp()) / "config.json"
_orig_config_path = app.CONFIG_PATH
app.CONFIG_PATH = _tmp_cfg
try:
    cfg_auto = {"lm_studio_url": cfg["lm_studio_url"], "searxng_url": "",
                "models": {"coding": "", "unlocked": "", "checker": ""}}
    assert app.auto_save_picks(cfg_auto) is True
    assert cfg_auto["models"] == {"coding": "qwen3.8-27b",
                                  "unlocked": "qwen3-32b-abliterated",
                                  "checker": "minicpm5-15b"}, cfg_auto
    assert json.loads(_tmp_cfg.read_text())["models"]["checker"] == "minicpm5-15b"
    cfg_auto["models"]["coding"] = "my-hand-picked-model"
    cfg_auto["models"]["checker"] = ""
    assert app.auto_save_picks(cfg_auto) is True
    assert cfg_auto["models"]["coding"] == "my-hand-picked-model", cfg_auto
    assert cfg_auto["models"]["checker"] == "minicpm5-15b", cfg_auto
    assert app.auto_save_picks(cfg_auto) is False
    cfg_dead = {"lm_studio_url": "http://127.0.0.1:9/v1", "searxng_url": "",
                "models": {"coding": "", "unlocked": "", "checker": ""}}
    assert app.auto_save_picks(cfg_dead) is False
finally:
    app.CONFIG_PATH = _orig_config_path

# v2.3: health_checks reports each link with plain levels and never throws;
# find_lmstudio returns a path or None without throwing on any platform
cfg_h = {"lm_studio_url": cfg["lm_studio_url"], "searxng_url": "",
         "models": {"coding": "qwen3.8-27b", "unlocked": "qwen3-32b-abliterated",
                    "checker": "minicpm5-15b"}}
checks_h = {c["name"]: c for c in app.health_checks(cfg_h)}
assert checks_h["LM Studio is answering"]["level"] == "ok", checks_h
assert checks_h["Model picks are set"]["level"] == "ok", checks_h
assert checks_h["Picked models are downloaded"]["level"] == "ok", checks_h
assert checks_h["Search server"]["level"] == "warn", checks_h
cfg_h2 = {"lm_studio_url": "http://127.0.0.1:9/v1", "searxng_url": "",
          "models": {"coding": "", "unlocked": "", "checker": ""}}
checks_h2 = {c["name"]: c for c in app.health_checks(cfg_h2)}
assert checks_h2["LM Studio is answering"]["level"] == "bad", checks_h2
assert checks_h2["Model picks are set"]["level"] == "bad", checks_h2
assert app.find_lmstudio() is None or isinstance(app.find_lmstudio(), str)
# v2.3 tiers: the setup check names a Graphics card line, and the VRAM
# probe returns None or a positive number without throwing
assert "Graphics card" in checks_h, checks_h
_v = app.gpu_vram_gb()
assert _v is None or _v > 0, _v
# whole-setup checks: RAM and disk lines are present too,
# and the RAM probe returns None or a positive number without throwing
assert "Computer memory (RAM)" in checks_h, checks_h
assert "Free disk space" in checks_h, checks_h
_r = app.system_ram_gb()
assert _r is None or _r > 0, _r

# v2.3 automated advice: every tier lands right, with the why attached
_adv = app.advise_setup(24.0, 64.0, 200.0, "RTX 5090")
assert _adv["tier"] == "Top" and all(m["status"] == "ok" for m in _adv["models"])
_adv = app.advise_setup(16.0, 64.0, 200.0, "RTX 5070 Ti")
assert _adv["tier"] == "Standard" and _adv["models"][1]["status"] == "ok"
_adv = app.advise_setup(16.0, 16.0, 200.0, None)
assert _adv["models"][1]["status"] == "tight", _adv["models"][1]
_adv = app.advise_setup(12.0, 32.0, 200.0, None)
assert _adv["tier"] == "12 GB" and all(m["status"] == "cant" for m in _adv["models"])
assert "Q4_K_M" in _adv["picks"][2]
_adv = app.advise_setup(8.0, 16.0, 200.0, None)
assert _adv["tier"] == "8 GB" and len(_adv["picks"]) == 3
_adv = app.advise_setup(6.0, 16.0, 200.0, None)
assert _adv["tier"] == "Limited"
_adv = app.advise_setup(None, None, None, None)
assert _adv["tier"] == "Unknown" and _adv["models"] == []
_adv = app.advise_setup(12.0, 32.0, 10.0, "RTX 4070 Laptop GPU")
assert any("Disk space" in n for n in _adv["notes"]), _adv["notes"]
assert "December 2026" in _adv["freshness"], _adv["freshness"]
_adv = app.advise_setup(16.0, 64.0, 200.0, "RTX 5070 Ti Laptop GPU")
assert any("laptop" in n for n in _adv["notes"]), _adv["notes"]

# v2.3 live recommendations: a fetched feed overlays the picks for the
# machine's tier (verdicts stay local); junk feeds change nothing, and
# a dead feed address returns None instead of raising
_feed = {"updated": "2027-01-15",
         "tiers": {"Standard": {"picks": ["NewBest-9000 — Q4_K_M"]}}}
_live = app.apply_live_recs(app.advise_setup(16.0, 64.0, 200.0, None),
                            _feed)
assert _live["picks"] == ["NewBest-9000 — Q4_K_M"], _live["picks"]
assert "2027-01-15" in _live["freshness"], _live["freshness"]
_same = app.apply_live_recs(app.advise_setup(16.0, 64.0, 200.0, None),
                            {"tiers": {"Top": {"picks": ["X"]}}})
assert "Q5_K_M" not in _same["picks"][0] and "UD-Q3_K_XL" in _same["picks"][0]
assert app.fetch_recs("http://127.0.0.1:9/nope.json") is None
# ...and a recs_url saved in config.json actually survives load_config
# (it was silently dropped by the key whitelist until this test)
import tempfile as _tf
from pathlib import Path as _Path
_tf_path = _Path(_tf.mkdtemp()) / "config.json"
_tf_path.write_text(json.dumps({"recs_url": "http://example.com/r.json"}),
                    encoding="utf-8")
_old_cp = app.CONFIG_PATH
app.CONFIG_PATH = _tf_path
try:
    assert app.load_config()["recs_url"] == "http://example.com/r.json"
finally:
    app.CONFIG_PATH = _old_cp

# v2.4: the Setup helper answers with the coding model, grounded in the
# guide and this machine's readings; history passes through; with no
# pick or no LM Studio it raises plainly instead of inventing an answer
reset_state()
_hreply = app.helper_reply(cfg, "why is generation slow?", [])
assert _hreply.startswith("Helper reply"), _hreply
_hp = [p for p in PAYLOADS if "setup helper" in p["messages"][0]["content"]]
assert _hp and _hp[-1]["model"] == "qwen3.8-27b", _hp
_hsys = _hp[-1]["messages"][0]["content"]
assert "Max Concurrent Predictions" in _hsys, _hsys[:300]
assert "tier" in _hsys, _hsys[:300]
assert _hp[-1].get("max_tokens") == 1600, _hp[-1]
# v2.5: the helper also runs a guided optimization session, and the
# page carries the button that starts it
assert "guided tuning session" in _hsys, _hsys[:600]
assert "estimated memory" in _hsys, _hsys[:600]
assert "Optimize my setup" in app.PAGE
app.helper_reply(cfg, "and the KV cache?",
                 [{"role": "user", "content": "why is generation slow?"},
                  {"role": "assistant", "content": _hreply}])
_huser = [p for p in PAYLOADS
          if "setup helper" in p["messages"][0]["content"]][-1]["messages"][1]["content"]
assert "why is generation slow?" in _huser and "and the KV cache?" in _huser, _huser
_cfg_dead_nopick = {"lm_studio_url": "http://127.0.0.1:9/v1", "searxng_url": "",
                    "models": {"coding": "", "unlocked": "", "checker": ""}}
try:
    app.helper_reply(_cfg_dead_nopick, "hi", [])
    raise AssertionError("helper_reply should raise when nothing is picked")
except ValueError as _exc:
    assert "SETUP.md" in str(_exc), _exc
_cfg_dead_pick = {"lm_studio_url": "http://127.0.0.1:9/v1", "searxng_url": "",
                  "models": {"coding": "qwen3.8-27b", "unlocked": "",
                             "checker": ""}}
try:
    app.helper_reply(_cfg_dead_pick, "hi", [])
    raise AssertionError("helper_reply should raise when LM Studio is down")
except Exception:
    pass

# v2.6: the one-click setup plans exact pinned downloads per tier,
# skips what is already on the PC, and never plans a download it
# cannot pin to a verified file
_p, _a, _m = app.download_plan("Standard", [])
assert len(_p) == 3 and not _a and not _m, (_p, _a, _m)
assert all(e["url"].startswith("https://huggingface.co/")
           and "@" not in e["url"] and e["quant"] for e in _p)
_p2, _a2, _ = app.download_plan("Standard", ["qwen3.8-27b"])
assert len(_p2) == 2 and len(_a2) == 1, (_p2, _a2)
_p3, _, _m3 = app.download_plan("12 GB", [])
assert len(_p3) == 2 and len(_m3) == 1, (_p3, _m3)
_p4, _, _m4 = app.download_plan("8 GB", [])
assert not _p4 and _m4, (_p4, _m4)
_lms = app.find_lms()
assert _lms is None or isinstance(_lms, str)
assert "Set it all up for me" in app.PAGE


# --- v2.7: copy-code buttons on the result sections ---
assert "Click here to copy the code" in app.PAGE and "extractCode" in app.PAGE and "setupCopy" in app.PAGE
assert "copyFinal" in app.PAGE and "copyDraft" in app.PAGE


# --- v2.8: housekeeping (config keys, model files, backup, fallback) ---
import os
import shutil
import tempfile
from pathlib import Path as _P
_save_cp = app.CONFIG_PATH
app.CONFIG_PATH = _P(tempfile.mkdtemp(prefix="llmcfg-")) / "config.json"
_cfg = app.load_config()
app.CONFIG_PATH = _save_cp
assert "update_url" in _cfg and _cfg["log_keep_days"] == 7
assert app.find_plan_entry("qwen3.8-27b") is not None
assert app.find_plan_entry("no-such-model") is None
_tmp = _P(tempfile.mkdtemp(prefix="llmhouse-"))
_old_home = os.environ.get("HOME")
os.environ["HOME"] = str(_tmp)
try:
    md = _tmp / ".lmstudio" / "models" / "pub" / "Some-Model-GGUF"
    md.mkdir(parents=True)
    gg = md / "Some-Model.Q4_K_M.gguf"
    gg.write_bytes(b"x" * 2048)
    disk = app.disk_models()
    assert len(disk) == 1 and disk[0]["name"] == "Some-Model.Q4_K_M.gguf"
    ok, msg = app.delete_model_file(_cfg, str(gg))
    assert ok and not gg.exists(), msg
    ok2, _ = app.delete_model_file(_cfg, "/etc/passwd")
    assert not ok2  # outside the models folder: refused
    ok3, _ = app.delete_model_file(_cfg, str(_tmp / "not-a-model.txt"))
    assert not ok3
    dest = app.backup_setup()
    import zipfile as _zf
    names = _zf.ZipFile(dest).namelist()
    assert "config.json" in names and "app.py" in names, names
finally:
    if _old_home is not None:
        os.environ["HOME"] = _old_home
    shutil.rmtree(_tmp, ignore_errors=True)
assert "Your models" in app.PAGE and "Back up my setup" in app.PAGE
assert "Go back to the previous version" in app.PAGE and "logBtn" in app.PAGE


# --- v2.9: log buttons, no broken file, model replace ---
assert "IF SOMETHING IS BROKEN" not in app.PAGE
assert "IF SOMETHING IS BROKEN.txt" not in app.BACKUP_FILES
assert "logBtn" in app.PAGE and "Delete after 1 day" in app.PAGE
assert "Keep everything" in app.PAGE
assert "automatically every time you start" in app.PAGE
_home2 = _P(tempfile.mkdtemp(prefix="llmrep-"))
_mdir = _home2 / ".lmstudio" / "models" / "someone"
_mdir.mkdir(parents=True)
(_mdir / "Qwen3.8-27B-UD-Q2_K_XL.gguf").write_bytes(b"old")
(_mdir / "Qwen3.8-27B-UD-Q3_K_XL.gguf").write_bytes(b"new")
(_mdir / "Other-Model-Q4_K_M.gguf").write_bytes(b"other")
_orig_home2 = app.Path.home
app.Path.home = classmethod(lambda cls: _home2)
try:
    removed = app._replace_older_files({}, {"expect": "qwen3.8-27b", "quant": "ud-q3_k_xl"})
finally:
    app.Path.home = _orig_home2
assert removed == ["Qwen3.8-27B-UD-Q2_K_XL.gguf"], removed
assert (_mdir / "Qwen3.8-27B-UD-Q3_K_XL.gguf").exists(), "new file deleted!"
assert (_mdir / "Other-Model-Q4_K_M.gguf").exists(), "unrelated model deleted!"
print("v1.1 app tests OK")


# v2.9: Close everything button + endpoint, and a real exit proof
assert 'id="exitBtn"' in app.PAGE and "exitbar" in app.PAGE and "position:sticky" in app.PAGE and "border-radius:999px" in app.PAGE
assert "barStatus" in app.PAGE and "syncBar" in app.PAGE  # v1.1: live status in the sticky bar  # v1.1 sticky pill and "Close everything" in app.PAGE
app.ALLOW_EXIT = False
assert app.schedule_shutdown() is False
app.ALLOW_EXIT = True
import subprocess as _sp, tempfile as _tf, shutil as _sh, sys as _sys, socket as _sock
_d = _tf.mkdtemp()
_sh.copy(app.__file__, _d + "/app.py")
_p = _sp.Popen([_sys.executable, "app.py"], cwd=_d)
try:
    _up = False
    for _ in range(60):
        try:
            _s = _sock.create_connection(("127.0.0.1", 8765), timeout=1)
            _s.close(); _up = True; break
        except OSError:
            time.sleep(0.25)
    assert _up, "subprocess app did not start"
    _req = urllib.request.Request("http://127.0.0.1:8765/api/exit",
                                  data=b"", method="POST")
    urllib.request.urlopen(_req, timeout=10).read()
    assert _p.wait(timeout=10) == 0
    print("exit subprocess test passed: /api/exit really closed the app")
finally:
    if _p.poll() is None:
        _p.kill()

# v1.1: a finished run auto-deletes its working notes (first draft + the
# checker's full review), leaving the verdict line and the final answer;
# a stopped run keeps everything. The helper log and history are capped
# so older exchanges delete themselves.
for _marker in ('id="reviewWrap"', 'id="draftWrap"', 'working notes were removed',
                'helperHistory.splice(0,2)', 'children.length>12'):
    assert _marker in app.PAGE, _marker
print("v1.1 app tests OK")

# v1.2: the helper can DO things - a whitelisted [[do:...]] tag in its
# reply becomes a one-click action for the user; anything else is
# stripped and ignored, and helper_reply still returns clean text.
_t, _a = app._parse_helper_action("Let me look.\n[[do:check]]")
assert _t == "Let me look." and _a and _a["kind"] == "check", (_t, _a)
_t, _a = app._parse_helper_action("Sure.\n[[do:logs:30]]")
assert _a and _a["kind"] == "logs" and _a["arg"] == 30, (_t, _a)
_t, _a = app._parse_helper_action("Boom [[do:wipe]] gone")
assert _a is None and "[[do" not in _t, (_t, _a)
_t, _a = app._parse_helper_action("plain answer")
assert _t == "plain answer" and _a is None, (_t, _a)
_real_chat = app.chat
try:
    app.chat = lambda *a, **k: "I can run the check for you.\n[[do:check]]"
    _t, _a = app.helper_reply_with_action(cfg, "is my setup ok?", [])
    assert _a and _a["kind"] == "check" and "[[do" not in _t, (_t, _a)
    assert app.helper_reply(cfg, "is my setup ok?", []) == _t
finally:
    app.chat = _real_chat
_hsys2 = app._helper_system_prompt(cfg)
assert "DOING THINGS" in _hsys2 and "[[do:check]]" in _hsys2, _hsys2[:400]
assert "runHelperAction" in app.PAGE and "helperGateAction" in app.PAGE
# v1.2: the helper is a floating chat box - a follow-you button opens
# it from anywhere on the page, Minimize tucks it back to the button
for _marker in ('id="helperPanel"', 'id="helperFab"', 'id="helperMin"',
                "classList.toggle('open')", '#helperFab{position:fixed'):
    assert _marker in app.PAGE, _marker
print("v1.2 app tests OK")

# v1.3: the helper asks ONCE for permission (yes/no) before doing
# tasks; a yes lets its actions run by themselves while it sets
# everything up and guides the user's own steps one at a time
for _marker in ('helperPerm', 'showPermPrompt', "You said yes",
                "You said no", "permission granted"):
    assert _marker in app.PAGE, _marker
assert "carry straight on into optimizing" in app._helper_system_prompt(cfg)
assert "and then optimize it" in app.PAGE
# v1.4: New topic button + server-log wipe
assert 'id="newTopicBtn"' in app.PAGE
assert "New topic" in app.PAGE
assert "/api/wipe-logs" in pathlib.Path(app.__file__).read_text(encoding="utf-8")
import os as _os
_td = tempfile.mkdtemp()
_old_home = _os.environ.get("HOME")
_os.environ["HOME"] = _td
try:
    _logs = pathlib.Path(_td) / ".lmstudio" / "server-logs"
    _logs.mkdir(parents=True)
    (_logs / "a.log").write_text("question text")
    (_logs / "b.log").write_text("more")
    _chats = pathlib.Path(_td) / ".lmstudio" / "conversations"
    _chats.mkdir(parents=True)
    (_chats / "keep.txt").write_text("a chat - never touched")
    assert app.wipe_server_logs() == 2
    assert not (_logs / "a.log").exists() and not (_logs / "b.log").exists()
    assert (_chats / "keep.txt").exists()
finally:
    if _old_home is None:
        del _os.environ["HOME"]
    else:
        _os.environ["HOME"] = _old_home
# v1.5: Save this answer + Test my speed
assert 'id="saveAnswerBtn"' in app.PAGE
assert 'id="speedBtn"' in app.PAGE
assert "/api/save-answer" in pathlib.Path(app.__file__).read_text(encoding="utf-8")
assert "/api/speedtest" in pathlib.Path(app.__file__).read_text(encoding="utf-8")
_td2 = tempfile.mkdtemp()
_old_home2 = _os.environ.get("HOME")
_os.environ["HOME"] = _td2
try:
    _p = app.save_answer("What is 2+2?", "4.")
    _saved = pathlib.Path(_p)
    assert _saved.exists() and "LocalLLM-Answers" in _p
    _txt = _saved.read_text(encoding="utf-8")
    assert "What is 2+2?" in _txt and "4." in _txt
finally:
    if _old_home2 is None:
        del _os.environ["HOME"]
    else:
        _os.environ["HOME"] = _old_home2
assert "normal range" in app._speed_verdict("qwen3.8-27b", 50)
assert "slower" in app._speed_verdict("qwen3.8-27b", 5)
assert "normal range" in app._speed_verdict("qwen3-32b-abliterated", 6.5)
assert "normal range" in app._speed_verdict("minicpm5-15b", 180)
# v1.6: Your files (RAG)
assert 'id="modeSel"' in app.PAGE
assert 'id="ragCard"' in app.PAGE
assert 'id="ragBuildBtn"' in app.PAGE
assert "/api/rag/drop" in pathlib.Path(app.__file__).read_text(encoding="utf-8")
assert app._chunk_text("x" * 3000)[0] and len(app._chunk_text("x" * 3000)) == 3
assert abs(app._cosine([1.0, 0.0], [1.0, 0.0]) - 1.0) < 1e-9
assert app._cosine([1.0, 0.0], [0.0, 1.0]) == 0.0
import re as _re
def _fake_vec(text):
    words = ["pi", "disk", "temp", "cook", "egg"]
    toks = _re.findall(r"[a-z]+", text.lower())
    return [float(toks.count(w)) for w in words] or [0.0] * 5
_real_embed = app._embed
app._embed = lambda cfg, text: _fake_vec(text)
_td3 = tempfile.mkdtemp()
_notes = pathlib.Path(_td3) / "notes"; _notes.mkdir()
(_notes / "pi.md").write_text("The Pi health check watches disk space and temp every hour.")
(_notes / "food.md").write_text("Cook each egg slowly and season at the end.")
try:
    _cfg = {"rag_folders": [_td3 + "/notes"],
            "rag_embedding_model": "fake",
            "lm_studio_url": "http://127.0.0.1:9/v1"}
    app.rag_build_index(_cfg)
    import time as _time
    for _ in range(50):
        _time.sleep(0.1)
        if app.RAG_STATE.get("status") in ("done", "error"):
            break
    assert app.RAG_STATE.get("status") == "done", app.RAG_STATE
    assert app.RAG_STATE.get("chunks") == 2, app.RAG_STATE
    _hits, _note = app.rag_retrieve(_cfg, "pi disk temp")
    assert _hits and _hits[0][1]["name"] == "pi.md", (_hits, _note)
    _hits2, _note2 = app.rag_retrieve(_cfg, "quantum zebra xylophone")
    assert _hits2 == [] and "No passages" in _note2
finally:
    app._embed = _real_embed
    _idx = pathlib.Path(app.__file__).resolve().parent / "rag-index.json"
    if _idx.exists():
        _idx.unlink()
print("v1.6 app tests OK")




print("ALL TESTS PASSED", CALLS)
