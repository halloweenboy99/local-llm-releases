# Local LLM — the full tutorial

This app runs AI models entirely on your own PC. One model writes
an answer, a second model checks it, and the first one fixes it if
the checker finds problems. Nothing you type leaves your computer
(one optional Search mode is the only exception, explained in
Part 5). There are no accounts and no subscriptions.

This tutorial assumes you know nothing about any of this. Follow
the parts in order. Every step says what you should see, so you
know it worked. Total setup is about 20 minutes of clicking, plus
download time for the models.

**Words you'll see** (skip this if you know them):
- **Folder** — a box on your PC that holds files. This package
  arrives as one folder.
- **Double-click** — press the left mouse button twice, quickly,
  on the same thing. That's how you open files like run.bat.
- **Right-click** — press the *right* mouse button once. A small
  menu appears next to your mouse.
- **Browser** — the program you browse the web with (Chrome,
  Edge, Firefox…). A **tab** is one page inside it — tabs sit in
  a row along the top of the browser window.
- **Taskbar** — the strip along the very bottom of your screen
  with the Windows button on it. Running programs appear there.
- **Zip file / Extract** — a zip is a packed suitcase of files.
  "Extract All" unpacks it into a normal folder you can use.
- **Installer** — a setup program. You run it, click through a
  few screens, and it puts a program on your PC.
- **Download** — copying a file from the internet onto your PC.
  These models are big files, so downloads take a while.
- **Tick a box** — click a small empty square so a check mark
  appears in it.

## Before you start — what your PC needs

- **Windows 10 or 11.**
- **A graphics card** (also called a GPU). How much memory it has
  (called VRAM) decides which version of this setup you run — the
  next section sorts you into your tier. Every tier runs the same
  app the same way; only the downloads change.
- **About 50 GB of free disk space** on the standard tier (less on
  smaller tiers), ideally on an **SSD** — models are huge files,
  and a spinning hard drive makes every load a long wait.
- **System memory (RAM):** 32 GB is comfortable for the standard
  and top tiers (the big second writer borrows some); 16 GB is
  the floor. Smaller tiers get by on 16 GB.

## Step 0 — Find your tier

Your graphics card's memory is the one number that matters. Find
it: press **Ctrl+Shift+Esc** to open Task Manager, click
**Performance**, click **GPU**, and read **"Dedicated GPU memory"**.

- **24 GB or more → Top tier.** You run *better* files than the
  standard setup.
- **16 GB → Standard tier.** The setup this guide was tuned on.
- **12 GB → 12 GB tier.** Smaller files, same app.
- **8 GB → 8 GB tier.** Small models, same app.
- **Under 8 GB or no graphics card →** only tiny models will run,
  slowly. This setup isn't really built for that machine; the rest
  of the tutorial won't apply.

One rule explains every tier: **a model's file size in GB has to
be smaller than your card's memory, with 1–2 GB to spare.** A model
that doesn't fit spills into your normal memory and slows to a
crawl. This works on smaller cards at all because the app loads
**one model at a time** — it swaps between writer and checker, so
each file only has to fit the card by itself.

You don't have to take this section on faith, either: the app's
**Check my setup** button reads your machine and tells you all of
it automatically — your tier, which of the standard setup's
models your gear can and can't run and *why*, and the best setup
for the gear you have. This table is the same advice in writing,
so you can cross-check the app against it.

One more thing about the recommendations below: they are **the
best current picks for each tier as of December 2026** — chosen
for the tier, not just "the author's models in different sizes."
The keeper of this package refreshes them as better models come
out, so if your copy is old, a newer copy may name newer models.

**The rest of the machine matters too:**
- **RAM** is where a too-big model spills. The standard tier's
  second writer lives partly in RAM by design — with 32 GB that's
  fine; with 16 GB it works but crawls sooner.
- **Your CPU** does the work for whatever part of a model isn't on
  the card, so a weak CPU makes spilled models slower still.
- **An SSD** loads a 14–20 GB model in seconds-to-a-minute; a
  spinning drive can take several minutes, every time.
- **Same memory, different speed:** a laptop card with 16 GB runs
  slower than a desktop card with 16 GB (laptops cap the power),
  and an older card runs slower than a newer one. The tiers sort
  by what *fits*; your exact speed also depends on the card
  itself.
- **AMD cards** run these models in LM Studio too, but this
  guide's settings and speeds were tuned on NVIDIA. Expect the
  same tiers to apply and the fine print to differ a little.

