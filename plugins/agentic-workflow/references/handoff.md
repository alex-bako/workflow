# From decision to evidence

The app owns product intent, design rules and implementation. Use its documents,
component catalog, tests and decision records. A small project can use linked
sections of one file. Keep a single source for each decision. Store pointers and
observable expectations where the next person or agent will look.

## Portable design sources

- Match the medium to the question. Use an editable board for layout, the app's
  real components in a story or native preview for interaction, and an app build
  for integration. OpenPencil, a design export, an artifact and a local sketch
  can all supply input. The workflow requires no particular editor or model.
- Preserve the editable original. Pin an immutable revision or a local snapshot
  with a content hash and record its location, page and frame. Supply a portable
  reference image or annotated flow and a reproducible fixture. For animation,
  include a recording or specify trigger, endpoints, duration, easing, interruption
  and reduced motion. A mutable link, tool session or screenshot of the candidate
  alone is insufficient. Keep private assets within the app's permitted storage.
- For OpenPencil, inspect a copy of the `.fig` file. Check pages, modes, variables,
  components and instance overrides. After edits save and reopen the copy, check
  the selected instances and compare exports with the intended states. Flag lost
  bindings or substituted fonts. Keep static references if an editor is missing.
- For token exchange prefer [DTCG format](https://www.designtokens.org/tr/2025.10/format/)
  when supported. Map source variable → semantic alias → code token → component
  variant. Verify resolved values per mode, units, fonts and platform conversions.
  Report unsupported or flattened values. Preserve the app's generator and review
  its diff. Never replace tokens from a screenshot or import an export blindly.

## Design decisions

Record which decision a selection settles. A direction can settle type and
density while leaving navigation open. A wireframe can settle entry and exit
without choosing a palette. Before accepting detailed states show the operator
the revision, task walkthrough, independent critique, remaining uncertainty
and any exceptions. Reuse explicit answers or combine related approvals.

## Switching clients

The sending agent leaves a pointer to the app's decision record, selected
states, pinned source, fixture, replay steps, exceptions and open decisions.
Keep these with the feature. A link into the previous chat can be supplemental.

The receiving agent works from those sources without the author's explanation.

1. Reconstruct the intended outcome and relevant acceptance IDs. Verify the
   selected revision and exception scope using the checks below. Keep drafts
   separate even if their timestamps are newer.
2. Before looking at the candidate, derive the expected result for a
   representative state and one material failure or recovery when present.
   Locate each on the original or its verified export. Replay the fixture
   where permitted. A static export covers only visible details.
3. Record what you could reproduce and the smallest missing input for any
   gap. Distinguish unknown intent from a missing tool. Route the latter to
   a capable verifier within scope. Reuse an existing approval when its
   content and scope match. Hold only work that depends on a discrepancy.

## State rows

Give each material state a stable ID. A row can reference a shared fixture,
source and device matrix. Include the following information without duplicating
the board or spec.

| State | Where and when | Approved source | Expected result | How to verify |
| --- | --- | --- | --- | --- |
| V2 | Save fails, editor, phone 390×844, dark, long title | board r7, Retry frame 41 + system v3 | Existing inline alert and Retry action, draft retained, focus on alert | Force a failed save, compare the frame, inspect focus, retry once |

Cover the supported breakpoints or device classes, input methods, themes and
states whose behavior differs. Include empty, pending, success, failure and
recovery where relevant. Identify layout rules between frames, semantic tokens,
component variants, content, accessibility and interaction details. Name accepted
tolerances when needed. Never assume a desktop frame specifies touch behavior.
Record the status, approval source and scope of each exception, including exactly
which element or behavior differs, why, and which states and revision it covers.
A proposal or a recorded discrepancy is still open until accepted.

## Coverage check

Walk each in-scope requirement through the spec to an observable result and back.
An example link chain is `R2 → US1 → AC3 → V2 + decision D1 → M1/T2 → retry test`.
Use the project's IDs. Omit irrelevant links. During specification stop at a
named check, then assign milestone and slice ownership during roadmap planning.
For each acceptance example name one owning slice and any downstream regression
checks. A single story can span several independently useful slices. Shared
constraints need checks wherever they apply. Every slice must serve an accepted
outcome or a justified prerequisite. Report gaps, dangling references and deferred
scope explicitly. Recheck after a split, scope change or design revision.

## Before building or resuming

Read the selected acceptance lines and follow their links to the current spec,
architecture decisions and, for UI, the actual approved references and app
components. Apply this to direct requests and tracker work alike.

1. Compare IDs, revisions and relevant contents across the plan, card, synced
   sources and acceptance evidence. Recompute any recorded hashes from the
   actual files or check an immutable revision against the selected content.
   A matching label alone cannot clear a changed file. Never regenerate a pin
   from the candidate to resolve a mismatch. Distinguish an explicitly
   superseded reference from an unexplained conflict. Newest file
   date, existing code and a green screenshot test cannot confer approval.
2. Use explicit decisions to reconcile stale copies within write scope. If a
   revision is missing, unapproved, or contradicts another controlling source,
   identify the exact delta, affected states and acceptance IDs. Hold affected
   work, recommend a resolution and ask only what evidence cannot settle.
   Continue independent authorized work. Never silently choose or blend versions.
3. Put the resolved references, expected effects, approved exceptions and checks
   in the plan's acceptance mapping or linked invariants. Include them in builder,
   QA and review briefs. On change, update the owning source with authorization,
   propagate links and invalidate affected plans, captures, tests and reviews.
   Recheck them against the new revision. Preserve unaffected work.

## Proof

Record acceptance ID and state, expected and actual behavior, tested revision,
environment, command or reproduction, evidence path and result. For UI follow
[browser and design QA](review.md#browser-and-design-qa). Keep missing evidence
unverified. A disputed or unresolved difference against an accepted requirement
blocks completion even if review rounds have ended. Only an explicit scoped
decision can change acceptance.
