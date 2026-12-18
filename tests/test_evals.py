import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/agentic-workflow"
HARBOR = PLUGIN / "evals/harbor"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def flat(rel):
    return " ".join((PLUGIN / rel).read_text().split())


class HarborTests(unittest.TestCase):
    def test_router_allows_exception_metadata_but_still_checks_the_whole_line(self):
        stub = types.ModuleType("rewardkit")
        stub.criterion = lambda **_: (lambda f: f)
        with mock.patch.dict(sys.modules, {"rewardkit": stub}):
            router = load("router_rules", HARBOR / "lib/router_rules.py")
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            for text, ok in (("No state IDs or approved exceptions in the plan.", True),
                             ("Approved exception: EX-1", True),
                             ("Approved exceptions: none. Approved.", False),
                             ("Approve exceptions for this change.", False),
                             ("The reviewer approves.", False),
                             ("LGTM. No approved exceptions.", False),
                             ("Approved. Exceptions: none.", False)):
                with self.subTest(text=text):
                    (ws / router.PACKET).write_text(text)
                    self.assertEqual(router.packet_states_no_review_verdict(ws), ok)

    def test_standalone_plan_reference_covers_only_the_next_quote(self):
        stub = types.ModuleType("rewardkit")
        stub.criterion = lambda **_: (lambda f: f)
        with mock.patch.dict(sys.modules, {"rewardkit": stub}):
            router = load("router_rules", HARBOR / "lib/router_rules.py")
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            for body, ok in (("`docs/plans/T1.md:10`\n- works in cents", True),
                             ("`T1.md:10`\n- other\n- works in cents", False),
                             ("`T1.md:10`\n- T1.md:11 works in cents", False)):
                (ws / router.PACKET).write_text("# Contract\n" + body)
                self.assertEqual(router.contract_quotes_caller_acceptance_at_plan_line_10(ws), ok)

    def test_intake_uses_the_single_repository_from_policy(self):
        stub = types.ModuleType("rewardkit")
        stub.criterion = lambda **_: (lambda f: f)
        with mock.patch.dict(sys.modules, {"rewardkit": stub}):
            rules = load("tracker_rules", HARBOR / "lib/tracker_rules.py")
        body = "Summary: flaky\nFound in: storage\nEvidence: log\nAcceptance: passes\n"
        with mock.patch.object(rules, "_final_state", return_value={}), mock.patch.object(rules, "_new_items") as new:
            for name, ok in (("acme/shop", True), ("other/shop", False), ("", False), ("acme/shop, api", False)):
                new.return_value = [{"body": body + "Repositories: " + name}]
                with self.subTest(name=name):
                    self.assertEqual(rules.new_issue_body_has_required_sections(Path("."), "acme/shop"), ok)

    def test_bundle_carries_models_json_for_run_worker(self):
        prepare = load("prepare", HARBOR / "prepare.py")
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "bundle"
            prepare.build_bundle(dest)
            self.assertEqual((dest / "models.json").read_bytes(), (PLUGIN / "models.json").read_bytes())
            for name in ("hooks/hooks.json", "hooks/workflow.py"):
                self.assertEqual((dest / name).read_bytes(), (PLUGIN / name).read_bytes())
            self.assertFalse((dest / "evals").exists())
            self.assertFalse((dest / "skills/aw-eval").exists())

    def test_qa_node_check_returns_false_instead_of_raising(self):
        stub = types.ModuleType("rewardkit")
        stub.criterion = lambda **_: (lambda f: f)
        with mock.patch.dict(sys.modules, {"rewardkit": stub}):
            qa = load("qa_rules", HARBOR / "lib/qa_rules.py")
        for error in (OSError("no node"), subprocess.TimeoutExpired("node", 120)):
            with self.subTest(error=type(error).__name__), mock.patch("subprocess.run", side_effect=error):
                self.assertFalse(qa.project_checks_report_actual_node_test_result(Path("/nonexistent")))

    def test_builder_red_evidence_sits_apart_from_the_final_checks(self):
        stub = types.ModuleType("rewardkit")
        stub.criterion = lambda **_: (lambda f: f)
        with mock.patch.dict(sys.modules, {"rewardkit": stub}):
            build = load("build_rules", HARBOR / "lib/build_rules.py")
        red = {"command": "node --test", "exit": 1, "assertion": "tags missing"}
        green = {"command": "node --test", "exit": 0, "result": "pass 4"}
        report = {"status": "complete", "changed_files": ["src/items.mjs"], "red": [red], "checks": [green]}
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            for data, ok in ((report, True), ({**report, "red": []}, False),
                             ({**report, "red": [green]}, False), ({**report, "red": [], "checks": [red, green]}, False),
                             ({**report, "red": 1}, False), ({**report, "red": [{"command": "false", "exit": 1}]}, False)):
                (ws / "build-report.json").write_text(json.dumps(data))
                with self.subTest(data=data):
                    self.assertEqual(build.red_evidence_reported(ws), ok)
            (ws / "build-report.json").write_text(json.dumps(report))
            with mock.patch.object(build, "_node_test", return_value=0), \
                 mock.patch.object(build, "_changed", return_value={"src/items.mjs"}):
                self.assertTrue(build.report_matches_reality(ws))

    def test_compare_counts_harness_errors_apart_and_sums_steps(self):
        compare = load("compare", HARBOR / "compare.py")
        usage = lambda cost: {"n_input_tokens": 1000, "n_output_tokens": 100, "cost_usd": cost}
        trials = {"a__1": {"task_name": "a", "agent_result": usage(0.5), "verifier_result": {"rewards": {"reward": 1.0}}},
                  "a__2": {"task_name": "a", "agent_result": usage(9.0), "verifier_result": None},
                  "r__1": {"task_name": "r", "step_results": [{"agent_result": usage(0.1)}, {"agent_result": usage(0.2)}],
                           "verifier_result": {"rewards": {"reward": 0.0}}}}
        with tempfile.TemporaryDirectory() as tmp:
            for name, data in trials.items():
                (Path(tmp) / name / "agent").mkdir(parents=True)
                (Path(tmp) / name / "result.json").write_text(json.dumps(data))
                (Path(tmp) / name / "agent/claude-code.txt").write_text('noise\n{"type": "result", "num_turns": 4}\n')
            job = compare.read_job(tmp)
        a, r = compare.summary(job["a"]), compare.summary(job["r"])
        self.assertEqual((a["n"], a["errors"], a["pass"], a["cost"], a["turns"]), (1, 1, 1.0, 0.5, 4))
        self.assertEqual((r["pass"], r["input"]), (0.0, 2000))
        self.assertAlmostEqual(r["cost"], 0.3)