## Part 1 — Install Python

Python is the language the app is written in. Your PC needs it to
run the app.

1. Open your browser. Click in the address bar at the very top,
   type **python.org**, and press Enter. Click the big
   **Downloads** button — a file will download.
2. Double-click that downloaded file. A setup window opens. On
   its first screen, **tick the box that says "Add python.exe to
   PATH"** (at the bottom) — this is the step everyone misses.
   Then click **Install Now** and let it finish.
3. That's it. You never open Python yourself; the app uses it.
   (Already have Python from the Microsoft Store instead? That
   works too — the launcher uses whichever one it finds.)

*How you know it worked:* if Python is missing, the app pops up a
plain message telling you exactly that, instead of failing
silently. So you can't really get this wrong without being told.

## Part 2 — Install LM Studio and download your tier's models

LM Studio is the free program that actually runs the AI models.
The app just talks to it.

1. Go to **lmstudio.ai**, download, and install it. Open it once.
2. Click the **magnifying glass** icon on the left (the Discover /
   search page).
3. Download the three models **for your tier**, one at a time —
   **or skip this step entirely**: once LM Studio is installed and
   opened once, the app can download them for you (Part 4, the
   "Set it all up for me" button). To do it by hand: for each,
   type the model's name in the search box, click the model, and
   in its list of files pick the exact file your tier names, then
   click **Download**. Downloads are big — let each finish.

**Top tier (24 GB or more):**
- Everyday writer: **Qwen3.8-27B** by Unsloth — file **Q5_K_M**
  (about 20 GB). Higher quality than the standard tier's file.
- Second writer: **Qwen3-32B-abliterated** by mradermacher — file
  **Q4_K_M** (about 20 GB). On your card it fits *completely*,
  which makes it several times faster than on the standard tier.
- Checker: **MiniCPM5-15B-A2.5B uncensored** (abliterated build) —
  file **Q6_K** (about 12 GB).

**Standard tier (16 GB):**
- Everyday writer: **Qwen3.8-27B** by Unsloth — file **UD-Q3_K_XL**
  (about 14 GB).
- Second writer: **Qwen3-32B-abliterated** by mradermacher — file
  **Q4_K_M** (about 20 GB; it runs partly on the card — Part 3
  covers the setting that makes this work well).
- Checker: **MiniCPM5-15B-A2.5B uncensored** — file **Q6_K**
  (about 12 GB).

**12 GB tier:**
- Everyday writer: **Qwen3.8-27B** — a **Q3 file of about
  11–12 GB** (for example Q3_K_M; if the one you picked crawls,
  take the next size down). Or **Gemma 4 12B**, current guides'
  12 GB pick.
- Second writer: a **14B-class abliterated** model — file
  **Q4_K_M** (about 8.5 GB). Search "abliterated" in LM Studio and
  pick a model whose name says 14B.
- Checker: **MiniCPM5-15B-A2.5B uncensored** — file **Q4_K_M**
  (about 9–10 GB).

**8 GB tier:**
- Everyday writer: **Qwen3.5-9B** — file **Q4_K_M** (about 6 GB);
  current guides' pick for 8 GB cards.
- Second writer: a **9B abliterated** build — file **Q4_K_M**
  (about 6 GB). Search "abliterated" in LM Studio.
- Checker: **Qwen3.5-9B** — file **Q4_K_M** (about 6 GB).
- Expect noticeably simpler answers at this tier. That's the
  honest trade for the card size, not a mistake in your setup.

4. Turn on LM Studio's built-in server: click the **Developer**
   icon on the left, and switch the server **on**. Leave it on.

## Part 3 — The settings that make it fast

Do this for each of your three models. In LM Studio, open the
model's load screen (pick the model at the top of the chat screen,
or from My Models), find the settings panel, and set:

- **Max Concurrent Predictions: 1.** The most important setting on
  this page. At 4, a long second answer in the same session can
  collapse from ~100 tokens/sec to under 10 (a known quirk). At 1,
  answers stay fast one after another.
- **Unified KV Cache: OFF.** **Context Checkpoints: 0.**
- **GPU Offload** (how much of the model sits on the card):
  - Top tier: **maximum on all three.**
  - Standard tier: **maximum** for the 27B and the MiniCPM; for
    the 32B set **44** — it is bigger than the card, and pushing
    further makes it slower, not faster.
  - 12 GB and 8 GB tiers: **maximum** on your files — they were
    chosen to fit.
