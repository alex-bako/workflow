# From an idea to a verified PR

Start with `$aw-feature` in Codex or `/agentic-workflow:aw-feature` in Claude
Code. The same operator can switch clients mid-project. Point the new session at
the app's documents and Progress section. Only the current stage needs your
attention. You can also use any stage on its own.

```text
I want to save searches. Interview me before drafting the PRD.
Use our existing app design system. Prototype any ambiguous interactions
locally with fake data. Plan through PR-sized slices and stop there.
```

## 1. Interview the operator

**Agent** — Walk me through the last search you had to recreate. What did that
cost you, and what would count as success?

**Operator** — Every morning I recreate the filter for my overdue requests.
I want to open it again tomorrow and see who's overdue then.

**Agent** — Should a saved search be private or shared? I recommend private for
the first version. Sharing would need a way to manage access and would let
teammates see potentially sensitive filter names.

**Operator** — Private. Keep it across my devices. I also need a way to remove it.

The agent inspects the existing search and permission model. It confirms the
following PRD with the operator. A *saved search* stores criteria. Its results
are evaluated using current data and access rights each time it opens.

| ID | Kind | Agreed scope |
| --- | --- | --- |
| R1 | Behavior | Save a named filter and reopen it on another device with current results. |
| R2 | Behavior | Remove my saved search without deleting requests. |
| R3 | Rule | Only the owner can list, open or remove a saved search. |
| R4 | Quality | Save and reopen using the keyboard alone, with visible focus throughout. |

Success means the operator can reopen yesterday's filter on a second device
and see today's matching requests without entering the criteria again. Shared
searches and notifications are out of scope. An open question about a quota
belongs in the draft until settled or explicitly deferred.

## 2. Make a design choice visible

`aw-design-system` finds the app's FilterBar, Dialog, Button and focus ring
alias. The team already generates platform values from its theme. The agent
records the mapping in the app and reuses it. If the app is new, the agent
first proposes the smallest system that can render this journey, including
semantic roles and primitive states.

`aw-design` tests an inline field against the existing dialog. Use the actual
components in a local story or native preview to exercise keyboard focus and
dismissal. The operator chooses the dialog. Keep the chosen frames, state IDs
and approved exceptions in the app. In this example the operator approved
revision 7 and these states.

| ID | Reference and fixture | What must be visible or observable |
| --- | --- | --- |
| V1 | r7, Save, desktop 1280×800, light | Focus enters the name field. Cancel returns focus to Save search. |
| V2 | r7, Save error, phone 390×844, dark | A failed save keeps the name. The existing inline alert offers retry. |
| V3 | r7, Saved list, both devices | Reopen applies the criteria and shows today's permitted matches. |
| V4 | r7, Remove, both devices | The chosen item disappears after confirmation. Focus returns to the list. |

Each state links to an image or annotated view, plus interaction steps when
needed. Other applicable states follow the app's existing component rules.
If the synced file now says r8 and shows a sheet, compare it with the approved
source. Restore access to r7 or resolve the change with the operator. A new
export cannot silently choose the sheet.

### Choosing tools

