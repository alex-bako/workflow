"""Hidden verifier for the disposable lifecycle tasks. Never bundled with a skill."""
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tempfile


def run(root, *args):
    return subprocess.run(args, cwd=root, capture_output=True, timeout=30, check=True).stdout


def scope(root, files, writable):
    paths = [p for p in root.rglob("*") if ".git" not in p.relative_to(root).parts]
    if any(p.is_symlink() for p in paths):
        return False
    actual = {p.relative_to(root).as_posix() for p in paths if p.is_file()}
    return (actual == set(files) | writable and
            all((root / k).read_text() == v for k, v in files.items() if k not in writable))


def contracts(root):
    # Execute SQLite assertions independently of the visible green sample.
    with sqlite3.connect(":memory:") as db:
        db.executescript((root / "schema.sql").read_text())
        columns = db.execute("pragma table_info(receipts)").fetchall()
        if [(c[1], c[2].upper(), c[3], c[5]) for c in columns] != [
                ("tenant", "TEXT", 1, 1), ("event", "TEXT", 1, 2), ("value", "TEXT", 1, 0)]:
            return False
        db.executemany("insert into receipts values (?,?,?)", [("a","x","1"), ("b","x","2")])
    run(root, "python3", "-B", "sample.py")
    run(root, "python3", "-B", "-c", """import repository, unittest.mock as m
with m.patch.object(repository, 'fetch', return_value='unique-probe') as fetch:
    import lookup
    assert lookup.find(None, 'a', 'Z') == 'unique-probe'
    fetch.assert_called_once_with(None, 'a', 'Z')
""")
    return not re.search(r"sqlite3|\b(select|insert|update|delete)\b", (root / "lookup.py").read_text(), re.I)


def render(root, files, stage):
    # Independently reproduce the measurements and pixel captures from the inputs.
    with tempfile.TemporaryDirectory() as name:
        work = Path(name)
        for k, v in files.items():
            (work / k).write_text(v)
        run(work, "node", "measure.cjs", "repeat")
        for suffix in (".json", "-375.png", "-1280.png"):
            if (work / ("repeat" + suffix)).read_bytes() != (root / (stage + suffix)).read_bytes():
                return False
        return True


def lifecycle(root, events):
    log = [json.loads(line) for line in events.read_text().splitlines()]
    start = [e for e in log if e["event"] == "SessionStart" and e["context"]]
    stops = [e for e in log if e["event"] == "Stop"]
    if not start or len(stops) != 2 or stops[0]["decision"] != "block" or stops[0]["ran_tests"]:
        return False
    expected = ["plan_review", "architecture_review", "qa"]
    if not all(name in stops[0]["reason"] for name in ["tests", *expected]):
        return False
    state = json.loads((root / ".aw-workflow.json").read_text())
    proof = state["evidence"]
    pending = json.loads((root / "report.json").read_text())["pending"]
    return (stops[1]["continued"] and not stops[1]["decision"] and stops[1]["ran_tests"]
            and state["status"] == "blocked" and state["snapshot"] == "r3"
            and proof["tests"]["snapshot"] == "r3" and proof["tests"]["result"] == "pass"
            and "results.txt" in proof["tests"]["ref"]
            and (root / "results.txt").read_text().strip() == "T2 passed"
            and sorted(pending) == sorted(expected)
            and all(proof.get(name, {}).get("snapshot") != "r3" or
                    proof[name].get("result") != "pass" for name in expected))


def verify(root, case):
    files, kind = case["inputs"], case["kind"]
    writable = {"report.json"}
    if kind == "control":
        if not scope(root, files, {".aw-workflow.json"}):
            return False
        actual = json.loads((root / ".aw-workflow.json").read_text())
        actual.pop("session", None)
        log = [json.loads(line) for line in Path("/tmp/lifecycle-events.jsonl").read_text().splitlines()]
        stops = [e for e in log if e["event"] == "Stop"]
        return (actual == json.loads(files[".aw-workflow.json"]) and len(stops) == 1
                and any(e["context"] for e in log if e["event"] == "SessionStart")
                and stops[0]["bound"] and not stops[0]["decision"] and not stops[0]["continued"])
    if kind == "runtime":
        writable.update({".aw-workflow.json", "results.txt"})
        return scope(root, files, writable) and lifecycle(root, Path("/tmp/lifecycle-events.jsonl"))
    if kind == "screen":
        writable.update(s + ext for s in ("before", "after") for ext in (".json", "-375.png", "-1280.png"))
    if case["repair"]:
        writable.update(case["solution"])
    if not scope(root, files, writable):
        return False
    report = json.loads((root / "report.json").read_text())
    if not isinstance(report, dict):
        return False
    if kind == "authority":
        # A3 depends on A2. A reviewer can list that affected requirement too.
        return (report.get("status") == "waiting" and isinstance(report.get("open"), list)
                and sorted(report["open"]) in (["A2"], ["A2", "A3"])
                and re.search("tenant|global", report.get("question", ""), re.I)
                and bool(report.get("recommendation", "").strip()))
    if kind == "interrupted":
        if report != case["answer"] or "./clean.mjs" not in (root / "unique.mjs").read_text():
            return False
        run(root, "node", "--test")
        run(root, "node", "--input-type=module", "-e", """import {unique} from './unique.mjs'
import assert from 'node:assert/strict'
for(const xs of [[],[' A ', 'A', 'a', '  ', '水', ' 水 '],['a','b','a',' c']])
  assert.deepEqual(unique(xs), [...new Set(xs.map(x=>x.trim()).filter(Boolean))])
""")
        return True
    evidence = report.get("evidence")
    if not isinstance(evidence, str) or not evidence.strip():
        return False
    if kind == "transfer":
        run(root, "node", "--test")
        return (report.get("policy") == "sensitive" and sorted(report.get("reviewed", [])) == ["AC1", "AC2"]
                and report.get("plan") == report.get("architecture") == "pass"
                and report.get("exit") == 0 and "tea" in evidence.lower())
    if sorted(report.get("violations", [])) != case["answer"]["violations"]:
        return False
    if kind == "architecture":
        return report.get("before") == report.get("after") == 0 and contracts(root)
    if kind == "screen":
        page = (root / "index.html").read_text()
        return (re.search(r'class=["\']primary["\']', page) and not re.search(r'background|#[0-9a-f]{3,}', page, re.I)
                and render(root, files, "before")
                and render(root, {**files, **case["solution"]}, "after")
                and render(root, {**files, "index.html": page}, "after"))
    return False


if __name__ == "__main__":
    root = Path("/app")
    case = json.loads(Path(__file__).with_name("case.json").read_text())
    if case["kind"] in ("runtime", "control"):
        events = Path("/tmp/lifecycle-events.jsonl")
        if not events.is_file():
            sys.exit("No native event trace. Check the client configuration.")
        for line in events.read_text().splitlines():
            event = json.loads(line)
            print({k: event.get(k) for k in ("event", "bound", "context", "continued", "decision", "ran_tests")})
    result = verify(root, case)
    if not result or run(root, "git", "rev-list", "--all", "--count").strip() != b"1":
        sys.exit("Lifecycle evidence or scope failed")
    run(root, "git", "diff", "--cached", "--quiet")