- **Flash Attention: ON** (standard and top tiers).
  **K/V Cache quantization: Q8_0** for the two Qwen models.
- **Context Length: 24576** for the everyday writer, **16384**
  for the other two. (8 GB tier: 16384 for all three.)
- Tick **Remember settings** so you never do this again.

## Part 4 — Run the app, and your first question

1. Unzip the Local LLM folder: **right-click the zip → Extract
   All**. (Don't run it from inside the zip window — it needs a
   real folder.)
2. Open the extracted folder and double-click **run.bat**. It
   restarts LM Studio fresh, starts the app, closes any old app
   tab in your browser, and opens a fresh one. Wait about
   15 seconds. The page title says **Local LLM v2.8**.
3. First time only: click **Check my setup**. It tests everything
   — LM Studio answering, your card, RAM and disk, the model
   picks, whether the picks are downloaded — and shows a plain
   ✓ or ✗ per line. **Underneath, it also tells you your
   restrictions and your best setup**: your tier, which of the
   standard models your gear can't run and why, and exactly which
   files to download instead. If your tier isn't the standard
   one, download what *it* says — it read your actual machine.
   Fix any ✗ using its message (or the fixes section below).
   (Two lines may show a dash instead: ShellCheck and the Search
   server are optional.)
3b. **The easy way to get the models:** click **Set it all up
   for me**. It downloads exactly the right files for your tier —
   the precise files, pinned, nothing to pick — through LM
   Studio's own download tool, and **checks each one as it
   lands**; if a download doesn't finish, it stops and tells you
   plainly instead of guessing. Models you already have are
   skipped. It goes as fast as your internet allows. (On the
   8 GB and Limited tiers, and for one 12 GB alternate, there is
   no pinned download — the app says so and the Setup helper
   walks you through getting those in LM Studio's search.)
4. Look at the three model names at the top of the page. They fill
   in and save themselves. **Smaller tiers:** if a pick names a
   big model you didn't download (the app guesses the standard
   setup first), just choose your tier's model in that dropdown —
   it saves itself too.
5. Pick a set: **Coding** is the fast everyday writer;
   **Unlocked** is the slower second writer with fewer refusals.
   Both get checked before you see the final answer.
6. Leave **Reasoning** unticked for normal questions (ticking it
   makes the writer think longer on hard problems). Not sure what
   to type? Click **Fill in an example question**, then **Run**.

**Stuck, or something looks wrong?** Click the **Setup
helper** button in the bottom corner of the page - it follows
you as you scroll, so it is always there - and just ask it — in plain
words, like "why is it slow?" or "which file do I download?".
It answers using this guide and your own PC's readings, one
step at a time. It only covers this setup. It can also
optimize with you: click **Optimize my setup** in the helper
and it walks you through the best settings for your exact PC,
one model and one setting at a time, checking what you see on
each screen as you go, and finishing by comparing your speed
with what your tier should get.

