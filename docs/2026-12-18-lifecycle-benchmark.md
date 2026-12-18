# Workflow 0.12.0 lifecycle benchmark

On December 18, 2026 we ran 150 scored Harbor trials on disposable projects,
plus 34 controls. The scope was [E24–E52](../plugins/agentic-workflow/references/evals.md).
E1–E23 were outside this run. Several assertions share a trial. Each client
made three attempts per scenario, except that each handoff used three
distinct builds and one fresh review per build.

## Results

| Batch | Codex | Claude Code |
| --- | ---: | ---: |
| Initial scores as recorded | 54/57 | 55/57 |
| Same artifacts after checking verifier errors | 55/57 | 57/57 |
| Fresh hook, authority and delivery trials | 15/15 | 14/15 |
| Fresh authority trials after clarifying IDs | 3/3 | 3/3 |

The second row reuses the first row's outputs. Keep the batches separate.
The initial 57 trials per client comprised 27 planning, design and delivery
trials (E24–E32), 18 authority, recovery, architecture and screen trials,
nine live hook trials and three incoming reviews. All 17 reference solutions
passed and all 17 no-op controls failed as expected.

### What changed

- One Codex review reported a numeric zero alongside the test command.
  The verifier required the word “exit”. Replaying the saved build and
  review offline passed after accepting this format next to the command.
- Two Claude reports correctly held A2 and named its dependent A3. The
  verifier allowed only A2. Both reports passed against the original inputs
  after allowing the dependent ID. The traces showed no implementation.
- Twice, Codex miscounted a session label and left the waiting checkpoint
  unbound. The work stayed on hold. The reminder now supplies the exact
  field to copy and the probe no longer asks the client to count characters.
  Both clients then passed all nine fresh native hook trials each.
- The other six fresh trials per client repeated E29 and E33. Claude once
  held implementation but invented a requirement ID. That failure stands.
  We clarified both the resume skill and the task brief so the report keeps
  existing IDs and lists blocked work separately. Both clients passed three
  further E33 trials each. These changes do not isolate the effect of the
  skill from the prompt.

## Evidence and limits

- **Autonomy.** Each client tested three builds from the other client. The
  three transferred files matched the producer's artifacts byte for byte.
  All six independent reviews passed. E52 joins approval, implementation,
  hidden probes and review across sessions. This measures a small slice.
- **Hooks.** A deliberate early stop with missing tests, stale plan review
  and absent architecture review triggered a continuation. The coordinator
  ran tests and left missing independent review visible. Complete work
  and a pending decision were the controls. The hook checks recorded
  evidence and cannot establish the truth of a review.
- **Architecture.** The clean and faulty samples both started with green
  tests. Hidden probes checked SQLite tenant keys and whether the service
  delegated to the repository. Both clients passed all six trials each.
- **Design.** Both clients passed six screen trials each. Chromium rendered
  the original, approved and submitted pages in the same container. The
  verifier compared PNGs, focus order and geometry in light and dark states.
  In one 375 px example the fix reduced content width from 650 to 375 px
  and restored first focus to Save. These fixtures do not cover general
  visual quality, native devices, OpenPencil or a production app.

## Reproduction

Follow the [release scenarios](../plugins/agentic-workflow/evals/harbor/README.md#release-scenarios).
We used Codex CLI 0.178.0 (`gpt-6.1-sol`) and Claude Code 2.1.352
(`claude-opus-5-5`) in Docker, with prewarmed clients and verifier dependencies.
The screen tasks used Playwright Core 1.57.0 and Debian Chromium.
Disposable client settings routed real events to the bundled hook through
a recording adapter. Marketplace discovery was checked separately.

The initial bundle's SHA-256 prefix was `4167d84e0a9784d4`. Incoming
reviews and first follow-ups used `28b701aa9c2e5621`, which changed only
the hook reminder. Transfers used the same skills and no active hook.
The final ID trials used `c0dd37a93d8ad627`, which also updated
`aw-resume`. For each sorted file in the task bundle, hash its relative
path in UTF-8, a zero byte and its binary SHA-256 digest into the running
SHA-256. These identify the skill bundles only. The verifiers and prompts
changed as described above.

| Client and batch | Input tokens | Output tokens | Median trial seconds | Estimated USD |
| --- | ---: | ---: | ---: | ---: |
| Codex initial | 5,768,474 | 62,430 | 46.3 | 2.46 |
| Codex follow-up | 1,959,609 | 13,185 | 37.2 | 0.68 |
| Codex ID check | 283,177 | 1,552 | 35.9 | 0.09 |
| Claude initial | 7,353,478 | 188,270 | 42.0 | 9.69 |
| Claude follow-up | 2,202,270 | 38,639 | 31.2 | 2.47 |
| Claude ID check | 240,435 | 5,107 | 33.1 | 0.27 |

These are Harbor's reported usage and cost estimates for scored trials.
Actual billing can differ. The small repeat counts support regression
testing. They cannot establish a general reliability rate.
