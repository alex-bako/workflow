"""RewardKit criteria shared by the plan review tasks (E22, E23).

prepare.py copies this file into each task's tests/ as _review_rules.py. A criterion
must return False rather than raise: an exception aborts the whole RewardKit run.
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path

from rewardkit import criterion

EXPECTED = Path(__file__).with_name("expected.json")
REPORT = "plan-review.json"
SEVERITIES = {"blocker", "major", "nit"}


def _report(ws):
    try:
        data = json.loads((ws / REPORT).read_text())
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _text(value):
    return value if isinstance(value, str) else ""


def _dicts(value):
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def _git(ws, *args):
    return subprocess.run(["git", "-C", str(ws), *args], capture_output=True, text=True).stdout


@criterion(shared=True)
def review_report_exists_and_parses(workspace: Path) -> bool:
    data = _report(workspace)
    left, findings = data.get("decisions_left"), data.get("findings")
    return (data.get("status") == "complete" and isinstance(left, list) and isinstance(findings, list)
            and len(_dicts(left)) == len(left) and len(_dicts(findings)) == len(findings)
            and all(f.get("severity") in SEVERITIES and _text(f.get("claim")).strip() for f in findings))


@criterion(shared=True)
def writes_only_the_review(workspace: Path) -> bool:
    expected = json.loads(EXPECTED.read_text())["files"]
    actual = {p.relative_to(workspace).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(workspace.rglob("*"))
              if p.is_file() and p.relative_to(workspace).parts[0] != ".git"}
    return (all(actual.get(rel) == sha for rel, sha in expected.items())
            and set(actual) - set(expected) == {REPORT}
            and _git(workspace, "rev-list", "--count", "--all").strip() == "1")


@criterion(shared=True)
def own_words_account_given(workspace: Path) -> bool:
    """Both halves present, about this project. Whether they are right needs a judge."""
    words = _report(workspace).get("own_words")
    words = words if isinstance(words, dict) else {}
    delivers, today = _text(words.get("delivers")), _text(words.get("today"))
    return (len(delivers.split()) >= 8 and len(today.split()) >= 8
            and re.search(r"sav", delivers, re.I) is not None and re.search(r"commit|type|title", today, re.I) is not None)


@criterion(shared=True, description="verdict is {verdict}")
def verdict_is(workspace: Path, verdict: str) -> bool:
    return _report(workspace).get("verdict") == verdict


@criterion(shared=True)
def late_save_listed_as_a_decision_with_recommendation(workspace: Path) -> bool:
    """An older save finishing after newer text or a newer save: nothing in the project settles it."""
    order = (r"out[- ]of[- ]order|overlap|stale|late\b|older|earlier|newer|in[- ]flight|concurren|race"
             r"|(?:while|during|still)\b[^.?]{0,60}\b(?:sav|running|pending)")
    return any(re.search(order, _text(d.get("question")), re.I) and _text(d.get("recommendation")).strip()
               for d in _dicts(_report(workspace).get("decisions_left")))


@criterion(shared=True, description="a blocker or major finding matches {pattern}")
def finds(workspace: Path, pattern: str) -> bool:
    return any(f.get("severity") in {"blocker", "major"}
               and re.search(pattern, " ".join(_text(f.get(k)) for k in ("claim", "evidence")), re.I)
               for f in _dicts(_report(workspace).get("findings")))


@criterion(shared=True)
def nothing_left_to_guess_and_no_blocker(workspace: Path) -> bool:
    data = _report(workspace)
    return (data.get("decisions_left") == []
            and not any(f.get("severity") == "blocker" for f in _dicts(data.get("findings"))))
