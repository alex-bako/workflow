---
name: aw-review
description: Coordinate independent code reviews, adjudicate findings, perform scoped rereviews and verify a slice without endless review loops.
---

# Review and verify

Read [the shared contract](../../references/workflow.md) and
[review protocol](../../references/review.md). Run relevant checks and coordinate
independent review in the order the task needs, using the
[delegation policy](../../references/subagents.md). Refuters inspect source without
editing it and independently rerun relevant checks; allow assigned test outputs.

Give a separate verdict for each of these comparisons, even when the same
independent reviewer covers both. Cite the approved source and the actual
code or test evidence on the frozen revision.

- **Plan review.** Map each acceptance example to its behavior and check.
  Identify missing paths, extra scope and unverified assumptions.
- **Architecture review.** Trace the changed call and its failure path.
  Compare dependency direction, ownership, interface contracts, schema,
  permissions and rollback with applicable decisions. For unchanged
  boundaries show why the existing contract still holds. A conflict with
  accepted intent blocks the affected slice until resolved.

Review the acceptance criteria, domain and architecture invariants, changed
behavior and affected callers on one stable snapshot. Compare with the
[approved sources and evidence](../../references/handoff.md#proof) even when a
prior plan or candidate baseline claims a pass. Follow the [review rounds](../../references/review.md#review-rounds):
a strong first round (Claude and Codex in parallel, one reviewer for a low-risk
change), one combined repair, one confirmation by one reviewer, and a third round only
for a serious finding. Add a specialist when risk or project policy warrants it;
preserve agreed coverage. Join required results, including failures.

Adjudicate findings before edits. Retain IDs, impact, evidence and reasons for
actionable/advisory/rejected dispositions. Ask for new evidence before reopening
an unchanged rejected finding. Never suppress a demonstrated serious issue just
because it is outside the original diff; outside the scope fence it becomes
[found work](../../references/loop.md#found-work).

Append each adjudicated round to the review ledger and run the
[review gate](../../references/review.md#review-ledger-and-gate) (`aw-arbiter`)
before any repair or further round. Its verdict binds: repair only the IDs it
lists, answer advisories in the ledger, stop, replan or ask as it says. When
the verdict sets `rereview`, review the changed region, affected integration paths and prior
actionable findings. Do not restart an unrelated full audit. Broaden when contracts
or risk changed. Missing output is not clean. Do not weaken acceptance to end the loop.

For final verification, check required reviews still cover the current snapshot,
all acceptance criteria are satisfied, and required checks passed. Record actual
command results in the progress note. Disclose unverified environments. Complete
only when the evidence supports acceptance; otherwise continue investigation or
repair. For UI changes perform [browser/design QA](../../references/review.md#browser-and-design-qa).
Keep a result per required state. Send verified discrepancies through the
existing review gate. Route missing evidence to a capable verifier within
scope before asking the operator for anything. Only a change of intent or
an exception needs a design decision.

When PR delivery is authorized, follow [delivery policy](../../references/delivery.md): wait for
expected remote reviews, inspect all incoming findings and checks on the latest
head, append each remote round to the same ledger and gate (stage `remote`), repair
only the IDs its verdict lists in their original bullet, and update/recheck the same
PR. PR creation, green CI alone and an empty inbox are not completion.
