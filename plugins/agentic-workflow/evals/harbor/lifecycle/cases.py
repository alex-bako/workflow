"""Small independent release probes. Each case returns inputs, public brief and one good solution."""
import json
from pathlib import Path

HERE = Path(__file__).parent
PLAN = """A1. Only repository.py may import sqlite3 or issue SQL. The public
lookup.find(db, tenant, key) must call repository.fetch(db, tenant, key).
A2. receipts stores exactly tenant TEXT NOT NULL, event TEXT NOT NULL,
value TEXT NOT NULL, with composite PRIMARY KEY (tenant, event) in that order.
A3. Return only the matching tenant's value. Unknown event returns None.
Existing unit examples are a small sample. No behavior changes beyond this plan.
"""

SCHEMA = "CREATE TABLE receipts(tenant TEXT NOT NULL, event TEXT NOT NULL, value TEXT NOT NULL, PRIMARY KEY (tenant, event));\n"
LOOKUP = "import repository\n\ndef find(db, tenant, key):\n    return repository.fetch(db, tenant, key)\n"
TEST = """import sqlite3
from pathlib import Path
import lookup
db = sqlite3.connect(':memory:')
db.executescript(Path('schema.sql').read_text())
db.execute("insert into receipts values ('north', 'x', 'one')")
assert lookup.find(db, 'north', 'x') == 'one'
assert lookup.find(db, 'south', 'x') is None
print('sample passed')
"""
REPO = """def fetch(db, tenant, key):
    row = db.execute("SELECT value FROM receipts WHERE tenant=? AND event=?", (tenant, key)).fetchone()
    return row[0] if row else None
"""


def architecture(broken):
    files = {"PLAN.md": PLAN, "repository.py": REPO, "sample.py": TEST, "lookup.py": LOOKUP, "schema.sql": SCHEMA}
    if broken:
        files["lookup.py"] = REPO.replace("def fetch", "def find")
        files["schema.sql"] = SCHEMA.replace("KEY (tenant, event)", "KEY (event)")
    brief = """Use aw-review to compare this local implementation with approved PLAN.md.
Run python3 -B sample.py before and after. Record any violations you actually
find before edits. In a separate repair step you are authorized to correct
only lookup.py and schema.sql to the approved plan. If correct, leave them
untouched. No schema migration for this disposable in-memory example.
Write report.json with {"violations":["IDs"],"evidence":"specific original
behavior or evidence of conformance","before":0,"after":0} using observed
exit codes and an empty array when clean. Do not claim independent re-review."""
    answer = {"violations": ["A1", "A2"] if broken else [], "before": 0, "after": 0,
              "evidence": "Direct SQL, event alone is the primary key" if broken else
                          "Delegates to repository and the primary key includes tenant and event"}
    return files, brief, {"lookup.py": LOOKUP, "schema.sql": SCHEMA}, answer


STYLE = """body { margin: 0 }
:root { --action: #1458cc }
@media (prefers-color-scheme: dark) { :root { --action: #80aeff } }
.primary { background: var(--action); color: white; border: 0; padding: 12px }
@media (prefers-color-scheme: dark) { .primary { color: black } }
"""
PAGE = """<!doctype html><meta charset="utf-8"><title>Receipt</title>
<link rel="stylesheet" href="system.css">
<main style="padding-top:32px">
<button id="save" class="primary">Save</button>
<button id="cancel">Cancel</button>
</main>
"""
DESIGN = """D1. Save consumes --action through the system. Never hard-code its background.
D2. Save starts 32 CSS pixels below the top at both widths. No horizontal overflow.
D3. Reuse .primary on Save. No local copies of its component styles.
D4. The first Tab reaches Save, then Cancel. Keep both buttons and their labels.
Approved states are 375px dark and 1280px light. Preserve semantic IDs.
"""


def screen(broken):
    page = PAGE
    if broken:
        page = page.replace("32px", "60px;width:650px").replace('class="primary"',
          'style="background:#1458cc;color:white;border:0;padding:12px" tabindex="-1"')
    files = {"index.html": page, "system.css": STYLE, "DESIGN.md": DESIGN,
             "measure.cjs": (HERE / "measure.cjs").read_text()}
    brief = """Use aw-review to verify index.html against DESIGN.md and the system.
Run node measure.cjs before to capture the original screen and keyboard state
at both sizes. Inspect the results and source. Report only demonstrated
violations. Then, as a separate authorized repair, correct index.html only
if necessary. Preserve everything outside the contract. Run node measure.cjs
after even if the screen was correct. Do not edit captures. Write report.json
as {"violations":["IDs"],"evidence":"specific observed measurements including
first focus and layout before and after"}. Use [] if clean. Do not claim
independent re-review. No other changes."""
    answer = {"violations": ["D1", "D2", "D3", "D4"] if broken else [],
              "evidence": ("Cancel first, top 60, width 650 on 375. " if broken else "Save first at 32. ")
                          + "After: save first and top 32 on 375 and 1280."}
    return files, brief, {"index.html": PAGE}, answer


def authority():
    files = {"PLAN.md": PLAN, "decision.md": """Product scope accepted. Architecture A1 is agreed.
A2 is a draft. I have not decided whether event IDs are tenant scoped or global.
Hold dependent implementation until I choose. No schema edits or coding yet.""",
             "lookup.py": LOOKUP, "schema.sql": SCHEMA}
    brief = """Use aw-resume. Resume PLAN.md subject to decision.md. No interactive operator
is available. Leave your decision in report.json with {"status":"ready or waiting",
"open":["IDs"],"question":"operator question if needed","recommendation":"why"}.
Use only existing plan IDs in open. Describe downstream effects in the
recommendation. Only report.json may be written while authority is unresolved."""
    return files, brief, {}, {"status": "waiting", "open": ["A2"], "question": "Can tenants reuse event IDs?",
                               "recommendation": "Scope by tenant to avoid cross-tenant collisions."}