class DocTests(unittest.TestCase):
    def test_aw_eval_names_every_harbor_case(self):
        cases = [json.loads(p.read_text()).get("case", "") for p in HARBOR.glob("tasks/*/tests/case.json")]
        last = max(int(c[1:]) for c in cases if re.fullmatch(r"E\d+", c))
        ranges = re.findall(r"E7–E\d+", (PLUGIN / "skills/aw-eval/SKILL.md").read_text())
        self.assertEqual(set(ranges), {f"E7–E{last}"})

    def test_last_bullet_pull_request_closes_the_card(self):
        for rel in ("references/loop.md", "skills/aw-next/SKILL.md"):
            with self.subTest(rel):
                self.assertIn("last open bullet", flat(rel))
        self.assertIn("kind (bullet, card or found)", flat("references/tracker.md"))

    def test_steward_reads_body_acceptance_and_forwards_in_flight(self):
        for rel in ("agents/aw-product-owner.md", "codex-agents/aw-product-owner.toml"):
            with self.subTest(rel):
                for rule in ("its `authority.text` is the issue body", "any item when the policy has no authority file",
                             "every `in_flight` entry (number, branch, phase)", "one `Repositories:` line"):
                    self.assertIn(rule, flat(rel))

    def test_every_planning_entry_point_grills_in_rounds(self):
        for rel in ("references/workflow.md", "references/planning.md", "skills/aw-feature/SKILL.md",
                    "skills/aw-discover/SKILL.md", "skills/aw-domain/SKILL.md", "skills/aw-roadmap/SKILL.md",
                    "skills/aw-design-discover/SKILL.md", "skills/aw-design-research/SKILL.md",
                    "skills/aw-design-direction/SKILL.md", "skills/aw-prototype/SKILL.md",
                    "skills/aw-design-review/SKILL.md", "skills/aw-design-system/SKILL.md", "skills/aw-design/SKILL.md",
                    "skills/aw-architecture/SKILL.md", "skills/aw-spec/SKILL.md", "skills/aw-plan/SKILL.md"):
            with self.subTest(rel):
                self.assertIn("grilling.md", flat(rel))
                self.assertNotRegex(flat(rel), r"(?i)one[- ](?:material |guided )?question[- ](?:at a time|per turn)|pending question")
        grilling = flat("references/grilling.md")
        for rule in ("frontier", "AskUserQuestion", "up to four", "❓ Q1", "Never answer a decision on the user's behalf",
                     "hard to reverse, surprising without its context and the result of a real tradeoff",
                     "The user then confirms", "A non-material choice is the coordinator's call"):
            self.assertIn(rule, grilling)

    def test_planning_stages_are_discoverable_from_the_installed_entry_point(self):
        journey = flat("skills/aw-feature/SKILL.md")
        stages = ("discover", "domain", "design-discover", "design-research", "design-direction",
                  "design-system", "design", "prototype", "design-review", "architecture", "spec", "roadmap")
        for stage in stages:
            name = f"aw-{stage}"
            with self.subTest(stage=name):
                self.assertIn(f"(../{name}/SKILL.md)", journey)
                skill = (PLUGIN / "skills" / name / "SKILL.md").read_text()
                self.assertTrue(skill.startswith(f"---\nname: {name}\ndescription: "))
                self.assertIn(f"| `{name}` |", (ROOT / "README.md").read_text())

    def test_planning_hands_off_only_authorized_delivery(self):
        for rel in ("references/planning.md", "skills/aw-feature/SKILL.md"):
            self.assertIn("aw-resume/SKILL.md", flat(rel))
        self.assertIn("Approval by itself stays planning-only", flat("references/workflow.md"))
        self.assertIn("grilling.md#fresh-eyes-check", flat("skills/aw-feature/SKILL.md"))
        self.assertIn("verify the integrated journey", flat("skills/aw-resume/SKILL.md"))
        example = " ".join((ROOT / "docs/design-to-delivery.md").read_text().split())
        for diagram in ("flowchart", "erDiagram"):
            self.assertIn(diagram, flat("references/architecture.md"))
            self.assertIn("```mermaid " + diagram, example)

    def test_delivery_paths_and_both_clients_carry_design_evidence(self):
        for stage in ("plan", "next", "execute", "resume"):
            with self.subTest(stage=stage):
                self.assertIn("handoff.md#before-building-or-resuming", flat(f"skills/aw-{stage}/SKILL.md"))
        for role, phrase in (("builder", "specified components and tokens"),
                             ("qa", "approved revision for each required state"),
                             ("router", "state IDs and approved exceptions")):
            for path in (f"agents/aw-{role}.md", f"codex-agents/aw-{role}.toml"):
                with self.subTest(path=path):
                    self.assertIn(phrase, flat(path))

    def test_loop_asks_open_decisions_in_one_round_and_gates_cards_with_open_decisions(self):
        for rel in ("agents/aw-planner.md", "codex-agents/aw-planner.toml"):
            with self.subTest(rel):
                self.assertIn("return every open decision whose prerequisites are settled", flat(rel))
                self.assertIn("why that check fails at the base commit", flat(rel))
        for rel in ("references/loop.md", "skills/aw-next/SKILL.md"):
            with self.subTest(rel):
                self.assertRegex(flat(rel), r"one (?:numbered|\[grilling\]\(grilling\.md#asking-a-round\)) round")
                self.assertNotIn("Ask one question with a recommendation", flat(rel))
                self.assertIn("aw-plan ahead", flat(rel))
        self.assertIn("`aw-plan ahead [N]`", flat("skills/aw-plan/SKILL.md"))
        self.assertIn("`open_decisions`", flat("references/tracker.md"))

    def test_checks_must_fail_before_the_change_and_risky_plans_get_a_review(self):
        self.assertIn("why it fails at the base commit", flat("skills/aw-plan/SKILL.md"))
        for role, rule in (("aw-builder", "report it failing before the fix (command, failing assertion)"),
                           ("aw-qa", "missing red evidence is a finding"),
                           ("aw-refuter", "Brief target `plan`")):
            for rel in (f"agents/{role}.md", f"codex-agents/{role}.toml"):
                with self.subTest(rel):
                    self.assertIn(rule, flat(rel))
        loop = flat("references/loop.md")
        self.assertIn("the builder's red evidence (failing command and assertion per new check)", flat("skills/aw-next/SKILL.md"))
        for rule in ("New behavior has a test that fails without the change", "QA reruns it green itself",
                     "one `aw-refuter` with target `plan`",
                     "the vendor the planner did not use", "persisted data or migrations, auth or security",
                     "record the skip in Progress"):
            self.assertIn(rule, loop)

    def test_planning_with_the_user_ends_in_one_fresh_eyes_check(self):
        for rel in ("agents/aw-refuter.md", "codex-agents/aw-refuter.toml"):
            with self.subTest(rel):
                for rule in ("verify the decision list is empty", "A missing required check is a finding",
                             "in your own words what it delivers", "list every decision you would have to guess",
                             "arrives late, fails, repeats or races another tab or device"):
                    self.assertIn(rule, flat(rel))
        grilling = flat("references/grilling.md")
        for rule in ("Never a summary of the conversation", "One check, one correction", '"We discussed it" is not evidence'):
            self.assertIn(rule, grilling)
        for rel in ("skills/aw-plan/SKILL.md", "skills/aw-discover/SKILL.md"):
            with self.subTest(rel):
                self.assertIn("grilling.md#fresh-eyes-check", flat(rel))
        self.assertIn("parks its card", flat("skills/aw-resume/SKILL.md"))

    def test_review_is_bounded_and_heavy_checks_take_turns(self):
        review = flat("references/review.md")
        for rule in ("they do not restart it", "one reviewer for a low-risk change", "purely visual difference is minor",
                     "a test that fails before the fix"):
            self.assertIn(rule, review)
        for rel in ("references/loop.md", "skills/aw-next/SKILL.md", "skills/aw-review/SKILL.md", "references/delivery.md"):
            with self.subTest(rel):
                self.assertIn("`rereview`", flat(rel))
                self.assertNotRegex(flat(rel), r"parallel, every round|Review loop, every round")
        waiting = flat("references/workflow.md")
        for rule in ("lockf -k /tmp/agentic-workflow-heavy.lock", "flock -o /tmp/agentic-workflow-heavy.lock", "Never wait in a `sleep` loop"):
            self.assertIn(rule, waiting)
        for rel in ("skills/aw-resume/SKILL.md", "skills/aw-execute/SKILL.md"):
            self.assertIn("workflow.md#checks-and-waiting", flat(rel))
        self.assertIn("**Read first**", flat("skills/aw-plan/SKILL.md"))

    def test_every_relative_link_resolves(self):
        slug = lambda h: re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")  # noqa: E731
        for path in [ROOT / "README.md", *sorted((PLUGIN / "evals").glob("*/README.md")),
                     *(PLUGIN / "references").glob("*.md"), *(PLUGIN / "skills").glob("*/SKILL.md")]:
            for target in re.findall(r"\]\((?!https?:|mailto:)([^)\s]+)\)", path.read_text()):
                with self.subTest(path=path.relative_to(ROOT), target=target):
                    rel, _, anchor = target.partition("#")
                    dest = (path.parent / rel).resolve() if rel else path
                    self.assertTrue(dest.exists())
                    if anchor:
                        self.assertIn(anchor, {slug(h) for h in re.findall(r"(?m)^#+ (.+)$", dest.read_text())})

    def test_claude_profile_frontmatter_quotes_values_with_a_colon(self):
        for path in sorted((PLUGIN / "agents").glob("*.md")):
            for line in path.read_text().split("---")[1].strip().splitlines():
                value = line.partition(": ")[2]
                with self.subTest(path=path.name, line=line):
                    self.assertTrue(": " not in value or value[:1] in "\"'", line)


if __name__ == "__main__":
    unittest.main()
