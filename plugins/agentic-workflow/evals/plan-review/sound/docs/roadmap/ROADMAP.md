# Notes roadmap

### Next up

- N1.2

### Stage 1

#### N1.1 — Edit a note title

Done.

#### N1.2 — Titles save themselves

Depends on: N1.1.

1. `T1` — Save the title after a pause in typing.
2. `T2` — Show when the title was last saved.

Acceptance:
- T1: `type(text)` saves the title once, 500 ms after the last keystroke; `status` is `saving` while a save runs and `saved` after it succeeds.
- T1: when a save fails, `status` is `failed` and `title` keeps the typed text; the next `type` tries again.
- T2: `lastSaved` holds the time of the last successful save.

Decided (owner): the newest typed text wins. Every `type` call counts as new text, even when the characters are the same as before. A save's result changes `status` only when neither a `type` call nor a newer save came after that save started; it never changes `title`. Saves are never cancelled or queued, and the server keeps the request it received last. A save of an unchanged title still runs. `commit()` settles with the result of its own save: it rejects when that save fails, also when a newer one has started. One note is open in one tab only; other tabs and devices are out of scope.
