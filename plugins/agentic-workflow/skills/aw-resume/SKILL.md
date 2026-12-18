---
name: aw-resume
description: Coordinate or resume approved work from plans and actual code, owning implementation, independent verification and recovery without scripted phase gates.
---

# Coordinate delivery

Read [the shared contract](../../references/workflow.md). Work directly in the host;
no Python scripts, graph run, JSON evidence or special setup is required.

1. Locate the requested plan and its Progress section or existing handoff. Inspect
   repository/worktree, code changes and dependencies. Reuse accepted product/domain
   decisions. Keep existing requirement and decision IDs. List unsettled
   decisions separately from the work they hold. A blocked downstream step
   does not reopen its approved requirements. Do not invent IDs to label it.
   For a partially planned feature use the
   [execution graph](../../references/planning.md#execution-graph) to locate
   the first unmet condition in scope. Start a brief progress note if absent;
   do not restart feature discovery.
   A planning-only request stays planning-only until implementation is authorized.
   For a goal record which slices it covers, its stop condition, required evidence
   and publication limits. If enabled, bind the [optional completion check](../../references/workflow.md#optional-completion-check)
   for that scope. Work through dependency-ready slices within that scope.
2. [Reconcile accepted sources](../../references/handoff.md#before-building-or-resuming)
   against the selected plan. Check [project quality rules](../../references/quality.md)
   even when resuming directly from a card. Reconcile files, checks, agents and PR status. Preserve
   unrelated changes. Invalidate stale evidence; never reset code to match a note.
   Resolve pending operation IDs before retrying so resumption does not duplicate
   commits, PRs or other mutations. A note does not restore running processes.
3. For an authorized multi-slice goal follow
   [autonomous delivery](../../references/workflow.md#operator-decisions-and-autonomous-delivery).
   If a slice lacks a detailed plan, use [aw-plan](../aw-plan/SKILL.md) yourself.
   The coordinator checks the plan against approved decisions. Build, run the
   checks, obtain independent QA and review, repair and prove each acceptance
   example. Record the result before advancing. Repeat through the agreed goal,
   then verify the integrated journey and report coverage by story and slice.
   Choose the next useful action: implement, investigate, delegate a focused task,
   review, exercise the application or repair a demonstrated defect. Use `aw-execute`
   and `aw-review` as needed, not as a compulsory sequence. Keep routine decisions
   and orchestration local; when separation or expertise helps, dispatch the `aw-*`
   role profiles by the [dispatch contract](../../references/subagents.md#dispatch-contract).
4. Own recovery. For repeated failure inspect new evidence and change strategy,
   narrow the problem, reproduce it, or reassign work. Adjudicate reviewer disputes
   against accepted behavior. There is no repair-attempt ceiling or permission
   request to continue fixing, except that the [review gate](../../references/review.md#review-ledger-and-gate)
   bounds review rounds. Do not rerun an unchanged failed approach. Run heavy
   checks one at a time and never sleep to wait ([checks and waiting](../../references/workflow.md#checks-and-waiting)).
   Temporary provider limits need a resumable note and a supported wait, not a product question.
5. Continue within existing authority. Ask the user only for a material product
   choice, additional authority, or access you cannot obtain. Do not weaken acceptance
   or review requirements to claim completion. In an unattended run over several cards
   a question only the user can answer parks its card: record the question with a
   recommendation in Progress, continue with the next card that does not depend on it,
   and ask all parked questions together in the final report. Update progress at meaningful
   handoffs: what changed, evidence, unresolved findings and the next action.
6. Finish when the actual final version satisfies acceptance, required checks and
   independent review. For UI work include browser/design QA as described in
   [review guidance](../../references/review.md). Disclose unavailable verification.
   Follow [delivery policy](../../references/delivery.md) for authorized publication
   and incoming reviews; creating a PR alone is not verified delivery.

For a state file of the removed graph helper, read it directly and preserve findings,
authority, pending IDs and evidence in the progress note; mark which handoff is
current. Keep the old records intact. Neither resumption nor completion authorizes merge/deploy.
