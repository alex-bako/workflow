---
name: aw-architecture
description: Plan the architecture of an app or feature from product requirements, design states and current code. Decide boundaries, data ownership, interfaces, failure handling and rollout before specifying delivery slices.
---

# Architecture planning

Read the [shared contract](../../references/workflow.md). Start from requirement
IDs, domain invariants, applicable designs, existing decisions and real callers.
Surface feasibility constraints early, even while design is in progress.

1. Trace one representative request or action from the entry point to the source
   of truth and back. Identify what exists, what must change, and who owns data,
   state and permissions at each boundary. For a new app explicitly label proposed
   boundaries. A short sequence or diagram is enough.
2. Compare the smallest viable change with a credible alternative where a choice
   matters. Explain the cost, quality target, reversibility and evidence that
   would change the recommendation. Reuse the current architecture when it fits.
   [Grill](../../references/grilling.md) only choices that need operator judgment.
   Record consequential tradeoffs using the project's decision records.
3. Specify the affected contracts and invariants. Follow a failure across the
   boundaries as well as a success. Cover authorization and privacy, state
   transitions, retries, concurrency, offline behavior, migration, compatibility,
   observability, recovery and rollback only where they affect the outcome.
   Tie risks to concrete tests or measurements. For uncertain feasibility propose
   a bounded spike with a question and exit evidence.
4. Write or update the scoped architecture section. Link each decision to the
   requirement, design state or constraint it supports, the affected interface
   and its verification. Separate existing behavior, accepted choices and open
   risks. For a small feature, a paragraph about the reused path, failure and test
   seam can suffice. A project with no UI can proceed straight here from discovery.
5. Reconcile contradictions with the PRD and design. A technical limitation that
   changes the experience returns to the operator. Report the path, decisions,
   assumptions, blockers and implications for `aw-spec`. Defer the file-by-file
   plan to `aw-plan`.
