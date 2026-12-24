#!/usr/bin/env python3
"""
Local LLM v1.6 for MasterPC — single file, Python standard library only.

v2.8 (Dec 23, 2026):
  - Automatic updates: run.bat runs updater.py at every launch. It
    fetches a small release list (version + a SHA-256 fingerprint per
    file) from the package's update address; a newer release is
    downloaded into a NEW folder beside the current one, every file
    fingerprint-checked, the active config.json copied in, and
    local-llm-latest.txt pointed at it. run.bat is the permanent
    door: it starts the newest good version, and if one ever fails
    to start it marks it broken and falls back by itself. Old
    version folders are tidied automatically (the original folder,
    the current one, and one fallback are always kept).
  - Housekeeping in the app: a models manager (download a missing
    recommended model, delete a model file with its size shown),
    a "Back up my setup" button (one zip of app + settings in
    Documents; models excluded — re-downloadable), a log-retention
    choice for LM Studio's server logs (updater deletes older ones
    at launch; "keep everything" is an option; chats never touched),
    and a "Go back to the previous version" button. Plus a plain
    The launcher repairs a damaged copy by itself and keeps one
    restore point; there is no fix-it file to read.

v2.7 (Dec 23, 2026):
  - Copy code buttons: every result section that contains a code block
    (final answer, checker review, static check, first draft) gets a
    "Copy code" button beside it. One click copies ALL the code in that
    section — fences and language tags stripped, multiple blocks joined
    — ready to paste into a terminal or a file. Sections without code
    show no button. Nothing is sent anywhere; it's the browser's own
    clipboard.

v2.6 (Dec 23, 2026): one-click setup — the app fetches the models.
  - New "Set it all up for me" button: reads the PC, works out the
    tier, then downloads exactly the right model files for it
    through LM Studio's own command tool (lms get), each pinned to
    its publisher's repository and quant file on Hugging Face, so
    there is nothing to pick and nothing to get wrong. Every
    download is verified (LM Studio lists it, or its file is on
    disk) before the next starts; a failure stops the setup with a
    plain report instead of a guess. Already-downloaded models are
    skipped. Progress streams to the page. What stays manual, by
    design: installing Python and LM Studio themselves, and the
    per-model settings in SETUP.md Part 3 (the helper walks those).
    Tiers 8 GB / Limited and a couple of alternates have no pinned
    download and are handed to the guide + helper instead.

v2.5 (Dec 23, 2026): the Setup helper learns to optimize.
  - New "Optimize my setup" button in the Setup helper: the helper
    runs a guided tuning session for the user's own PC — one model
    at a time (writer, checker, second writer), one setting at a
    time, in SETUP.md Part 3's order, asking what the load screen
    shows (especially estimated memory) before moving on, and
    adjusting if a model does not fit the card. It ends by having
    the user run a question and comparing the speed with the
    guide's expectations for their tier. The helper only guides —
    it cannot change LM Studio's settings itself, and says so.

v2.4 (Dec 23, 2026): a Setup helper joins the app.
  - New "Setup helper" section on the page (POST /api/helper): a
    friend can ask about installing, tuning, or fixing this setup
    and get answers from the everyday-writer model, grounded in
    SETUP.md (read from this folder at ask time) plus the app's own
    readings of their PC (card, RAM, disk, tier, best picks). It
    runs entirely on their machine with their models, sends nothing
    anywhere, and keeps no history — the conversation lives only in
    the page and is gone when the app closes. It only covers this
    setup, and says so when asked about anything else.
  - The built-in Standard pick for the second writer no longer
    quotes a specific GPU Offload number, matching the live
    recommendations file (the guide's Part 3 keeps the per-tier
    numbers).
  - The built-in default search address is now empty: each copy's
    config.json carries its own (the author's copy keeps his Pi's
    address in its config file; a fresh copy has no search server
    until its owner sets one). Before, the default itself pointed
    at the author's Pi — a leftover detail of his setup in every
    copy, now removed.

v2.3 (Dec 23, 2026): the clean start moves into the app, and the static
check's line-ending flood is fixed at the transport.
  - New "Clean-start LM Studio" button (the author's request — no more
    .bat file to click): the app closes LM Studio completely, relaunches
    it, starts its server, and waits until it answers, showing progress
    on the page. run.bat now does the same clean start at launch
    (the author's call — one file, one double-click); the button covers
    mid-session slow-downs without restarting the app. It refuses to
    start while a run is in progress, and asks for confirmation first
    because it closes any open LM Studio chat.
  - Friend-proofing begins (the author's direction, Dec 23, 2026 — make
    it shareable as we go): if Search is requested but no SearXNG
    answers, the run no longer dies — the result page notes it and the
    run continues offline. A SETUP.md friend guide ships in the folder
    (requirements, the LM Studio per-model settings, model list).
  - Beginner pass (same day, the author: "very beginner friendly", with
    in-depth detail for the sceptical): run.bat now preflights Python
    and LM Studio and explains a miss in a plain popup instead of
    failing silently; SETUP.md is a click-by-click walkthrough plus a
    full transparency section (every file, every network claim, how
    to remove it); the page's not-reachable message now says where
    LM Studio's server switch lives.
  - Portability pass (same day): LM Studio is now FOUND, not assumed —
    run.bat and the clean-start button check the per-user path, the
    all-users path, then the registry App Paths entries. SETUP.md
    gained a "Different graphics card?" section (24/16/12/8 GB and
    no-GPU) built on one rule: the model file must be smaller than
    the card, with 1–2 GB to spare.
  - Beginner batch (same day, all five of Muse's suggested
    adaptations, approved by the author): a "Check my setup" button
    (/api/health + health_checks) that tests each link — LM Studio
    answering, picks set, picks downloaded, shellcheck, search
    server — and reports in plain words with ok/bad/warn levels;
    plain-English subtitles for the Coding/Unlocked sets; a "Fill in
    an example question" button; a START HERE.txt in the folder; and
    SETUP.md's fixes section keyed to the app's exact message texts
    so a friend can Ctrl+F what they are seeing.
  - Self-QA pass (same day, the author: "I don't want to have to test
    your work"): the page's JavaScript was extracted and syntax-
    checked; the app was booted standalone and /api/health exercised
    in the nothing-running state (its plain-word failures are the
    beginner path); the full mock suite re-run. One real find, fixed:
    run.bat only tried the `py` launcher — it now falls back to a
    verified-working `python` (Microsoft Store installs; a bare
    `where python` is not proof because of the WindowsApps stub).
  - Tier system (same day, the author: the shared setup must optimize
    DOWN for weaker rigs and UP for stronger ones): SETUP.md now
    opens with a Step 0 tier table (24+ GB runs better files — 27B
    Q5_K_M, 32B fully on-card; 16 GB is the standard setup; 12 and
    8 GB get smaller files that still fit, one model at a time), and
    Check my setup reads the card via nvidia-smi (gpu_vram_gb) and
    names the friend's tier. Two packages are produced: the author's
    own zip (config.json baked in with his models and his Pi's
    search address — his standing rule) and a friends zip with no
    config.json, so picks auto-fill on the friend's machine.
  - Whole-setup checks (same day, the author: "it wouldnt be just
    the gpu that matters right? it would be the whole setup?"):
    Check my setup also reports total RAM (system_ram_gb, Windows
    ctypes) and free disk space, with tier-appropriate guidance,
    and SETUP.md's Step 0 gained a "rest of the machine" section
    (RAM spill, CPU for the spilled part, SSD load times, laptop
    vs desktop cards at equal VRAM, AMD fine print).
  - Automated restrictions advice (same day, the author: the app
    should tell friends where their restrictions are, why, and
    what their best setup is given their gear): advise_setup() is
    a pure function of (VRAM, RAM, disk, GPU name) returning the
    tier, a per-model verdict for the standard setup's three
    models (ok / tight / cant, each with the reason), the tier's
    recommended downloads, and notes (laptop card, low RAM, disk
    shortfall). /api/health now returns it as "advice" alongside
    the checks, and the page renders it under Check my setup.
    SETUP.md's Step 0 table is the same logic in writing, so a
    sceptical friend can cross-check the app's advice by hand.
  - Best-for-rig, not my-models (same day, the author: "I don't
    want it to necessarily recommend my models, I want it to
    recommend what's best for their rig with the most up to date
    info"): the picks are the best current choice per tier/role
    (Dec 2026), the advice payload carries a "freshness" line
    saying so, the 8 GB tier names the strongest small models
    rather than shrinking the big ones, and the keep-files-current
    background job is charged with refreshing the recommendations
    (guide + app strings + both zips) when a clearly better model
    is released — the author's own baked config never changes
    without his say-so.
  - Live at open time (same day, the author: "most up to date
    meaning at the time they open the file"): a downloaded zip is
    frozen, so the app itself now checks for fresh picks when a
    friend clicks Check my setup — IF config.json carries a
    recs_url, current_advice fetches that JSON feed (fetch_recs,
    3s, plain GET, sends nothing) and apply_live_recs overlays
    the feed's picks for the detected tier, marking freshness
    "checked just now"; unreachable feed → built-in picks plus an
    honest note. The feed itself still needs a home (a public
    URL the author controls, e.g. a GitHub gist) — asked Dec 23;
    until then recs_url ships empty and the mechanism is dormant
    but tested (fake-feed overlay + dead-feed tests, plus a live
    localhost feed exercised end to end).
  - shellcheck_blocks now sends the script to shellcheck as BYTES.
    Live evidence (v2.2 Test 1, Dec 23, 2026): the static check still
    flooded SC1017 on every line despite the v2.1 in-memory \r strip —
    on Windows, a text-mode subprocess pipe translates \n back to \r\n
    while writing, undoing the strip in transit. (The mock tests run on
    Linux, where no translation happens, so they never saw it.)

v2.2 (Dec 23, 2026): model picks save themselves (the author's request —
clicking Save in every new version folder was busywork).
  - auto_save_picks(): whenever a model pick is empty, it is filled from
    the same auto-detection the UI used to only *show*, and config.json is
    written immediately. It runs at app startup, when the page fetches the
    model list, and at the start of every run — so a fresh folder simply
    works, even if LM Studio started after the app.
  - It NEVER overwrites a pick that is already saved: a manual choice made
    with the Save button always wins. The Save button stays for overrides,
    and the page still shows the three picks so a wrong guess is visible.

v2.1 (Dec 23, 2026): polish from the first live v2.0 run.
  - Verdict-step budget 256 -> 1024 tokens. Live evidence: MiniCPM spent
    the whole 256 thinking and was cut before it could state a verdict, so
    the fast path never fired. 1024 leaves room to think AND answer.
  - The revision gate now uses the same tolerant verdict extractor as the
    verdict step, and REVERSE counts as REVISE. Live evidence: the checker
    wrote "VERDICT: REVERSE" (its typo), the old exact-string gate missed
    it, and the revision pass never ran despite the REVISE intent.
  - Carriage returns (\r) are stripped from model output on arrival, and
    again from code blocks before the static check. Live evidence: the
    model emitted a ~280-line script with Windows line endings and
    shellcheck flagged SC2087 on dozens of lines; answers now come out
    Pi-ready as copied, and the static-check report shows real problems.

v2.0 (Dec 23, 2026): the name was EARNED, not given — this build
  (developed as v1.10 under the author's versioning rule) completed the
  first full live pipeline run end to end on Dec 23, 2026: generator,
  checker verdict, and a static check with real shellcheck findings.
  Code is identical to v1.10; only the name changed.
  - Checker restructured (the v1.9 live run showed MiniCPM ignores
    /no_think — it is a Qwen switch — and ignored the verdict-first
    instruction too, looping back into enumerated reasoning):
    * Every checker request now carries llama.cpp's repeat_penalty (1.15),
      aimed directly at the verbatim repetition loops. LM Studio's docs
      list repeat_penalty, frequency_penalty and presence_penalty as
      accepted fields on the OpenAI-compatible endpoint (verified Dec 23,
      2026). The generator's requests carry NO penalty and NO cap.
    * Two-step check: step 1 asks for ONLY the one-line verdict (256-token
      budget, verdict extracted from anywhere in the reply). PASS ends the
      check in seconds. REVISE triggers step 2, a separate problems-list
      request with the 6,000-token budget and the v1.9 retry behind it.
    * If the verdict step yields no usable verdict, the app falls back to
      the v1.9 single-pass check (with penalties) — the two-step can never
      become a new failure mode, only a faster path.
    * The result page's note explains any fallback or re-run, as before.

v1.9 (Dec 23, 2026):
  - Checker budget: the checker stage gets a 6,000-token cap (the generator
    stays uncapped — the author's rule). Live case: MiniCPM's review fell
    into a verbatim repetition loop and filled its whole 16k window without
    ever emitting a verdict. If the checker's first pass hits the budget
    (or returns without a VERDICT line), the app automatically re-runs the
    check once with thinking off and a verdict-first instruction; the
    result page notes the re-run. If the re-run also stops short, the
    stopped-short banner reports it as before.
  - Settled by live test after v1.8 shipped: the 27B's saved GUI context is
    24576 (77.3 tok/s sustained over 20,710 tokens via a GUI load); JIT
    loads inherit each model's saved config, which is what makes the v1.8
    no-explicit-load design work at 24k.

v1.8 (Dec 23, 2026):
  - Loading strategy reversed: the app no longer loads models explicitly.
    Three explicit-load runs (32k x2, 24k x1, reasoning on and off) all
    cliffed mid-generation; no JIT load ever did. Stages eject, then the
    chat request lets LM Studio load the model with its remembered GUI
    settings. Context is LM Studio's default (16k) again.

v1.7 (Dec 23, 2026):
  - Clean slate: every run starts by ejecting ALL loaded models (any
    previous model, including one left over from GUI use or a force-stopped
    run), with a short settle delay before the fresh load. A failed load
    is retried once after a pause before falling back. No more manual
    Eject step in LM Studio.

v1.6 (Dec 23, 2026):
  - Coding generator context: 16k -> 24k trial (the author's pick after the
    32k collapses). Checker and the unlocked 32B stay at 16k; the automatic
    fallback now retries at 16k if a 24k load fails.

v1.5 (Dec 23, 2026):
  - Coding context back to 16k (see the note at CODING_CONTEXT): both clean
    32k live runs collapsed to ~1-5 tok/s mid-generation and never
    recovered. Explicit per-model loading and the 16k fallback note stay.

v1.4 (Dec 23, 2026):
  - Per-model context windows, loaded explicitly by the app: the coding
    generator (Qwen3.8-27B) loads at 32k context so long reasoning cannot
    evict the answer; checker and the unlocked 32B stay at 16k. If a 32k
    load fails, the app retries at 16k and notes the fallback on the page.

v1.3 (Dec 23, 2026):
  - Reasoning/thinking default flipped to OFF (the author's call after the live
    tests: routine work runs direct with the checker + shellcheck behind it;
    thinking is opt-in per request for hard, ill-defined problems).

v1.2 (Dec 23, 2026, after the second live test):
  - When a length cutoff catches the model still inside its reasoning (answer
    text empty), the stopped-short page now shows the tail of that unfinished
    reasoning, labeled as such, instead of an empty box.

v1.1 (Dec 23, 2026, after the first live test):
  - Solo-model stages: before each stage, every OTHER loaded model is ejected
    via LM Studio's API, so the working model gets the full 16GB card. (In v1
    the generator + checker shared VRAM, spilled to system RAM, and crawled.)
  - Reasoning stays ON by default (the author's call: quality over speed) with a
    per-request toggle; OFF appends Qwen's /no_think switch. No token cap —
    the only ceiling is the per-request timeout, unchanged.
  - Stopped-short reporting: if the timeout hits or an answer fills the whole
    context window, the result page says so plainly, naming the stage, and
    labels anything shown as incomplete instead of failing silently.

Pipeline (per the author's Dec 20, 2026 decisions):
  Coding set:   Qwen3.8-27B generates -> MiniCPM checks -> revise only if needed
                -> shellcheck on extracted bash blocks if shellcheck is installed
                   (static check only; generated code is NEVER executed here)
  Unlocked set: abliterated Qwen3-32B generates -> MiniCPM checks -> revise only if needed
                (Qwen3.8 never touches this set)

Modes: Offline (default, nothing leaves the PC) or Search (query terms go to the
self-hosted SearXNG server, which queries search engines —
terms leave the house, so Search is opt-in per question and the mode is shown).

Privacy: binds 127.0.0.1 only, no-store headers, no prompt/output logging,
no localStorage, conversation state in memory only. The only file written is
config.json next to this script, holding model IDs and endpoints — no prompts.

Talks to LM Studio's OpenAI-compatible API at http://127.0.0.1:1234/v1.
Model IDs are discovered from /v1/models and confirmed in the UI, never guessed
silently: auto-matches are shown in the dropdowns for you to verify.
"""

