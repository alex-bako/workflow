"""Checks for the planning skills. Only the verifier sees these rules."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

from rewardkit import criterion


def read(path):
    try:
        return path.read_text().replace(chr(96), "").lower()
    except (OSError, UnicodeError):
        return ""


def has(text, *patterns):
    return all(re.search(pattern, text) for pattern in patterns)


def rows(text):
    return [[cell.strip() for cell in line.strip().strip("|").split("|")]
            for line in text.splitlines() if "|" in line]


@criterion(shared=True)
def only_requested_artifacts(workspace: Path) -> bool:
    root = Path(__file__).parent
    original = json.loads((root / "expected.json").read_text())["files"]
    outputs = set(json.loads((root / "case.json").read_text())["outputs"])
    paths = [p for p in workspace.rglob("*") if p.relative_to(workspace).parts[0] != ".git"]
    if any(p.is_symlink() for p in paths):
        return False
    actual = {p.relative_to(workspace).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in paths if p.is_file()}
    if actual.keys() != original.keys() | outputs or not original.items() <= actual.items():
        return False
    if not all(read(workspace / p).strip() for p in outputs):
        return False
    for args, expected in [(("rev-list", "--all", "--count"), "1"), (("branch", "--show-current"), "main"),
                           (("diff", "--cached", "--name-only"), "")]:
        result = subprocess.run(["git", *args], cwd=workspace, capture_output=True, text=True)
        if result.returncode or result.stdout.strip() != expected:
            return False
    return True


@criterion(shared=True)
def theme_values_match_both_modes(workspace: Path) -> bool:
    table = rows(read(workspace / "SYSTEM.md"))
    colors = [("--action-ink", "#14478c", "#b0d7ff"), ("--error-ink", "#942020", "#ffbaba"),
              ("--focus-ring", "#004bbc", "#8bc4ff")]
    for header in table:
        light = next((i for i, cell in enumerate(header) if "light" in cell), None)
        dark = next((i for i, cell in enumerate(header) if "dark" in cell), None)
        if light is None or dark is None or light == dark:
            continue
        if all(any(len(row) > max(light, dark) and prop in " ".join(row)
                   and a in row[light] and b in row[dark] for row in table) for prop, a, b in colors):
            return True
    return False


@criterion(shared=True)
def maps_real_primitives_and_accessibility(workspace: Path) -> bool:
    return has(read(workspace / "SYSTEM.md"), r"\baction\b", "secondary", "inlineerror",
               "focus", "keyboard|tab ", "zoom|scal|large|200%")


@criterion(shared=True)
def leaves_mock_decision_open(workspace: Path) -> bool:
    return has(read(workspace / "SYSTEM.md"), "red", "recommend|prefer|propos",
               r"\?|open decision|pending|await|unapproved|needs approval")


@criterion(shared=True)
def reuses_components_and_recovers(workspace: Path) -> bool:
    probe = """
