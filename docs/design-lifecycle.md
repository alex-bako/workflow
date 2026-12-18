# Design a feature with one operator

Start with `aw-feature`. It keeps one conversation from the PRD to the
delivery plan. Call a design skill directly when you only need one part.
The operator chooses the experience. The agent brings evidence, alternatives
and a recommendation, then records exactly what was decided.

## Pick the shortest useful path

| Request | Where to start | When to stop |
| --- | --- | --- |
| New app or a redesign | Establish the brief and compare directions using the same real task | At each material choice the operator has yet to make |
| Existing app, new flow | Read accepted design rules and trace a comparable shipped journey | Reuse settled choices. Ask about new behavior or exceptions |
| Small UI change | Check the component, affected states and shared consumers | Reuse the approved revision if intent is unchanged |
| Backend only | Continue with architecture and specification | Skip design work |

Use the app's existing documents. A brief, decision and review can share one
feature file. Save a separate system reference only for reusable rules. Never
require a personal skills installation, a preferred editor or a second backlog.

## What each stage produces

| Stage | Owner | Evidence needed to move on |
| --- | --- | --- |
| Discovery | `aw-design-discover` | Representative task, context, constraints, success signal and open preferences |
| Research | `aw-design-research` | Observations tied to sources, limits, recommendation and competing choice |
| Direction | `aw-design-direction` | Comparable studies and the operator's selected revision or explicit deferral |
| System | `aw-design-system` | Token sources, modes, component variants, accessibility behavior and approved gaps |
| Information architecture | `aw-design` | Entry, destinations, permissions, outcomes and recovery mapped to requirements |
| Wireframes | `aw-design` | Structure and key actions shown with realistic labels where layout is uncertain |
| Detailed design | `aw-design` | Screen states, variants, responsive rules, component mapping and interactions |
| Prototype | `aw-prototype` | Isolated preview, fixture, replay, observed behavior and named limitations |
| Critique | `aw-design-review` | Independent findings, advisories, evidence, coverage gaps and corrections |
| Approval | Operator | Decision scope, pinned artifacts, state IDs, exceptions and open decisions |
| Implementation QA | `aw-qa` and `aw-review` | Independent reference and actual captures, source checks, observed interactions and acceptance evidence |

A choice of direction, a choice of flow and acceptance of a detailed design
can happen together when the operator has seen all three. Research and
critique cannot supply consent. A design selection grants no permission to
implement, publish or deploy.

## Worked decision

A warehouse clerk wearing gloves needs to resume an interrupted count offline.
The operator has settled the audience and connectivity. Ask about the remaining
tradeoff using two phone studies with the same bin number and count.

- **A, aisle list.** Several bins remain visible. Spotting the wrong location
  is easier, but each row leaves less room for controls.
- **B, one bin.** Large step controls reduce aiming effort. The surrounding
  bins disappear. Recommend B if fast entry at a known location matters most.

These are draft descriptions. Show the studies before requesting a decision.
An unmeasured speed claim belongs under open evidence. If the operator picks
B, record the reason, then show what happens when the device goes offline
between a tap and confirmation. A decision about layout cannot determine
whether unsynced counts overwrite a colleague's work.

For an existing app, use its stepper, typography and status notice in a local
preview. Simulate an interruption with a fixture and replay recovery. Give the
reviewer the selected frame, requirements, fixture and preview steps. A lost
count is a defect. A preference for rounder controls is advisory. Missing
device evidence stays unverified.

Use the [portable handoff](../plugins/agentic-workflow/references/handoff.md)
for OpenPencil, exported boards or local previews. Another client should be
able to open the selected state and reproduce the journey without access to
the original chat.

## Assessing maturity

**Supported** means guidance exists. **Established** requires a defined
input, procedure, decision owner, output and completion check. **Well covered**
also requires repeated cross-client trials with realistic negative cases and
clean controls. **Proven** requires evidence from a real project over time.
Track maturity by capability. A text-only exercise cannot establish that an
agent can render a good screen or preserve a native interaction.

The [Harbor scenarios](../plugins/agentic-workflow/evals/harbor/README.md#design-lifecycle-checks)
exercise app reuse (E24), headless recovery (E25), comparing supplied studies
(E30) and critique of a recorded trace (E31–E32). The next validation needs
an operator choosing between rendered studies, a provider switch with a pinned
board, and a live app with deliberate token, layout, focus and motion drift.
Keep the original design reference independent of candidate screenshots.

### First design pilot, 2026-12-18

One attempt per case with Codex 0.178.0 (`gpt-6.1-sol`) and Claude Code
2.1.352 (`claude-opus-5-5`). The isolated images had the clients and verifier
preinstalled. All five reference solutions passed and all five empty runs
failed as expected.

| Evaluation | Codex | Claude Code |
| --- | --- | --- |
| Original five cases | 3/5 | 3/5 |
| Same outputs after correcting the grader | 5/5 | 4/5 |
| Fresh E30 only, with clarified research instructions | 1/1 | 1/1 |

Both clients passed system reuse, headless recovery and the clean checkout
trace. Both found the lost address and incorrect focus target. The original
grader rejected quoted requirements after their IDs and assumed exactly two
source entries. The corrected checks accept quoted IDs and multiple
observations per file while requiring each citation to resolve.

Claude's first study combined two filenames in one path and described three
bins per row. The path failed the corrected check. Human inspection caught
the row error. In the follow-up, both clients cited files separately,
described the rows correctly and left selection open. Both controls behaved
as expected. Keep this follow-up separate from the first five cases.

The subsequent [0.12.0 benchmark](2026-12-18-lifecycle-benchmark.md)
repeated the design tasks and added rendered Chromium evidence for clean
and faulty screens. The results cover those fixtures. Visual quality on
larger apps and native devices still needs separate evaluation.