import json
import os
import re
import shutil
import socket
import subprocess
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8765
CONFIG_PATH = Path(__file__).resolve().parent / "config.json"
DEFAULT_CONFIG = {
    "lm_studio_url": "http://127.0.0.1:1234/v1",
    "searxng_url": "",
    "recs_url": "",
    "update_url": "",
    "log_keep_days": 7,
    "rag_folders": [],
    "rag_embedding_model": "text-embedding-nomic-embed-text-v1.5",
    "models": {"coding": "", "unlocked": "", "checker": ""},
}
# Model loads/swaps on a 16GB card are slow; be patient rather than failing.
# This timeout is the ONLY ceiling on a single answer (no token cap, by design);
# if it ever hits, the UI says the model was stopped short — see StoppedShort.
LM_TIMEOUT = 1800
# Checker-only token budget (v1.9). The generator is NEVER capped (the author's
# rule); the checker's thinking is internal scaffolding, and a runaway loop
# there (live case, Dec 23, 2026) must terminate. A clean check used ~3,000.
CHECKER_MAX_TOKENS = 6000
# v2.0 checker tuning: the verdict-only step gets a small budget (a one-line
# verdict is hard to loop on), and every checker request carries llama.cpp's
# repeat_penalty to break verbatim repetition loops at the sampler level —
# the lever that does not depend on the model obeying instructions.
# v2.1: the budget is 1024, not 256 — live evidence showed MiniCPM spending
# all 256 thinking and getting cut before it could state the verdict.
VERDICT_MAX_TOKENS = 1024
CHECKER_REPEAT_PENALTY = 1.15
# v2.4 Setup helper budget: a helper answer is guidance, not a generated
# deliverable, so it gets a budget like the checker's (the generator in
# the main pipeline is still never capped).
HELPER_MAX_TOKENS = 1600
SEARCH_TIMEOUT = 30
TIME_LIMIT_MINUTES = LM_TIMEOUT // 60


class StoppedShort(Exception):
    """A model was cut off before finishing: 'time' = the per-request time
    limit hit; 'length' = the answer filled the whole context window.
    Carries any partial text so the UI can show it labeled as incomplete."""

    def __init__(self, kind, partial=""):
        super().__init__(kind)
        self.kind = kind
        self.partial = partial


def stopped_message(kind, stage_label):
    if kind == "time":
        return (f"STOPPED SHORT — the {TIME_LIMIT_MINUTES}-minute time limit hit while "
                f"{stage_label} was working. The model was stopped before it finished; "
                "anything shown below is incomplete, not a finished answer.")
    return (f"STOPPED SHORT — the answer filled the model's whole context window while "
            f"{stage_label} was working, so it ends mid-thought. "
            "Anything shown below is incomplete, not a finished answer.")


def _is_timeout(exc):
    if isinstance(exc, (TimeoutError, socket.timeout)):
        return True
    reason = getattr(exc, "reason", None)
    if isinstance(reason, (TimeoutError, socket.timeout)):
        return True
    return "timed out" in str(exc).lower() or "timeout" in type(exc).__name__.lower()

JOBS = {}  # job_id -> dict, in memory only, by design
JOBS_LOCK = threading.Lock()
RESTART = {"status": "idle", "message": ""}  # v2.3 clean-start progress
RESTART_LOCK = threading.Lock()
SETUP = {"status": "idle", "lines": [], "message": ""}  # v2.6 one-click setup
SETUP_LOCK = threading.Lock()


def load_config():
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    try:
        saved = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        for key in ("lm_studio_url", "searxng_url", "recs_url", "update_url"):
            if isinstance(saved.get(key), str) and saved[key]:
                cfg[key] = saved[key]
        if "log_keep_days" in saved:
            v = saved["log_keep_days"]
            if v is None or (isinstance(v, int) and not isinstance(v, bool) and 0 <= v <= 3650):
                cfg["log_keep_days"] = v
        if isinstance(saved.get("rag_folders"), list):
            cfg["rag_folders"] = [p for p in saved["rag_folders"]
                                  if isinstance(p, str) and p][:20]
        if isinstance(saved.get("rag_embedding_model"), str) and saved["rag_embedding_model"]:
            cfg["rag_embedding_model"] = saved["rag_embedding_model"]
        if isinstance(saved.get("models"), dict):
            for key in cfg["models"]:
                if isinstance(saved["models"].get(key), str):
                    cfg["models"][key] = saved["models"][key]
    except (OSError, ValueError):
        pass
    return cfg


def save_config(cfg):
    CONFIG_PATH.write_text(json.dumps(cfg, indent=2), encoding="utf-8")


def http_json(url, payload=None, timeout=30):
    data = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def list_models(cfg):
    data = http_json(cfg["lm_studio_url"].rstrip("/") + "/models", timeout=15)
    return [m["id"] for m in data.get("data", []) if isinstance(m, dict) and m.get("id")]


def _native_models_url(cfg):
    """LM Studio's native REST API lives at /api/v1 next to the OpenAI /v1."""
    base = cfg["lm_studio_url"].rstrip("/")
    if base.endswith("/v1"):
        base = base[: -len("/v1")]
    return base + "/api/v1/models"


def ensure_solo(cfg, keep_model):
    """Eject every loaded model except keep_model, so the model about to work
    gets the full graphics card. Two resident models on a 16GB card spill into
    system RAM and crawl (v1's revision ran at ~6 tok/s). Best-effort: any
    failure just leaves things as they were and the stage proceeds."""
    try:
        data = http_json(_native_models_url(cfg), timeout=30)
    except Exception:
        return
    for entry in data.get("models", []) if isinstance(data, dict) else []:
        if not isinstance(entry, dict):
            continue
        key = entry.get("key") or entry.get("id") or ""
        if key == keep_model:
            continue
        for inst in entry.get("loaded_instances") or []:
            iid = inst.get("id") if isinstance(inst, dict) else None
            if iid:
                try:
                    http_json(_native_models_url(cfg) + "/unload",
                              payload={"instance_id": iid}, timeout=120)
                except Exception:
                    pass


# Loading strategy (v1.8): the app NEVER loads a model itself. Every
# explicit POST /api/v1/models/load run on Dec 23, 2026 - at 32k AND at
# 24k context, reasoning on and off, clean slate or not - fell off a cliff
# partway through generation (~70 or ~35 tok/s down to ~1-5, never
# recovering). Every JIT load (LM Studio loading the model itself on the
# chat request, using the model's remembered GUI settings: full GPU
# offload, Flash Attention on, Q8_0 KV cache) finished cleanly or
# recovered from dips. So stages just eject whatever is in the way and
# let the chat request trigger the load. Context length is whatever
# LM Studio's own default says (16k) - the app cannot set it without
# breaking the load.

def _loaded_map(cfg):
    """{model key: [{"id": instance_id, "context_length": n or None}]} from
    the native API; {} if LM Studio cannot be reached."""
    try:
        data = http_json(_native_models_url(cfg), timeout=30)
    except Exception:
        return {}
    out = {}
    for entry in data.get("models", []) if isinstance(data, dict) else []:
        if not isinstance(entry, dict):
            continue
        key = entry.get("key") or entry.get("id") or ""
        insts = []
        for inst in entry.get("loaded_instances") or []:
            if isinstance(inst, dict) and inst.get("id"):
                conf = inst.get("config") or {}
                insts.append({"id": inst["id"],
                              "context_length": conf.get("context_length")})
        if key:
            out[key] = insts
    return out


def _unload_instance(cfg, instance_id):
    try:
        http_json(_native_models_url(cfg) + "/unload",
                  payload={"instance_id": instance_id}, timeout=120)
    except Exception:
        pass


def eject_all(cfg):
    """Eject EVERY loaded model, whatever it is (v1.7, the author's request).
    Runs at the start of every pipeline run so each run begins from an
    empty server: no stale instance at the wrong context, no leftover GUI
    chat model, and no reload racing the teardown of a force-stopped run
    (the Dec 23 slow load). A short settle delay lets VRAM actually free."""
    loaded = _loaded_map(cfg)
    for insts in loaded.values():
        for inst in insts:
            _unload_instance(cfg, inst["id"])
    if loaded:
        time.sleep(2)


def guess_models(model_ids):
    """Best-effort role guesses from model IDs; the UI shows them for confirmation."""
    def find(*needles):
        for mid in model_ids:
            low = mid.lower()
            if all(n in low for n in needles):
                return mid
        return ""
    return {
        "coding": find("3.8") or find("27b"),
        "unlocked": find("32b"),
        "checker": find("minicpm"),
    }


def auto_save_picks(cfg, ids=None):
    """v2.2: fill any EMPTY model pick from auto-detection and save
    config.json, so a fresh install folder runs without a manual Save.
    Never overwrites a saved pick. Silent no-op (returns False) when
    LM Studio is unreachable or nothing needed filling."""
    missing = [k for k, v in cfg["models"].items() if not v]
    if not missing:
        return False
    try:
        if ids is None:
            ids = list_models(cfg)
        guesses = guess_models(ids)
    except Exception:
        return False
    changed = False
    for key in missing:
        if guesses.get(key):
            cfg["models"][key] = guesses[key]
            changed = True
    if changed:
        try:
            save_config(cfg)
        except OSError:
            pass
    return changed


def chat(cfg, model, system, user, temperature=0.3, max_tokens=None,
         repeat_penalty=None):
    """One model request. Raises StoppedShort when the model is cut off —
    by the time limit, or by filling the whole context window — so the UI can
    say so plainly instead of presenting a truncated answer as finished.
    max_tokens and repeat_penalty are used ONLY for the checker (see
    CHECKER_MAX_TOKENS / CHECKER_REPEAT_PENALTY); the generator is never
    capped or penalized."""
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": temperature,
        "top_p": 0.9,
        "stream": False,
    }
    if max_tokens:
        payload["max_tokens"] = max_tokens
    if repeat_penalty:
        payload["repeat_penalty"] = repeat_penalty
    try:
        data = http_json(cfg["lm_studio_url"].rstrip("/") + "/chat/completions",
                         payload=payload, timeout=LM_TIMEOUT)
    except Exception as exc:
        if _is_timeout(exc):
            raise StoppedShort("time") from exc
        raise
    choice = data["choices"][0]
    message = choice["message"]
    content = (message.get("content") or "").strip()
    if choice.get("finish_reason") == "length":
        partial = content
        if not partial:
            # The model spent the whole window thinking and never produced
            # answer text (live case, Dec 23, 2026: 15,617 of 16,209 tokens
            # were reasoning). Show the tail of its thinking instead of an
            # empty box, labeled for what it is.
            reasoning = (message.get("reasoning_content") or "").strip()
            if reasoning:
                partial = ("[The model never got out of its thinking, so there is no "
                           "answer text. Here is the end of its unfinished reasoning:]\n\n"
                           + reasoning[-4000:])
        raise StoppedShort("length", partial=partial)
    return content


def _extract_verdict(text):
    """Find a VERDICT anywhere in a reply (the checker may not put it first).
    REVERSE counts as REVISE — the checker produced that exact typo live on
    Dec 23, 2026, and its intent was unmistakable."""
    m = re.search(r"VERDICT:\s*(PASS|REVISE|REVERSE)", (text or "").upper())
    if not m:
        return None
    return "REVISE" if m.group(1) in ("REVISE", "REVERSE") else "PASS"


def _checker_detail(job_id, cfg, model, system, user, legacy=False):
    """One budgeted, penalty-carrying checker pass. On a length stop (or, for
    the legacy single-pass form, a reply with no VERDICT line), retry once
    with the verdict-first / no-think instruction (v1.9 behavior).
    Returns (text, used_retry). A second length stop propagates StoppedShort."""
    text = None
    try:
        got = chat(cfg, model, system, user, temperature=0.2,
                   max_tokens=CHECKER_MAX_TOKENS,
                   repeat_penalty=CHECKER_REPEAT_PENALTY)
        if not legacy or got.upper().startswith("VERDICT:"):
            text = got
    except StoppedShort as exc:
        if exc.kind != "length":
            raise
    if text is not None:
        return text, False
    set_stage(job_id, "Checker's reasoning ran long — re-running the check with thinking off…")
    text = chat(cfg, model, system,
                user + "\n\n/no_think\n\nGive your verdict now, starting with "
                       "the VERDICT line. Do not re-analyze line by line; if revising, "
                       "list at most 10 specific problems.",
                temperature=0.2, max_tokens=CHECKER_MAX_TOKENS,
                repeat_penalty=CHECKER_REPEAT_PENALTY)
    return text, True


def run_check(job_id, cfg, model, system, user):
    """v2.0 two-step check. Returns (review_text, note_for_the_page).
    Step 1: verdict only, small budget. PASS ends the check. REVISE asks for
    the problems list as its own request. No usable verdict -> fall back to
    the v1.9 single-pass check, so this can only ever be a faster path,
    never a new failure mode."""
    verdict = None
    try:
        vtext = chat(cfg, model, system,
                     user + "\n\nFirst, give ONLY your verdict. Reply with exactly one line: "
                            "'VERDICT: PASS' or 'VERDICT: REVISE'. Do not explain yet.",
                     temperature=0.2, max_tokens=VERDICT_MAX_TOKENS,
                     repeat_penalty=CHECKER_REPEAT_PENALTY)
        verdict = _extract_verdict(vtext)
    except StoppedShort as exc:
        if exc.kind != "length":
            raise
    if verdict == "PASS":
        return "VERDICT: PASS", ""
    if verdict == "REVISE":
        set_stage(job_id, "Checker said REVISE — asking for the specific problems…")
        problems, retried = _checker_detail(
            job_id, cfg, model, system,
            user + "\n\nList the specific problems to fix, numbered. "
                   "Only actual problems — do not list things that are fine.")
        body = re.sub(r"^\s*VERDICT:\s*(PASS|REVISE)\s*\n?", "", problems,
                      count=1, flags=re.IGNORECASE).strip() or problems
        note = ("Note: the problems list hit its "
                f"{CHECKER_MAX_TOKENS:,}-token budget on the first attempt and was "
                "re-run with thinking off; the list below is from that re-run."
                if retried else "")
        return "VERDICT: REVISE\n" + body, note
    # Fallback: no usable verdict from the verdict-only step.
    review, retried = _checker_detail(job_id, cfg, model, system, user, legacy=True)
    note = ("Note: the checker's verdict-only step did not produce a usable "
            "verdict, so the full single-pass check ran instead.")
    if retried:
        note += (" Its first pass also hit the "
                 f"{CHECKER_MAX_TOKENS:,}-token budget and was re-run with thinking off.")
    return review, note


def searxng_search(cfg, query, limit=5):
    qs = urllib.parse.urlencode({"q": query, "format": "json"})
    url = cfg["searxng_url"].rstrip("/") + "/search?" + qs
    data = http_json(url, timeout=SEARCH_TIMEOUT)
    results = []
    for r in data.get("results", [])[:limit]:
        results.append({
            "title": r.get("title", ""),
            "url": r.get("url", ""),
            "snippet": (r.get("content") or "")[:500],
        })
    return results


def shellcheck_blocks(text):
    """Static-check bash/sh code blocks if shellcheck exists. Never executes code."""
    blocks = re.findall(r"```(?:bash|sh|shell)\n(.*?)```", text, re.DOTALL)
    if not blocks:
        return "No bash/sh code blocks found to static-check."
    exe = shutil.which("shellcheck")
    if not exe:
        return (f"{len(blocks)} bash block(s) found, but shellcheck is not installed "
                "on this PC yet — static check skipped, nothing was run.")
    reports = []
    for i, block in enumerate(blocks, 1):
        # v2.1: clean carriage returns before checking, so the report is
        # about real problems, not SC1017 line-ending noise.
        block = block.replace("\r\n", "\n").replace("\r", "\n")
        # v2.3: send BYTES, not text — on Windows a text-mode pipe turns
        # \n back into \r\n while writing, undoing the strip in transit.
        proc = subprocess.run([exe, "-s", "bash", "-"],
                              input=block.encode("utf-8"),
                              capture_output=True, timeout=60)
        out = (proc.stdout + proc.stderr).decode("utf-8", "replace").strip()
        reports.append(f"Block {i}: " + (out if out else "shellcheck clean."))
    return "\n\n".join(reports)


def find_lmstudio():
    """Locate LM Studio.exe beyond the standard install path, so the
    clean start also works for friends who installed it somewhere else
    (friend-proofing, Dec 23, 2026). Returns a path or None."""
    candidates = []
    local = os.environ.get("LOCALAPPDATA", "")
    if local:
        candidates.append(os.path.join(local, "Programs", "LM Studio",
                                       "LM Studio.exe"))
    prog = os.environ.get("ProgramFiles", "")
    if prog:
        candidates.append(os.path.join(prog, "LM Studio", "LM Studio.exe"))
    for path in candidates:
        if os.path.exists(path):
            return path
    try:  # registry App Paths, per-user then machine-wide
        import winreg
        for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            try:
                with winreg.OpenKey(
                        hive, r"SOFTWARE\Microsoft\Windows\CurrentVersion"
                              r"\App Paths\LM Studio.exe") as key:
                    path, _ = winreg.QueryValueEx(key, None)
                    if path and os.path.exists(path):
                        return path
            except OSError:
                continue
    except Exception:
        pass
    return None



