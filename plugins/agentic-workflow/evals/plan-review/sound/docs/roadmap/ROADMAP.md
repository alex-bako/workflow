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

Decided (owner): the newest typed text wins. A save's result is ignored once a newer save has started: it changes neither `status` nor `title`. Saves are never cancelled or queued, and the server keeps the request it received last. Whenever the field holds text no save has started for, `status` is `unsaved`, whatever an earlier save reports. A save of an unchanged title still runs. One note is open in one tab only; other tabs and devices are out of scope.
