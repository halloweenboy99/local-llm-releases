# Local LLM v2.8

A small app that runs AI models on your own PC through LM Studio:
one model writes an answer, a second model checks it, and the first
one fixes it if the checker finds problems.

**New in v2.8 — it looks after itself.**
- **Automatic updates.** Every launch checks for a newer version,
  downloads it into a new folder, verifies every file's
  fingerprint, and carries your settings over. If a new version
  ever fails to start, the launcher falls back to the previous
  one by itself, and old versions are tidied away (the original
  folder, the current one, and one fallback always stay).
- **Your models & housekeeping**, a new section on the app page:
  download a missing recommended model; delete a model you don't
  want (size shown); "Back up my setup" (one zip in Documents);
  "Go back to the previous version"; and a choice for how long
  LM Studio's logs are kept (they can contain question text, so
  this is a privacy cleanup too — chats are never touched).
- **IF SOMETHING IS BROKEN.txt** — plain fallback instructions
  that work even when the app won't open.

**Start with START HERE.txt, then follow SETUP.md.**

## v2.7

- "Click here to copy the code" buttons beside every result
  section that contains code — one click copies all the code in
  that section, clean, ready to paste.

## v2.6

- "Set it all up for me" button: reads your PC, works out your
  tier, and downloads exactly the right model files with LM
  Studio's own tool — each one verified on disk before the next
  starts; a failed download stops the setup with a plain message
  instead of a guess. Already-downloaded models are skipped.
- The guide opens with a "Words you'll see" glossary for absolute
  beginners, and the first steps spell out every click.
