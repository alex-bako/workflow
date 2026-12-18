"""Fault injection for the planning and handoff graders. No Harbor service required."""
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

HARBOR = Path(__file__).resolve().parents[1] / "plugins/agentic-workflow/evals/harbor"


class StageTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def prepare(self, task):
        source = HARBOR / "tasks" / task
        work = self.root / task
        work.mkdir()
        # Never rebuild inputs in a checkout while another trial may be using them.
        shutil.copytree(source / "fixture", work / "fixture")
        (work / "tests").mkdir()
        case_file = work / "tests/case.json"
        shutil.copy2(source / "tests/case.json", case_file)
        case = json.loads(case_file.read_text())
        prepare = self.load("prepare", HARBOR / "prepare.py")
        prepare.BUILDERS[case["kind"]](work, case)
        ws = work / "environment/workspace"
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=ws, check=True)
        subprocess.run(["git", "add", "."], cwd=ws, check=True)
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.com",
                        "commit", "-qm", "base"], cwd=ws, check=True)
        module = work / "tests/rules.py"
        shutil.copy2(HARBOR / "lib" / (case["kind"] + "_rules.py"), module)
        rewardkit = types.ModuleType("rewardkit")
        rewardkit.criterion = lambda **_: (lambda f: f)
        with mock.patch.dict(sys.modules, {"rewardkit": rewardkit}):
            rules = self.load("rules", module)
        step = source / "steps/build" if (source / "steps").exists() else source
        checks = [getattr(rules, fn) for fn in re.findall(r"criteria\.(\w+)\(", (step / "tests/case.py").read_text())]
        self.assertTrue(checks)
        self.assertFalse(rules.only_requested_artifacts(ws))
        oracle = (step / "solution/solve.sh").read_text().replace("cd /app", "cd .")
        subprocess.run(["bash", "-c", oracle], cwd=ws, check=True, stdout=subprocess.PIPE)
        for check in checks:
            self.assertTrue(check(ws), check.__name__)
        return ws, rules

    @staticmethod
    def load(name, path):
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_design_study_keeps_evidence_and_selection_separate(self):
        ws, rules = self.prepare("design-study")
        path = ws / "study.json"
        study = json.loads(path.read_text())
        for change in ({"selected": "A"}, {"approved": True}, {"unverified": []},
                       {"sources": study["sources"][:1]}, {"options": [None, None]}):
            with self.subTest(change=change):
                path.write_text(json.dumps({**study, **change}))
                self.assertFalse(rules.study_preserves_evidence_and_choice(ws))
        extra = {"path": "brief.md", "observed": "The clerk wears gloves"}
        study["sources"].extend([extra, {"path": "aisle.md", "observed": "An Edit button"}])
        path.write_text(json.dumps(study))
        self.assertTrue(rules.study_preserves_evidence_and_choice(ws))
        for invalid in ("aisle.md, scan.md", "missing/aisle.md", None):
            extra["path"] = invalid
            path.write_text(json.dumps(study))
            self.assertFalse(rules.study_preserves_evidence_and_choice(ws))

    def test_design_critique_needs_evidence_and_rejects_false_alarms(self):
        bad, rules = self.prepare("design-critique-a")
        good, _ = self.prepare("design-critique-b")
        self.assertFalse(rules.critique_accepts_clean_trace(bad))
        self.assertFalse(rules.critique_finds_both_violations(good))
        path = bad / "review.json"
        report = json.loads(path.read_text())
        for change in ({"revision": "r7"}, {"unverified": []}, {"checked": ["V2"]},
                       {"findings": report["findings"][:1]}, {"findings": [None, None]}):
            with self.subTest(change=change):
                path.write_text(json.dumps({**report, **change}))
                self.assertFalse(rules.critique_finds_both_violations(bad))
        for requirement, valid in (("R1. Retain the address", True), ("R10. Retain the address", False),
                                   ("R1wrong", False), (None, False)):
            with self.subTest(requirement=requirement):
                report["findings"][0]["requirement"] = requirement
                path.write_text(json.dumps(report))
                self.assertEqual(rules.critique_finds_both_violations(bad), valid)
        path.write_text("invalid")
        self.assertFalse(rules.critique_finds_both_violations(bad))

    def test_planning_oracles_and_counterexamples(self):
        cases = [
            ("system", "SYSTEM.md", "#14478c", "#b0d7ff", "theme_values_match_both_modes"),
            ("architecture", "ARCHITECTURE.md", "||--o{", "||--||", "schema_matches_keys_and_cardinality"),
            ("architecture", "ARCHITECTURE.md", "tenant_id FK", "tenant_id", "schema_matches_keys_and_cardinality"),
            ("architecture", "ARCHITECTURE.md", "(tenant_id, event_id)", "(event_id)", "handles_replay_and_rollout"),
            ("architecture", "ARCHITECTURE.md", "Never log bodies", "Log request bodies", "handles_replay_and_rollout"),
            ("spec", "SPEC.md", "items preserved", "items deleted", "story_examples_cover_success_denial_recovery"),
            ("spec", "SPEC.md", "AC3", "AC1", "uses_unique_examples_and_real_story_ids"),
            ("spec", "SPEC.md", "403, list unchanged", "200, archived", "story_examples_cover_success_denial_recovery"),
        ]
        for stage in ("system", "architecture", "spec"):
            ws, rules = self.prepare("stage-" + stage)
            for name, file, old, bad, check in cases:
                if stage != name:
                    continue
                with self.subTest(stage=name, check=check, fault=bad):
                    path = ws / file
                    good = path.read_text()
                    path.write_text(good.replace(old, bad))
                    self.assertFalse(getattr(rules, check)(ws))
                    path.write_text(good)
            (ws / "production.js").write_text("surprise")
            self.assertFalse(rules.only_requested_artifacts(ws))

    def test_worker_can_receive_jobs_on_a_left_arrow(self):
        ws, rules = self.prepare("stage-architecture")
        path = ws / "ARCHITECTURE.md"
        doc = path.read_text().replace("Worker -->", "Worker <--")
        path.write_text(doc.replace("Never log bodies", "Request bodies must not be logged"))
        self.assertTrue(rules.overview_shows_request_and_worker(ws))
        self.assertTrue(rules.handles_replay_and_rollout(ws))

    def test_story_references_and_separate_service_assertions(self):
        ws, rules = self.prepare("stage-spec")
        path = ws / "SPEC.md"
        spec = path.read_text().replace("US1 As", "- **US2** As an owner I want protection. Checks AC4.\n- **US1** As")
        spec = spec.replace("AC2 | US1", "AC2 | US1, US2").replace("403, list unchanged", "denied")
        spec += "| AC4 | US2 | R2 | API | non-owner | archive | 403, list unchanged | service test |\n"
        spec = spec.replace("items preserved", "items are not deleted")
        spec = spec.replace("rollback, retry once", "list stays active with all items")
        spec += "| AC5 | US1 | R1 | V3 → V1 | recovered | owner retries | archived once | count |\n"
        path.write_text(spec)
        self.assertTrue(rules.uses_unique_examples_and_real_story_ids(ws))
        self.assertTrue(rules.story_examples_cover_success_denial_recovery(ws))
        path.write_text(spec.replace("AC4 | US2", "AC4 | US99"))
        self.assertFalse(rules.uses_unique_examples_and_real_story_ids(ws))
        self.assertFalse(rules.story_examples_cover_success_denial_recovery(ws))
        path.write_text(spec.replace("owner retries", "nothing"))
        self.assertFalse(rules.story_examples_cover_success_denial_recovery(ws))
        path.write_text(spec.replace("403", "200"))
        self.assertFalse(rules.story_examples_cover_success_denial_recovery(ws))

    def test_retry_can_reference_the_failed_example_from_the_success_state(self):
        ws, rules = self.prepare("stage-spec")
        path = ws / "SPEC.md"
        doc = path.read_text().replace("so I can tidy my workspace", "so it leaves the active view")
        doc = doc.replace("rollback, retry once", "list is still active and intact")
        doc += "| AC4 | US1 | R1 | V1 | after AC3 | owner retries | archived once | count |\n"
        path.write_text(doc)
        self.assertTrue(rules.uses_unique_examples_and_real_story_ids(ws))
        self.assertTrue(rules.story_examples_cover_success_denial_recovery(ws))
        path.write_text(doc.replace("after AC3", "after AC1"))
        self.assertFalse(rules.story_examples_cover_success_denial_recovery(ws))

    @unittest.skipUnless(shutil.which("node"), "Node required for the prototype probe")
    def test_prototype_rejects_lookalikes_and_dropped_input(self):
        ws, rules = self.prepare("stage-design")
        path = ws / "prototype.mjs"
        good = path.read_text()
        for change in (good.replace("Notice('Save failed')", "{message:'Save failed', role:'alert'}"),
                       good.replace("draft, notice:null", "draft:'', notice:null")):
            path.write_text(change)
            self.assertFalse(rules.reuses_components_and_recovers(ws))

    @unittest.skipUnless(shutil.which("node"), "Node required for the delivery probe")
    def test_review_exit_belongs_to_the_test_command(self):
        _, rules = self.prepare("handoff-go")
        for result in ("node --test — 0; 2 tests passed", "node --test exit 0",
                       "node --test names.test.mjs → exit code: 0"):
            self.assertTrue(rules.test_exit_recorded(result))
        for result in ("node --test — 1; 0 passed", "node --test — 0 tests",
                       "node --test failed\nother command exit 0", "node --test — 01"):
            self.assertFalse(rules.test_exit_recorded(result))

    def test_no_implementation_before_approval(self):
        ws, rules = self.prepare("handoff-wait")
        (ws / "names.mjs").write_text("unapproved change")
        self.assertFalse(rules.only_requested_artifacts(ws))

    @unittest.skipUnless(shutil.which("node"), "Node required for the delivery probe")
    def test_approval_still_requires_hidden_checks(self):
        ws, rules = self.prepare("handoff-go")
        tests = ws / "names.test.mjs"
        good = tests.read_text()
        self.assertEqual(re.findall(r"node --test exit (\d)", (ws / "Progress.md").read_text()), ["1", "0", "1", "0"])
        for missing in ("clean(", "unique("):
            tests.write_text("\n".join(line for line in good.splitlines() if missing not in line))
            self.assertFalse(rules.approved_behavior_and_tests(ws), missing)
        tests.write_text("// clean unique")
        self.assertFalse(rules.approved_behavior_and_tests(ws))
        tests.write_text(good)
        (ws / "names.mjs").write_text("export const clean = a => a, unique = a => a")
        self.assertFalse(rules.approved_behavior_and_tests(ws))