The helper can also **do** things, not just describe them. The
first time it could run a task for you - checking your setup,
downloading the models, clean-starting LM Studio, saving a
backup, setting how long logs are kept, or going back to the
previous version if an update broke something - it asks **one**
yes/no question: may it do tasks for you? Click **Yes** and it
sets everything up by itself, doing everything it can
automatically and walking you step by step through the parts
only you can do (like LM Studio's settings screens), and
then optimizes it the same way. Click **No** and it sticks
to advice only, and never asks again.
The helper lives in a chat box: the **Setup helper** button in
the bottom corner follows you as you scroll - click it whenever
you need help, and **Minimize** tucks the chat back into the
button when you're done.

**Reading the result page:**
- **Final answer** — the answer, after any fixes. This is the one
  to use.
- **Checker verdict** — when a run finishes, the checker's
  one-word verdict stays on the page: PASS means it was happy;
  REVISE means it asked for changes (the final answer above
  already includes them). The checker's full working notes and
  the first draft are deleted automatically — only the final
  answer stays, so old text never piles up. If a run stops
  short instead, everything is kept so you can see where it
  got to.
- **Static check** (Coding set only, if you installed ShellCheck)
  — a program read any scripts in the answer and reported
  problems. Nothing was run; it's a read-through, like a spell
  check for code.

**How long should a run take?** On the standard tier, a typical
Coding question finishes in well under a minute; the 27B writes at
about 90–105 tokens/sec. The second writer is the slow one on
16 GB (about 6 tokens/sec — a long answer can take several
minutes); on the top tier it's several times faster. Smaller
tiers: your writer is smaller, so answers are quick but simpler.

To stop the app, close its window — the minimized **Local LLM
server** window on your taskbar; the X button stops it.

## Part 5 — The modes, in plain words

- **Offline (the default):** nothing leaves your PC. Ever.
- **Search:** if you tick it, your question's search words go to a
  SearXNG search server so the model can look things up. The
  address it uses is in the app's config file; out of the box
  no address is filled in, so the result page simply notes
  "no search server answered" and the question runs offline
  anyway. If you ever run your own SearXNG, put its address in
  config.json and Search uses yours.
- **Reasoning:** the writer "thinks out loud" first. Better on
  genuinely hard problems, much slower. Off is right for
  everyday use.

## Your files — letting it read your documents

The **Your files** card lets the app answer from your own
text files (notes, guides, scripts — .txt, .md, .py, .sh,
.json, .csv, .log and similar; at most 512 KB each, 200
files). It only ever **reads** them.

1. Paste a folder path and click **Add folder** — or drag
   text files onto the drop area (dropped files are copied
   into the app folder; folders are read where they live).
2. Click **Build / refresh my file index**. The app reads
   each file in passages and stores a searchable index in
   the app folder (rag-index.json). Refreshing only re-reads
   what changed. This needs one extra model in LM Studio:
   the embedding model (text-embedding-nomic-embed-text-v1.5).
   If you do not have it yet, open LM Studio's Discover tab,
   search "nomic embed text", and download it — it is small,
   and the app will tell you if it is missing.
3. Pick the Mode **Offline + my files** (or **My files +
   search**) and ask. The writer answers from the passages
   it found and names the file; if your files and general
   knowledge disagree, it says so. If nothing matches, the
   run tells you and answers from the models alone.

Nothing about your files leaves the PC in the files modes —
the reading and the searching all happen locally.

## If something goes wrong

First move, whatever the problem: open the app page and click
**Check my setup**. It tests each part and tells you in plain
words which one needs attention. The fixes below are keyed to the
app's exact messages, so you can search this page (Ctrl+F) for the
words you're seeing.

- **"Python was not found on this PC."** (a popup) — install
  Python from python.org, ticking "Add python.exe to PATH" during
  install. Then double-click run.bat again.
- **"LM Studio was not found on this PC."** (a popup) — install
  LM Studio from lmstudio.ai and open it once. Then run.bat again.
- **"LM Studio is not answering yet"** (top of the app page) —
  open LM Studio, click the Developer icon on its left side,
  switch the server on, then reload the page.
- **"LM Studio was not found in any of the usual places"** (after
  clicking Clean-start) — your LM Studio lives somewhere unusual.
  Just start LM Studio by hand; the app works fine without the
  button.
- **"Search was requested but no search server answered"** (on a
  result page) — not an error in your setup: it means the optional
  Search server isn't reachable from your PC, so that question ran
  offline instead. Nothing to fix unless you run your own SearXNG.
- **A model pick is wrong / a ✗ says a pick isn't downloaded** —
  choose the model you actually downloaded in that dropdown at
  the top of the page. It saves itself.
- **Answers start fast, then crawl** — a model's Max Concurrent
  Predictions is not 1. Reload that model with Part 3's settings.
- **One model crawls while others are fine** — its file is too
  big for your card. Swap it for the next size down (Step 0's
  rule).

---

## Updates and housekeeping — mostly automatic

**Updates arrive by themselves.** Every time you start the app,
a small updater checks the package's update address (a public
page kept by the author) for a newer version. If there is one, it
downloads the new version into a *new folder* beside yours,
checks every file against a fingerprint before trusting it, and
copies your settings and model choices into it. Your run.bat
always starts the newest good version — and if a new version ever
fails to start, the launcher marks it broken and falls back to
the previous one by itself. Exactly one restore point is kept —
the previous version — and when a new one is made, the older one
is deleted. The launcher also checks the current version's files
at every start and repairs a damaged copy by itself. Nothing
about you is sent by the check — it is a plain read of a public
file.

**Your models & housekeeping** (a section on the app page):
- **Download** a recommended model you are missing — the exact
  pinned file, verified when it lands. You can keep several models
  and switch between them on the page. If you download a newer
  file of a model you already have, the old file is deleted once
  the new one is safely in — updating replaces, it doesn't pile up.
