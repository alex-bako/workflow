---
name: aw-spec
description: Refine a PRD, design and architecture into a testable specification. Classify requirements, write stories and acceptance examples, or define the app's quality rules and how to verify them.
---

# Specification and user stories

Read the [shared contract](../../references/workflow.md) and
[handoff](../../references/handoff.md). Reuse the PRD's IDs, user language,
domain rules, design states and architecture decisions. Refine the project's
existing specification in place. Start from any supplied artifacts and mark
missing decisions explicitly.

For shared constraints, follow [project quality rules](../../references/quality.md).
For a quality-only request, audit existing checks, propose only missing rules
and record accepted, measured and open items with their sources. Stop there
without creating stories, modifying tooling or starting delivery.

1. Split ambiguous or compound requirements into observable obligations. Preserve
   original IDs through links. Separate priority and scope from kind. Classify
   behavior, business rules or constraints, and quality targets. A vague target
   needs a measure, conditions and threshold or an open decision. Never invent
   a service level. Resolve disagreements through [grilling](../../references/grilling.md).
2. Write stable user stories for outcomes. Each names a real actor, trigger,
   intent and benefit, grounded in a concrete example. Link one or more
   requirements. Attach shared rules and quality targets to all affected
   stories and checks. Keep implementation chores out of the story list.
3. Give each story numbered acceptance examples in Given/When/Then form or the
   project's equivalent. Include meaningful failure, denial, empty and recovery
   cases. Specify observable results, state changes and side effects that must
   **not** happen. Connect relevant examples to design state IDs, interface
   decisions, fixtures and a test or observation. Distinguish a changed outcome
   from a regression guard that already passes.
4. Walk the examples against the design and architecture. Trace both ways using
   the [coverage check](../../references/handoff.md#coverage-check). Repair gaps
   in the source that owns the decision. Put unknowns in `Open decisions` with
   their affected stories. Label assumptions, deferrals and acceptance honestly.
5. Show the operator one normal journey and the riskiest exception in plain
   language. Record changes in the same spec. Report the actual path, uncovered
   requirements and decisions. For broader planning pass the stories and checks
   to `aw-roadmap` for milestone and PR ownership. Stop here for a spec-only request.
