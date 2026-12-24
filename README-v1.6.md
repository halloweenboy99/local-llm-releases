# Local LLM — what's new in v1.6

What's new in v1.6 (everything from v1.5 is still in):

- **Your files** — the app can now read your own text files and answer from them. Add a folder (or drag files onto the card), build the index, then pick 'Offline + my files' as the Mode. Answers name the file they came from, flag disagreements, and say honestly when nothing in your files matches. Folders are only ever read, never changed.

- **Save this answer** — a button by the final answer. Nothing is ever saved unless you click it; a click saves just that one answer into Documents, in a folder called LocalLLM-Answers.

- **Test my speed** — next to Check my setup. One short timed run, reported in tokens per second with a plain verdict on whether that is normal for your model.

- **New topic button** — press it when you start something new: the page and the helper chat clear back to blank, and LM Studio's server logs (which can hold the text of your questions) are wiped on the spot. Close everything wipes them again on the way out. Your research history is not kept unless you choose to keep logs.

- **One yes, and the helper takes it from there.** The
  first time the helper could run a task for you, it
  asks a single yes/no question. Yes: it sets
  everything up by itself - checks, downloads, clean
  starts - walks you step by step through the parts
  only you can do, and then optimizes it the same
  way. No: advice only, and it
  never asks again.

- **The setup helper does things now, not just talks.**
  When a tool would help, its message gets a **Do it
  for me** button: run the setup check, download the
  models, clean-start LM Studio, save a backup, set
  how long logs are kept, or go back to the previous
  version. One click and the app does it, then tells
  the helper the result so it can carry on helping.
  Nothing ever happens without your click.
- **The helper is a chat box that follows you.** The **Setup
  helper** button sits in the bottom corner of the page and
  stays there as you scroll. Click it any time and the chat
  opens; **Minimize** tucks it back into the button.

- **The app tidies up after itself.** When a run finishes,
  the first draft and the checker's working notes are
  deleted automatically — the verdict (PASS or REVISE) and
  the final answer stay. The setup helper forgets older
  exchanges as you go, too. Nothing piles up.

- **The Close everything button now follows you, with the live status beside it.** It's smaller — a soft red pill — and stays pinned at the top of the page while you scroll, so it's always within reach if you change your mind. Beside it, the bar always shows your mode (OFFLINE or SEARCH) and what a run is doing (Writing / Checking / Done).
- **One click opens everything, minimized.** Double-clicking
  run.bat opens LM Studio, the app and the browser — LM Studio
  now opens minimized too, so the app page is the only thing
  on screen.
- **Faster starts.** The launcher polls instead of sleeping —
  it waits only until things are actually ready, so opening the
  app takes seconds, not fixed delays.
- **One restore point, always reachable.** The previous version
  is kept as the restore point; when a new one is made, the
  older one is deleted, so folders never pile up. A
  RESTORE-PREVIOUS-VERSION file sits beside the version folders
  and goes back in one click — it works even if the app itself
  won't start.
- **Log keeping is four clear buttons** on the app page:
  delete after 1 day, 7 days, 30 days, or keep everything.
- **Backups are automatic.** A fresh backup of the setup (not
  the models) is saved to your Documents folder at every start —
  one rolling zip. The manual button is still there too.
- **Models: keep several, replace cleanly.** Download and keep
  multiple models and switch between them; downloading a newer
  file of a model deletes the old one once the new one is in.
- **It fixes itself.** The "IF SOMETHING IS BROKEN" file is
  gone. At every start the launcher checks the app's files and
  repairs a damaged copy by itself; a version that won't start
  is replaced by the restore point automatically.

Also included: automatic fingerprint-
checked updates, your settings carry over, nothing is sent
anywhere, and the friends edition contains no personal data.
