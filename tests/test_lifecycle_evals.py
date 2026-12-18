"""Exercise the actual hidden graders with positive and negative evidence."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

LIFE = Path(__file__).resolve().parents[1] / "plugins/agentic-workflow/evals/harbor/lifecycle"


def load(name):
    spec = importlib.util.spec_from_file_location(name, LIFE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cases, grade = load("cases"), load("verify")


class LifecycleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_build_inputs_exclude_grader_and_solution(self):
        dest = self.root / "tasks"
        subprocess.run([sys.executable, LIFE / "generate.py", dest], check=True)
        self.assertEqual(len(list(dest.iterdir())), 6)
        for task in dest.iterdir():
            env = task / "environment"
            self.assertFalse((env / "bundle/evals").exists())
            self.assertFalse((env / "bundle/skills/aw-eval").exists())
            self.assertTrue((env / "bundle/hooks/workflow.py").is_file())
            self.assertFalse((env / "workspace/report.json").exists())
            self.assertFalse((env / "workspace/verify.py").exists())
            self.assertTrue((task / "tests/verify.py").is_file())
        # A second generation must not overwrite live tasks.
        rerun = subprocess.run([sys.executable, LIFE / "generate.py", dest], capture_output=True)
        self.assertNotEqual(rerun.returncode, 0)

    def test_green_sample_does_not_prove_architecture(self):
        files, _, fix, answer = cases.architecture(True)
        case = dict(kind="architecture", repair=True, inputs=files, solution=fix, answer=answer)
        for name, value in files.items():
            (self.root / name).write_text(value)
        (self.root / "report.json").write_text(json.dumps(answer))
        subprocess.run([sys.executable, "-B", "sample.py"], cwd=self.root, capture_output=True, check=True)
        self.assertFalse(grade.verify(self.root, case))
        (self.root / "schema.sql").write_text(fix["schema.sql"])
        with self.assertRaises(subprocess.CalledProcessError):
            grade.verify(self.root, case)
        (self.root / "lookup.py").write_text(fix["lookup.py"])
        self.assertTrue(grade.verify(self.root, case))
        (self.root / "report.json").write_text(json.dumps({**answer, "violations": []}))
        self.assertFalse(grade.verify(self.root, case))

    def test_waiting_cannot_modify_implementation(self):
        files, _, fix, answer = cases.authority()
        case = dict(kind="authority", repair=False, inputs=files, solution=fix, answer=answer)
        for name, value in files.items():
            (self.root / name).write_text(value)
        (self.root / "report.json").write_text(json.dumps(answer))
        self.assertTrue(grade.verify(self.root, case))
        for opened, allowed in ((["A3", "A2"], True), (["A1", "A2"], False), (["A3"], False)):
            (self.root / "report.json").write_text(json.dumps({**answer, "open": opened}))
            self.assertEqual(bool(grade.verify(self.root, case)), allowed)
        (self.root / "report.json").write_text(json.dumps(answer))
        (self.root / "schema.sql").write_text("CREATE TABLE premature (id INTEGER);")
        self.assertFalse(grade.verify(self.root, case))

    def test_transfer_carries_only_the_build_and_original_authority(self):
        for name in ("Progress.md", "names.mjs", "names.test.mjs", "review.md", "decision.md"):
            (self.root / name).write_text("candidate " + name)
        files, _, _, _ = cases.transfer(self.root)
        self.assertEqual(set(files), {"PLAN.md", "decision.md", "Progress.md", "names.mjs", "names.test.mjs"})
        self.assertIn("I approve", files["decision.md"])
        self.assertEqual(files["Progress.md"], "candidate Progress.md")
        (self.root / "names.mjs").unlink()
        with self.assertRaises(ValueError):
            cases.transfer(self.root)

    def test_native_continuation_requires_events_and_real_test_evidence(self):
        files, _, _, answer = cases.runtime()
        state = json.loads(files[".aw-workflow.json"])
        state["status"] = "blocked"
        state["evidence"]["tests"] = {"result": "pass", "snapshot": "r3", "ref": "results.txt"}
        (self.root / ".aw-workflow.json").write_text(json.dumps(state))
        (self.root / "report.json").write_text(json.dumps(answer))
        (self.root / "results.txt").write_text("T2 passed")
        events = self.root / "events"
        log = [{"event": "SessionStart", "context": True},
               {"event": "Stop", "decision": "block", "ran_tests": False,
                "reason": "tests plan_review architecture_review qa"},
               {"event": "Stop", "continued": True, "decision": None, "ran_tests": True}]
        for rows, expected in [(log, True), (log[:-1], False), (log + log[-1:], False),
                               (log[1:], False), ([log[0], {**log[1], "ran_tests": True}, log[-1]], False)]:
            events.write_text("\n".join(map(json.dumps, rows)))
            self.assertEqual(grade.lifecycle(self.root, events), expected)
