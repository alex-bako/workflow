# Agentic Workflow

Plan with **Claude Code or Codex**. You decide what to build and approve the
design, system architecture, database schema and scope. The agent turns those
decisions into small vertical slices, implements the authorized work and
verifies each outcome.

| Where you are | Start here | What you get |
| --- | --- | --- |
| An idea or partial PRD | [`aw-feature`](#1-plan-a-new-feature-or-app) | A guided interview, proposals and a plan for approval |
| Reviewing a technical proposal | [`aw-architecture`](docs/design-to-delivery.md#3-decide-the-architecture) | System and data diagrams, failure paths and tradeoffs |
| Ready to authorize delivery in advance | [`aw-feature` with a goal](#one-request-through-verified-delivery) | Local implementation and verification after your approval |
| Returning to approved work | [`aw-resume`](#4-resume-interrupted-work) | The next ready slice and evidence of what still needs checking |

[First-time setup](#first-time-setup) · [All skills](#which-skill-should-i-use) · [Evaluation results](docs/2026-12-17-full-harbor-benchmark.md)

## Everyday use

Open your project's repository or worktree in your coding tool. Use the commands
below in **Claude Code**. In **Codex**, replace `/agentic-workflow:aw-feature` with
`$aw-feature`, and use the same pattern for the other skills. You can also say
“Use aw-feature…” in plain language.

### 1. Plan a new feature or app

```text
/agentic-workflow:aw-feature I want to add team invitations to my app.
```

Just describe your idea. The skill already knows to:

- Act as both a Product Engineer and a Senior Staff Engineer.
- Grill you in rounds: every decision it can ask now, each with a recommended
  answer and its tradeoff (in Claude Code up to four per prompt, in Codex as a
  numbered list you answer by number). It looks facts up in your code instead of
  asking, challenges terms that clash with the domain document and asks you to
  confirm before it calls planning done.
- Write the PRD with you, including the user, success measure, business rules,
  examples, classified requirements and what is out of scope.
- For a new visual direction, prepare a brief, investigate open questions
  and show comparable studies. For an existing feature, reuse its design
  system. Check the flow, prototype uncertain interactions within scope
  and critique the proposed states before recording your selection.
- Show a system overview and database schema. Explain request paths, risks,
  failure recovery and tradeoffs. You decide the architecture and product scope.
- Turn the requirements into testable user stories. Review the specification
  and proposed split with you.
- Write the roadmap and milestone files. Each task is one **vertical slice**
  (a tracer bullet) small enough for a PR, with a working outcome and a check.

**Planning alone stops before implementation.** Bring any existing PRD, prototype or
specification. The agent reuses your decisions and resumes at the first open
question. Small changes can use sections in a single document. Backend work can
skip the design steps.

Include interactive prototyping in the request when you want to try the flow.

```text
$aw-feature Plan a retry flow for failed saves. Grill me on the PRD.
Prototype the interaction locally with our existing components and sample data.
Show me phone and desktop recovery before we settle the spec. No product edits.
```

For a new app, try this in Codex or adapt it for Claude Code.

```text
$aw-feature Plan a stock-count app for warehouse staff. Explore two directions
for resuming an interrupted count on a phone. Keep the content identical.
Explain the tradeoffs and wait for my choice before refining the screens.
```

[Design stages and evidence](docs/design-lifecycle.md) · [Walk through an example](docs/design-to-delivery.md) from interview to a
delivery goal. The app keeps its own tokens, components, boards and exceptions.
Codex or Claude Code can pick up from the same files.

### Optional workflow hooks

Codex and Claude Code share the [execution graph](plugins/agentic-workflow/references/planning.md#execution-graph).
The skills work without hooks. For reminders, create a local `.aw-workflow.json`
in the directory where you start the client. Keep it out of Git.

```json
{"mode": "resume", "phase": "architecture"}
```

Choose `design`, `architecture` or `development`. Set `mode` to `verify` to
also check for missing evidence when the coordinator tries to finish. Start
a new session and request the workflow. The coordinator maintains the
[checkpoint](plugins/agentic-workflow/references/completion.md) for the
authorized task. Use one active task per working directory. Remove the file
to disable both behaviors. No parent directories are searched.

The clients discover [the same hooks](plugins/agentic-workflow/hooks/hooks.json).
They invoke a read-only Python 3 command at session start and stop. Without
an opt-in file it returns silently. In Codex, review the plugin hooks in
`/hooks` before relying on them. Avoid registering another copy in settings.
See [Codex plugin hooks](https://developers.openai.com/plugins/build/plugins)
and [Claude Code plugin hooks](https://code.claude.com/docs/en/plugins/components).

In development the agent runs tests and obtains independent review against
the plan and architecture, plus acceptance and applicable design QA.
The coordinator also runs the check before advancing within a single turn.
If the recorded results are missing, failed or for a different snapshot,
the Stop hook requests one continuation. A real blocker or a decision can
still end the turn. This check cannot prove the evidence is genuine or
enforce a merge policy. Keep required CI checks in place.

### One request through verified delivery

```text
$aw-feature Interview me about saved searches. Recommend options. I decide
the PRD, features, design, architecture and data model, spec and slices.
Show the proposed bundle and wait for my approval. Once I approve it,
implement all approved slices locally. Run the tests, independent review
and QA, fix failures and show me the evidence. No publishing or deployment.
```

This advance authorization starts delivery after your approval. The coordinator
uses `aw-resume` and `aw-plan` itself. It resolves routine implementation and
verification choices and continues independent slices when one is blocked.
Only a new material decision, missing access or missing authority needs you.

Before unattended delivery, a [fresh reviewer](plugins/agentic-workflow/references/grilling.md#fresh-eyes-check)
checks whether the documents alone explain the plan. At handoff, look for a
trace such as `R1 → US1 → AC2 → V2 + D1 → M1/T1 → retry test`. The final
report should link each acceptance example to its result and list any missing
evidence. A missing reviewer or device check stays unverified.

### Set quality rules for the app

```text
$aw-spec Review the app's quality rules and CI. Show me which checks
actually run and where we need a decision. Recommend targets with their
tradeoffs. Update the existing standards document only.
```

Use this on its own or during feature planning. The agent distinguishes
approved requirements from observed baselines and proposed targets. It carries
[the applicable rules](plugins/agentic-workflow/references/quality.md) into
each slice and checks that required tests still run. If a change affects older
clients or stored data, `aw-architecture` also shows the
[compatibility and migration plan](plugins/agentic-workflow/references/architecture.md#compatibility-and-migration).

For example, one slow startup on a test phone is a measurement. You decide
whether to adopt a limit. Once accepted, the agent checks it under matching
conditions and reports missing or inconclusive evidence.

### 2. Prepare a specific tracer bullet

```text
/agentic-workflow:aw-plan Plan U2.2.T1 from docs/plans/U2-PLAN.md.
```

Replace the ID and file path with yours. This checks current code and dependencies,
then produces the detailed implementation plan: the decisions it rests on with
their sources, important contract snippets, and a check for every acceptance line
with why it fails before the change. Use it when the selected bullet still needs
detailed planning. The agent checks the selected design and specification
against the actual references before work begins. If revisions disagree, it
holds the affected work and shows you the difference.

Before handing cards to `aw-next`, settle their open decisions while you are there:

```text
/agentic-workflow:aw-plan ahead 3
```

It grills you on the next three cards and writes your answers into each card's
`Decisions:` lines. Whatever stays open goes under `Open decisions:`, and the
tracker does not hand out work it holds: an item tagged `(T2)` holds that bullet,
an untagged one (or any item, before the card is split into bullets) the whole
card. So the autonomous loop rarely has to stop and ask.

### 3. Implement a planned card or tracer bullet

```text
/agentic-workflow:aw-resume Implement U2.2 from docs/plans/U2-PLAN.md.
Run tests and reviews, commit and push the feature branch, and create or
update its PR. Address incoming PR reviews. Do not merge.
```

The coordinator reconciles the plan with current progress, reuses the matching
run, and works through the selected scope. Review fixes stay with their original
tracer-bullet commits. PR creation starts the remote review phase; completion
requires the expected reviews and latest-head checks to finish without unresolved
actionable findings. The coordinator owns recovery: diagnose, change approach or
reassign work without a fixed retry cap. It asks you only for decisions, authority
or access that it cannot obtain itself.

For local-only work, replace the publication instructions with **“Local changes
and reviews only; do not commit, push or create a PR.”**

### 4. Resume interrupted work

```text
/agentic-workflow:aw-resume Continue U2.2 from its saved workflow state.
```

Use the same worktree and point to the plan or progress note. The coordinator
reconciles that note with actual code, checks and pending operations before
continuing within existing authorization. Planning runs stay planning-only until you request implementation.

### 5. Work through an issue board

If your roadmap items are GitHub issues on a Projects board, add
`tracker-policy.json` to the project root. It maps your board to the workflow:

```json
{
  "repo": "owner/name",
  "project": {"owner": "owner", "number": 1, "status_field": "Status"},
  "states": {"backlog": "Backlog", "ready": "Ready", "in_progress": "In progress",
             "in_review": "In review", "blocked": "Blocked", "done": "Done"},
  "items": {"label": "roadmap", "startable_states": ["ready"]},
  "bullets": {"label": "tracer-bullet", "pattern": "^\\d+\\. `(?P<id>[^`]+)` — (?P<text>.+)$"},
  "authority": "docs/roadmap/ROADMAP.md",
  "merge": {"allowed": false, "method": "rebase"}
}
```

Then say:

```text
/agentic-workflow:aw-next Implement the next issue.
```

Each pass delivers one tracer bullet as its own sub-issue and pull request, then
takes the next one. Your session is the coordinator: it dispatches the agents below,
accepts the plan, decides on review findings and owns Git.

| Stage | Agent | What it does |
| --- | --- | --- |
| Pick | `aw-product-owner` | Picks and claims the next bullet on the board through the bundled tracker script, and returns a work order |
| Plan | `aw-planner` | Writes the plan: acceptance lines, decisions with sources, scope fence, a check for every acceptance line that fails before the change |
| Plan review | `aw-refuter` | Only for risky bullets (data, auth, cross-repository contracts, decision records, re-plans): the other vendor's model checks the plan before any code |
| Publish | `aw-product-owner` | Writes the accepted plan into the bullet's issue |
| Implement | `aw-builder` | Builds that bullet and nothing else |
| QA | `aw-qa` | Runs the project checks and maps every change to a plan step |
| Review | `aw-router`, `aw-refuter` | The router writes a short review packet; a Claude and a Codex reviewer review from it (one for a low-risk bullet and for later rounds) |
| Gate | `aw-arbiter` | Decides after each round: repair, stop, replan or ask you |
| Pull request | coordinator | Commits, opens the pull request, works through its reviews, merges when allowed |

It stops and reports when the board has nothing ready or access is missing, and
asks you when a decision is not settled by your roadmap, plans or code, all of a
bullet's open questions together as one numbered round. Routine test mechanics
stay with the agent. A single repository needs only `repo` for issue routing.
For a product spread over several repositories, list them under `repos`.
Without a configured Git remote, delivery stops at the local commit.
The workflow merges only
when you set `"merge": {"allowed": true}` and every review and check has passed;
with `false` it leaves each pull request ready for you. The script uses your `gh`
login, which needs the `repo` and `project` scopes (`gh auth refresh -s project`).
All policy keys are in the [tracker reference](plugins/agentic-workflow/references/tracker.md).

**Use it in another repository.** You need a GitHub Projects board linked to the
repository with a single-select `Status` field, your roadmap items as open issues
carrying the card label (`roadmap` unless you change it), and `gh` logged in with
the `repo` and `project` scopes. You do not have to write the policy: run `aw-next`
in that repository, or `python3 <plugin>/scripts/tracker.py init` (add
`--project OWNER/NUMBER` when several boards are linked). It drafts
`tracker-policy.json` from the repository and board, lists what is missing (a
column, a label with the `gh label create` command for it), changes nothing on
GitHub, and `aw-next` waits for your go-ahead. Check three things in the draft:
`items.label`, the label that marks a card; `bullets.pattern`, how a card's body
lists its tracer bullets (the default reads a numbered list); and `merge.allowed`,
which stays `false` until you set it. `authority` and `order` are optional: without
an order file, cards are taken in issue-number order.

**Review rounds stop on nitpicks.** Reviewers always find something. After every
review round, a separate gate agent reads all earlier rounds of that bullet (kept in
a review ledger next to its plan) and decides what happens next. Only a finding that
demonstrates a real problem (a failing test, a broken acceptance line, wrong
behavior at the cited line) is fixed; style, naming and "consider" suggestions get
a one-line answer and no code change, and a point already answered does not come
back without new evidence. When nothing real is left, the loop stops.

The first round is the strong one: two reviewers at once, all findings fixed together.
One reviewer then confirms the repair. A third round happens only for a serious
problem, such as lost data, a security hole or a broken acceptance line; smaller ones
are fixed and covered by a test without another review. Pull request reviews continue
the same count. If a serious problem survives round three, the coordinator stops
patching and rethinks the design once, and asks you if that fails too.

**Heavy test runs take turns.** Agents run targeted checks while they work and the full
suite once at the end, through one lock shared by all your sessions.

**Unplanned problems are filed, not fixed on the side.** A flaky test, a defect next
to the change or a problem seen after merge is never fixed inside the current
bullet. The Product Owner agent collects the evidence (command, output, how often it
fails), checks for an existing issue, files or extends one and ranks it `urgent`,
`soon` or `later`. `aw-next` picks found issues up by rank, urgent ones first, and
tells you at the end of each pass what it filed. Enable it in the policy:

```json
"found": {"label": "found", "issue_type": "Bug",
          "priorities": {"urgent": "priority:urgent", "soon": "priority:soon", "later": "priority:later"}}
```

The labels must exist in the tracker repository:

```sh
gh label create found --description "Found while delivering" -R owner/name
gh label create priority:urgent -R owner/name
gh label create priority:soon -R owner/name
gh label create priority:later -R owner/name
```

To reorder, change an issue's priority label on GitHub; the agent never lowers a
rank you set.

## Which skill should I use?

Most work starts with **aw-feature** or continues with **aw-resume**. The individual
stages are also available when you only need one part:

| Skill | Use it for |
| --- | --- |
| `aw-feature` | Plan through PR-sized tasks and hand approved work to delivery when authorized |
| `aw-discover` | A PRD only |
| `aw-domain` | Domain vocabulary, examples, invariants and boundaries |
| `aw-design-discover` | Turn a user task, constraints and preferences into a design brief |
| `aw-design-research` | Investigate an interface question and cite the evidence and its limits |
| `aw-design-direction` | Show comparable creative directions for the operator to choose |
| `aw-design-system` | Reuse or define app-specific tokens, primitives, variants and usage rules |
| `aw-design` | Create or reconcile screens, prototype a flow and capture the selected states |
| `aw-prototype` | Exercise an uncertain interaction in an isolated preview with synthetic data |
| `aw-design-review` | Critique a candidate against the requirements before approval |
| `aw-architecture` | Review a system overview, database schema, tradeoffs, recovery and rollout |
| `aw-spec` | Specify stories and acceptance examples, or audit the app’s quality rules |
| `aw-roadmap` | Group stories into milestones and independently verifiable vertical slices |
| `aw-plan` | A detailed plan for one tracer bullet; `aw-plan ahead N` settles the next cards' decisions before delivery |
| `aw-execute` | A bounded implementation or repair stage |
| `aw-review` | Independent reviews, finding adjudication and verification |
| `aw-resume` | Coordinate or resume approved work, including recovery and verification |
| `aw-next` | Deliver the next tracer bullet from an issue board, then continue |
| `aw-eval` | Evaluate a skill change against realistic scenarios; optional plugin development tool |
| `aw-context` | Retrieve relevant Mem0 context and prepare worker briefs |
| `aw-setup` | Install the bundled native profiles or configure Claude compaction |

## First-time setup

Install and authenticate the coding client(s) you will use. **The skills do not
require Python, JSON state or an agent-launch script.** They work
from your project documents and a short Progress section in the selected plan.
Use your normal project tools for builds and tests. The one exception is `aw-next`:
its tracker script needs Python 3.10+ (standard library only) and the `gh` CLI.

Native host agents are the default. A change gets two independent reviewers (Claude and
Codex) in its first review, a small low-risk one gets one.
Configure Mem0 for shared recall; unavailable memory does not block work supported
by project documents. The plugin does not provision credentials.

Install directly from the released marketplace—no manual clone needed:

**Claude Code**

```sh
claude plugin marketplace add https://github.com/alex-bako/workflow.git#stable
claude plugin install agentic-workflow@agentic-workflow
```

Restart Claude to load the skills. `aw-setup` is optional.

**Codex**

```sh
codex plugin marketplace add alex-bako/workflow --ref stable
codex plugin add agentic-workflow@agentic-workflow
```

Restart Codex to load the skills. **“Use aw-setup”** is optional.

Optional setup installs the bundled Codex profiles or configures Claude's
compaction window. This convenience helper needs Python 3.10+ on macOS/Linux;
it preserves unrelated settings and refuses conflicting files. You can instead
use native agents with coordinator-supplied role briefs, without running setup.

Already using the old local marketplace? See [migration and updates](docs/releases.md#installations-and-updates)
before registering the remote source.

The 200k Claude compaction window applies to the main session and subagents;
it is not a weekly usage cap. See [agent setup and limits](plugins/agentic-workflow/references/subagents.md#compaction).

## What happens automatically?

- **Human-led planning:** collaborative discovery, domain language, roadmap and
  milestone documents. Planning stops before implementation.
- **Coordinator-led delivery:** choose the next useful implementation, investigation,
  review or QA action. Preserve scope and acceptance; adapt the execution strategy.
- **Browser/design QA:** independently exercise UI changes against the accepted
  design, with screenshots and concrete findings. Do not accept a candidate's
  screenshot as its own proof of correctness.
- **Focused workers:** smaller models handle bounded tasks; Caveman/Ponytail rules
  are embedded, so workers need no separate copies of those plugins.
- **Shared memory:** Mem0 is the only shared-memory provider. Workers receive small
  context packets; project documents and exact checkpoints remain local artifacts.

The coding client runs the work; the plugin is not a background scheduler. Keep
the worktree and use `aw-resume` after an interruption. The old graph helper
(`workflow.py`) is removed; `aw-resume` still reads the state files it left.

## Models

Agent roles name a tier, never a model, so the same roles run in Claude Code and
in Codex. [`models.json`](plugins/agentic-workflow/models.json) maps each tier to a
Claude and a Codex model and is the only place model names live.

| Tier | Used by |
| --- | --- |
| `light` | `aw-scout` |
| `standard` | `aw-researcher`, `aw-builder`, `aw-product-owner`, `aw-qa`, `aw-router` |
| `deep` | `aw-refuter`, `aw-debugger`, `aw-arbiter`, and the coordinating session |
| `planner` | `aw-planner` only |

Run your session on the `deep` tier's model. The `planner` tier writes
tracer-bullet plans in the delivery loop and nothing else; no role inherits the
session's model. To change models, edit `models.json` and run
`python3 scripts/sync_profiles.py` to restamp the bundled profiles; the release
check fails when a profile and the mapping disagree.

## Evaluate the skills

Use `aw-eval` when changing a skill, not for every delivery task. It runs
[behavioral scenarios](plugins/agentic-workflow/references/evals.md) against
held-out criteria. E1–E6 use a prose protocol. E7–E32 run in 33
[Harbor tasks](plugins/agentic-workflow/evals/harbor/README.md), including
[repeatable cross-client trials](plugins/agentic-workflow/evals/harbor/README.md#repeat-the-planning-and-handoff-benchmark)
for the four planning skills, independent plan review and operator approval.
The [release scenarios](plugins/agentic-workflow/evals/harbor/README.md#release-scenarios)
cover E33–E52 in linked trials. They check approval, real hook continuations,
database and service boundaries, Chromium captures and handoff to a fresh
client. Several checks share one task, so count trials separately from checks.
The [0.12.0 lifecycle benchmark](docs/2026-12-18-lifecycle-benchmark.md)
reports 150 Codex and Claude Code trials across E24–E52, including the
original failures, verifier corrections and fresh runs.
See the [full Codex and Claude benchmark](docs/2026-12-17-full-harbor-benchmark.md)
for the original 30 tasks and the [earlier planning benchmark](docs/2026-12-17-harbor-benchmark.md)
for the history of the specification and delivery checks.

RewardKit and the release verifiers score the files, exit states and logs a run leaves. Harbor, Docker
and uv are optional development tools. These behavioral evaluations run
separately from the helper's unit tests.

```sh
uv tool install harbor
H=plugins/agentic-workflow/evals/harbor
python3 $H/prepare.py                                  # rebuild bundle and fixtures
harbor run -p $H/tasks -a oracle -o /tmp/aw-jobs -y    # self-check: every task 1.0
harbor run -p $H/tasks -a nop -o /tmp/aw-jobs -y       # self-check: every task 0.0
harbor run -p $H/tasks -a claude-code -m anthropic/<model> --env-file <credential file> \
  -k 3 -o /tmp/aw-jobs                                 # real run, 3 attempts per task
CODEX_FORCE_AUTH_JSON=1 harbor run -p $H/tasks -a codex -m openai/<model> \
  -k 3 -o /tmp/aw-jobs                                 # same tasks with your Codex login
```

Run a changed role on every model its tier maps to, and compare revisions with the
same agent, model and `-k`. Do not run `prepare.py` while a job is in progress: it
regenerates the fixtures the verifiers compare against.

## Updates

**Claude Code:** run `claude plugin marketplace update agentic-workflow`, then
`claude plugin update agentic-workflow@agentic-workflow`.

**Codex:** run `codex plugin marketplace upgrade agentic-workflow`, then
`codex plugin add agentic-workflow@agentic-workflow`.

Restart after updating. Rerun optional `aw-setup` only if you use its installed profiles and their configuration changed.

## Further details

- [Releases, pinned versions and marketplace migration](docs/releases.md)
- [Selected practices adapted from Addy Osmani’s Agent Skills](plugins/agentic-workflow/THIRD_PARTY_NOTICES.md)
- [Planning interview and document outputs](plugins/agentic-workflow/references/planning.md)
- [Commit history and PR review policy](plugins/agentic-workflow/references/delivery.md)
- [Issue board tracker policy and script](plugins/agentic-workflow/references/tracker.md)
- [Delivery loop, scope fence, QA and merge rules](plugins/agentic-workflow/references/loop.md)
- [Agent roles, model tiers and budgets](plugins/agentic-workflow/references/subagents.md)
- [Mem0 and worker isolation](plugins/agentic-workflow/references/memory.md)
- [Optional project knowledge index](plugins/agentic-workflow/references/knowledge.md)

For plugin development, run `python3 -m unittest discover -s tests -v` and
`python3 scripts/check_release.py`, which validates both plugin manifests, the
required files and the profiles' model lines. Tests use temporary Git repositories
and make no model calls.