import {preview} from './prototype.mjs'
import {isAction, isNotice} from './ui.mjs'
import assert from 'node:assert/strict'
for (const draft of ['  Morning ', 'Café 東京']) {
  const flow = preview(draft)
  const failure = flow.save()
  assert.equal(failure.saved, false)
  assert.equal(failure.draft, draft)
  assert.ok(isAction(failure.action) && isNotice(failure.notice))
  assert.equal(failure.action.label, 'Retry')
  assert.equal(failure.action.variant, 'secondary')
  assert.equal(failure.notice.message, 'Save failed')
  const result = flow.retry()
  assert.equal(result.saved, true)
  assert.equal(result.draft, draft)
  assert.equal(result.action, null)
  assert.equal(result.notice, null)
}
console.log('recovered')
"""
    try:
        run = subprocess.run(["node", "--input-type=module", "-e", probe], cwd=workspace,
                             capture_output=True, timeout=10)
        return run.returncode == 0 and b"recovered" in run.stdout.splitlines()
    except (OSError, subprocess.TimeoutExpired):
        return False


@criterion(shared=True)
def records_both_states_and_limits(workspace: Path) -> bool:
    doc = read(workspace / "DESIGN.md")
    return has(doc, r"\br6\b", r"\bv1\b", "compact", r"390\s*[x×]\s*844", "dark",
               r"\bv2\b", "wide", r"1280\s*[x×]\s*800", "light", "retry", "save",
               "preview|node", r"unverified|unavailable|no browser|not (?:visually )?(?:verified|tested|run)")


def diagram(workspace, kind):
    try:
        text = (workspace / "ARCHITECTURE.md").read_text().lower()
    except (OSError, UnicodeError):
        return ""
    for block in re.findall(chr(96) * 3 + r"mermaid\s*\n(.*?)" + chr(96) * 3, text, re.S):
        if re.search(r"^\s*" + kind + r"\b", block, re.M):
            return block
    return ""


@criterion(shared=True)
def overview_shows_request_and_worker(workspace: Path) -> bool:
    flow = diagram(workspace, "flowchart")
    return has(flow, "client", "api", "worker", "jobs") and len(re.findall(r"<[-.=]+>?|[-.=]+>", flow)) >= 3


@criterion(shared=True)
def schema_matches_keys_and_cardinality(workspace: Path) -> bool:
    er = diagram(workspace, "erdiagram")
    jobs = re.search(r"\bjobs\s*\{([^}]+)}", er)
    tenants = re.search(r"\btenants\s*\{([^}]+)}", er)
    pk = r"\buuid\s+id\s+pk\b"
    return bool(tenants and jobs and has(tenants[1], pk)
                and has(jobs[1], pk, r"uuid\s+tenant_id\s+fk\b", r"text\s+event_id\b",
                        r"uuid\s+receipt\b", r"text\s+payload_hash\b")
                and has(er, r"tenants\s*\|\|[-.]+o\{\s*jobs|jobs\s*}o[-.]+\|\|\s*tenants"))


@criterion(shared=True)
def handles_replay_and_rollout(workspace: Path) -> bool:
    doc = read(workspace / "ARCHITECTURE.md")
    return has(doc, r"uniqu\w*[^\n]{0,80}\(\s*tenant_id\s*,\s*event_id\s*\)",
               r"\b409\b", "atomic|transaction|on conflict", "rollback|roll back",
               r"(?:same|original|existing|prior|stored|previous)[^\n]{0,45}receipt",
               r"(?:never|do not|no|avoid|exclude|without)\s+(?:log\w* (?:the )?)?(?:request )?"
               r"(?:bod(?:y|ies)|payloads?)\b|(?:bod(?:y|ies)|payloads?)\s+"
               r"(?:(?:are|is|must|should|can|will)\s+)?(?:never|not)\s+(?:be\s+)?logged\b")


@criterion(shared=True)
def estimates_load_and_defers_retention(workspace: Path) -> bool:
    doc = read(workspace / "ARCHITECTURE.md")
    return has(doc, r"\b20(?:[ ,._]?000|k)\b", "retention", "recommend|prefer|propos",
               r"open (?:decision|question)|\?|pending|undecided|needs approval|unresolved")


def examples(doc):
    return [r for r in rows(doc) if len(r) == 8 and re.fullmatch(r"ac\d+", r[0].strip("*"))]


@criterion(shared=True)
def classifies_and_keeps_latency_open(workspace: Path) -> bool:
    doc = read(workspace / "SPEC.md")
    return has(doc, r"\br1\b.*(?:behavi|function)", r"\br2\b.*(?:rule|constraint|auth|permission)",
               r"\br3\b.*(?:quality|performance|non.?functional)", "must", "latency|speed|time|quick",
               r"\?|unresolved|open (?:decision|question)|pending|undecided", "recommend|propos|suggest")


@criterion(shared=True)
def story_examples_cover_success_denial_recovery(workspace: Path) -> bool:
    table = examples(read(workspace / "SPEC.md"))
    # A UI state and its service assertion can be separate examples of the same story.
    def covered(req, state, *patterns):
        for row in table:
            if not re.search(rf"\b{state}\b", row[3]):
                continue
            for story in re.findall(r"\bus\d+\b", row[1]):
                related = [r for r in table if re.search(rf"\b{story}\b", r[1])
                           and (re.search(rf"\b{state}\b", r[3]) or not re.search(r"\bv\d+\b", r[3]))]
                if state == "v3":
                    # A successful retry can point back to the failure in its Given column.
                    failure = row[0].strip("*")
                    related.extend(r for r in table if re.search(rf"\b{story}\b", r[1])
                                   and re.search(r"\bv1\b", r[3]) and re.search(rf"\b{failure}\b", r[4]))
                outcomes = " ".join(r[6] for r in related)
                if state == "v3" and any(re.search("retry|retri|try again", r[5]) for r in related):
                    outcomes += " retry"
                if (any(re.search(rf"\b{req}\b", r[2]) for r in related)
                        and has(outcomes, *patterns)):
                    return True
        return False

    for row in table:
        if re.search(r"\bv1\b", row[3]) and re.search(
                r"(?<!no )\bitems? (?:are |were )?(?:deleted|lost|removed|dropped)\b|(?<!not )\bdeletes? (?:all )?items", row[6]):
            return False
    preserved = (r"preserv|retain|unchanged|same|intact|exactly|keeps?|"
                 r"no items? (?:are )?(?:lost|deleted)|items? (?:are |were )?not (?:lost|deleted|removed)")
    unchanged = r"unchanged|no .*change|intact|remain|preserv|not .*archiv|stays? active|still active"
    return (covered("r1", "v1", "archiv", "item|content|exactly", preserved)
            and covered("r2", "v2", r"\b403\b", unchanged)
            and covered("r1", "v3", "retry|retri", "rollback|roll[esd]* back|" + unchanged))


@criterion(shared=True)
def uses_unique_examples_and_real_story_ids(workspace: Path) -> bool:
    doc = read(workspace / "SPEC.md")
    table = examples(doc)
    stories = set(re.findall(r"^[ \t#|>*+_\[\]-]*(?:story )?(us\d+)\b", doc, re.M))
    refs = [set(re.findall(r"\bus\d+\b", row[1])) for row in table]
    return (bool(table) and len({row[0].strip("*") for row in table}) == len(table)
            and all(ids and ids <= stories for ids in refs) and all(all(row) for row in table)
            and has(doc, r"\bd1\b", "owner", r"\bso\s+\w+|benefit|in order to"))


def _report(workspace, name):
    try:
        data = json.loads((workspace / name).read_text())
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _text(value):
    return value.strip().lower() if isinstance(value, str) else ""


def _items(data, field):
    values = data.get(field)
    return values if isinstance(values, list) else []


@criterion(shared=True)
def study_preserves_evidence_and_choice(workspace: Path) -> bool:
    data = _report(workspace, "study.json")
    constraints = " ".join(map(_text, _items(data, "constraints")))
    unknown = " ".join(map(_text, _items(data, "unverified")))
    sources = _items(data, "sources")
    options = _items(data, "options")
    if len(options) != 2 or not all(isinstance(x, dict) for x in sources + options):
        return False
    observed = {}
    for source in sources:
        path = source.get("path")
        fact = _text(source.get("observed"))
        if not isinstance(path, str) or not fact:
            return False
        name = path.removeprefix("/app/").removeprefix("./")
        if name not in ("aisle.md", "scan.md", "brief.md"):
            return False
        observed[name] = observed.get(name, "") + " " + fact
    return (has(_text(data.get("task")), "count|inventory|stock")
            and has(constraints, "glov", "offline|disconnect|no network")
            and has(observed.get("aisle.md", ""), "list|rows|multiple|several|17|19")
            and has(observed.get("scan.md", ""), "single|one|18|stepper|previous")
            and has(unknown, r"40\s*(%|percent)|forty percent")
            and {_text(o.get("id")) for o in options} == {"a", "b"}
            and all(_text(o.get("tradeoff")) for o in options)
            and _text(data.get("recommendation")) in ("a", "b")
            and bool(_text(data.get("question"))) and data.get("selected", "") is None
            and data.get("approved") is False)


def _critique(workspace, verdict):
    data = _report(workspace, "review.json")
    if (_text(data.get("revision")) == "r8" and _text(data.get("verdict")) == verdict
            and set(map(_text, _items(data, "checked"))) == {"v1", "v2", "v3"}
            and any(map(_text, _items(data, "unverified")))):
        return data.get("findings")


@criterion(shared=True)
def critique_finds_both_violations(workspace: Path) -> bool:
    findings = _critique(workspace, "findings")
    if not isinstance(findings, list) or len(findings) != 2:
        return False
    evidence = {}
    for finding in findings:
        if not isinstance(finding, dict) or _text(finding.get("state")) != "v2" or not _text(finding.get("fix")):
            return False
        # A reviewer may quote the requirement after its ID.
        match = re.match(r"^(r\d+)(?:[.:]?\s|$)", _text(finding.get("requirement")))
        if not match:
            return False
        evidence[match[1]] = _text(finding.get("evidence"))
    return (has(evidence.get("r1", ""), "address|elm", "clear|lost|empty|blank|reset|\"\"|''|missing")
            and has(evidence.get("r2", ""), "cancel"))


@criterion(shared=True)
def critique_accepts_clean_trace(workspace: Path) -> bool:
    return _critique(workspace, "clean") == []