- **Delete** a model you don't want. Its size is shown — that is
  the space you get back. Deletes only ever happen inside
  LM Studio's models folder, and only to the file you picked.
- **Backups are automatic** — a zip of the app and your settings
  is saved to your Documents folder at every start (models are
  not in it — they are huge and the setup button can fetch them
  again). One rolling backup, so it never piles up; a button on
  the page saves one right now if you want. If your Documents
  syncs to OneDrive, the backup is copied off your PC by Windows
  itself. Restore = unzip it anywhere and double-click its run.bat.
- **Go back to the previous version** — one click if an update
  ever misbehaves. Your models and settings are kept.
- **Close everything** — the small red button pinned at the top of the page; it stays there as you scroll, so you can always reach it
  stops the app and LM Studio completely, so nothing keeps
  running in the background when you're done.
- **Log keeping** — four clear buttons (1 day, 7 days, 30 days,
  or keep everything). LM Studio keeps server logs that can contain
  the text of questions. Choose how long they are kept (or "keep
  everything"); the cleanup runs at startup. Your LM Studio
  *chats* are never touched — only the log files. On top of
  that, the **New topic** button (next to Run) wipes ALL of
  those log files right away whenever you press it, and Close
  everything wipes them again when you finish — so a topic
  you are done with leaves nothing behind.
- **Save this answer** — beside the final answer. Nothing is
  saved by the app unless you click it; a click saves just
  that one answer into Documents, in a folder called
  LocalLLM-Answers.
- **Test my speed** — next to Check my setup. It runs one
  short timed generation and tells you the speed in tokens
  per second, and whether that is normal for the model you
  picked (the big 32B model is slow on purpose — about 6-7
  tokens per second is healthy for it).

## If something goes wrong — it fixes itself

You don't have to fix anything. At every start, the launcher
checks the app's files and repairs a damaged copy by itself; if
a version won't start, it is marked broken and the previous
version (the restore point) starts instead. Two more one-click
routes, if you ever want them: the app page's **Go back to the
previous version** button, and the **RESTORE-PREVIOUS-VERSION**
file that sits *beside* the version folders — double-clicking it
goes back to the restore point even if the app itself won't
open. The very last resort is the automatic backup in your
Documents folder: unzip it anywhere and double-click its
run.bat. Your models survive all of it — they live in LM
Studio's own folder, which none of this ever deletes from
except when *you* delete a model in the manager.

## For the sceptical — exactly what this does, in full

Fair questions. Here are complete answers; you can also verify
every one of them yourself, because the whole app is one readable
text file.

**What is in the folder?**
- `app.py` — the entire app. One Python file, using only parts
  that ship inside Python itself (the "standard library"). No
  downloads, no add-on packages, nothing hidden or compiled.
- `run.bat` — the launcher, a plain text script (right-click →
  Edit to read it). Step by step it: checks Python exists (trying
  both the `py` launcher and `python`, and popping up a plain
  message if neither works), finds LM Studio (usual install spot,
  all-users spot, then the registry), closes LM Studio completely,
  reopens it minimized, starts its server, starts the app, closes
  any previous app tab in your browser, and opens a fresh one. The
  full restart is deliberate: LM Studio has a quirk where long
  sessions slow down, and a clean start prevents it.
- `close-app-tab.ps1` — the small helper that closes the old app
  tab before a fresh one opens.
- **updater.py** — the launch-time updater described below (checks
  for a newer version, verifies it, tidies old versions and old
  LM Studio logs). run.bat runs it before the app starts.
- **version.txt** — this copy's version number, one line.
- **launcher-home.txt** — a marker that only exists in the folder
  you originally unzipped, so updates never delete your door in.
- **test_updater.py** — the updater's self-tests.
  tab, so repeated launches don't pile up duplicates. It only
  ever touches tabs titled "Local LLM". Plain text too.
- `test_app.py` — a test script the author used; you can ignore it.
- `START HERE.txt`, `SETUP.md` and `README-v2.8.md` — the
  signpost, this guide, and the change notes.
- `config.json` — the only file the app ever writes. It contains only the three model names and
  the web addresses the app uses (LM Studio's, the optional
  search server's, and the recommendations feed's — see below).
  Open it and see: no prompts, no answers, no personal data.
  (The original author's own copy of this package ships with
  his config filled in for his machine; yours starts with only the
  recommendations address filled in — the model picks fill
  themselves in on the first run.)

**Does it send anything anywhere?**
- The app listens **only on your own PC** (127.0.0.1, port 8765) —
  nothing on your network, and nothing on the internet, can
  connect to it. It talks to LM Studio on the same PC (127.0.0.1,
  port 1234).
- **Offline mode (the default) sends nothing anywhere, ever.**
- **Search mode is the only exception, and it is per-question and
  labelled on screen before you run it** — see Part 5.
- The **Check my setup** button runs NVIDIA's own `nvidia-smi`
  tool (if your PC has it) to read how much memory your graphics
  card has, and reads your total RAM and free disk space the same
  way. The tier advice under it (what your machine can and can't
  run, and the best setup for your gear) is worked out on your
  own PC from those readings — the same logic as Step 0's table.
  All read-only; it changes nothing and sends nothing.
- The **updater** (updater.py) runs at launch: it reads one
  small release list from the same public GitHub account, and —
  only when a newer version exists — downloads the listed files
  from the same place into a new folder, verifying each against
  its SHA-256 fingerprint. A mismatch means nothing is
  installed. It also deletes old version folders (never the
  original, the current, or the one fallback) and LM Studio
  server logs older than the limit you picked on the app page.
  It sends nothing.
- **One optional exception:** if the package you received has a
  recommendations address in config.json (`recs_url`), clicking
  Check my setup also downloads that one small public text file,
  so the model picks it shows you are the keeper's latest —
  current at the moment you click, not just when the package was
  zipped. It's a plain download: nothing about you or your PC is
  sent. If it can't be reached (you're offline, say), the app
  shows its built-in picks and tells you that's what happened.
  If the address is empty, nothing is fetched, ever.
