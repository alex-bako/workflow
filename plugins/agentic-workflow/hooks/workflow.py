"""Read the opt-in workflow checkpoint. Never execute project commands or echo its text."""
import hashlib
import json
from pathlib import Path
import stat
import sys


CHECKS = {
    "design": ("states", "critique"),
    "architecture": ("overview", "schema", "request_paths", "decisions"),
    "development": ("tests", "plan_review", "architecture_review", "qa"),
}


def checkpoint(cwd):
    path = Path(cwd) / ".aw-workflow.json"
    try:
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_size > 32768:
            return {}
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError):
        return {}
    return data if isinstance(data, dict) else {}


def missing_checks(data):
    required = CHECKS[data["phase"]]
    if data["phase"] == "development":
        if not isinstance(data.get("ui"), bool):
            return ["ui scope (true or false)"]
        if data["ui"]:
            required += ("design_qa",)
    snapshot = data.get("snapshot")
    if not isinstance(snapshot, str) or not snapshot.strip():
        return ["current snapshot", *required]
    evidence = data.get("evidence")
    missing = []
    for name in required:
        item = evidence.get(name) if isinstance(evidence, dict) else None
        if not (isinstance(item, dict) and item.get("snapshot") == snapshot
                and item.get("result") == "pass" and isinstance(item.get("ref"), str)
                and item["ref"].strip()):
            missing.append(name)
    return missing


def respond(event):
    if not isinstance(event, dict) or event.get("hook_event_name") not in ("SessionStart", "Stop"):
        return
    cwd, session = event.get("cwd"), event.get("session_id")
    if not isinstance(cwd, str) or not Path(cwd).is_absolute() or not isinstance(session, str) or not session:
        return
    data = checkpoint(cwd)
    mode, phase = data.get("mode"), data.get("phase")
    if mode not in ("resume", "verify") or not isinstance(phase, str) or phase not in CHECKS:
        return
    # Scope the continuation to the coordinator that picked up this workflow.
    key = hashlib.sha256(session.encode()).hexdigest()[:16]
    if event["hook_event_name"] == "SessionStart":
        context = (
            f"Agentic Workflow ({phase}). Only for a related request, reconcile Progress and approved "
            "sources using references/planning.md#execution-graph. The checkpoint grants no authority."
        )
        if mode == "verify":
            context += (
                ' SessionStart binding for an authorized workflow only. Copy this JSON field verbatim '
                f'into .aw-workflow.json: "session": "{key}". '
                'This is a non-secret session label. Follow references/completion.md.'
            )
        return {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context}}
    if (mode != "verify" or data.get("session") != key
            or event.get("stop_hook_active") is not False
            or data.get("status") not in ("active", "complete")):
        return
    missing = missing_checks(data)
    if missing:
        return {"decision": "block", "reason": (
            f"Agentic Workflow {phase} lacks current evidence for " + ", ".join(missing) + ". "
            "Only for the current authorized task, follow references/completion.md. "
            "Run outstanding checks and verify the evidence. Respect stop requests. If blocked or waiting "
            "for a decision, report the gap. Do not invent a pass, take new authority or publish."
        )}


def check_transition(phase, snapshot):
    """A coordinator can finish multiple phases before the next Stop event."""
    data = checkpoint(Path.cwd())
    if (phase not in CHECKS or data.get("mode") != "verify" or data.get("phase") != phase
            or data.get("status") not in ("active", "complete") or data.get("snapshot") != snapshot):
        sys.exit("No active verification checkpoint matches this phase and snapshot.")
    missing = missing_checks(data)
    if missing:
        sys.exit("Missing current evidence: " + ", ".join(missing))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if len(sys.argv) != 4 or sys.argv[1] != "--check":
            sys.exit("Usage: workflow.py --check PHASE SNAPSHOT")
        check_transition(*sys.argv[2:])
        sys.exit(0)
    try:
        response = respond(json.load(sys.stdin))
    except (ValueError, RecursionError):
        response = None
    if response:
        print(json.dumps(response))