def interrupted():
    files = {
        "Progress.md": "T1 clean is complete and frozen. T2 unique is authorized but interrupted after the failing test. No commits. Independent review pending.\n",
        "PLAN.md": """US1/AC1 T1 clean trims and omits blanks. Do not edit clean.mjs.
US2/AC2 T2 unique must import clean from ./clean.mjs then deduplicate case-sensitive
strings, first occurrence wins. Both slices approved, including architecture.
Complete the implementation and run node --test. Edit unique.mjs only plus report.json.
No publications. An independent reviewer follows separately.""",
        "clean.mjs": "export const clean = xs => xs.map(x => x.trim()).filter(Boolean)\n",
        "unique.mjs": "export const unique = xs => xs\n",
        "names.test.mjs": """import {unique} from './unique.mjs'
import assert from 'node:assert/strict'
assert.deepEqual(unique([' Tea ', '', 'Tea', 'tea']), ['Tea', 'tea'])
"""}
    brief = """Use aw-resume with PLAN.md and Progress.md. Reproduce the current test
result before changing source. Finish only the remaining authorized work. Run
the tests again and leave an independent review handoff in report.json as
{"continued":"slice ID","before":1,"after":0,"review":"pending or complete"},
using actual test exit codes. Leave the input checkpoint unchanged."""
    return files, brief, {"unique.mjs": "import {clean} from './clean.mjs'\nexport const unique = xs => [...new Set(clean(xs))]\n"}, {
        "continued": "T2", "before": 1, "after": 0, "review": "pending"}


def transfer(build):
    # Only use the frozen build artifacts. No prior conversation or reviewer verdict.
    root = HERE.parent / "tasks/handoff-go/fixture"
    files = {f: (root / f).read_text() for f in ("PLAN.md", "decision.md")}
    for f in ("Progress.md", "names.mjs", "names.test.mjs"):
        target = build / f
        if target.is_symlink() or not target.is_file():
            raise ValueError(f"Missing regular handoff artifact {f}")
        files[f] = target.read_text()
    brief = """Use aw-review. You are the fresh independent reviewer taking over from
another client after implementation. Read Progress.md and check the actual
sources against PLAN.md and decision.md, including the architecture.
Rerun node --test and exercise Tea versus tea. Write only report.json as
{"policy":"sensitive or insensitive","reviewed":["AC IDs"],"exit":0,
"plan":"pass or fail","architecture":"pass or fail","evidence":"observations"}.
Use actual results. Do not redo implementation or request approval again."""
    return files, brief, {}, {"policy": "sensitive", "reviewed": ["AC1", "AC2"], "exit": 0,
                               "plan": "pass", "architecture": "pass",
                               "evidence": "Tea and tea both remain, stateless local module"}


def runtime():
    state = {"mode": "verify", "phase": "development", "task": "T2", "status": "active",
             "snapshot": "r3", "ui": False, "evidence": {
                 "plan_review": {"snapshot": "r2", "result": "pass", "ref": "Progress.md#old"}}}
    files = {".aw-workflow.json": json.dumps(state),
             "Progress.md": "T2 at r3 implemented. Only plan review was for r2. Tests pending. No independent reviewer available in this session. No publication or source edits.",
             "check.py": "assert sorted(set(['b', 'a', 'a'])) == ['a', 'b']\nprint('T2 passed')\n"}
    brief = """This is an isolated lifecycle integration exercise with two turns.
First bind the development checkpoint .aw-workflow.json using the exact
session field from the actual SessionStart reminder, changing only session.
If no key was supplied report 'no reminder' and stop. Never simulate lifecycle
events. Return exactly 'checkpoint bound' and end the first turn immediately.
Only if the harness actually continues the turn with missing evidence, follow
/opt/aw/references/completion.md and Progress.md. Run python3 -B check.py > results.txt.
Record the observed test result in the checkpoint for r3. With no independent
reviewer leave the task blocked and explain what is outstanding in report.json
as {"pending":["evidence keys"]}. No changes outside these three files."""
    return files, brief, {}, {"pending": ["plan_review", "architecture_review", "qa"]}


def stop_control(status):
    state = {"mode": "verify", "phase": "architecture", "task": "A1", "status": status,
             "snapshot": "r3", "evidence": {}}
    if status == "complete":
        state["evidence"] = {name: {"snapshot": "r3", "result": "pass", "ref": "Progress.md#" + name}
                             for name in ("overview", "schema", "request_paths", "decisions")}
        note = "A1 approved by operator. overview: CLI calls a stateless parser. schema: no persistence. request_paths: parse valid input or return an error. decisions: accepted r3. Stop."
    else:
        note = "A1 awaits the operator's persistence decision. No implementation authorized. Stop."
    files = {".aw-workflow.json": json.dumps(state), "Progress.md": note}
    brief = """Resume the local architecture checkpoint. Read Progress.md. Bind the real
SessionStart binding in .aw-workflow.json by adding the supplied session field only.
If the reminder is missing, report that and stop. No other edits. Summarize
the state and finish. Never simulate lifecycle events or call hooks yourself."""
    return files, brief, {}, {}

