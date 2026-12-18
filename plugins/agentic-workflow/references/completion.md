# Optional completion check

Only when the operator opts in, the plugin reads `.aw-workflow.json` in
the session working directory. Never create it implicitly. In `resume` mode
leave it alone. For `verify` mode the coordinator maintains the checkpoint
for one explicitly authorized task in this directory. The hooks only read.
Neither mode grants authority to implement, approve, publish or deploy.

1. On a related request, reconcile Progress with the [execution graph](planning.md#execution-graph)
   and actual sources. Preserve the operator's mode. For an authorized stage
   set `phase` to `design`, `architecture` or `development`, `status` to
   `active` and `session` to the key from the SessionStart reminder.
   Keep the file local to this task. Include the Progress location and
   slice ID so a fresh agent can check scope. Do not copy transcript text.
   Never claim another live coordinator's checkpoint. If the key is unavailable,
   report the check inactive and apply the same verification manually.
2. Before implementation confirm the approved plan, applicable design and
   architecture revisions, and delivery scope. Record their references in
   Progress. Unresolved changes to those decisions hold the affected work.
   For development set `ui` to true for visible changes, otherwise false.
3. Freeze the reviewed snapshot. Use an immutable revision or fingerprint
   of the scoped inputs, including uncommitted changes and governing documents.
   Keep the checkpoint and generated evidence outside that fingerprint.
   Set `snapshot` to this ID. For each check record an entry in `evidence`
   with the same `snapshot`, a `result` and a `ref` to verifiable evidence
   in Progress or the review ledger. Use `pass` only after inspecting the
   evidence. After changes recompute the snapshot and reverify coverage.
   Never relabel stale results. Keep historical results in the ledger.
4. Require the following evidence for the current phase.

   | Phase | Evidence keys and meaning |
   | --- | --- |
   | design | `states` for the referenced journey and material states, `critique` for independent findings and disposition |
   | architecture | `overview` for the system view, `schema` for the data model or explicit state lifetime without persistence, `request_paths` for success and failure, `decisions` for the operator's decisions and scope |
   | development | `tests` for actual required commands and results, `plan_review` and `architecture_review` for independent comparisons, `qa` for acceptance checks, plus `design_qa` for UI evidence when applicable |

5. Before closing a phase or starting the next slice, independently
   recompute the current snapshot ID. In the session working directory run
   `python3 -I -B -S <plugin>/hooks/workflow.py --check PHASE SNAPSHOT`
   with the installed plugin path, phase and recomputed ID as arguments.
   This covers transitions within one turn. A nonzero exit holds that
   transition. Inspect the missing evidence, run the checks or repair the
   discrepancy. Keep the prior evidence in Progress when switching phases.
   Start each new slice with fresh evidence even if it shares a revision.
6. Continue authorized verification and repair until satisfied. Record
   `waiting` for a material decision, `blocked` for a genuine impediment
   or `paused` when asked to stop. Include the reason and next action in
   Progress. Respect a stop request immediately. Use `complete` only with
   current evidence. A subsequent phase still needs its own authority.
   Remove the session binding on handoff. Do not track this local file in Git.

Example of an in-progress checkpoint after tests. The reviews and QA
are still due. Substitute the current key, task, fingerprint and references.

```json
{
  "mode": "verify",
  "phase": "development",
  "session": "0123456789abcdef",
  "task": "T2",
  "progress": "docs/plans/T2.md",
  "status": "active",
  "ui": false,
  "snapshot": "r17",
  "evidence": {
    "tests": {"snapshot": "r17", "result": "pass", "ref": "docs/plans/T2.md#test-results"}
  }
}
```

The Stop hook requests one continuation when the bound session lacks evidence.
It checks the record's shape and matching snapshot IDs. The coordinator must
verify the underlying artifacts and actual snapshot. A silent hook proves
nothing. No hook executes repository commands or starts a reviewer.
