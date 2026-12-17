---
name: aw-design
description: Design screens and flows from a PRD, prototype unresolved interactions with the app's components, or reconcile existing boards with the app. Produce a portable, versioned design handoff for specification and verification.
---

# Design and prototype

Read the [shared contract](../../references/workflow.md) and
[design handoff](../../references/handoff.md). Use the PRD's journeys and
domain rules. Skip this stage for work without a visible change.

1. Inspect the current journey and reuse the app's system through
   [aw-design-system](../aw-design-system/SKILL.md). Start from supplied boards or
   prototypes when available. Resolve which artifact, revision and states the
   operator chose. Importing or exporting a board confers no approval.
2. List the decisions a user must experience to answer. For each, choose the
   cheapest useful demonstration. Prefer the app's component explorer, a native
   preview, or an isolated local example using its real primitives and fixtures.
   A board or annotated wireflow works for layout. For timing, gestures, keyboard
   or state transitions exercise a runnable interaction. Offer a recommendation
   and show alternatives only for a real tradeoff.
3. For design work actually create or update the relevant frames, preview or
   annotated flow. Under documents-only scope stay in documents. For an authorized
   runnable prototype isolate disposable files from production paths, use fake
   data and avoid live writes. Never promote prototype code, change app behavior,
   install tooling or upload private assets implicitly. If rendering is unavailable
   give the annotated flow, mark the interaction unverified and name the missing
   capability.
4. Walk through a representative task and an important failure or recovery.
   Compare against existing screens and each required platform. Capture the
   [state rows](../../references/handoff.md#state-rows), including approved
   exceptions. Pin the selected artifacts with an immutable revision or verified
   content hashes and keep the pins outside the files they identify.
   [Grill](../../references/grilling.md) on what changed for the user.
   Record the selected revision, alternatives discarded and remaining questions.
   Keep an unselected direction in draft. Reopen the PRD if behavior changed.
5. Hand the linked app-local design, actual prototype access or replay steps,
   verified states and open decisions to `aw-architecture` and `aw-spec` when in
   scope. A visual selection settles only the choices it shows.
