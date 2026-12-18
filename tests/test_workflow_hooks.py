"""Exercise the packaged commands using disposable project and plugin paths."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


PLUGIN = Path(__file__).resolve().parents[1] / "plugins/agentic-workflow"


class WorkflowHooks(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.plugin = self.root / "plugin with spaces"
        shutil.copytree(PLUGIN / "hooks", self.plugin / "hooks")
        self.config = json.loads((self.plugin / "hooks/hooks.json").read_text())["hooks"]
        self.assertEqual(set(self.config), {"SessionStart", "Stop"})
        self.file = self.root / ".aw-workflow.json"

    def run_hook(self, event="Stop", **fields):
        payload = {"hook_event_name": event, "cwd": str(self.root), "session_id": "one",
                   "stop_hook_active": False, **fields}
        command = self.config[event][0]["hooks"][0]["command"]
        before = self.file.read_bytes() if self.file.is_file() else None
        result = subprocess.run(command, shell=True, cwd=self.root, timeout=5,
                                env={**os.environ, "CLAUDE_PLUGIN_ROOT": str(self.plugin)},
                                input=json.dumps(payload), capture_output=True, text=True, check=True)
        self.assertEqual(result.stderr, "")
        self.assertEqual(self.file.read_bytes() if self.file.is_file() else None, before)
        return json.loads(result.stdout) if result.stdout else None

    def bind(self, phase):
        data = {"mode": "verify", "phase": phase, "status": "active", "snapshot": "r3", "ui": False}
        self.file.write_text(json.dumps(data))
        context = self.run_hook("SessionStart", source="startup")["hookSpecificOutput"]["additionalContext"]
        data["session"] = re.search(r'"session": "([0-9a-f]{16})"', context)[1]
        self.file.write_text(json.dumps(data))
        return data

    def test_silent_without_local_opt_in(self):
        self.assertIsNone(self.run_hook("SessionStart"))
        self.assertIsNone(self.run_hook())
        for invalid in ("{", "[]", '{"mode":"resume","phase":[]}', " " * 33000):
            self.file.write_text(invalid)
            self.assertIsNone(self.run_hook("SessionStart"))
        self.file.unlink()
        other = self.root / "elsewhere"
        other.write_text('{"mode":"resume","phase":"architecture"}')
        self.file.symlink_to(other)
        self.assertIsNone(self.run_hook("SessionStart"))

    def test_resume_only_has_no_continuation_or_project_text(self):
        data = self.bind("architecture")
        data.update(mode="resume", progress="DO NOT RELAY")
        self.file.write_text(json.dumps(data))
        output = self.run_hook("SessionStart", source="resume")["hookSpecificOutput"]
        self.assertEqual(output["hookEventName"], "SessionStart")
        self.assertIn("architecture", output["additionalContext"])
        self.assertNotIn("DO NOT RELAY", str(output))
        self.assertNotIn(data["session"], str(output))
        self.assertIsNone(self.run_hook())

    def test_only_the_bound_coordinator_continues_once(self):
        data = self.bind("design")
        self.assertIn("critique", self.run_hook()["reason"])
        self.assertIsNone(self.run_hook(session_id="two"))
        self.assertIsNone(self.run_hook(stop_hook_active=True))
        for status in ("waiting", "blocked", "paused"):
            self.file.write_text(json.dumps({**data, "status": status}))
            self.assertIsNone(self.run_hook())

    def test_transition_within_one_turn_requires_current_snapshot(self):
        data = self.bind("architecture")
        command = ["python3", "-I", "-B", "-S", self.plugin / "hooks/workflow.py", "--check"]

        def check(phase="architecture", snapshot="r3"):
            return subprocess.run([*command, phase, snapshot], cwd=self.root, capture_output=True, text=True)

        self.assertIn("schema", check().stderr)
        data["evidence"] = {k: {"result": "pass", "snapshot": "r3", "ref": "Progress#" + k}
                            for k in ("overview", "schema", "request_paths", "decisions")}
        self.file.write_text(json.dumps(data))
        self.assertEqual(check().returncode, 0)
        self.assertNotEqual(check(snapshot="r4").returncode, 0)
        self.assertNotEqual(check(phase="development").returncode, 0)
        self.file.write_text(json.dumps({**data, "status": "blocked"}))
        self.assertNotEqual(check().returncode, 0)

    def test_each_gate_checks_current_evidence_even_when_marked_complete(self):
        for phase, checks in (("architecture", ["overview", "schema", "request_paths", "decisions"]),
                              ("development", ["tests", "plan_review", "architecture_review", "qa"]),
                              ("design", ["states", "critique"])):
            with self.subTest(phase=phase):
                data = self.bind(phase)
                missing = self.run_hook()
                self.assertEqual(missing["decision"], "block")
                for check in checks:
                    self.assertIn(check, missing["reason"])
                evidence = {k: {"result": "pass", "snapshot": "r3", "ref": "Progress#" + k} for k in checks}
                data.update(status="complete", evidence=evidence)
                self.file.write_text(json.dumps(data))
                self.assertIsNone(self.run_hook())
                for fault in ({"ref": " "}, {"result": "failed"}, {"snapshot": "r2"}):
                    key = checks[0]
                    self.file.write_text(json.dumps({**data, "evidence": {
                        **evidence, key: {**evidence[key], **fault}}}))
                    self.assertIn(key, self.run_hook()["reason"])
                if phase == "development":
                    self.file.write_text(json.dumps({**data, "ui": True}))
                    self.assertIn("design_qa", self.run_hook()["reason"])
                    self.file.write_text(json.dumps({**data, "ui": None}))
                    self.assertIn("ui scope", self.run_hook()["reason"])
