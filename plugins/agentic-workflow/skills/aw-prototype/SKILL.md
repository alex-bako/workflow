---
name: aw-prototype
description: Build and exercise an isolated interaction prototype to settle a specific UX decision. Reuse app components and fixtures and record reproducible evidence for the design handoff.
---

# Prototype an uncertain interaction

Read the [shared contract](../../references/workflow.md) and
[handoff](../../references/handoff.md). Identify the question, current
direction, state IDs, target input method and a result that distinguishes
the choices. Skip work if existing evidence answers it.

1. Use linked frames for navigation. For focus, gestures, timing or recovery
   use a runnable preview. Prefer the app's component explorer or native
   preview, then a disposable local screen. A headless model can demonstrate
   state transitions only. In documents-only scope supply an annotated
   walkthrough and name what remains unverified.
2. With prototyping authority, use the app's actual tokens, variants and
   import paths. Isolate files from production entry points and builds.
   Use synthetic fixtures, stub side effects, and provide a reset. Keep real
   accounts, analytics, payments, notifications and production writes out.
   Disclose substitutes. Never install tooling or upload assets implicitly.
3. Run the prototype. Replay the primary path and a material failure or
   interruption through recovery, including repeated actions where relevant.
   Observe retained input, focus and feedback. Check the relevant input,
   theme and motion settings on a capable surface. Record missing coverage.
4. Deliver the preview location, start and reset steps, fixture, revision,
   expected and observed behavior by state, evidence and limitations.
   [Ask only about unresolved choices](../../references/grilling.md).
   Return results to the design owner. Prototype files remain disposable
   even when the operator approves the interaction.
