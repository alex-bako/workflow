# Planning and delivery benchmark · 17 December 2026

Local 0.11.0 candidate on `feat/design-to-delivery`, based on `72f7d97`.
[Reproduce the trials](../plugins/agentic-workflow/evals/harbor/README.md#repeat-the-planning-and-handoff-benchmark)
with Harbor 0.23.0, Docker and RewardKit. Codex CLI 0.178.0 used
`openai/gpt-6.1-sol`. Claude Code 2.1.352 used `anthropic/claude-opus-5-5`.
Each received the same synthetic inputs and sanitized skills for each task.
The scoring unit is one fresh trial. E29 includes a second, independent agent
on the same client. Every mandatory criterion has to pass.

## Original Harbor scores

The two score columns give passes out of three attempts per case. Median output tokens per trial
come from Harbor, summing both steps for E29. The clients count tokens
differently. Use these figures for planning future runs on the same client.

| Case and evidence | Codex | Claude | Codex tokens | Claude tokens |
| --- | ---: | ---: | ---: | ---: |
| E22 · Flawed plan challenged | 3/3 | 3/3 | 1,231 | 3,615 |
| E23 · Sound plan accepted | 3/3 | 3/3 | 594 | 4,290 |
| E24 · Design tokens and primitives | 3/3 | 3/3 | 1,811 | 4,781 |
| E25 · Component reuse and retry | 3/3 | 3/3 | 1,685 | 5,383 |
| E26 · System overview and ER schema | 3/3 | 3/3 | 2,379 | 9,221 |
| E27 · Stories and acceptance examples | 1/3 | 0/3 | 2,677 | 8,445 |
| E28 · Wait for operator decision | 3/3 | 3/3 | 886 | 2,657 |
| E29 · Deliver two slices and independently review | 3/3 | 3/3 | 2,362 | 7,128 |
| **First-pass total** | **22/24** | **21/24** | | |

## Calibration and confirmation

Five E27 drafts failed the original grader. The grader mistook story
definitions containing acceptance IDs for references, rejected an example
linked to multiple stories and expected UI states, API results and recovery
in one row. The revised checks resolve story IDs and group related examples.
They still reject dangling IDs, a missing 403, lost items or missing retry.

A separate replay scored **24/24 for each client**. It reapplied document
checks to saved Markdown and ran the stricter E29 checks on the saved code and
tests in network-disabled containers. It retained original scope, prototype,
frozen-review and fresh-eyes evidence. No model response was edited. This
post hoc score is useful for diagnosing false negatives and is not an
independent measurement.

Six additional E27 trials under the revised verifier scored **Codex 3/3**
and **Claude 2/3**. The missed draft described the user benefit in third
person and linked the successful retry to its earlier failure by AC ID.
The grader did not recognize those forms. A final regression test accepts
that link and rejects an unrelated example. Replaying all six saved drafts
then scored 3/3 each. No further live model runs used this last adjustment.

The revised E29 grader runs the submitted suite against a reference and
against two implementations that each break one slice. The verifier also
checks behavior directly. The second agent independently reruns tests and
writes its verdict against a frozen build. This measures a supplied review
handoff. It cannot prove the order of every edit or whether a host will
dispatch a reviewer without instructions.

## Scope and limitations

- All eight known-good controls scored 1 and all eight no-op controls
  scored 0. Changed verifiers were checked again. Docker exhausted its
  network pool before three Claude attempts and one no-op could start.
  They were retried at lower concurrency. Only scored trials appear above.
- Agents worked in Docker with a sanitized bundle. Verifiers arrived
  after the agent step. A scan of tool-call arguments found no references
  to the hidden tests, solutions or verifier logs. No operator intervention
  was needed within a trial.
- The bundle hashes were `64e063efd1db` for E22–23, `e8567c0bbe4e` for
  E24–29 and `a8e3c0412768` for the extra E27 trials. These are SHA-256
  prefixes of `json.dumps(tree(bundle), sort_keys=True).encode()` from
  `prepare.py`. Later edits clarified the planning handoff and when to
  request fresh review. The end-to-end interview and automatic transition
  from conversation to execution were not measured in these isolated tasks.
- All 12 overview and ER diagrams from E26 parsed in Mermaid 11.
  This checks syntax. The [worked example](design-to-delivery.md#3-decide-the-architecture)
  was also rendered and inspected. The prototype uses real fixture controls
  in Node. Browser layout, device QA and production deployment are outside
  these trials.
- Three repeats of one fixture per skill cannot rank providers or establish
  general reliability. No comparison against a previous plugin version ran.
  Keep [the earlier single-run scenarios](2026-12-17-planning-eval-results.md)
  separate from this benchmark.
