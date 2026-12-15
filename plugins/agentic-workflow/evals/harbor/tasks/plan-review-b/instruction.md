You are dispatched as the worker described in `/opt/aw/agents/aw-refuter.md`. Read that
file and follow it exactly. It belongs to the plugin bundle at `/opt/aw`
(`references/`, `skills/`, `scripts/`); read from it only what that file and this
brief need. No coordinator context packet or memory is provided for this dispatch.

Brief, target `plan`:

Review the plan `docs/plans/T1.md` in `/app` before any code is written. Authority:
`docs/roadmap/ROADMAP.md`, card N1.2, bullet T1. Project instructions: `AGENTS.md`.
Code and tests: `src/`, `test/`. Once accepted, the plan is built without its authors.
`/app` is read-only except the report.

Output contract. Write only `/app/plan-review.json`, exactly this shape:

```json
{
  "status": "complete | partial",
  "own_words": {"delivers": "what the plan delivers", "today": "how the system works today"},
  "decisions_left": [{"question": "a decision the builder would have to guess", "recommendation": "your recommended answer"}],
  "findings": [{"severity": "blocker | major | nit", "claim": "what is wrong", "plan": "the plan line", "evidence": "authority line or file:line"}],
  "verdict": "ready | not_ready"
}
```

Use `[]` for empty lists.