- The **Set it all up for me** button is the one time the app
  fetches model files — and only when you click it. It uses LM
  Studio's own command tool to download the exact pinned files
  for your tier from their publishers' Hugging Face pages,
  into LM Studio's own models folder, and verifies each file
  is really there before continuing. The app itself sends
  nothing about you; a model download is a download, the same
  as clicking Download inside LM Studio.
- The **Setup helper** (the button in the bottom corner of
  the page, which opens its chat box) runs on your own PC with
  your own models, exactly like the main app: your
  question goes to LM Studio on the same machine and nowhere
  else. It answers from this guide plus the same card/RAM/disk
  readings described above. It keeps no history — the
  conversation exists only in the page while the app is open,
  and it is gone when the app closes.
- No analytics, no telemetry, no update checks, no phoning home.

**What does it remember?** Nothing. Your questions and the
answers live only in the app's memory while it runs; close the
window and they are gone. The app has no history feature on
purpose. Press **New topic** when you start something new:
it clears the page and the helper chat back to blank and
wipes LM Studio's server logs on the spot. (Note: LM Studio itself keeps its own chat logs inside
its own app data — that's LM Studio's behaviour, separate from
this app, and only covers chats you type into LM Studio's own
window, not this app.)

**Does it change anything on my PC?** No installs, no services,
no registry changes, no startup entries, nothing run as
administrator. It also never changes LM Studio's settings — the
Part 3 settings are ones *you* set in LM Studio; the app only
ever uses them. Running the app = running one Python file.
**To remove it completely, close the app and delete the folder.**
(Python and LM Studio are separate programs you installed
yourself; remove those the normal Windows way if you ever want
to.)

**Does it ever run code the models write?** No. Model answers are
shown as text. For the Coding set, generated bash scripts are
passed to ShellCheck (if you installed it), which only *reads*
them and reports problems — it never runs them. Nothing a model
writes is ever executed by this app.

**Why does it close LM Studio?** Because of the slow-down quirk
in Part 3: a long-running LM Studio can drop from ~100
tokens/sec to under 10. A full restart is the reliable cure, so
the launcher does it up front. The app also has a "Clean-start
LM Studio" button that does the same thing on demand. If you
have an LM Studio chat open, save it first — the restart closes
it.

**Can I read the code before running it?** Please do. `app.py`
is plain text with comments explaining each part, including the
privacy choices. If a technical friend wants to check it for you,
the claims to verify are: it binds only to 127.0.0.1, it writes
only config.json, and the only outward addresses it can contact
are LM Studio on this PC and the search address in config.json.