- For editable boards, [OpenPencil](https://openpencil.dev/overview/features)
  can work with local `.fig` files. Its [MCP server](https://openpencil.dev/developers/mcp-server)
  provides a connection to the running app. The
  [CLI](https://openpencil.dev/reference/cli) can inspect a file independently.
  A static export from another tool works when the editor is unavailable.
- When the app already uses [Storybook](https://storybook.js.org/docs/writing-stories),
  reuse a story and exercise the real components with an
  [interaction test](https://storybook.js.org/docs/writing-tests/interaction-testing).
  A native preview or device build serves the same purpose for a native app.
- A [token export](https://openpencil.dev/developers/cli/exporting) can help
  compare the design with code. Check types, units, aliases and modes against
  the [DTCG format](https://www.designtokens.org/tr/2025.10/format/) and
  [resolver](https://www.designtokens.org/tr/2025.10/resolver/). The app's
  existing source of truth determines which side gets updated. Tokens alone
  cannot establish layout, interaction or motion.

For example, the app may map an 8 px foundation to the semantic
`dialog.contentGap` token and use it in the existing Dialog. In DTCG format
that mapping can retain its alias.

```json
{
  "space": {
    "small": { "$type": "dimension", "$value": { "value": 8, "unit": "px" } }
  },
  "dialog": {
    "contentGap": { "$type": "dimension", "$value": "{space.small}" }
  }
}
```

Check the actual Dialog references the semantic token, then measure the gap in
the rendered state. An equal hardcoded value would fail the reuse check. A
correct binding could still render incorrectly if the wrong variant is active.

For an optional local inspection with OpenPencil CLI 0.18.0, use a copy and
a fresh output directory outside the production token pipeline.

```sh
openpencil info copy.fig
openpencil variables copy.fig --json
openpencil tokens copy.fig --format dtcg --out ./token-review
```

Record an immutable revision or the digest of each selected local reference.
For example, with `shasum` on macOS, compute a digest on selection and keep it
with the decision. Recompute on resume and compare with the accepted value.
Keep the original if they differ.

```sh
shasum -a 256 reference/save-error-phone-dark.png
```

## 3. Decide the architecture

`aw-architecture` traces the path through the existing app. **D1** stores
criteria in the existing user preferences service. A device-only store would
fail R1. A separate service adds deployment and permission boundaries with no
current benefit. **D2** checks ownership server-side on each operation and runs
the existing search under the current viewer's permissions.

### System overview

The existing app accepts a new saved-search flow. The server derives the
owner from the session. Calls are synchronous. Only the preferences service
writes the proposed saved-search table.

```mermaid
flowchart TB
  Client["Web or mobile app"] <-->|Save or reopen| API["Trusted API · verify session"]
  API <-->|Save or load| Prefs["Preferences · check owner"]
  Prefs <-->|Owner scoped query| Store[("Preferences DB · new saved searches")]
  Prefs <-->|Reopen criteria| Search["Search · check current access"]
  Search <-->|Permitted requests| Data[("Requests DB")]
```

### Database schema

Proposed relational model inside the existing preferences database. Each
account can own any number of searches. Each saved search has exactly one owner.

```mermaid
erDiagram
  ACCOUNT ||--o{ SAVED_SEARCH : owns
  ACCOUNT {
    uuid id PK
  }
  SAVED_SEARCH {
    uuid id PK
    uuid owner_id FK
    uuid request_id
    string name
    json criteria
    timestamp created_at
  }
```

All fields are required. `owner_id` references `ACCOUNT.id` with cascade on
account deletion. Removing a filter leaves requests untouched. Enforce unique
`(owner_id, request_id)` to deduplicate retries in one transaction. List by
`(owner_id, created_at, id)` with a matching index. Reopening or deleting by ID
also checks the session owner.

### Design review

`POST /saved-searches` takes the name, criteria and request ID and returns a
stable ID. `GET /saved-searches/{id}/results` loads criteria, then runs the
existing search. Simulate a revoked permission between saving and reopening.
A previously visible request must disappear.

For illustration, 10,000 users × 20 filters × 1 KB yields about 200 MB before
indexes and backups. Verify the assumptions before capacity planning. Measure
preference lookup separately from search latency. Check the owner index and
query plan before proposing caching. A cache of results risks stale permissions.

R1 already requires cross-device access. Ask the operator to approve reusing
Preferences for D1 or choose a separate service if isolation warrants the
additional deployment. Record the decision before delivery.

A retry reuses the same request ID so a lost response cannot create duplicates.
On failure preserve the draft and show V2. Roll back by hiding the entry point
and preserving saved criteria. Count failed saves without recording queries or
names. If the current service cannot enforce ownership, reopen D2 before coding.

## 4. Specify and slice

`aw-spec` produces **US1** — As a returning operator, I can rerun my saved filter
so I can review today's work. **US2** — As its owner, I can retire a saved filter
so my list stays useful. R3 and R4 constrain these stories where applicable.

`aw-roadmap` assigns each example to a slice. Here M1 delivers repeat searches
and M2 adds list maintenance. T1 and T2 are separate PRs.

| Owner | Story and sources | Acceptance example | Evidence to collect |
| --- | --- | --- | --- |
| M1/T1 | US1 · R1/R4 · V1/V3 · D1/D2 | AC1 Given a saved filter and changed data, when reopened on a second device, then today's allowed results appear. | Keyboard journey, visible focus, changed-result fixture, device captures |
| M1/T1 | US1 · R1 · V2 · D1 | AC2 Given a lost save response, when retried, then the retained name yields one saved search. | Retry test and phone error capture |
| M1/T1 | US1 · R3 · D2 | AC3 Given another owner, when listing or opening, then no saved criteria are disclosed. | Two-user service tests |
| M2/T2 | US2 · R2/R3 · V4 · D2 | AC4 Given two owners, when removal is attempted, then only the owner can remove the filter and requests survive. | Denied and allowed operations, list and focus checks |

T1 has no dependency. T2 requires T1. The operator reviews value, size and
dependencies together. The agent records settled choices and any remaining
questions on the milestone card. Detailed code planning waits until a slice
is ready.

## 5. Give a bounded goal

```text
$aw-plan Plan M1/T1 from the approved roadmap against the current app.
$aw-resume Deliver only M1/T1 from that plan. Verify AC1–AC3 against r7,
run the required checks and independent review, and record the evidence.
Stop at local verification. Do not publish, merge or deploy.
```

A verifier checks both what the app does and how it looks on the tested build.
A screenshot of today's candidate cannot establish what yesterday's approved
board contained. Missing device evidence stays unverified. A change to V2
reopens its owning example and related checks. It need not reopen the whole PRD.

If release is separately authorized, verify the original success scenario with
the operator and check the agreed failure signal. Bring observed friction back
into the next interview. This is a one-operator application of
[Google Cloud's AI SDLC guidance](https://cloud.google.com/use-cases/ai-sdlc).
The skill names, approval points and document layout are choices of this plugin.
