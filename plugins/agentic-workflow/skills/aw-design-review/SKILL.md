---
name: aw-design-review
description: Critique a proposed design before approval against the PRD, app design system, flows and prototype evidence. Identify real gaps, separate subjective suggestions and preserve operator authority.
---

# Independent design critique

Read the [shared contract](../../references/workflow.md) and
[state rows](../../references/handoff.md#state-rows). Review the proposed
revision read-only. For shipped code use [implementation QA](../../references/review.md#browser-and-design-qa).

1. A fresh reviewer receives the task, acceptance IDs, applicable app rules,
   candidate revision, reference states, fixtures and replay steps. Exclude
   the author's reasoning and preferred outcome. If you authored the candidate
   and cannot obtain independent review, label the result a self-check and
   leave independent coverage open.
2. Attempt the goal from the actual entry point. Follow success, cancellation,
   failure and recovery. Check permissions, back navigation and retained work.
   Inspect hierarchy, language, contrast, text scaling, reachability, keyboard
   and focus, supported widths, motion and component reuse where evidence
   permits. Check feasibility against platform and app constraints.
3. For each actionable issue give the state, requirement or invariant, expected
   and observed result, reproducible evidence, impact and smallest correction.
   A blocked task is a blocker. A substantial obstacle with a workaround is
   major. A smaller demonstrated mismatch is minor. Keep taste and optional
   improvements advisory. Missing evidence is unverified. Do not invent a
   defect, an approval or a pass.
4. Return findings, advisories, coverage gaps and checked states separately.
   A clean review requires the relevant checks to have run. The coordinator
   fixes verified discrepancies within scope and rechecks affected states.
   Reopen a closed finding only with new evidence. If a fix changes intent,
   [ask the operator](../../references/grilling.md) and review the revised
   artifact. The reviewer never chooses the direction or approves delivery.
