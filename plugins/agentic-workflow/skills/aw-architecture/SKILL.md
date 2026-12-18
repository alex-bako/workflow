---
name: aw-architecture
description: Plan the architecture of an app or feature from product requirements, design states and current code. Show a system overview and database schema. Recommend boundaries, contracts and tradeoffs for the operator to decide.
---

# Architecture planning

Read the [shared contract](../../references/workflow.md). Start from requirement
IDs, domain invariants, applicable designs, existing decisions and real callers.
Surface feasibility constraints early, even while design is in progress.

1. Trace one representative request or action from the entry point to the source
   of truth and back. Identify what exists, what must change, and who owns data,
   state and permissions at each boundary. For a new app explicitly label proposed
   boundaries. Start the document with the [visual system overview](../../references/architecture.md)
   and a database schema. Update existing views in place.
2. Compare the smallest viable change with a credible alternative where a choice
   matters. Explain the cost, quality target, reversibility and evidence that
   would change the recommendation. Reuse the current architecture when it fits.
   [Grill](../../references/grilling.md) the operator on the proposed architecture
   and schema. Show the diagrams, recommendation and tradeoffs before acceptance.
   Existing approvals count. Record consequential tradeoffs using the project's
   decision records. Technical evidence alone cannot approve a new architecture.
3. Specify the affected contracts and invariants. Follow a failure across the
   boundaries as well as a success. Cover authorization and privacy, state
   transitions, retries, concurrency, offline behavior, migration, compatibility,
   observability, recovery and rollback only where they affect the outcome.
   For changed interfaces or persisted data, map [consumer compatibility and
   migration](../../references/architecture.md#compatibility-and-migration).
   Tie risks to concrete tests or measurements. For uncertain feasibility propose
   a bounded spike with a question and exit evidence.
4. Write or update the scoped architecture section. Link each decision to the
   requirement, design state or constraint it supports, the affected interface
   and its verification. Separate existing behavior, accepted choices and open
   risks. Link unchanged views and describe the delta for a small feature.
   For a project with no persistent state say so and explain state lifetime.
   A project with no UI can proceed straight here from discovery.
5. Reconcile contradictions with the PRD and design. A technical limitation that
   changes the experience returns to the operator. Verify diagrams against each
   other and the sources. Link the overview and schema directly. Report status,
   assumptions, blockers and implications for `aw-spec`. Defer the file-by-file
   plan to `aw-plan`. Before handing off a settled architecture, trace one
   success and one failure against both views. Confirm each changed owner,
   interface and data invariant has an acceptance check. List unresolved
   decisions separately and hold the affected implementation. When enabled,
   record [architecture evidence](../../references/workflow.md#optional-completion-check).
