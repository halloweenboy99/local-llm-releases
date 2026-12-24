# Local LLM — what's new in v2.10

What's new in v2.10 (everything from v2.9 is still in):

- **The Close everything button now follows you, with the live status beside it.** It's smaller — a soft red pill — and stays pinned at the top of the page while you scroll, so it's always within reach if you change your mind. Beside it, the bar always shows your mode (OFFLINE or SEARCH) and what a run is doing (Writing / Checking / Done).
- **One click opens everything, minimized.** Double-clicking
  run.bat opens LM Studio, the app and the browser — LM Studio
  now opens minimized too, so the app page is the only thing
  on screen.
- **A Close everything button**, always at the top of the
  page, clearly labeled. One click stops the app and
  LM Studio completely — nothing left running in the background.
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

Everything from before still applies: automatic fingerprint-
checked updates, your settings carry over, nothing is sent
anywhere, and the friends edition contains no personal data.