def find_lms():
    """Locate LM Studio's command-line tool (lms), which ships with
    the app. Used only by the one-click setup, to download models.
    Returns a path or None; never raises."""
    home = Path.home()
    for path in (home / ".lmstudio" / "bin" / "lms.exe",
                 home / ".lmstudio" / "bin" / "lms"):
        if path.exists():
            return str(path)
    return shutil.which("lms")


# v2.6 one-click setup: the exact downloads for each tier, verified
# against the publishers' Hugging Face pages on Dec 23, 2026. Every
# entry pins the repository AND the quant file, so there is nothing
# to pick and nothing to get wrong. "expect" is the text a finished
# download's model ID / file name must contain before the app calls
# that step done — every download is verified, never assumed.
_DL_27B = "https://huggingface.co/unsloth/Qwen3.8-27B-GGUF"
_DL_32B = ("https://huggingface.co/"
           "mradermacher/Qwen3-32B-abliterated-GGUF")
_DL_CPM = ("https://huggingface.co/mradermacher/"
           "MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF")
DOWNLOAD_PLANS = {
    "Top": [
        {"label": "Everyday writer: Qwen3.8-27B (Q5_K_M file)",
         "url": _DL_27B, "quant": "ud-q5_k_m", "expect": "qwen3.8-27b"},
        {"label": "Second writer: Qwen3-32B-abliterated (Q4_K_M file)",
         "url": _DL_32B, "quant": "q4_k_m",
         "expect": "qwen3-32b-abliterated"},
        {"label": "Checker: MiniCPM5-15B (Q6_K file)",
         "url": _DL_CPM, "quant": "q6_k", "expect": "minicpm5-15b"},
    ],
    "Standard": [
        {"label": "Everyday writer: Qwen3.8-27B (UD-Q3_K_XL file)",
         "url": _DL_27B, "quant": "ud-q3_k_xl", "expect": "qwen3.8-27b"},
        {"label": "Second writer: Qwen3-32B-abliterated (Q4_K_M file)",
         "url": _DL_32B, "quant": "q4_k_m",
         "expect": "qwen3-32b-abliterated"},
        {"label": "Checker: MiniCPM5-15B (Q6_K file)",
         "url": _DL_CPM, "quant": "q6_k", "expect": "minicpm5-15b"},
    ],
    "12 GB": [
        {"label": "Everyday writer: Qwen3.8-27B (UD-Q2_K_XL file)",
         "url": _DL_27B, "quant": "ud-q2_k_xl", "expect": "qwen3.8-27b"},
        {"label": "Checker: MiniCPM5-15B (Q4_K_M file)",
         "url": _DL_CPM, "quant": "q4_k_m", "expect": "minicpm5-15b"},
    ],
}
MANUAL_DOWNLOADS = {
    "12 GB": ["your tier's second writer (SETUP.md Part 2) — it is "
              "downloaded in LM Studio's own search; the Setup "
              "helper below can walk you through it."],
    "8 GB": ["your tier's models (SETUP.md Part 2) — they are "
             "downloaded in LM Studio's own search; the Setup "
             "helper below can walk you through each one."],
    "Limited": ["your tier's models (SETUP.md Part 2) — they are "
                "downloaded in LM Studio's own search; the Setup "
                "helper below can walk you through each one."],
    "Unknown": ["your tier's models (SETUP.md Part 2) — work out "
                "your tier from the guide's Step 0 table first."],
}


def download_plan(tier, present):
    """Pure: what the one-click setup still has to fetch for this
    tier, given what is already on the PC (model IDs and/or model
    file names). Returns (to_get, already, manual)."""
    lowered = [p.lower().replace("-", "_") for p in present]
    to_get, already = [], []
    for entry in DOWNLOAD_PLANS.get(tier, []):
        if any(entry["expect"].replace("-", "_") in p for p in lowered):
            already.append(entry["label"])
        else:
            to_get.append(entry)
    return to_get, already, list(MANUAL_DOWNLOADS.get(tier, []))


def _download_verified(cfg, entry):
    """True only if the model is really there: LM Studio lists it,
    or its file is on disk in LM Studio's models folder."""
    try:
        ids = list_models(cfg)
    except Exception:
        ids = []
    if any(entry["expect"] in i.lower() for i in ids):
        return True
    models_dir = Path.home() / ".lmstudio" / "models"
    try:
        for gguf in models_dir.rglob("*.gguf"):
            name = gguf.name.lower().replace("-", "_")
            if (entry["expect"].replace("-", "_") in name
                    and entry["quant"] in name):
                return True
    except Exception:
        pass
    return False


def _setup_line(text):
    with SETUP_LOCK:
        SETUP["lines"].append(text)
        SETUP["lines"] = SETUP["lines"][-80:]



def models_dir():
    return Path.home() / ".lmstudio" / "models"


def disk_models():
    """Every .gguf in LM Studio's models folder, with its size."""
    out = []
    try:
        for g in sorted(models_dir().rglob("*.gguf")):
            try:
                out.append({"name": g.name, "path": str(g),
                            "gb": round(g.stat().st_size / 1e9, 2)})
            except Exception:
                pass
    except Exception:
        pass
    return out


def find_plan_entry(expect):
    for plan in DOWNLOAD_PLANS.values():
        for e in plan:
            if e["expect"] == expect:
                return e
    return None


