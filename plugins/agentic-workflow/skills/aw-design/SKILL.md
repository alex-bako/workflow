---
name: aw-design
description: Design screens and flows from a PRD, prototype unresolved interactions with the app's components, or reconcile existing boards with the app. Produce a portable, versioned design handoff for specification and verification.
---

# Design and prototype

Read the [shared contract](../../references/workflow.md) and
[design handoff](../../references/handoff.md). Use the PRD's journeys and
domain rules. Skip this stage for work without a visible change.

1. Inspect the shipped journey and supplied boards. Identify approved sources
   and revisions separately from drafts. If direction is open, follow the
   [design stages](../aw-feature/SKILL.md) within the request. Reuse the
   [app system](../aw-design-system/SKILL.md). Keep a focused change local to
   the affected states and shared components.
2. **Flow.** Map each affected PRD journey to entry, navigation, permissions,
   actions, outcomes, cancel/back, errors and recovery. Identify what persists
   across interruptions. Link states to requirements. A screen list alone
   cannot reveal an unreachable recovery path. For uncertain structure show
   annotated wireframes with real labels and navigation. For branching flows
   mark what opens each destination, what users can go back to and where
   drafts live. Walk the shortest path and a wrong turn from entry to exit.
   Remove dead ends or record the pending product decision. Confirm material
   changes to the flow before polishing it. Reopen the PRD for changed behavior.
3. **Detailed design.** Create or update the actual frames or preview. Show
   the hierarchy, content, responsive rules, component variants, token roles
   and interaction feedback. Use representative data including long text.
   Capture [state rows](../../references/handoff.md#state-rows) for distinct
   empty, pending, success, failure and recovery experiences. Include permissions,
   offline and platform variants where different. Reference shared states once.
   For each resizable region specify what wraps, grows, scrolls or disappears
   and which action must remain reachable. Inspect an intermediate size
   whenever endpoints leave the transition uncertain.
4. **Try the journey.** Use [aw-prototype](../aw-prototype/SKILL.md) for a
   prototype request or a question about behavior. Stay in documents under
   documents-only scope. If rendering is unavailable give an annotated flow,
   mark visual and interaction gaps unverified and name the missing capability.
5. **Critique.** Before requesting approval of a new design, dispatch a fresh
   reviewer with [aw-design-review](../aw-design-review/SKILL.md) and its
   scoped inputs. Recheck corrections. When independent review is unavailable
   or out of scope, disclose the gap. A standalone prototype request ends
   with the prototype and its evidence. For an opted-in design workflow,
   record [state and critique evidence](../../references/completion.md).
6. **Selection.** Show the candidate, review results and open decisions.
   [Grill](../../references/grilling.md) only on material choices. Record the
   selected states, scoped exceptions, discarded alternatives and authority.
   Distinguish an approved state from a proposed revision. Keep the prior
   approval intact until a replacement is explicitly accepted. List the
   changed states and ask only about the unresolved differences.
   Pin the selected artifacts with an immutable revision or verified hashes
   stored separately. An export, a clean critique or approval of a direction
   cannot approve unseen states. Keep unselected work in draft.
7. For [handoff](../../references/handoff.md#before-building-or-resuming)
   link the app-local sources, state IDs, fixture, replay steps, verification
   limits and open questions to architecture and specification. Apply the
   [handoff check](../../references/handoff.md#switching-clients) when
   passing work to another client. Continue
   independent work while affected choices remain open.
