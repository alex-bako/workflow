---
name: aw-roadmap
description: Turn accepted product scope and domain language into dependency-ordered milestones of vertical tracer-bullet slices.
---

# Roadmap

Read [the shared contract](../../references/workflow.md), accepted PRD/domain
sections, relevant architecture, stories, acceptance examples and design decisions.
Reuse an existing roadmap. For a legacy brief, recover the same information from
the available evidence without forcing a document migration.
Follow the [planning output contract](../../references/planning.md#output-contract)
for the roadmap index and milestone handoff documents.

1. Group user stories into milestones by user-observable outcome. Each tracer
   bullet is one PR-sized task with an independently demonstrable path through
   the layers it needs, including verification. Split a large story by scenario,
   permission, platform or recovery path with a working result at each step. Avoid
   horizontal milestones such as “all tables, then all APIs, then all UI.” A wide
   mechanical change is its own prefactor bullet or an expand, migrate, contract
   sequence ([output contract](../../references/planning.md#output-contract)).
2. For each stable slice ID record its outcome, story and acceptance IDs,
   applicable design states and decisions, requirement/term IDs, dependencies,
   repository ownership, important contracts, acceptance examples and checks,
   exclusions, risks, and the sources to read first. Keep dependency relationships
   explicit and acyclic. Identify the earliest useful executable slice.
3. Resolve decisions that affect several slices before scheduling dependent work.
   [Grill](../../references/grilling.md) the user when the decision needs
   product/domain input; record each card's `Decisions:` and `Open decisions:`.
   Separate exploration spikes from shippable slices and give spikes exit evidence.
4. Distinguish shipped/current behavior from intended behavior. Keep historical
   plans labeled as historical; maintain one current execution index. Update graph
   `depends_on` edges and requirement links if `aw-context` is in use.
5. Check [coverage in both directions](../../references/handoff.md#coverage-check).
   Write/update the product roadmap AND each milestone document (or the project's
   existing combined milestone sections). Link them by stable IDs. Each milestone
   must contain its outcome, entry dependencies, exit gate, scope/non-goals and
   vertical bullet specifications with requirement/domain references, acceptance
   and verification approach. Preserve completed work and current source authority.
6. Run the slicing review with the user as one grilling round: granularity,
   dependency edges, bullets to merge or split. Challenge slicing and dependencies
   with a bounded independent perspective when requested/available. Do not rewrite all accepted scope during every review.

Exit: each milestone has coherent value, slices have testable acceptance, blocked
dependencies are visible, and all in-scope requirements are covered or explicitly
deferred. Produce actual roadmap and milestone file links plus a recommended next
slice. Defer code-level detail to `aw-plan`. Record document links and the next
action in the existing progress note. Planning-only scope stops before implementation;
continue delivery only when already authorized.