def run_download_one(cfg, expect):
    """v2.8 model manager: download ONE planned model file, with the
    same care as the one-click setup — pinned file, verified after,
    plain stop on failure. Progress lands in SETUP."""
    def fail(msg):
        _setup_line("✗ " + msg)
        with SETUP_LOCK:
            SETUP["status"] = "error"
            SETUP["message"] = msg

    try:
        with SETUP_LOCK:
            SETUP["lines"] = []
        entry = find_plan_entry(expect)
        if not entry:
            return fail("That model isn't in the current plan, so it "
                        "can't be downloaded automatically.")
        lms = find_lms()
        if not lms:
            return fail("LM Studio's command tool was not found. "
                        "Install LM Studio first (SETUP.md Part 2) "
                        "and open it once, then try again.")
        _setup_line(f"Downloading {entry['label']} — it goes as fast "
                    "as your internet allows; you can leave it running.")
        cmd = [lms, "get", f"{entry['url']}@{entry['quant']}",
               "--gguf", "--yes"]
        try:
            proc = subprocess.Popen(
                cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            for line in proc.stdout:
                line = line.strip()
                if line:
                    _setup_line("  " + line[-160:])
            proc.wait()
        except Exception as exc:
            return fail(f"The download tool failed to start: {exc}")
        if _download_verified(cfg, entry):
            _setup_line(f"✓ Downloaded and checked: {entry['label']}")
            for old_name in _replace_older_files(cfg, entry):
                _setup_line(f"  Removed the older file it replaces: {old_name}")
            auto_save_picks(cfg)
            with SETUP_LOCK:
                SETUP["status"] = "done"
        else:
            return fail(f"{entry['label']} did not arrive — the "
                        "download didn't finish, so nothing was "
                        "changed. Check your internet and try again.")
    except Exception as exc:
        return fail(f"{type(exc).__name__}: {exc}")


def _replace_older_files(cfg, entry):
    """After a model download: delete OTHER files of the same model
    (same name, different quality file) — updating a model replaces
    the old one instead of piling up. Returns the removed names.
    The file that was just downloaded (matching name AND quality)
    is never touched."""
    removed = []
    try:
        models_dir = Path.home() / ".lmstudio" / "models"
        want = entry["expect"].replace("-", "_")
        quant = entry["quant"].replace("-", "_")
        for gguf in list(models_dir.rglob("*.gguf")):
            name = gguf.name.lower().replace("-", "_")
            if want in name and quant not in name:
                ok, _msg = delete_model_file(cfg, str(gguf))
                if ok:
                    removed.append(gguf.name)
    except Exception:
        pass
    return removed


def delete_model_file(cfg, path_str):
    """Delete one .gguf inside LM Studio's models folder — and
    nothing outside it, ever. Models are ejected first so no file
    is in use. Returns (ok, message)."""
    try:
        p = Path(path_str).resolve()
        root = models_dir().resolve()
        if (root not in p.parents or p.suffix.lower() != ".gguf"
                or not p.exists()):
            return False, ("That file isn't a model file in LM "
                           "Studio's models folder, so it was left "
                           "alone.")
    except Exception:
        return False, "That path could not be read."
    try:
        eject_all(cfg)
    except Exception:
        pass
    try:
        size = p.stat().st_size / 1e9
        p.unlink()
        parent = p.parent
        while (parent != root and parent.exists()
               and not any(parent.iterdir())):
            parent.rmdir()
            parent = parent.parent
        return True, f"Deleted {p.name} — freed about {size:.1f} GB."
    except Exception as exc:
        return False, (f"Couldn't delete it ({type(exc).__name__}). "
                       "If LM Studio has it open, close LM Studio "
                       "and try again.")


BACKUP_FILES = ["app.py", "updater.py", "test_app.py", "test_updater.py", "SETUP.md",
                "START HERE.txt",
                "run.bat", "close-app-tab.ps1", "config.json",
                "version.txt", "launcher-home.txt"]


def backup_setup():
    """Zip this setup — app + settings, NOT the models (they are
    huge and re-downloadable) — into the user's Documents folder,
    which Windows often syncs to OneDrive on its own. Returns the
    zip's path. Restore = unzip anywhere, double-click run.bat."""
    import datetime
    import zipfile
    docs = Path.home() / "Documents"
    docs.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
    dest = docs / f"LocalLLM-backup-{stamp}.zip"
    here = Path(__file__).resolve().parent
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for name in BACKUP_FILES:
            f = here / name
            if f.exists():
                z.write(f, arcname=name)
        for f in here.glob("README-*.md"):
            z.write(f, arcname=f.name)
    return str(dest)


def version_folders():
    """(version_tuple, folder) for every local-llm-v* folder beside
    this app's parent, newest first."""
    parent = Path(__file__).resolve().parent.parent
    out = []
    try:
        for p in parent.iterdir():
            if (p.is_dir() and p.name.startswith("local-llm-v")
                    and (p / "app.py").exists()):
                try:
                    vt = tuple(int(x) for x in
                               p.name[len("local-llm-v"):].split("."))
                except Exception:
                    vt = (0,)
                out.append((vt, p))
    except Exception:
        pass
    out.sort(key=lambda t: t[0], reverse=True)
    return out


def go_back_target():
    """Work out the fallback: (pointer_name_or_None, note). The
    pointer lives in the parent folder; deleting it returns to the
    launcher-home (original) folder."""
    parent = Path(__file__).resolve().parent.parent
    here = Path(__file__).resolve().parent
    folders = version_folders()
    my_vt = None
    for vt, p in folders:
        if p == here:
            my_vt = vt
    older = [p for vt, p in folders if my_vt is not None and vt < my_vt]
    if older:
        return older[0].name, "the previous version"
    return None, "the original version"


def local_models_payload(cfg):
    name, vram = gpu_info()
    ram = system_ram_gb()
    try:
        free = shutil.disk_usage(str(Path.home())).free / 1e9
    except Exception:
        free = None
    tier = advise_setup(vram, ram, free, name)["tier"]
    disk = disk_models()
    hay = " ".join(d["name"].lower().replace("-", "_") for d in disk)
    try:
        ids = list_models(cfg)
    except Exception:
        ids = []
    hay += " " + " ".join(i.lower().replace("-", "_") for i in ids)
    plan = []
    for e in DOWNLOAD_PLANS.get(tier, []):
        plan.append({"label": e["label"], "expect": e["expect"],
                     "have": e["expect"] in hay})
    return {"tier": tier, "plan": plan, "disk": disk,
            "log_keep_days": cfg.get("log_keep_days", 7)}


def run_setup(cfg):
    """v2.6 one-click setup, in a thread; progress lands in SETUP.
    Careful by design: read the PC first, download only the exact
    pinned files for the tier (through LM Studio's own tool),
    verify each one before moving on, and stop at the first
    failure with a plain report instead of guessing."""
    def fail(msg):
        _setup_line("✗ " + msg)
        with SETUP_LOCK:
            SETUP["status"] = "error"
            SETUP["message"] = msg

    try:
        with SETUP_LOCK:
            SETUP["lines"] = []
        lms = find_lms()
        if not lms:
            return fail("LM Studio's command tool was not found. "
                        "Install LM Studio first (SETUP.md Part 2) "
                        "and open it once, then click the button "
                        "again.")
        name, vram = gpu_info()
        ram = system_ram_gb()
        try:
            free = shutil.disk_usage(str(Path.home())).free / 1e9
        except Exception:
            free = None
        advice = advise_setup(vram, ram, free, name)
        tier = advice["tier"]
        _setup_line("Your PC: " + (name or "graphics card not read")
                    + (f" — {vram:.0f} GB" if vram else "")
                    + f". Your tier: {tier}.")
        try:
            present = list_models(cfg)
        except Exception:
            present = []
        try:
            models_dir = Path.home() / ".lmstudio" / "models"
            present += [g.name for g in models_dir.rglob("*.gguf")]
        except Exception:
            pass
        to_get, already, manual = download_plan(tier, present)
        for label in already:
            _setup_line(f"✓ Already on your PC: {label}")
        for entry in to_get:
            _setup_line(f"Downloading {entry['label']} — the slow "
                        "part. It goes as fast as your internet "
                        "allows; you can leave it running.")
            cmd = [lms, "get", f"{entry['url']}@{entry['quant']}",
                   "--gguf", "--yes"]
            try:
                proc = subprocess.Popen(
                    cmd, stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT, text=True,
                    creationflags=getattr(subprocess,
                                          "CREATE_NO_WINDOW", 0))
                for line in proc.stdout:
                    line = line.strip()
                    if line:
                        _setup_line("  " + line[-160:])
                proc.wait()
            except Exception as exc:
                return fail(f"The download tool failed to start: "
                            f"{exc}")
            if _download_verified(cfg, entry):
                _setup_line(f"✓ Downloaded and checked: "
                            f"{entry['label']}")
            else:
                return fail(f"{entry['label']} did not arrive — the "
                            "download didn't finish, so setup "
                            "stopped rather than guess. Check your "
                            "internet and click the button again; "
                            "finished downloads are kept.")
        for note in manual:
            _setup_line("– One to get by hand: " + note)
        auto_save_picks(cfg)
        _setup_line("✓ Model choices filled in for you.")
        _setup_line("One step is still yours: the per-model "
                    "settings in SETUP.md Part 3 — a few minutes, "
                    "and the Setup helper below can walk you "
                    "through them (its Optimize my setup button).")
        with SETUP_LOCK:
            SETUP["status"] = "done"
            SETUP["message"] = "Downloads finished and checked."
    except Exception as exc:
        fail(f"Setup stopped: {type(exc).__name__}: {exc}")


def gpu_info():
    """(name, VRAM GB) for the strongest NVIDIA card, or (None, None)
    when it can't be read (non-NVIDIA card, tool missing). Read-only;
    used to tell the user what their machine can and can't run."""
    exe = shutil.which("nvidia-smi")
    if not exe:
        return None, None
    try:
        out = subprocess.run(
            [exe, "--query-gpu=name,memory.total",
             "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=10).stdout
        best = (None, None)
        for line in out.splitlines():
            parts = [p.strip() for p in line.split(",")]
            if len(parts) == 2 and parts[1].replace(".", "", 1).isdigit():
                gb = float(parts[1]) / 1024.0
                if best[1] is None or gb > best[1]:
                    best = (parts[0], gb)
        return best
    except Exception:
        return None, None


def gpu_vram_gb():
    return gpu_info()[1]


# What the standard (16 GB) setup's three models need from a card.
# need = VRAM that runs the file fully on the card, file + headroom.
TIER_DOWNLOADS_GB = {"Top": 52, "Standard": 46, "12 GB": 30,
                     "8 GB": 16, "Limited": 0}


def advise_setup(vram, ram, disk_free, gpu_name=None):
    """Pure advice from measured gear: which tier this machine lands
    in, which of the standard setup's models it can and can't run
    (and why), and the best setup for the gear it actually has."""
    notes = []
    if gpu_name and "Laptop" in gpu_name:
        notes.append("Yours is a laptop card: same memory as a desktop "
                     "card, but it runs slower (laptops cap the power). "
                     "The tiers still apply.")
    if vram is None:
        return {"tier": "Unknown",
                "headline": "Couldn't read your graphics card, so I "
                            "can't place your tier automatically. Open "
                            "Task Manager → Performance → GPU, read "
                            "\"Dedicated GPU memory\", and find your row "
                            "in SETUP.md's Step 0 table.",
                "models": [], "picks": [], "notes": notes,
                "freshness": BUILTIN_FRESHNESS}
    if vram >= 23:
        tier = "Top"
        models = [
            {"name": "Qwen3.8-27B standard file (~14 GB)",
             "status": "ok",
             "note": f"fits your {vram:.0f} GB card easily — and your "
                     "tier can run a better file instead (below)."},
            {"name": "Qwen3-32B-abliterated (~20 GB file)",
             "status": "ok",
             "note": "fits your card completely — several times "
                     "faster than on the standard setup."},
            {"name": "MiniCPM5-15B checker (~12 GB file)",
             "status": "ok", "note": "fits easily."}]
        picks = ["Everyday writer: Qwen3.8-27B — Q5_K_M file (~20 GB)",
                 "Second writer: Qwen3-32B-abliterated — Q4_K_M "
                 "(~20 GB), GPU Offload maximum",
                 "Checker: MiniCPM5-15B uncensored — Q6_K (~12 GB)"]
    elif vram >= 15.5:
        tier = "Standard"
        if ram is not None and ram < 15.5:
            d32 = ("tight", "runs partly from your RAM by design, and "
                            "your RAM is low — expect it to be slow.")
        elif ram is not None and ram < 31.5:
            d32 = ("tight", "runs partly from your RAM by design; "
                            "workable with your RAM, happier with 32 GB.")
        else:
            d32 = ("ok", "runs partly from your RAM by design — your "
                         "RAM handles that fine.")
        models = [
            {"name": "Qwen3.8-27B standard file (~14 GB)",
             "status": "ok",
             "note": f"fits your {vram:.0f} GB card — this tier is the "
                     "setup the guide was tuned on."},
            {"name": "Qwen3-32B-abliterated (~20 GB file)",
             "status": d32[0], "note": d32[1]},
            {"name": "MiniCPM5-15B checker (~12 GB file)",
             "status": "ok", "note": "fits your card."}]
        picks = ["Everyday writer: Qwen3.8-27B — UD-Q3_K_XL (~14 GB)",
                 "Second writer: Qwen3-32B-abliterated — Q4_K_M "
                 "(~20 GB)",
                 "Checker: MiniCPM5-15B uncensored — Q6_K (~12 GB)"]
    elif vram >= 11:
        tier = "12 GB"
        models = [
            {"name": "Qwen3.8-27B standard file (~14 GB)",
             "status": "cant",
             "note": f"doesn't fit your {vram:.0f} GB card — it would "
                     "spill into RAM and crawl. Your tier runs a "
                     "smaller file of the same model (below)."},
            {"name": "Qwen3-32B-abliterated (~20 GB file)",
             "status": "cant",
             "note": "far bigger than your card. Your tier swaps in a "
                     "14B-class second writer instead (below)."},
            {"name": "MiniCPM5-15B checker, Q6_K file (~12 GB)",
             "status": "cant",
             "note": "just over your card. Your tier runs its smaller "
                     "Q4_K_M file instead (below)."}]
        picks = ["Everyday writer: Qwen3.8-27B — a Q3 file of about "
                 "11–12 GB, or Gemma 4 12B (current guides' 12 GB "
                 "pick)",
                 "Second writer: a 14B-class abliterated model — "
                 "Q4_K_M (~8.5 GB)",
                 "Checker: MiniCPM5-15B uncensored — Q4_K_M (~9–10 GB)"]
    elif vram >= 7:
        tier = "8 GB"
        models = [
            {"name": "Qwen3.8-27B standard file (~14 GB)",
             "status": "cant",
             "note": f"nearly twice your {vram:.0f} GB card — no way "
                     "to run it well. Your tier uses small models "
                     "(below)."},
            {"name": "Qwen3-32B-abliterated (~20 GB file)",
             "status": "cant",
             "note": "far bigger than your card."},
            {"name": "MiniCPM5-15B checker (~12 GB file)",
             "status": "cant",
             "note": "bigger than your card, even in its smallest "
                     "useful file."}]
        picks = ["Everyday writer: Qwen3.5-9B — Q4_K_M (~6 GB), "
                 "current guides' pick for 8 GB cards",
                 "Second writer: a 9B abliterated build — Q4_K_M "
                 "(~6 GB); search \"abliterated\" in LM Studio",
                 "Checker: Qwen3.5-9B — Q4_K_M (~6 GB)"]
        notes.append("Answers will be noticeably simpler at this "
                     "tier — that's the honest trade for the card size.")
    else:
        tier = "Limited"
        models = [
            {"name": "The standard setup's models (12–20 GB files)",
             "status": "cant",
             "note": f"your card has {vram:.0f} GB — they simply don't "
                     "fit."}]
        picks = ["Only tiny 3–4B models will run, slowly. This setup "
                 "isn't really built for this machine."]
    if ram is not None and ram < 15.5 and tier in ("Standard", "12 GB"):
        notes.append(f"Your RAM ({ram:.0f} GB) is also low: anything "
                     "that spills off the card will struggle. More RAM "
                     "would help this machine as much as anything.")
    need = TIER_DOWNLOADS_GB.get(tier, 0)
    if disk_free is not None and need and disk_free < need:
        notes.append(f"Disk space: your tier's downloads need about "
                     f"{need} GB and you have {disk_free:.0f} GB free "
                     "on the drive where models download — free up "
                     "space first.")
    return {"tier": tier,
            "headline": f"Your tier: {tier} "
                        f"({vram:.0f} GB graphics card"
                        + (f" — {gpu_name}" if gpu_name else "") + ")",
            "models": models, "picks": picks, "notes": notes,
            "freshness": BUILTIN_FRESHNESS}


BUILTIN_FRESHNESS = ("Model recommendations are the best current "
                     "picks for each tier as of December 2026 — "
                     "not just the package author's own models. "
                     "The keeper of this package refreshes them "
                     "as better models come out.")


def fetch_recs(url):
    """Download a recommendations feed (JSON) or return None. A plain
    GET of a public file: sends nothing about the user or their PC
    beyond the request itself."""
    try:
        req = urllib.request.Request(
            url, headers={"User-Agent": "local-llm-setup-check"})
        with urllib.request.urlopen(req, timeout=3) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def apply_live_recs(advice, feed):
    """Overlay a fetched feed's picks onto built-in advice. Only the
    picks are overlaid — the verdicts stay computed from this
    machine's actual gear. Feed shape: {"updated": "YYYY-MM-DD",
    "tiers": {"Standard": {"picks": [...]}, ...}}."""
    try:
        entry = feed.get("tiers", {}).get(advice.get("tier"), {})
        picks = entry.get("picks")
        if picks:
            advice = dict(advice)
            advice["picks"] = [str(p) for p in picks]
            advice["freshness"] = (
                "Live recommendations — updated "
                + str(feed.get("updated", "recently"))
                + ", checked just now when you clicked.")
    except Exception:
        pass
    return advice


def current_advice(cfg):
    name, vram = gpu_info()
    ram = system_ram_gb()
    try:
        disk = shutil.disk_usage(str(Path.home())).free / (1024 ** 3)
    except Exception:
        disk = None
    advice = advise_setup(vram, ram, disk, name)
    # "Most up to date at the time they open the file" (the author):
    # if a recommendations feed address is configured, Check my
    # setup fetches the keeper's latest picks live; offline or
    # unreachable, the built-in picks stand and the page says so.
    url = (cfg.get("recs_url") or "").strip()
    if url:
        feed = fetch_recs(url)
        if feed:
            advice = apply_live_recs(advice, feed)
        else:
            advice["freshness"] = (
                BUILTIN_FRESHNESS + " (Couldn't check for updated "
                "recommendations just now — offline or the feed "
                "didn't answer — so these are the built-in picks.)")
    return advice


def system_ram_gb():
    """Total system RAM in GB on Windows (ctypes, stdlib), else None.
    VRAM decides what fits on the card; RAM decides how painful the
    spill is for models too big for the card — so the setup check
    reports both."""
    if os.name != "nt":
        return None
    try:
        import ctypes

        class MEMORYSTATUSEX(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_ulong),
                        ("dwMemoryLoad", ctypes.c_ulong),
                        ("ullTotalPhys", ctypes.c_ulonglong),
                        ("ullAvailPhys", ctypes.c_ulonglong),
                        ("ullTotalPageFile", ctypes.c_ulonglong),
                        ("ullAvailPageFile", ctypes.c_ulonglong),
                        ("ullTotalVirtual", ctypes.c_ulonglong),
                        ("ullAvailVirtual", ctypes.c_ulonglong),
                        ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]

        stat = MEMORYSTATUSEX()
        stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
            return stat.ullTotalPhys / (1024 ** 3)
    except Exception:
        pass
    return None


def health_checks(cfg):
    """v2.3 'Check my setup' (friend-proofing): test each link in the
    chain and report in plain words, so a beginner can see WHICH link
    is broken instead of just 'it doesn't work'. Levels: ok/bad/warn —
    warn means optional (the app works without it)."""
    checks = []
    ids = None
    try:
        ids = list_models(cfg)
        checks.append({"name": "LM Studio is answering", "level": "ok",
                       "message": f"{len(ids)} model(s) available."})
    except Exception:
        checks.append({"name": "LM Studio is answering", "level": "bad",
                       "message": "Open LM Studio, click the Developer "
                                  "icon on its left side, and switch "
                                  "the server on."})
    vram = gpu_vram_gb()
    if vram is None:
        checks.append({"name": "Graphics card", "level": "warn",
                       "message": "Couldn't read it (no NVIDIA tool "
                                  "found). Check Task Manager → "
                                  "Performance → GPU, then find your "
                                  "size in SETUP.md's tier table."})
    else:
        size = f"{vram:.0f} GB"
        if vram >= 23:
            tier = ("24 GB class — top tier in SETUP.md: you can run "
                    "better-quality model files than the standard setup.")
        elif vram >= 15:
            tier = ("16 GB class — SETUP.md's standard setup is "
                    "written for exactly your card.")
        elif vram >= 11:
            tier = ("12 GB class — see the 12 GB row in SETUP.md for "
                    "smaller files that fit your card.")
        elif vram >= 7:
            tier = ("8 GB class — see the 8 GB row in SETUP.md for "
                    "the small-model setup.")
        else:
            tier = ("under 8 GB — this setup will be very limited; "
                    "see SETUP.md's tier table.")
        checks.append({"name": "Graphics card", "level": "ok",
                       "message": f"{size} of video memory. {tier}"})
    ram = system_ram_gb()
    if ram is None:
        checks.append({"name": "Computer memory (RAM)", "level": "warn",
                       "message": "Couldn't read it. Check Task Manager "
                                  "→ Performance → Memory. 32 GB is "
                                  "comfortable; 16 GB is the floor for "
                                  "the standard tier."})
    elif ram >= 31.5:
        checks.append({"name": "Computer memory (RAM)", "level": "ok",
                       "message": f"{ram:.0f} GB — plenty, including "
                                  "room for the big second writer to "
                                  "spill into."})
    elif ram >= 15.5:
        checks.append({"name": "Computer memory (RAM)", "level": "warn",
                       "message": f"{ram:.0f} GB — workable, but the "
                                  "big second writer will be tight. "
                                  "32 GB is the comfortable amount "
                                  "for the standard tier."})
    else:
        checks.append({"name": "Computer memory (RAM)", "level": "warn",
                       "message": f"{ram:.0f} GB — low for this setup. "
                                  "Stick to a smaller tier in SETUP.md."})
    try:
        # Measure the home drive: that's where LM Studio downloads
        # the models (~/.lmstudio), wherever this folder itself sits.
        free_gb = shutil.disk_usage(str(Path.home())).free / (1024 ** 3)
    except Exception:
        free_gb = None
    if free_gb is None:
        checks.append({"name": "Free disk space", "level": "warn",
                       "message": "Couldn't read it. The model "
                                  "downloads need roughly 20–50 GB "
                                  "depending on tier."})
    elif free_gb >= 40:
        checks.append({"name": "Free disk space", "level": "ok",
                       "message": f"{free_gb:.0f} GB free — enough for "
                                  "any tier's downloads."})
    elif free_gb >= 20:
        checks.append({"name": "Free disk space", "level": "warn",
                       "message": f"{free_gb:.0f} GB free — enough for "
                                  "a smaller tier; the standard tier's "
                                  "downloads want about 50 GB."})
    else:
        checks.append({"name": "Free disk space", "level": "bad",
                       "message": f"Only {free_gb:.0f} GB free — not "
                                  "enough room for the model downloads. "
                                  "Free up space first."})
    models = cfg.get("models", {})
    labels = {"coding": "Coding", "unlocked": "Unlocked",
              "checker": "Checker"}
    missing = [labels[k] for k in ("coding", "unlocked", "checker")
               if not models.get(k)]
    if missing:
        checks.append({"name": "Model picks are set", "level": "bad",
                       "message": "Missing: " + ", ".join(missing) +
                                  ". Picks fill in by themselves once "
                                  "LM Studio is answering."})
    else:
        checks.append({"name": "Model picks are set", "level": "ok",
                       "message": "All three picks are set."})
        if ids is not None:
            absent = [models[k] for k in ("coding", "unlocked", "checker")
                      if models[k] not in ids]
            if absent:
                checks.append({"name": "Picked models are downloaded",
                               "level": "bad",
                               "message": "Not in LM Studio: " +
                                          ", ".join(absent) +
                                          " — download them there, or "
                                          "pick different ones above."})
            else:
                checks.append({"name": "Picked models are downloaded",
                               "level": "ok",
                               "message": "All three are in LM Studio."})
    if shutil.which("shellcheck"):
        checks.append({"name": "ShellCheck (script checker)",
                       "level": "ok",
                       "message": "Installed — generated scripts get a "
                                  "safety read-through."})
    else:
        checks.append({"name": "ShellCheck (script checker)",
                       "level": "warn",
                       "message": "Not installed — optional; without it "
                                  "scripts skip the safety read-through."})
    url = (cfg.get("searxng_url") or "").rstrip("/")
    reachable = False
    if url:
        try:
            req = urllib.request.Request(url + "/", method="GET")
            with urllib.request.urlopen(req, timeout=3) as resp:
                reachable = resp.status < 500
        except Exception:
            reachable = False
    if reachable:
        checks.append({"name": "Search server", "level": "ok",
                       "message": "Answering — Search mode can use it."})
    else:
        checks.append({"name": "Search server", "level": "warn",
                       "message": "Not reachable — fine; Search mode "
                                  "will say so and run offline instead."})
    return checks


ALLOW_EXIT = True   # the test suite turns this off; the real app allows it

def save_answer(prompt, text):
    """Save ONE answer into Documents/LocalLLM-Answers - only when
    the user clicks Save this answer. Nothing is ever saved without
    that click (the user's rule: history is not kept unless they
    say so). Returns the saved path."""
    import datetime
    folder = Path.home() / "Documents" / "LocalLLM-Answers"
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S")
    dest = folder / f"answer-{stamp}.txt"
    body = text.strip()
    if prompt and prompt.strip():
        body = "Question:\n" + prompt.strip() + "\n\nAnswer:\n" + body
    dest.write_text(body + "\n", encoding="utf-8")
    return str(dest)


SPEED_GUIDE = [
    ("qwen3.8-27b", 25.0, "usually runs about 35-100 tokens per second on a strong graphics card"),
    ("qwen3-32b", 4.0, "usually runs about 6-7 tokens per second - it is a big, careful model, so slow is normal for it"),
    ("minicpm", 90.0, "usually runs 150 or more tokens per second"),
]


def _speed_verdict(model, tps):
    m = (model or "").lower()
    for key, floor, guide in SPEED_GUIDE:
        if key in m:
            if tps >= floor:
                return f"That is in the normal range for this model ({guide})."
            return (f"That is slower than this model usually runs ({guide}). "
                    "A clean start of LM Studio often fixes a slowdown.")
    if tps >= 12:
        return "That is a healthy speed for a local model."
    return ("That is on the slow side for a local model. "
            "A clean start of LM Studio often fixes a slowdown.")


def speed_test(cfg, mode_set):
    """One short timed generation on the chosen set's writer model.
    Returns tokens per second plus a plain verdict."""
    picks = cfg.get("models", {})
    model = picks.get("unlocked" if mode_set == "unlocked" else "coding") or ""
    if not model:
        return {"error": "Pick the models first (top of the page), then Save."}
    payload = {"model": model,
               "messages": [{"role": "user", "content":
                   "Write the numbers from 1 to 60, one per line, and nothing else."}],
               "temperature": 0.0, "stream": False, "max_tokens": 400}
    start = time.time()
    data = http_json(cfg["lm_studio_url"].rstrip("/") + "/chat/completions",
                     payload=payload, timeout=LM_TIMEOUT)
    elapsed = max(time.time() - start, 0.01)
    choice = data["choices"][0]
    content = (choice["message"].get("content") or "")
    tokens = (data.get("usage") or {}).get("completion_tokens")
    if not tokens:
        tokens = max(len(content) // 4, 1)
    tps = tokens / elapsed
    return {"ok": True, "model": model, "tokens": tokens,
            "seconds": round(elapsed, 1), "tps": round(tps, 1),
            "verdict": _speed_verdict(model, tps)}


def wipe_server_logs():
    """Delete ALL of LM Studio's server-log files right now and
    return how many were removed. Those logs can contain the text
    of questions sent through this app; the user's rule is that
    research history is not kept unless they say so. LM Studio's
    own chats are never touched - only the server-log files."""
    removed = 0
    try:
        logs = Path.home() / ".lmstudio" / "server-logs"
        if logs.is_dir():
            for f in logs.iterdir():
                try:
                    if f.is_file():
                        f.unlink()
                        removed += 1
                except Exception:
                    pass
    except Exception:
        pass
    return removed


def _shutdown_everything():
    """Close LM Studio and this app so nothing keeps running."""
    time.sleep(1.0)
    for image in ("LM Studio.exe", "llama-server.exe"):
        try:
            subprocess.run(["taskkill", "/F", "/IM", image],
                           capture_output=True, timeout=20)
        except Exception:
            pass
    wipe_server_logs()
    os._exit(0)

def schedule_shutdown():
    if not ALLOW_EXIT:
        return False
    threading.Thread(target=_shutdown_everything, daemon=True).start()
    return True

def restart_lmstudio():
    """v2.3: the clean start, built into the app (replaces run-clean.bat).
    Fully restarts LM Studio, starts its server, and waits until it
    answers. Runs in a thread; progress lands in RESTART for the page."""
    def set_status(status, message):
        with RESTART_LOCK:
            RESTART["status"] = status
            RESTART["message"] = message
    try:
        set_status("working", "Closing LM Studio…")
        for image in ("LM Studio.exe", "llama-server.exe"):
            subprocess.run(["taskkill", "/F", "/IM", image],
                           capture_output=True, timeout=30)
        time.sleep(3)
        exe = find_lmstudio()
        if not exe:
            set_status("error", "LM Studio was not found in any of the "
                                "usual places — reinstall it from "
                                "lmstudio.ai, or start it by hand and "
                                "use the app as normal.")
            return
        set_status("working", "Relaunching LM Studio…")
        popen_kwargs = {"stdout": subprocess.DEVNULL,
                        "stderr": subprocess.DEVNULL}
        try:  # ask Windows for a maximized window (the author's preference)
            si = subprocess.STARTUPINFO()
            si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            si.wShowWindow = 3  # SW_MAXIMIZE
            popen_kwargs["startupinfo"] = si
        except Exception:
            pass
        subprocess.Popen([exe], **popen_kwargs)
        time.sleep(6)
        lms = os.path.join(str(Path.home()), ".lmstudio", "bin", "lms.exe")
        if os.path.exists(lms):
            set_status("working", "Starting the LM Studio server…")
            subprocess.run([lms, "server", "start"],
                           capture_output=True, timeout=60)
        set_status("working", "Waiting for LM Studio to answer…")
        cfg = load_config()
        deadline = time.time() + 90
        while time.time() < deadline:
            try:
                list_models(cfg)
                set_status("done", "LM Studio restarted clean — its server "
                                   "is answering. You can run as normal.")
                return
            except Exception:
                time.sleep(2)
        set_status("error", "LM Studio relaunched but its server did not "
                            "answer within 90 seconds — open LM Studio and "
                            "check that its local server is on.")
    except Exception as exc:
        set_status("error", f"{type(exc).__name__}: {exc}")


def _helper_system_prompt(cfg):
    """v2.4 Setup helper: everything the helper knows is local — the
    SETUP.md guide from this folder plus this machine's own readings
    (card, RAM, disk, tier). No identity of any person appears here."""
    parts = [
        "You are the setup helper built into the Local LLM app. You help "
        "a beginner install, tune, and fix THIS setup: the Local LLM app, "
        "LM Studio, and the local models it uses. Use plain, friendly "
        "words; give one step at a time; keep answers short unless more "
        "detail is asked for. Only help with this setup — for anything "
        "else, politely say you only cover this setup. Never invent a "
        "setting, a menu name, or a number: if the guide below does not "
        "cover something, say so and point to the part of SETUP.md that "
        "comes closest.",
        "OPTIMIZING: if the user asks you to optimize their setup, run "
        "a guided tuning session. Use this PC's tier and picks (below) "
        "and Part 3 of the guide. Go one model at a time — the everyday "
        "writer first, then the checker, then the second writer — and "
        "one setting at a time, in the guide's order. After each step, "
        "ask what the user sees on the load screen (especially the "
        "estimated memory figure) and wait for their answer before "
        "continuing. If the estimate is bigger than their card, adjust "
        "using the guide (fewer offloaded layers, or the smaller file "
        "for their tier) instead of pushing on. When every model is "
        "done, have the user run one question in the main app and tell "
        "you the speed it shows; compare it with the guide's "
        "expectations for their tier, and if it is far slower, have "
        "them re-check Max Concurrent Predictions first, then offer "
        "the clean start (see DOING THINGS below) and try again.",
        "DOING THINGS FOR THE USER: you can make the app do real "
        "things, not just describe them. The app asks the user ONCE "
        "whether you may do tasks for them. If they say yes, your "
        "action tags run by themselves - no more clicking - so use "
        "them freely: do everything you can automatically to set "
        "everything up, and between actions walk the user step by "
        "step through anything only they can do (like LM Studio's "
        "load settings), one step at a time, waiting for their "
        "answer each time. If they say no, never use action tags "
        "again - just advise. When an action would help, end your "
        "reply with exactly one action tag on its own last line: "
        "[[do:check]] run the setup check on this PC; "
        "[[do:setup]] download and set up the recommended models for "
        "this PC (big downloads, can take a while); "
        "[[do:cleanstart]] close LM Studio completely and restart it "
        "clean; [[do:backup]] save a backup of the setup into their "
        "Documents; [[do:logs:1]], [[do:logs:7]], [[do:logs:30]] or "
        "[[do:logs:0]] set how many days logs are kept (0 keeps "
        "everything); [[do:fallback]] go back to the previous version "
        "of the app - only when the user says the app itself broke "
        "after an update. Prefer doing over describing: if the user "
        "needs a check, run the check instead of listing manual "
        "steps. One tag per reply, and only when it truly helps. "
        "After an action runs, the app tells you the result as the "
        "next message - read it and carry on from there: the next "
        "action, or the next step only the user can do. Never claim "
        "you did something before that result message says so.",
        "SETTING UP FROM SCRATCH: when you are setting a PC up from "
        "the start, do not stop after the downloads - carry straight "
        "on into optimizing it too. Walk the user through each "
        "model's load settings from Part 3 of the guide, one model "
        "and one setting at a time, asking what they see; then have "
        "them run one question in the main app and tell you the "
        "speed it shows; compare it with the guide's numbers for "
        "their tier, and if it is far slower, fix it with them - Max "
        "Concurrent Predictions first, then a clean start - until "
        "the speed is right.",
        "WHERE YOU LIVE: you are the chat box that opens from the "
        "Setup helper button in the bottom corner of the page - it "
        "follows the user as they scroll, and Minimize tucks you "
        "back to that button. ",
        "HOW THE APP WORKS TODAY (answer from this when the guide is "
        "silent): the red Close everything pill stays pinned at the "
        "top of the page, with the live status beside it (the mode - "
        "OFFLINE or SEARCH - and what a run is doing). When a run "
        "finishes, the first draft and the checker's working notes "
        "are deleted automatically; only the verdict and the final "
        "answer stay (a run that stops short keeps everything, so "
        "the user can see where it got to). The app backs itself up "
        "into Documents at every start, repairs its own damaged "
        "files at every start, keeps exactly one restore point, and "
        "updates arrive by themselves at start, fingerprint-checked. "
        "Downloading a newer file of a model deletes the old one "
        "once the new one is in. You, the helper, forget older "
        "exchanges as the chat grows - if the user repeats a "
        "question, just answer it fresh. The New topic button "
        "next to Run clears the page and this chat back to blank "
        "and wipes LM Studio's server logs on the spot, and Close "
        "everything wipes them again on the way out - the user's "
        "research history is not kept unless they choose to keep "
        "logs on the housekeeping card. Save this answer "
        "(by the final answer) is the one way an answer is kept: "
        "only when clicked, into Documents/LocalLLM-Answers. "
        "Test my speed, next to Check my setup, times one short "
        "run and says whether the speed is normal for the model. "
        "The Mode picker has four choices: Offline, Offline + my "
        "files, Search, and My files + search. In the files modes "
        "the app searches passages from folders the user added "
        "on the Your files card (read-only, indexed with the "
        "embedding model) and the writer answers from them, "
        "naming the file; if nothing in the files matches, the "
        "run says so and uses the models alone.",
        "",
        "What this PC looks like (measured just now by the app):",
    ]
    name, vram = gpu_info()
    ram = system_ram_gb()
    try:
        disk_free = shutil.disk_usage(str(Path.home())).free / 1e9
    except Exception:
        disk_free = None
    parts.append("- Graphics card: " + (name or "could not be read")
                 + (f" ({vram:.0f} GB)" if vram else ""))
    parts.append(f"- Computer memory (RAM): {ram:.0f} GB" if ram
                 else "- Computer memory (RAM): could not be read")
    parts.append(f"- Free disk space: {disk_free:.0f} GB" if disk_free
                 else "- Free disk space: could not be read")
    advice = advise_setup(vram, ram, disk_free, name)
    parts.append(f"- Setup tier for this PC: {advice['tier']} — "
                 f"{advice['headline']}")
    if advice["picks"]:
        parts.append("- Best model picks for this tier: "
                     + "; ".join(advice["picks"]))
    guide = ""
    try:
        guide = (Path(__file__).resolve().parent / "SETUP.md").read_text(
            encoding="utf-8", errors="replace")
    except Exception:
        guide = ""
    if guide:
        parts += ["", "The full setup guide (SETUP.md) follows. Answer "
                      "from it whenever it covers the question:",
                  guide[:14000]]
    else:
        parts += ["", "The guide file could not be read, so rely on these "
                      "key settings: in LM Studio's model load settings, "
                      "set Max Concurrent Predictions to 1 (the most "
                      "important one — at 4, generation can slow to a "
                      "crawl), Unified KV Cache OFF, Context Checkpoints "
                      "0, GPU Offload as high as fits the card, Flash "
                      "Attention ON, and K and V cache quantization Q8_0 "
                      "for the two Qwen models; tick Remember settings."]
    return "\n".join(parts)


_HELPER_ACTIONS = {
    "check": "Check my setup for me",
    "setup": "Set it all up for me",
    "cleanstart": "Clean-start LM Studio for me",
    "backup": "Save a backup for me",
    "fallback": "Go back to the previous version for me",
}
_HELPER_TAG = re.compile(r"\[\[do:([a-z]+)(?::([0-9]+))?\]\]")


def _parse_helper_action(text):
    """v1.2: the helper may end a reply with one [[do:...]] tag naming
    an app tool to run for the user. Returns (clean text, action or
    None). Unknown or malformed tags are stripped and ignored - the
    helper can only ever trigger the whitelist above."""
    holder = {}

    def _sub(m):
        kind, arg = m.group(1), m.group(2)
        if kind == "logs" and arg in ("1", "7", "30", "0"):
            label = ("Keep logs for me: keep everything" if arg == "0"
                     else "Keep logs for me: " + arg
                     + (" day" if arg == "1" else " days"))
            holder["action"] = {"kind": "logs", "arg": int(arg),
                                "label": label}
        elif kind in _HELPER_ACTIONS and arg is None:
            holder["action"] = {"kind": kind, "arg": None,
                                "label": _HELPER_ACTIONS[kind]}
        return ""

    cleaned = _HELPER_TAG.sub(_sub, text or "")
    return cleaned.strip(), holder.get("action")


def helper_reply_with_action(cfg, message, history):
    """v1.2: like helper_reply, but also returns the action the helper
    asked to run (already validated against the whitelist)."""
    text, action = _parse_helper_action(
        _helper_model_reply(cfg, message, history))
    if not text and action:
        text = ("I can do that for you - click the button under this "
                "message and the app does it.")
    return text, action


def helper_reply(cfg, message, history):
    text, _action = helper_reply_with_action(cfg, message, history)
    return text


def _helper_model_reply(cfg, message, history):
    """v2.4: answer one Setup helper question with the everyday-writer
    (coding) model. Returns the reply text; raises on failure so the
    route can answer in the app's plain error style."""
    auto_save_picks(cfg)
    model = (cfg.get("models") or {}).get("coding") or ""
    if not model:
        raise ValueError("No everyday-writer model is picked yet — "
                         "finish Parts 2 and 3 of SETUP.md first, then "
                         "ask again.")
    eject_all(cfg)
    lines = []
    for turn in (history or [])[-8:]:
        role = "User" if turn.get("role") == "user" else "Helper"
        lines.append(f"{role}: {turn.get('content', '')}")
    lines.append(f"User: {message}")
    lines.append("Helper:")
    user = "\n".join(lines) + " /no_think"
    reply = chat(cfg, model, _helper_system_prompt(cfg), user,
                 max_tokens=HELPER_MAX_TOKENS)
    return reply.replace("\r", "")


def set_stage(job_id, stage):
    with JOBS_LOCK:
        if job_id in JOBS:
            JOBS[job_id]["stage"] = stage


RAG_EXTS = {".txt", ".md", ".py", ".sh", ".bash", ".json", ".csv", ".log",
            ".html", ".bat", ".ps1", ".yaml", ".yml", ".ini", ".cfg", ".toml"}
RAG_MAX_FILE = 512 * 1024
RAG_MAX_FILES = 200
RAG_STATE = {"status": "idle", "message": "", "files": 0, "chunks": 0}
RAG_LOCK = threading.Lock()


def _rag_index_path():
    return Path(__file__).resolve().parent / "rag-index.json"


def _rag_drop_dir():
    return Path(__file__).resolve().parent / "rag-dropped"


def _embed(cfg, text):
    model = (cfg.get("rag_embedding_model")
             or "text-embedding-nomic-embed-text-v1.5")
    try:
        data = http_json(cfg["lm_studio_url"].rstrip("/") + "/embeddings",
                         payload={"model": model, "input": text},
                         timeout=LM_TIMEOUT)
        return data["data"][0]["embedding"]
    except Exception as exc:
        raise RuntimeError(
            f"The embedding model ({model}) did not answer. In LM "
            "Studio, open the Discover tab, search for 'nomic embed "
            "text', download it, then build the index again. "
            f"(Details: {type(exc).__name__}: {exc})") from exc


def _cosine(a, b):
    import math
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def _chunk_text(text, size=1200, overlap=200):
    chunks = []
    i = 0
    while i < len(text):
        chunks.append(text[i:i + size])
        if i + size >= len(text):
            break
        i += size - overlap
    return [c for c in (c.strip() for c in chunks) if c]


def _rag_files(cfg):
    """Every readable text file in the allowed folders, plus any
    files dropped onto the page. Folders are only ever READ."""
    out = []
    folders = list(cfg.get("rag_folders") or [])
    drop = _rag_drop_dir()
    if drop.is_dir():
        folders.append(str(drop))
    for folder in folders:
        base = Path(folder)
        if not base.is_dir():
            continue
        try:
            paths = sorted(base.rglob("*"))
        except Exception:
            continue
        for f in paths:
            if len(out) >= RAG_MAX_FILES:
                return out
            try:
                if (f.is_file() and f.suffix.lower() in RAG_EXTS
                        and f.stat().st_size <= RAG_MAX_FILE):
                    out.append(f)
            except Exception:
                pass
    return out


def rag_build_index(cfg):
    """(Re)build the file index in a thread; progress in RAG_STATE.
    Unchanged passages keep their old vectors, so a refresh only
    embeds what is new or edited."""
    def work():
        with RAG_LOCK:
            RAG_STATE.update(status="working", message="Reading your files...",
                             files=0, chunks=0)
        try:
            files = _rag_files(cfg)
            old = {}
            p = _rag_index_path()
            if p.exists():
                try:
                    old = {c["file"] + "|" + str(c["i"]): c
                           for c in json.loads(p.read_text(encoding="utf-8")).get("chunks", [])}
                except Exception:
                    old = {}
            chunks = []
            for f in files:
                try:
                    text = f.read_text(encoding="utf-8", errors="replace")
                except Exception:
                    continue
                for i, piece in enumerate(_chunk_text(text)):
                    key = str(f) + "|" + str(i)
                    if key in old and old[key].get("text") == piece:
                        chunks.append(old[key])
                    else:
                        chunks.append({"file": str(f), "name": f.name, "i": i,
                                       "text": piece, "vec": _embed(cfg, piece)})
                with RAG_LOCK:
                    RAG_STATE.update(files=len(files), chunks=len(chunks),
                                     message=f"Indexing... {len(chunks)} passages so far")
            p.write_text(json.dumps({"chunks": chunks}), encoding="utf-8")
            with RAG_LOCK:
                RAG_STATE.update(
                    status="done", files=len(files), chunks=len(chunks),
                    message=(f"Done - {len(files)} file(s), {len(chunks)} passage(s) "
                             "indexed. Your files were only read, never changed."))
        except Exception as exc:
            with RAG_LOCK:
                RAG_STATE.update(status="error",
                                 message=f"{type(exc).__name__}: {exc}")
    threading.Thread(target=work, daemon=True).start()
    return True


def rag_retrieve(cfg, question, top=5):
    """The best-matching passages from the indexed files, as
    (hits, note). A note explains an empty result honestly."""
    p = _rag_index_path()
    if not p.exists():
        return [], ("No file index yet - build it on the Your files card "
                    "first, so this run used the models alone.")
    try:
        chunks = json.loads(p.read_text(encoding="utf-8")).get("chunks", [])
    except Exception:
        chunks = []
    if not chunks:
        return [], ("Your file index is empty - add a folder and build the "
                    "index first, so this run used the models alone.")
    qv = _embed(cfg, question)
    scored = sorted(((_cosine(qv, c["vec"]), c) for c in chunks),
                    key=lambda t: t[0], reverse=True)
    hits = [(score, c) for score, c in scored[:top] if score > 0.20]
    if not hits:
        return [], ("No passages in your files matched this question, so "
                    "this run used the models alone.")
    return hits, ""


def run_pipeline(job_id, cfg, mode_set, use_search, prompt, reasoning=False, use_rag=False):
    stage_label = "the generator"
    draft = ""
    review = ""
    check_note = ""
    search_note = ""
    sources = []
    try:
        auto_save_picks(cfg)  # v2.2: a fresh folder self-configures at run time
        models = cfg["models"]
        gen_model = models["coding"] if mode_set == "coding" else models["unlocked"]
        checker_model = models["checker"]
        if not gen_model or not checker_model:
            raise ValueError("Pick the generator and checker models first (top of the page), then Save.")

        search_context = ""
        if use_search:
            set_stage(job_id, "Searching via SearXNG (terms leave the house)…")
            try:
                sources = searxng_search(cfg, prompt)
            except Exception:
                # Friend-proofing (Dec 23, 2026): a machine without a
                # reachable SearXNG must not lose the whole run — say so
                # on the result page and continue offline.
                sources = []
                search_note = ("Search was requested but no search server "
                               "answered, so this run continued offline "
                               "with no web results.")
            if sources:
                search_context = "\n\nWeb search results (cite as [1], [2], …):\n" + "\n".join(
                    f"[{i}] {s['title']} — {s['url']}\n{s['snippet']}"
                    for i, s in enumerate(sources, 1))

        rag_context = ""
        rag_note = ""
        if use_rag:
            set_stage(job_id, "Looking through your files...")
            try:
                hits, rag_note = rag_retrieve(cfg, prompt)
            except Exception:
                hits = []
                rag_note = ("Your files could not be searched (is the "
                            "embedding model loaded in LM Studio?), so this "
                            "run used the models alone.")
            if hits:
                rag_context = (
                    "\n\nPassages from the user's own files (prefer these over "
                    "general knowledge; if they disagree with what you know, say "
                    "so in the answer; cite them as [F1], [F2], ...):\n"
                    + "\n".join(f"[F{i}] (from {c['name']})\n{c['text']}"
                                 for i, (_s, c) in enumerate(hits, 1)))
                for i, (_s, c) in enumerate(hits, 1):
                    sources.append({"title": f"Your file: {c['name']} [F{i}]",
                                    "url": "", "snippet": ""})

        if mode_set == "coding":
            gen_system = (
                "You write Linux code for a Raspberry Pi 5 running Raspberry Pi OS Lite "
                "(Debian-based, systemd, Docker, Samba, Pi-hole). Be precise about paths, "
                "users, and permissions. Prefer read-only checks before changes, make scripts "
                "idempotent, and never suggest port forwarding. If unsure, say so instead of "
                "guessing. Put shell code in ```bash blocks.")
        else:
            gen_system = (
                "Answer precisely. If unsure, say so instead of guessing. "
                "Show your reasoning before the final answer on technical questions.")

        # Reasoning toggle: Qwen's soft switch. OFF (default since v1.3) appends
        # /no_think to the generator's requests; ON leaves the model to think in full.
        think_suffix = "" if reasoning else "\n\n/no_think"

        set_stage(job_id, "Ejecting any loaded models for a clean start…")
        eject_all(cfg)

        stage_label = f"the generator ({gen_model})"
        set_stage(job_id, f"Freeing the graphics card for {gen_model}…")
        ensure_solo(cfg, gen_model)
        set_stage(job_id, f"Generator ({gen_model}) is answering — model swap/load can take a while…")
        draft = chat(cfg, gen_model, gen_system, prompt + rag_context + search_context + think_suffix)
        # v2.1: strip Windows carriage returns from model output on arrival,
        # so the displayed/copyable script is Pi-ready (see shellcheck_blocks).
        draft = draft.replace("\r\n", "\n").replace("\r", "\n")

        stage_label = f"the checker ({checker_model})"
        set_stage(job_id, f"Freeing the graphics card for {checker_model}…")
        ensure_solo(cfg, checker_model)
        set_stage(job_id, f"Checker ({checker_model}) is reviewing…")
        checker_system = (
            "You are a strict reviewer. Check the draft for factual errors, wrong paths/commands, "
            "unsafe steps, and unsupported claims. Reply with exactly one of these first lines: "
            "'VERDICT: PASS' if it is correct and safe as-is, or 'VERDICT: REVISE' followed by a "
            "numbered list of specific problems to fix. Do not rewrite the whole answer.")
        checker_user = (f"Original request:\n{prompt}{rag_context}{search_context}\n\n"
                        f"Draft to review:\n{draft}")
        review, check_note = run_check(job_id, cfg, checker_model,
                                       checker_system, checker_user)
        if search_note:
            check_note = (search_note + " " + check_note).strip()
        if rag_note:
            check_note = (rag_note + " " + check_note).strip()

        final = draft
        revised = False
        # v2.1: the gate uses the tolerant verdict extractor (REVERSE counts
        # as REVISE) instead of an exact-string match — the old gate missed
        # the checker's "VERDICT: REVERSE" typo live and skipped the revision.
        if _extract_verdict(review) == "REVISE":
            stage_label = f"the generator ({gen_model}) revising its answer"
            set_stage(job_id, f"Freeing the graphics card for {gen_model}…")
            ensure_solo(cfg, gen_model)
            set_stage(job_id, "Checker found problems — generator is revising…")
            final = chat(cfg, gen_model, gen_system,
                         f"Original request:\n{prompt}{rag_context}{search_context}\n\n"
                         f"Your draft:\n{draft}\n\nReviewer problems to fix:\n{review}\n\n"
                         "Produce the corrected final answer only." + think_suffix)
            final = final.replace("\r\n", "\n").replace("\r", "\n")
            revised = True

        static = shellcheck_blocks(final) if mode_set == "coding" else ""
        with JOBS_LOCK:
            JOBS[job_id].update({
                "status": "done", "stage": "Done", "final": final, "draft": draft,
                "review": review, "check_note": check_note, "revised": revised,
                "sources": sources,
                "static_check": static, "finished": time.time(),
            })
    except StoppedShort as exc:
        # The model was cut off: say so plainly, name the stage, and keep
        # whatever finished stages exist — labeled incomplete, never "done".
        partial = exc.partial or draft
        with JOBS_LOCK:
            JOBS[job_id].update({
                "status": "stopped", "stage": "Stopped short",
                "stopped_message": stopped_message(exc.kind, stage_label),
                "final": partial, "draft": draft, "review": review,
                "check_note": check_note,
                "revised": False, "sources": sources, "static_check": "",
                "finished": time.time(),
            })
    except Exception as exc:  # surface plainly; never log the prompt
        with JOBS_LOCK:
            JOBS[job_id].update({"status": "error", "stage": "Failed",
                                 "error": f"{type(exc).__name__}: {exc}"})


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Local LLM v1.6</title>
<style>
 body{font-family:system-ui,sans-serif;max-width:900px;margin:24px auto;padding:0 16px;background:#111;color:#eee}
 .card{background:#1c1c1c;border:1px solid #333;border-radius:12px;padding:16px;margin:14px 0}
 label{display:block;margin:8px 0 4px;color:#bbb;font-size:14px}
 select,textarea{width:100%;background:#0d0d0d;color:#eee;border:1px solid #444;border-radius:8px;padding:9px;box-sizing:border-box}
 textarea{min-height:130px}
 button{background:#2f6fed;color:#fff;border:0;border-radius:8px;padding:10px 18px;cursor:pointer;font-size:15px}
 button:disabled{opacity:.5}
 .row{display:flex;gap:18px;flex-wrap:wrap;align-items:center}
 .banner{padding:10px 14px;border-radius:8px;font-weight:600}
 .offline{background:#14351f}.search{background:#4a3205}
 .stopped{background:#5a1616;color:#ffd7d7}
 pre{white-space:pre-wrap;word-wrap:break-word;background:#0d0d0d;border:1px solid #333;border-radius:8px;padding:12px}
 .muted{color:#999;font-size:14px}
 .hok{color:#8fce93}.hbad{color:#ef9a9a}.hwarn{color:#ffcc80}
 #healthOut{margin-top:8px;font-size:14px}
 #healthOut div{margin:3px 0}
 #adviceOut{font-size:14px}
 #adviceOut div{margin:3px 0}
 #helperLog div{margin:6px 0}
 #helperLog strong{color:#9ec1ff}
 #helperFab{position:fixed;right:18px;bottom:18px;z-index:70;border-radius:999px;padding:12px 20px;font-size:1em;background:#2b5ea7;color:#fff;border:1px solid #9ec1ff;box-shadow:0 4px 14px rgba(0,0,0,.5)}
 #helperPanel{position:fixed;right:18px;bottom:78px;z-index:70;width:400px;max-width:92vw;max-height:72vh;overflow:auto;background:#1b1b1b;border:1px solid #444;border-radius:12px;padding:14px 16px;box-shadow:0 8px 24px rgba(0,0,0,.6);display:none}
 #helperPanel.open{display:block}
 .exitbar{position:sticky;top:0;z-index:60;background:#111;padding:8px 0;border-bottom:1px solid #333}
</style></head><body>
<h2>Local LLM v1.6</h2>
<div class="exitbar"><button id="exitBtn" type="button" style="font-size:0.92em;padding:7px 14px;border-radius:999px;background:#a33327"><strong>Close everything — stop the app and LM Studio</strong></button><span id="barStatus" class="muted" style="margin-left:12px;font-size:0.92em"></span></div>
<p class="muted">This button stays pinned at the top of the page as you scroll, so it is always within reach if you change your mind. One click closes this app and LM Studio completely, so nothing keeps running in the background. To use the app again, double-click run.bat.</p>
<div class="card">
 <div class="row"><strong>Models</strong><span class="muted" id="modelStatus">loading from LM Studio…</span></div>
 <label>Coding generator (Qwen3.8-27B)</label><select id="m_coding"></select>
 <label>Unlocked generator (abliterated Qwen3-32B)</label><select id="m_unlocked"></select>
 <label>Checker (MiniCPM)</label><select id="m_checker"></select>
 <p><button id="saveCfg">Save model choices</button></p>
 <p class="muted">Only these model IDs are saved (config.json). Prompts and answers are never saved.</p>
 <p><button id="cleanStart">Clean-start LM Studio</button> <span class="muted" id="restartStatus"></span></p>
 <p class="muted">Fully restarts LM Studio and its server — use it if generation ever slows to a crawl. It closes any LM Studio chat you have open.</p>
 <p><button id="healthBtn">Check my setup</button> <button id="speedBtn" type="button">Test my speed</button> <span class="muted" id="speedOut"></span></p>
 <p><button id="setupBtn">Set it all up for me</button> <span class="muted" id="setupStatus"></span></p>
 <p class="muted">Reads your PC, then downloads exactly the right models for it — each one checked as it lands. You only install Python and LM Studio first (SETUP.md Parts 1–2). The settings in Part 3 stay yours, with the helper below to walk you through them.</p>
 <pre id="setupLog" style="white-space:pre-wrap"></pre>
 <div id="healthOut"></div>
 <div id="adviceOut"></div>
</div>
<div class="card" id="ragCard">
 <h3>Your files (read-only)</h3>
 <p class="muted">Let the models read your own text files and answer from them, with the file named as the source. The app only ever reads these folders - it never changes anything in them. Files you drop below are copied into the app folder; folders are read where they live. To use it: add a folder, build the index, then pick "Offline + my files" (or "My files + search") as the Mode.</p>
 <div id="ragFolders"></div>
 <p><input id="ragFolderInput" type="text" placeholder="Paste a folder path, e.g. C:/Users/you/Documents/Notes" style="width:70%"> <button id="ragAddBtn" type="button">Add folder</button></p>
 <p id="ragDrop" class="muted" style="border:2px dashed #444;border-radius:8px;padding:14px;text-align:center">Drag and drop text files here to add them</p>
 <p><button id="ragBuildBtn" type="button">Build / refresh my file index</button> <span class="muted" id="ragStatus"></span></p>
</div>
<div class="card">
 <div class="row">
  <label><input type="radio" name="set" value="coding" checked> Coding set</label>
  <label><input type="radio" name="set" value="unlocked"> Unlocked set</label>
  <label>Mode <select id="modeSel"><option value="offline" selected>Offline - just the models</option><option value="rag">Offline + my files</option><option value="search">Search (SearXNG on the Pi)</option><option value="ragsearch">My files + search</option></select></label>
  <label><input type="checkbox" id="useReasoning"> Reasoning / thinking (generator) — on = best answers, slower; off = faster routine work</label>
 </div>
 <p class="muted"><strong>Coding</strong> = the fast everyday writer. <strong>Unlocked</strong> = the slower second writer with fewer refusals, for when the first one won't help. Both are checked by the second model before you see the final answer.</p>
 <p class="banner offline" id="modeBanner">OFFLINE — nothing leaves this PC.</p>
 <label>Your question / task</label>
 <textarea id="prompt" autocomplete="off" placeholder="Ask…"></textarea>
 <p><button id="run">Run generator → checker</button> <button id="exampleBtn" type="button">Fill in an example question</button> <button id="newTopicBtn" type="button">New topic</button> <span class="muted" id="stage"></span></p>
</div>
<div class="card" id="outCard" style="display:none">
 <p class="banner stopped" id="stoppedBanner" style="display:none"></p>
 <h3 id="finalTitle">Final answer</h3><button id="copyFinal" type="button" style="display:none">Click here to copy the code</button> <button id="saveAnswerBtn" type="button" style="display:none">Save this answer</button> <span class="muted" id="saveOut"></span><pre id="final"></pre>
 <div id="sources"></div>
 <div id="reviewWrap"><h3>Checker review</h3><button id="copyReview" type="button" style="display:none">Click here to copy the code</button><p class="muted" id="checkNote" style="display:none"></p><pre id="review"></pre></div>
 <div id="staticWrap"><h3>Static check (nothing was executed)</h3><button id="copyStatic" type="button" style="display:none">Click here to copy the code</button><pre id="static"></pre></div>
 <details id="draftWrap"><summary>First draft</summary><button id="copyDraft" type="button" style="display:none">Click here to copy the code</button><pre id="draft"></pre></details>
</div>
<div id="helperPanel">
 <div style="display:flex;justify-content:space-between;align-items:center">
  <h3 style="margin:0">Setup helper</h3>
  <button id="helperMin" type="button">Minimize</button>
 </div>
 <p class="muted">Ask about installing, tuning, or fixing this setup. It runs on your own PC with your own models — nothing is sent anywhere, and it forgets everything when you close the app.</p>
 <div id="helperLog"></div>
 <p><textarea id="helperInput" style="min-height:60px" placeholder="e.g. Why is generation so slow?"></textarea></p>
 <p><button id="helperAsk">Ask</button> <button id="helperOptimize" type="button">Optimize my setup</button> <span class="muted" id="helperStatus"></span></p>
 <p class="muted">"Optimize my setup" starts a guided tuning session: the helper walks you through the best settings for your PC, one step at a time, and checks what you see as you go.</p>
</div>
<button id="helperFab" type="button">Setup helper</button>
<div class="card">
 <h3>Your models &amp; housekeeping</h3>
 <p class="muted">Download a recommended model you are missing, delete one you don't want (its size is the space you get back), back up this setup, choose how long LM Studio's logs are kept, or go back to the previous version. Everything happens on this PC only.</p>
 <div id="mgrPlan"></div>
 <div id="mgrDisk" style="margin-top:8px"></div>
 <p><button id=\"mgrRefresh\" type=\"button\">Refresh this list</button> <button id=\"backupBtn\" type=\"button\">Back up my setup now</button> <button id=\"fallbackBtn\" type=\"button\">Go back to the previous version</button> <span class=\"muted\" id=\"houseOut\"></span></p>
 <p class=\"muted\">A backup of this setup is saved to your Documents folder <b>automatically every time you start</b> — the button just saves one right now.</p>
 <p><b>How long should LM Studio's logs be kept?</b><br>
 <button class=\"logBtn\" data-v=\"1\" type=\"button\">Delete after 1 day</button>
 <button class=\"logBtn\" data-v=\"7\" type=\"button\">Delete after 7 days</button>
 <button class=\"logBtn\" data-v=\"30\" type=\"button\">Delete after 30 days</button>
 <button class=\"logBtn\" data-v=\"keep\" type=\"button\">Keep everything</button>
 <span class=\"muted\" id=\"logOut\"></span><br>
 <span class=\"muted\">Logs can contain the text of questions, so deleting them is also a privacy cleanup. It runs when the app starts. Your LM Studio chats are never touched.</span></p>
</div>
<script>
const $=id=>document.getElementById(id);
function banner(){const m=$('modeSel').value;const b=$('modeBanner');
 const search=m==='search'||m==='ragsearch';
 b.className='banner '+(search?'search':'offline');
 b.textContent=m==='search'?'SEARCH - your query terms go to SearXNG on the Pi and out to search engines.':m==='ragsearch'?'YOUR FILES + SEARCH - your files stay on this PC; only the search terms go to SearXNG on the Pi.':m==='rag'?'OFFLINE + YOUR FILES - nothing leaves this PC; answers can quote your files.':'OFFLINE - nothing leaves this PC.';}
$('modeSel').addEventListener('change',banner);banner();
async function loadModels(){
 try{const r=await fetch('/api/models');const d=await r.json();
  if(d.error)throw new Error(d.error);
  for(const role of['coding','unlocked','checker']){const sel=$('m_'+role);sel.innerHTML='';
   for(const id of d.models){const o=document.createElement('option');o.value=id;o.textContent=id;sel.appendChild(o);}
   sel.value=d.selected[role]||d.guessed[role]||'';}
  $('modelStatus').textContent=d.models.length+' model(s) found — picks save automatically; change one only if it is wrong, then Save.';
 }catch(e){$('modelStatus').textContent='LM Studio is not answering yet — open LM Studio, click the Developer icon on its left side, switch the server on, then reload this page. ('+e.message+')';}
}
loadModels();
$('healthBtn').onclick=async()=>{$('healthOut').innerHTML='<div class="muted">Checking…</div>';$('adviceOut').innerHTML='';
 try{const r=await fetch('/api/health');const d=await r.json();
  const mark={ok:'✓',bad:'✗',warn:'–'};
  $('healthOut').innerHTML=d.checks.map(c=>'<div class="h'+c.level+'">'+mark[c.level]+' <strong>'+c.name+'</strong> — '+c.message+'</div>').join('');
  const a=d.advice;if(a){const sm={ok:'✓',tight:'!',cant:'✗'};const sc={ok:'hok',tight:'hwarn',cant:'hbad'};
   let h='<div style="margin-top:10px"><strong>'+a.headline+'</strong></div>';
   h+=a.models.map(m=>'<div class="'+sc[m.status]+'">'+sm[m.status]+' <strong>'+m.name+'</strong> — '+m.note+'</div>').join('');
   if(a.picks.length){h+='<div style="margin-top:6px"><strong>Best setup for your rig:</strong></div>'+a.picks.map(p=>'<div>• '+p+'</div>').join('');}
   if(a.freshness){h+='<div class="muted" style="margin-top:4px">'+a.freshness+'</div>';}
   h+=a.notes.map(n=>'<div class="hwarn">– '+n+'</div>').join('');
   $('adviceOut').innerHTML=h;}
 }catch(e){$('healthOut').innerHTML='<div class="hbad">✗ The check itself failed: '+e.message+'</div>';}};
$('exampleBtn').onclick=()=>{$('prompt').value="Write a bash script that backs up a folder into a zip file with today's date in the filename, and prints how big the backup is.";$('prompt').focus();};
$('setupBtn').onclick=async()=>{
 if(!confirm('Download the models for your tier now? It can be tens of gigabytes — it takes a while on slower internet, finished downloads are kept if you stop, and each one is checked as it lands.'))return;
 $('setupBtn').disabled=true;$('setupLog').textContent='';$('setupStatus').textContent='Starting…';
 try{const r=await fetch('/api/setup',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
  const d=await r.json();if(d.error)throw new Error(d.error);
  const poll=setInterval(async()=>{const sr=await fetch('/api/setup-status');const s=await sr.json();
   $('setupLog').textContent=(s.lines||[]).join('\\n');
   $('setupStatus').textContent=s.status==='working'?'Working…':(s.message||'');
   if(s.status==='done'||s.status==='error'){clearInterval(poll);$('setupBtn').disabled=false;loadModels();}},2000);
 }catch(e){$('setupBtn').disabled=false;$('setupStatus').textContent='Error: '+e.message;}};
$('saveCfg').onclick=async()=>{const body={models:{coding:$('m_coding').value,unlocked:$('m_unlocked').value,checker:$('m_checker').value}};
 const r=await fetch('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 $('modelStatus').textContent=r.ok?'Saved.':'Save failed.';};
$('cleanStart').onclick=async()=>{
 if(!confirm('Close LM Studio completely and restart it clean? Any open LM Studio chat will be closed.'))return;
 $('cleanStart').disabled=true;$('restartStatus').textContent='Starting…';
 try{const r=await fetch('/api/restart-lmstudio',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
  const d=await r.json();if(d.error)throw new Error(d.error);
  const poll=setInterval(async()=>{const sr=await fetch('/api/restart-status');const s=await sr.json();
   $('restartStatus').textContent=s.message||'';
   if(s.status==='done'||s.status==='error'){clearInterval(poll);$('cleanStart').disabled=false;
    if(s.status==='done')loadModels();}},1500);
 }catch(e){$('cleanStart').disabled=false;$('restartStatus').textContent='Error: '+e.message;}
};
$('newTopicBtn').onclick=async()=>{ $('prompt').value='';$('final').textContent='';$('review').textContent='';$('draft').textContent='';$('checkNote').style.display='none';$('copyFinal').style.display='none';$('copyReview').style.display='none';$('copyDraft').style.display='none';$('saveAnswerBtn').style.display='none';$('saveOut').textContent='';$('outCard').style.display='none';$('helperLog').innerHTML='';helperHistory.length=0;helperPending=null; try{ await fetch('/api/wipe-logs',{method:'POST'}); $('stage').textContent='New topic - the page is blank and the LM Studio logs of the old topic are wiped.'; }catch(e){ $('stage').textContent='New topic - the page is blank.'; } };
$('saveAnswerBtn').onclick=async()=>{ const t=$('final').textContent; if(!t)return; try{ const r=await fetch('/api/save-answer',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({prompt:$('prompt').value,text:t})}); const d=await r.json(); if(d.error)throw new Error(d.error); $('saveOut').textContent='Saved to '+d.path; }catch(e){ $('saveOut').textContent='Save failed: '+e.message; } };
$('speedBtn').onclick=async()=>{ $('speedOut').textContent='Testing - one short run...'; try{ const set=document.querySelector('input[name=set]:checked').value; const r=await fetch('/api/speedtest',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mode_set:set})}); const d=await r.json(); if(d.error)throw new Error(d.error); $('speedOut').textContent=d.tps+' tokens per second ('+d.tokens+' tokens in '+d.seconds+'s). '+d.verdict; }catch(e){ $('speedOut').textContent='Speed test failed: '+e.message; } };
async function loadRag(){ try{ const r=await fetch('/api/rag'); const d=await r.json();
  $('ragFolders').innerHTML=(d.folders||[]).map(f=>'<p class="muted">'+f+' <button type="button" data-ragremove="'+f.replace(/"/g,'&quot;')+'">Remove</button></p>').join('')||'<p class="muted">No folders added yet.</p>';
  document.querySelectorAll('[data-ragremove]').forEach(b=>{ b.onclick=async()=>{ await fetch('/api/rag/folders',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'remove',path:b.getAttribute('data-ragremove')})}); loadRag(); }; });
  const st=d.state||{}; if(st.message)$('ragStatus').textContent=st.message;
 }catch(e){} }
$('ragAddBtn').onclick=async()=>{ const p=$('ragFolderInput').value.trim(); if(!p)return; await fetch('/api/rag/folders',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'add',path:p})}); $('ragFolderInput').value=''; loadRag(); };
$('ragBuildBtn').onclick=async()=>{ $('ragStatus').textContent='Building...'; await fetch('/api/rag/index',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
 const poll=setInterval(async()=>{ const r=await fetch('/api/rag/index-status'); const st=await r.json(); $('ragStatus').textContent=st.message||''; if(st.status==='done'||st.status==='error')clearInterval(poll); },1000); };
const ragDropEl=$('ragDrop');
ragDropEl.addEventListener('dragover',e=>{e.preventDefault();ragDropEl.style.borderColor='#2f6fed';});
ragDropEl.addEventListener('dragleave',()=>{ragDropEl.style.borderColor='#444';});
ragDropEl.addEventListener('drop',async e=>{ e.preventDefault(); ragDropEl.style.borderColor='#444';
 for(const f of e.dataTransfer.files){ if(f.size>512*1024){ $('ragStatus').textContent=f.name+' is too big (512 KB at most).'; continue; }
  try{ const t=await f.text(); const r=await fetch('/api/rag/drop',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:f.name,text:t})}); const d=await r.json(); $('ragStatus').textContent=d.message||d.error||''; }catch(err){ $('ragStatus').textContent='Could not read '+f.name; } }
 loadRag(); });
loadRag();
$('exitBtn').onclick=async()=>{ if(!confirm('Close everything? This stops the app and LM Studio, and nothing will keep running.'))return; try{ await fetch('/api/exit',{method:'POST'}); }catch(e){} document.body.innerHTML='<h2>Everything is closed.</h2><p>Nothing is running in the background now. You can close this tab.</p><p>To use the app again, double-click run.bat in the app folder.</p>'; };
function syncBar(){const m=$('modeBanner').textContent.trim();const s=$('stage').textContent.trim();$('barStatus').textContent=s?m+' \u00b7 '+s:m;}
setInterval(syncBar,400);syncBar();
$('run').onclick=async()=>{
 const body={mode_set:document.querySelector('input[name=set]:checked').value,
             use_search:$('modeSel').value==='search'||$('modeSel').value==='ragsearch',use_rag:$('modeSel').value==='rag'||$('modeSel').value==='ragsearch',reasoning:$('useReasoning').checked,
             prompt:$('prompt').value};
 if(!body.prompt.trim())return;
 $('run').disabled=true;$('outCard').style.display='none';$('stage').textContent='Starting…';
 try{const r=await fetch('/api/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  const d=await r.json();if(d.error)throw new Error(d.error);
  const poll=setInterval(async()=>{const jr=await fetch('/api/job/'+d.job_id);const j=await jr.json();
   $('stage').textContent=j.stage||'';
   if(j.status==='done'||j.status==='error'||j.status==='stopped'){clearInterval(poll);$('run').disabled=false;
    if(j.status==='error'){$('stage').textContent='Error: '+j.error;return;}
    const stopped=j.status==='stopped';
    $('stoppedBanner').style.display=stopped?'block':'none';
    $('stoppedBanner').textContent=j.stopped_message||'';
    $('finalTitle').textContent=stopped?'Incomplete answer (stopped short)':'Final answer';
    $('stage').textContent=stopped?'Stopped short — see the red banner.':'Done';
    $('outCard').style.display='block';
    $('final').textContent=j.final;$('saveAnswerBtn').style.display='';$('saveOut').textContent='';
    if(stopped){ $('reviewWrap').style.display='';$('draftWrap').style.display='';
     $('checkNote').style.display=j.check_note?'block':'none';$('checkNote').textContent=j.check_note||'';
     $('review').textContent=j.review;$('draft').textContent=j.draft; }
    else{ $('review').textContent='';$('draft').textContent='';
     $('reviewWrap').style.display='none';$('draftWrap').style.display='none';
     const vm=/VERDICT:\\s*([A-Za-z]+)/.exec(j.review||'');let v=vm?vm[1].toUpperCase():'';
     if(v==='REVERSE')v='REVISE';
     const cleanLine=(v?'Checker verdict: '+v+'. ':'')+'The first draft and the checker\u2019s working notes were removed \u2014 only the final answer stays.';
     $('checkNote').style.display='block';$('checkNote').textContent=(j.check_note?j.check_note+' ':'')+cleanLine; }
    $('staticWrap').style.display=j.static_check?'block':'none';$('static').textContent=j.static_check||'';
    $('sources').innerHTML=j.sources&&j.sources.length?'<h3>Sources</h3>'+j.sources.map((s,i)=>
      '<p>['+(i+1)+'] '+(s.url?'<a href="'+s.url+'" target="_blank" rel="noreferrer">'+s.title+'</a>':s.title)+'</p>').join(''):'';
    setupCopy();
   }},1500);
 }catch(e){$('run').disabled=false;$('stage').textContent='Error: '+e.message;}
};
function extractCode(t){
 if(!t)return '';
 const parts=t.split('```');const out=[];
 for(let i=1;i<parts.length;i+=2){
  let p=parts[i];const nl=p.indexOf(String.fromCharCode(10));
  if(nl>=0)p=p.slice(nl+1);
  p=p.trim();if(p)out.push(p);
 }
 return out.join(String.fromCharCode(10)+String.fromCharCode(10));
}
function wireCopy(btnId,preId){
 const btn=$(btnId),pre=$(preId);if(!btn||!pre)return;
 const code=extractCode(pre.textContent);
 btn.style.display=code?'inline-block':'none';
 btn.onclick=async()=>{
  try{await navigator.clipboard.writeText(code);}
  catch(e){const ta=document.createElement('textarea');ta.value=code;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');}catch(e2){}ta.remove();}
  const old=btn.textContent;btn.textContent='Copied!';setTimeout(()=>{btn.textContent=old;},1500);
 };
}
function setupCopy(){wireCopy('copyFinal','final');wireCopy('copyReview','review');wireCopy('copyStatic','static');wireCopy('copyDraft','draft');}
const helperHistory=[];
function helperAdd(role,text){const d=document.createElement('div');
 const b=document.createElement('strong');b.textContent=role==='user'?'You: ':'Helper: ';
 const s=document.createElement('span');s.textContent=text;
 d.appendChild(b);d.appendChild(s);$('helperLog').appendChild(d);
 while($('helperLog').children.length>12)$('helperLog').removeChild($('helperLog').firstChild);}
async function helperSend(msg,quiet){
 if(!quiet)helperAdd('user',msg);
 $('helperAsk').disabled=true;$('helperOptimize').disabled=true;$('helperStatus').textContent='thinking…';
 try{const r=await fetch('/api/helper',{method:'POST',headers:{'Content-Type':'application/json'},
   body:JSON.stringify({message:msg,history:helperHistory})});
  const d=await r.json();if(d.error)throw new Error(d.error);
  helperAdd('helper',d.reply);
  if(d.action)helperGateAction(d.action);
  helperHistory.push({role:'user',content:msg},{role:'assistant',content:d.reply});
  while(helperHistory.length>12)helperHistory.splice(0,2);
 }catch(e){helperAdd('helper','Sorry — '+e.message);}
 $('helperAsk').disabled=false;$('helperOptimize').disabled=false;$('helperStatus').textContent='';}
let helperPerm=null;
let helperPending=null;
function helperGateAction(action){
 if(helperPerm==='yes'){ runHelperAction(action); }
 else if(helperPerm===null){ helperPending=action; showPermPrompt(action); }
}
function showPermPrompt(action){
 const wrap=document.createElement('div');
 const q=document.createElement('div');
 q.textContent='I can do tasks for you on this PC - like "'+action.label+'" - and set everything up, guiding you step by step through the parts only you can do. Should I?';
 const by=document.createElement('button');by.type='button';by.textContent='Yes';
 const bn=document.createElement('button');bn.type='button';bn.textContent='No';bn.style.marginLeft='8px';
 by.onclick=async()=>{ by.disabled=true;bn.disabled=true;helperPerm='yes';
  helperAppNote('You said yes - the helper can do tasks for you.',false);
  const pending=helperPending;helperPending=null;
  if(pending&&pending.kind==='optimize'){ await helperSend('(Yes - permission granted. Please set everything up for me and then optimize it: do everything you can automatically, and walk me through anything only I can do, one step at a time.)',true); }
  else if(pending){ runHelperAction(pending); } };
 bn.onclick=()=>{ by.disabled=true;bn.disabled=true;helperPerm='no';helperPending=null;
  helperAppNote('You said no - the helper will only give advice, never run tasks.'); };
 wrap.appendChild(q);wrap.appendChild(by);wrap.appendChild(bn);
 $('helperLog').appendChild(wrap);
 while($('helperLog').children.length>12)$('helperLog').removeChild($('helperLog').firstChild);
}
function helperAppNote(text,push){
 const d=document.createElement('div');
 const b=document.createElement('strong');b.textContent='App: ';
 const sp=document.createElement('span');sp.textContent=text;
 d.appendChild(b);d.appendChild(sp);$('helperLog').appendChild(d);
 while($('helperLog').children.length>12)$('helperLog').removeChild($('helperLog').firstChild);
 if(push!==false){helperHistory.push({role:'user',content:'(App report) '+text});
  while(helperHistory.length>12)helperHistory.splice(0,2);}
}
async function helperFollowUp(text){
 helperAppNote(text,false);
 await helperSend('(The app just did that. Result: '+text+')',true);
}
async function runHelperAction(a){
 $('helperAsk').disabled=true;$('helperOptimize').disabled=true;
 try{
  if(a.kind==='check'){
   const r=await fetch('/api/health');const d=await r.json();
   const bad=(d.checks||[]).filter(c=>c.level!=='ok').map(c=>c.name+': '+c.message);
   const adv=d.advice?d.advice.headline:'';
   await helperFollowUp('Setup check done. '+adv+(bad.length?(' Problems found - '+bad.join('; ')):' Everything checked out OK.'));
  }else if(a.kind==='setup'){
   const r=await fetch('/api/setup',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
   const d=await r.json();if(d.error)throw new Error(d.error);
   const done=await new Promise(res=>{const poll=setInterval(async()=>{try{const st=await (await fetch('/api/setup-status')).json();
     if(st.status==='done'||st.status==='error'){clearInterval(poll);res(st);}}catch(e){clearInterval(poll);res({status:'error',message:e.message});}},2000);});
   if(done.status==='done')loadModels();
   await helperFollowUp('The one-click setup finished with status: '+done.status+'. '+(done.message||''));
  }else if(a.kind==='cleanstart'){
   const r=await fetch('/api/restart-lmstudio',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
   const d=await r.json();if(d.error)throw new Error(d.error);
   const done=await new Promise(res=>{const poll=setInterval(async()=>{try{const st=await (await fetch('/api/restart-status')).json();
     if(st.status==='done'||st.status==='error'){clearInterval(poll);res(st);}}catch(e){clearInterval(poll);res({status:'error',message:e.message});}},1500);});
   if(done.status==='done')loadModels();
   await helperFollowUp('The clean start finished with status: '+done.status+'. '+(done.message||''));
  }else if(a.kind==='backup'){
   const r=await fetch('/api/backup',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
   const d=await r.json();if(d.error)throw new Error(d.error);
   helperAppNote(d.message||'Backup saved.');
  }else if(a.kind==='logs'){
   const v=a.arg===0?null:a.arg;
   const r=await fetch('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({log_keep_days:v})});
   if(!r.ok)throw new Error('the setting did not save');
   helperAppNote(v===null?'Log keeping set to: keep everything.':('Log keeping set to: delete after '+v+(v===1?' day.':' days.')));
  }else if(a.kind==='fallback'){
   const r=await fetch('/api/fallback',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
   const d=await r.json();if(d.error)throw new Error(d.error);
   helperAppNote(d.message||'Switched back to the previous version.');
  }
 }catch(e){ helperAppNote('That did not work: '+e.message); }
 $('helperAsk').disabled=false;$('helperOptimize').disabled=false;
}
$('helperFab').onclick=()=>{const p=$('helperPanel');const open=p.classList.toggle('open');if(open)$('helperInput').focus();};
$('helperMin').onclick=()=>{$('helperPanel').classList.remove('open');};
$('helperAsk').onclick=async()=>{
 const msg=$('helperInput').value.trim();if(!msg)return;
 $('helperInput').value='';await helperSend(msg);};
$('helperOptimize').onclick=async()=>{
 if(helperPerm==='yes'){ await helperSend('Optimize my setup — walk me through the best settings for my PC, one step at a time.'); }
 else if(helperPerm===null){ helperPending={kind:'optimize',label:'Set up and optimize my PC for me'}; showPermPrompt(helperPending); }
 else { await helperSend('Optimize my setup — walk me through the best settings for my PC, one step at a time. (Advice only - I said no to tasks.)'); }};

async function loadMgr(){
 try{
  const r=await fetch('/api/local-models');const d=await r.json();
  if(d.error){$('mgrPlan').textContent='Could not read your models: '+d.error;return;}
  let h='<strong>Recommended for your tier ('+d.tier+'):</strong>';
  if(!d.plan.length)h+='<div class="muted">No pinned downloads for this tier \u2014 SETUP.md covers these by hand.</div>';
  d.plan.forEach(e=>{h+='<div>'+(e.have?'\u2713 ':'\u2013 ')+e.label+(e.have?'':' <button type="button" data-dl="'+e.expect+'">Download</button>')+'</div>';});
  $('mgrPlan').innerHTML=h;
  let g='<strong>On your disk:</strong>';
  if(!d.disk.length)g+='<div class="muted">No model files found yet.</div>';
  d.disk.forEach(m=>{g+='<div>'+m.name+' \u2014 '+m.gb+' GB <button type="button" data-del="'+m.path+'">Delete</button></div>';});
  $('mgrDisk').innerHTML=g;
  const cur=(d.log_keep_days===null||d.log_keep_days===undefined)?'keep':String(d.log_keep_days);
  document.querySelectorAll('.logBtn').forEach(b=>{b.style.fontWeight=(b.dataset.v===cur)?'bold':'normal';b.style.outline=(b.dataset.v===cur)?'2px solid #7dd87d':'none';});
  document.querySelectorAll('[data-dl]').forEach(b=>{b.onclick=()=>mgrDownload(b.getAttribute('data-dl'));});
  document.querySelectorAll('[data-del]').forEach(b=>{b.onclick=()=>mgrDelete(b.getAttribute('data-del'));});
 }catch(e){$('mgrPlan').textContent='Could not read your models: '+e.message;}
}
async function mgrDownload(expect){
 const r=await fetch('/api/models/download',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({expect})});
 const d=await r.json();if(d.error){alert(d.error);return;}
 $('setupLog').scrollIntoView();
 const t=setInterval(async()=>{try{const s=await (await fetch('/api/setup-status')).json();
  $('setupLog').textContent=(s.lines||[]).join(String.fromCharCode(10));
  if(s.status==='done'||s.status==='error'){clearInterval(t);loadMgr();loadModels();}}catch(e){clearInterval(t);}},1500);
}
async function mgrDelete(path){
 if(!confirm('Delete this model file for good? You can download it again later, but it is a big file.'))return;
 const r=await fetch('/api/models/delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({file:path})});
 const d=await r.json();alert(d.message||d.error||'Done');loadMgr();loadModels();
}
$('mgrRefresh').onclick=loadMgr;
$('backupBtn').onclick=async()=>{$('houseOut').textContent='Working\u2026';
 const r=await fetch('/api/backup',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
 const d=await r.json();$('houseOut').textContent=d.path?('Backup saved to '+d.path):('Failed: '+(d.error||'unknown'));};
$('fallbackBtn').onclick=async()=>{
 if(!confirm('Go back to the previous version? Your models and settings are kept.'))return;
 const r=await fetch('/api/fallback',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
 const d=await r.json();alert(d.message||d.error||'Done');};
document.querySelectorAll('.logBtn').forEach(b=>{b.onclick=async()=>{const v=b.dataset.v;
 await fetch('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({log_keep_days:v==='keep'?null:parseInt(v,10)})});
 $('logOut').textContent='Saved — '+(v==='keep'?'logs are kept, never deleted.':'logs older than '+v+' day(s) are deleted when the app starts.');
 refreshMgr();};});
loadMgr();
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # no request logging, by design
        pass

    def send_json(self, obj, status=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(length).decode("utf-8")) if length else {}

    def do_GET(self):
        cfg = load_config()
        if self.path == "/":
            body = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/rag/index-status":
            self.send_json(dict(RAG_STATE))
        elif self.path == "/api/rag":
            dropped = 0
            dd = _rag_drop_dir()
            if dd.is_dir():
                dropped = sum(1 for _ in dd.iterdir())
            self.send_json({"folders": cfg.get("rag_folders") or [],
                            "state": dict(RAG_STATE),
                            "embedding_model": cfg.get("rag_embedding_model") or "",
                            "dropped": dropped})
        elif self.path == "/api/models":
            try:
                ids = list_models(cfg)
                auto_save_picks(cfg, ids)  # v2.2: persist auto-picks
                self.send_json({"models": ids, "selected": cfg["models"],
                                "guessed": guess_models(ids)})
            except Exception as exc:
                self.send_json({"error": f"{type(exc).__name__}: {exc}"}, 502)
        elif self.path == "/api/health":
            cfg = load_config()
            auto_save_picks(cfg)
            self.send_json({"checks": health_checks(cfg),
                            "advice": current_advice(cfg)})
        elif self.path == "/api/restart-status":
            with RESTART_LOCK:
                self.send_json(dict(RESTART))
        elif self.path == "/api/setup-status":
            with SETUP_LOCK:
                self.send_json(dict(SETUP))
        elif self.path == "/api/local-models":
            self.send_json(local_models_payload(cfg))
        elif self.path.startswith("/api/job/"):
            job_id = self.path.rsplit("/", 1)[-1]
            with JOBS_LOCK:
                job = dict(JOBS.get(job_id) or {})
            if not job:
                self.send_json({"error": "unknown job"}, 404)
            else:
                self.send_json(job)
        else:
            self.send_json({"error": "not found"}, 404)

    def do_POST(self):
        cfg = load_config()
        try:
            body = self.read_json()
        except ValueError:
            return self.send_json({"error": "bad JSON"}, 400)
        if self.path == "/api/config":
            models = body.get("models") or {}
            for key in cfg["models"]:
                if isinstance(models.get(key), str):
                    cfg["models"][key] = models[key]
            if "log_keep_days" in body:
                v = body.get("log_keep_days")
                if (v is None or (isinstance(v, int)
                        and not isinstance(v, bool) and 0 <= v <= 3650)):
                    cfg["log_keep_days"] = v
            save_config(cfg)
            self.send_json({"ok": True})
        elif self.path == "/api/exit":
            started = schedule_shutdown()
            self.send_json({"ok": started, "message":
                "Closing everything — the app and LM Studio are stopping."
                if started else "Exit is turned off in this copy."})
        elif self.path == "/api/wipe-logs":
            removed = wipe_server_logs()
            self.send_json({"ok": True, "deleted": removed, "message":
                "LM Studio's server logs are wiped - the last topic "
                "leaves nothing behind."})
        elif self.path == "/api/save-answer":
            text = (body.get("text") or "").strip()
            if not text:
                return self.send_json({"error": "there is no answer to save yet"}, 400)
            try:
                path = save_answer(body.get("prompt") or "", text[:200000])
            except Exception as exc:
                return self.send_json(
                    {"error": f"{type(exc).__name__}: {exc}"}, 500)
            self.send_json({"ok": True, "path": path, "message":
                "Saved - it is in Documents, in the LocalLLM-Answers folder."})
        elif self.path == "/api/speedtest":
            try:
                result = speed_test(cfg, body.get("mode_set") or "coding")
            except Exception as exc:
                return self.send_json(
                    {"error": f"{type(exc).__name__}: {exc}"}, 502)
            if result.get("error"):
                return self.send_json(result, 400)
            self.send_json(result)
        elif self.path == "/api/rag/folders":
            action = body.get("action")
            path = (body.get("path") or "").strip()
            folders = list(cfg.get("rag_folders") or [])
            if action == "add" and path:
                if path not in folders:
                    folders.append(path)
            elif action == "remove" and path:
                folders = [f for f in folders if f != path]
            else:
                return self.send_json({"error": "action must be add or remove, with a folder path"}, 400)
            cfg["rag_folders"] = folders
            save_config(cfg)
            self.send_json({"ok": True, "folders": folders})
        elif self.path == "/api/rag/index":
            rag_build_index(cfg)
            self.send_json({"ok": True, "message": "Building your file index..."})
        elif self.path == "/api/rag/drop":
            import re as _re
            name = _re.sub(r"[^A-Za-z0-9._-]", "_", (body.get("name") or "dropped.txt"))[-80:]
            text = body.get("text") or ""
            if not text:
                return self.send_json({"error": "that file had no readable text"}, 400)
            if len(text.encode("utf-8", "ignore")) > RAG_MAX_FILE:
                return self.send_json({"error": "that file is too big (512 KB of text at most)"}, 400)
            dd = _rag_drop_dir()
            dd.mkdir(exist_ok=True)
            (dd / name).write_text(text, encoding="utf-8")
            self.send_json({"ok": True, "message": f"Added {name} - build the index to include it."})
        elif self.path == "/api/restart-lmstudio":
            with JOBS_LOCK:
                busy = any(j.get("status") == "running" for j in JOBS.values())
            if busy:
                return self.send_json(
                    {"error": "a run is in progress — wait for it to finish first"}, 409)
            with RESTART_LOCK:
                if RESTART["status"] == "working":
                    return self.send_json(
                        {"error": "a clean start is already running"}, 409)
                RESTART["status"] = "working"
                RESTART["message"] = "Starting…"
            threading.Thread(target=restart_lmstudio, daemon=True).start()
            self.send_json({"ok": True})
        elif self.path == "/api/setup":
            with JOBS_LOCK:
                busy = any(j.get("status") == "running" for j in JOBS.values())
            if busy:
                return self.send_json(
                    {"error": "a run is in progress — wait for it to finish first"}, 409)
            with SETUP_LOCK:
                if SETUP["status"] == "working":
                    return self.send_json(
                        {"error": "setup is already running"}, 409)
                SETUP["status"] = "working"
                SETUP["message"] = "Starting…"
                SETUP["lines"] = []
            threading.Thread(target=run_setup, args=(cfg,),
                             daemon=True).start()
            self.send_json({"ok": True})
        elif self.path == "/api/models/download":
            expect = (body.get("expect") or "").strip()
            if not find_plan_entry(expect):
                return self.send_json({"error": "unknown model"}, 400)
            with JOBS_LOCK:
                busy = any(j.get("status") == "running"
                           for j in JOBS.values())
            if busy:
                return self.send_json(
                    {"error": "a run is in progress — wait for it to finish first"}, 409)
            with SETUP_LOCK:
                if SETUP["status"] == "working":
                    return self.send_json(
                        {"error": "a download is already running"}, 409)
                SETUP["status"] = "working"
                SETUP["lines"] = []
                SETUP["message"] = ""
            threading.Thread(target=run_download_one,
                             args=(cfg, expect), daemon=True).start()
            self.send_json({"ok": True})
        elif self.path == "/api/models/delete":
            with JOBS_LOCK:
                busy = any(j.get("status") == "running"
                           for j in JOBS.values())
            if busy:
                return self.send_json(
                    {"error": "a run is in progress — wait for it to finish first"}, 409)
            ok, msg = delete_model_file(cfg, body.get("file") or "")
            if ok:
                self.send_json({"ok": True, "message": msg})
            else:
                self.send_json({"error": msg}, 400)
        elif self.path == "/api/backup":
            try:
                path = backup_setup()
                self.send_json({"ok": True, "path": path})
            except Exception as exc:
                self.send_json(
                    {"error": f"{type(exc).__name__}: {exc}"}, 500)
        elif self.path == "/api/fallback":
            target, note = go_back_target()
            parent = Path(__file__).resolve().parent.parent
            pointer = parent / "local-llm-latest.txt"
            try:
                if target:
                    pointer.write_text(target, encoding="utf-8")
                elif pointer.exists():
                    pointer.unlink()
                self.send_json({"ok": True, "message":
                    f"Set to start on {note} next time. Now close "
                    "this app's window (the Local LLM server window "
                    "on your taskbar) and double-click run.bat in "
                    "the ORIGINAL folder you unzipped — the one "
                    "with launcher-home.txt in it."})
            except Exception as exc:
                self.send_json(
                    {"error": f"{type(exc).__name__}: {exc}"}, 500)
        elif self.path == "/api/helper":
            message = (body.get("message") or "").strip()
            if not message:
                return self.send_json({"error": "type a question first"}, 400)
            history = body.get("history") or []
            if not isinstance(history, list):
                history = []
            try:
                reply, action = helper_reply_with_action(cfg, message, history)
            except StoppedShort as exc:
                return self.send_json(
                    {"error": stopped_message(exc.kind, "the helper")}, 502)
            except Exception as exc:
                return self.send_json(
                    {"error": f"{type(exc).__name__}: {exc}"}, 502)
            self.send_json({"reply": reply, "action": action})
        elif self.path == "/api/run":
            mode_set = body.get("mode_set")
            prompt = (body.get("prompt") or "").strip()
            if mode_set not in ("coding", "unlocked") or not prompt:
                return self.send_json({"error": "pick a set and enter a prompt"}, 400)
            job_id = uuid.uuid4().hex
            with JOBS_LOCK:
                JOBS[job_id] = {"status": "running", "stage": "Starting…"}
            threading.Thread(target=run_pipeline,
                             args=(job_id, cfg, mode_set, bool(body.get("use_search")), prompt),
                             kwargs={"reasoning": bool(body.get("reasoning", False)),
                                    "use_rag": bool(body.get("use_rag"))},
                             daemon=True).start()
            self.send_json({"job_id": job_id})
        else:
            self.send_json({"error": "not found"}, 404)


if __name__ == "__main__":
    print(f"Local LLM v1.6 at http://{HOST}:{PORT}  (or use the Close everything button on the page; nothing is saved but model choices)")
    auto_save_picks(load_config())  # v2.2: self-configure a fresh folder at startup
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
