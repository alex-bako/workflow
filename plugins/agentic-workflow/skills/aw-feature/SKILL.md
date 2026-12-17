---
name: aw-feature
description: Plan a feature or app with one operator. Grill for a PRD, reuse or design the UI, plan architecture, refine a specification and user stories, then write milestones with PR-sized vertical slices. Hand approved work to aw-resume when authorized.
---

# Feature planning journey

Read the [shared contract](../../references/workflow.md),
[planning guidance](../../references/planning.md) and [grilling](../../references/grilling.md).
One coordinator combines Product Engineer and Senior Staff Engineer judgment.
Carry one conversation across stages. Read the linked skill for the current
stage yourself. Reuse accepted inputs and existing IDs, paths and completed work.
Resume from Progress and the actual documents. No graph, Git or Python is required.

1. **Interview and PRD.** Use [aw-discover](../aw-discover/SKILL.md) with
   [aw-domain](../aw-domain/SKILL.md) as terms and rules emerge. Inspect scoped
   evidence first. Ask the operator about real outcomes, challenge assumptions,
   recommend choices with tradeoffs and wait for answers. Write the draft as you
   go. Confirm scope and success before treating them as accepted.
2. **Design.** For visible changes use [aw-design-system](../aw-design-system/SKILL.md)
   to reuse or define the app's foundations and [aw-design](../aw-design/SKILL.md)
   to design the journey, prototype uncertain interactions within scope and
   capture the selected states. Preserve existing approval by revision. Skip
   this for non-visual work. Resolve feasibility risks as they emerge.
3. **Architecture and specification.** Use [aw-architecture](../aw-architecture/SKILL.md)
   to show the system diagram, database schema and failure paths. Recommend
   options for the operator to decide. Use [aw-spec](../aw-spec/SKILL.md)
   to turn classified requirements into stories, examples and checks. Revisit
   only decisions the design or technical evidence changes.
4. **Milestones and tasks.** Use [aw-roadmap](../aw-roadmap/SKILL.md) to write
   the roadmap and milestone documents with PR-sized vertical slices, their
   dependencies, `Decisions:` and `Open decisions:`. Check
   [coverage](../../references/handoff.md#coverage-check) and review the slicing
   with the operator in one round. Before final approval for unattended delivery,
   run the [fresh-eyes check](../../references/grilling.md#fresh-eyes-check)
   on the proposed bundle. Bring back only material unresolved choices. Disclose
   a skipped or unavailable check. The user can confirm related choices together.
   Never assume acceptance of a draft or ask again for an approval already given.
5. **Handoff.** Show the proposed PRD, design, architecture and schema,
   specification, stories and slices by path and revision. Identify remaining
   decisions, the first ready slice and verification criteria. Apply the
   [operator's instructions](../../references/workflow.md#operator-decisions-and-autonomous-delivery).
   End planning here. If delivery is already authorized for the approved scope,
   hand it to [aw-resume](../aw-resume/SKILL.md) in this conversation. Otherwise
   stop before implementation and offer a concrete goal.

While waiting, keep the current stage, decisions and sources, assumptions, open
questions and next action in Progress. Draft independent sections as useful.
Planning is complete when the bundle is coherent, material decisions are settled
and the operator confirms the shared understanding.
