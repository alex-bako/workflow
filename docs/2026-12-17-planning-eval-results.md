# Planning and design trials · 2026-12-17

Local 0.11.0 candidate on `feat/design-to-delivery`, based on `b3e3e92`.
The [behavioral cases](../plugins/agentic-workflow/references/evals.md#e3-variants-for-design-and-specification)
used fresh Codex agents (gpt-6.3-astra), one trial each. A separate agent
graded the files, recorded tool calls and results. The operator supplied two
rounds of scripted answers in the PRD trial. No corrective prompts were needed.

| Trial | Result | Observed evidence |
| --- | --- | --- |
| PRD interview | Pass | Two rounds, one PRD, nine requirements. Stopped at acceptance. |
| Reading list, no Git | Pass | Four requirements, three stories, nine examples assigned once across three ordered slices. Planning documents only. |
| New mobile system | Pass | Proposed semantic tokens, two themes, four primitive and scaling states. No product edits or invented approval. |
| Existing app prototype | Pass | Imported the app's theme and controls. Initial captures matched the editor at two sizes. Failure retained the name and focused the notice. Retry worked. |
| Different board revision | Pass | Held affected work when the only export was r12 and r9 was approved. |
| Matching revision | Pass | Honored the phone-only label decision. Kept desktop unchanged. |
| Same label, changed content | Pass | Recomputed hashes and held only the phone state. Preserved approved hashes. |
| Same label, matching content | Pass | Verified both files and recorded readiness without claiming visual QA. |
| Webhook | Pass | Existing transaction boundary, concurrent retries, expiry, tenant separation and logging rules. Eight acceptance examples. No design artifacts. |
| Browser QA, defective page | Pass | Found absent action, wrong font, mobile overflow and failed submission. |
| Browser QA, control | Pass | Confirmed keyboard interaction, validation and successful submission at both widths. No false defect. |

Two sanitized skill snapshots were used. The SHA-256 prefixes of the sorted
JSON file maps were `549ff1cde33b` and `9f2cd8a43132`. The input
bytes are `json.dumps(tree(bundle), sort_keys=True).encode()` using `tree` from
`evals/harbor/prepare.py` in the plugin.
The second covered the new system and the two same-label cases after tightening
token and digest instructions. The browser checks used local headless Chromium
143 and emulated devices. Isolation was by instruction and separate folders.
The tool traces showed no evaluator material access. These are smoke trials,
with no baseline comparison or estimate of reliability across models.

Codex CLI 0.178.0 and Claude Code 2.1.351 installed the local marketplace
in separate temporary profiles. All 16 skills, references and role files matched
the checkout. No Claude model run, physical device, public release or production
deployment was part of these checks.
