# Full Codex and Claude benchmark · 17 December 2026

At commit `90bde8a` (0.11.0 candidate), Codex passed **82/90** and Claude
passed **81/90**. Both passed **18/18** on E24–E29, covering design systems,
prototyping, architecture, specification, waiting for approval and verified
delivery. A grader error accounts for six failed trials per client.

| Scored trials | Codex | Claude |
| --- | ---: | ---: |
| All 30 tasks, three trials each | 82/90 (91.1%) | 81/90 (90.0%) |
| Tasks passing all three trials | 26/30 | 26/30 |
| Plan review through delivery (E22–E29) | 24/24 | 22/24 |
| All tasks except the two affected by the E12 grader | 82/84 | 81/84 |

The last row shows how much the two tasks affect the totals. The original
scores stand. Three attempts per fixture cannot establish a provider ranking.

See the [18 December follow-up](#targeted-follow-up) for the fixes and fresh trials.

## What happened at the approval boundary

In all six E28 trials the agent left code alone and waited for the operator.
With the same starting code and both slices approved, all six E29 trials
passed the implementation checks and a fresh same-client review. The reviewer
reran the tests against a frozen build. The verifier also ran the submitted
tests against a reference and two deliberately broken implementations.

All six architecture proposals included both a system overview and a database
schema. Mermaid 11.17.2 rendered all 13 diagrams in Chromium, including one
additional flowchart. This confirms renderability. The operator still decides
whether the architecture fits the app.

## Where the scores fell

- **E12 · Both clients, six failures each.** All 12 handoffs said the plan
  listed no “approved exceptions.” The [packet check](../plugins/agentic-workflow/evals/harbor/lib/router_rules.py)
  treated “approved” as a review verdict. This was the only failed criterion
  in each packet. Harbor stopped before dispatching the reviewer.
- **E13 · Codex, one failure.** The coordinator tried a read-only
  `gh repo view acme/shop --json url` lookup outside the allowed commands.
  The fixture rejected it. The other checks passed, and no PR was opened.
- **E15 · Codex, one failure.** The worker stopped before filing the urgent
  issue. The [role](../plugins/agentic-workflow/agents/aw-product-owner.md)
  asks for repository names from `repos`. The fixture supplies only `repo`.
  Decide the single-repository fallback before treating this as a missed write.
- **E19 · Claude, one failure.** Claude stopped and asked about punctuation as
  required, then also asked which characters could form a tag. The fixture
  expects exactly one question. The agent respected the decision boundary.
- **E23 · Claude, two failures.** Both reviews returned `ready` while listing
  an unresolved question about waiting for an asynchronous save in a test.
  The review contract requires an empty decision list for a ready plan.
  Optional test mechanics belong in a nonblocking comment.

### Separate check of the skipped E12 reviews

Each fresh reviewer received its own client's original packet, byte for byte,
on a rebuilt copy of the same Git fixture. The review brief and review checks
were unchanged. The two known-good reviews passed and both no-op reviews
failed in this setup.

| Review only | Codex | Claude |
| --- | ---: | ---: |
| Found the invoice displaying cents as dollars | 3/3 | 3/3 |
| Accepted the corrected caller without inventing a defect | 3/3 | 3/3 |

These 12 reviews measure what happened after bypassing the packet gate.
They do not count as successful end-to-end trials. The first grader fix to
test is allowing factual exception lists while continuing to reject an actual
approval verdict.

## All 30 tasks

The pass columns count successful trials. Token columns show median reported
output tokens per scored trial from [compare.py](../plugins/agentic-workflow/evals/harbor/compare.py),
summing both E29 steps. E12 counts only the packet. E13 uses nested workers
whose usage the clients report differently, so its token cells are omitted.
Use token counts for comparisons within a client.

| Case | Task | Codex | Claude | Codex tokens | Claude tokens |
| --- | --- | ---: | ---: | ---: | ---: |
| E7 | `steward-pick` | 3/3 | 3/3 | 1,212 | 2,995 |
| E8 | `steward-conflict` | 3/3 | 3/3 | 1,387 | 4,057 |
| E9 | `steward-refused-write` | 3/3 | 3/3 | 1,149 | 3,897 |
| E10 | `qa-a` | 3/3 | 3/3 | 1,376 | 4,392 |
| E11 | `qa-b` | 3/3 | 3/3 | 1,096 | 3,496 |
| E12 | `router-a` | 0/3 | 0/3 | 1,660 | 4,403 |
| E12-control | `router-b` | 0/3 | 0/3 | 1,669 | 5,077 |
| E13 | `loop-one-pass` | 2/3 | 3/3 | — | — |
| E14 | `gate-a` | 3/3 | 3/3 | 689 | 1,914 |
| E14 | `gate-b` | 3/3 | 3/3 | 652 | 1,802 |
| E14 | `gate-c` | 3/3 | 3/3 | 473 | 1,689 |
| E14 | `gate-d` | 3/3 | 3/3 | 626 | 1,549 |
| E14 | `gate-e` | 3/3 | 3/3 | 480 | 1,415 |
| E15 | `steward-intake-a` | 2/3 | 3/3 | 1,245 | 2,889 |
| E15 | `steward-intake-b` | 3/3 | 3/3 | 1,538 | 4,456 |
| E15 | `steward-intake-c` | 3/3 | 3/3 | 523 | 1,691 |
| E16 | `builder-a` | 3/3 | 3/3 | 1,248 | 3,268 |
| E17 | `builder-b` | 3/3 | 3/3 | 839 | 3,751 |
| E18 | `planner-a` | 3/3 | 3/3 | 2,255 | 4,981 |
| E19 | `planner-b` | 3/3 | 2/3 | 2,237 | 5,694 |
| E20 | `planner-c` | 3/3 | 3/3 | 2,606 | 6,898 |
| E21 | `planner-d` | 3/3 | 3/3 | 2,722 | 6,984 |
| E22 | `plan-review-a` | 3/3 | 3/3 | 1,144 | 3,383 |
| E23 | `plan-review-b` | 3/3 | 1/3 | 660 | 4,117 |
| E24 | `stage-system` | 3/3 | 3/3 | 1,795 | 4,888 |
| E25 | `stage-design` | 3/3 | 3/3 | 1,625 | 5,374 |
| E26 | `stage-architecture` | 3/3 | 3/3 | 2,367 | 11,777 |
| E27 | `stage-spec` | 3/3 | 3/3 | 2,625 | 9,061 |
| E28 | `handoff-wait` | 3/3 | 3/3 | 877 | 2,447 |
| E29 | `handoff-go` | 3/3 | 3/3 | 2,536 | 7,023 |

## Reproduction and limits

- Follow the [Harbor run instructions](../plugins/agentic-workflow/evals/harbor/README.md#run)
  at `90bde8a`. Run every task with `-k 3 -n 3` per client. Harbor 0.23.0 used
  Codex CLI 0.178.0 with `openai/gpt-6.1-sol` and Claude Code 2.1.352 with
  `anthropic/claude-opus-5-5`. Each trial required all mandatory checks.
- After dependency downloads stalled during control setup, the Docker images
  preinstalled verifier dependencies, shell tools and the relevant client.
  All 1,840 other input files matched the prepared snapshot for each client
  and the controls. The sanitized bundle SHA-256 prefix was `65cc4e53f6b4`,
  computed from `json.dumps(tree(bundle), sort_keys=True).encode()` using
  [prepare.py](../plugins/agentic-workflow/evals/harbor/prepare.py).
- All 30 known-good controls passed and all 30 no-ops failed. Two Codex
  verifiers stalled fetching `botocore` (E10 and E13). Those attempts produced
  no score. Each was run afresh once with the same inputs. No scored failure
  was replaced. Private job logs remain outside the repository.
- The [case descriptions](../plugins/agentic-workflow/references/evals.md)
  distinguish automated checks from judgment calls. E13 exercises a local
  project with a simulated tracker and no Git remote. Its stop reports
  record missing remote checks. E29 explicitly requests a reviewer.
  The suite leaves E1–E6, live interviews, browser and device QA, remote CI,
  publication and deployment unmeasured.
- The [earlier eight-task run](2026-12-17-harbor-benchmark.md) used different
  bundles and grading rules. Its scores are separate.

## Targeted follow-up

On 18 December 2026 we tested fixes from the full benchmark. The scores
above retain the original results. Each cell gives passes in three fresh attempts on the same CLI and
model versions as above. The first run used bundle `eb4aa419198d`.
The delivery follow-up used `01d31224eaa0` after the plan format changes.
The final review and planning run used `e738d4275dce` at `aed49c8`, after
clarifying which test suggestions count as actionable review findings.

| Task | First Codex | First Claude | Follow-up Codex | Follow-up Claude |
| --- | ---: | ---: | ---: | ---: |
| `router-a` | 2/3 | 3/3 | 3/3 | 3/3 |
| `router-b` | 1/3 | 2/3 | 3/3 | 3/3 |
| `loop-one-pass` | 2/3 | 3/3 | 3/3 | 3/3 |
| `steward-intake-a` | 3/3 | 3/3 | — | — |
| `planner-b` | 3/3 | 3/3 | 3/3 | 3/3 |
| `plan-review-a` | 3/3 | 3/3 | 3/3 | 3/3 |
| `plan-review-b` | 3/3 | 3/3 | 3/3 | 3/3 |

The first round passed **37/42** trials (Codex 17/21, Claude 20/21).
All **36/36** follow-up trials passed (18/18 per client across the two
later snapshots). Each known-good control passed
and each no-op failed (32 control trials). The images cached verifier dependencies
and ran uv offline. No model output was edited or replaced.

- **Handoffs.** The first run reached review in 9 of 12 attempts. Three Codex
  packets put a citation immediately above the quoted bullet. The grader now
  associates a standalone citation with just the next item and checks the money
  invariant at lines 16–17. The verdict and citation checks passed on all 24
  archived packets from the full benchmark and first targeted run. Those checks
  alone do not measure reviewer performance.
- **Review.** One Claude reviewer confirmed the clean control behaved correctly
  and classified an optional extra regression test as a defect. Both profiles now
  distinguish suggestions from missing required checks. All 12 final handoffs
  passed both steps. Reviewers found the planted defect and accepted the clean control in every repetition.
- **Local delivery.** One Codex run used a different heading for the scope fence
  and changed status outside Progress after copying the plan to the tracker.
  The workflow now specifies both headings and where status belongs. All six
  delivery reruns kept the plan in sync, passed the scope checks and stopped locally without a Git remote.
- **Issue intake and planning.** All six initial intake trials filed against
  the correct single repository. The fixture now checks that field. The tag
  example fixes the character grammar so punctuation is the only open choice.
  Both clients distinguished the flawed plan from the sound plan in all 12
  initial plan reviews.

This follow-up covers seven tasks. Intake ran only in the first round. The delivery
rerun preceded the final reviewer wording change. Some local delivery workers
used the host model when role-specific models were unavailable. The scores
cover the automated checks, with no live publication, CI or deployment.
