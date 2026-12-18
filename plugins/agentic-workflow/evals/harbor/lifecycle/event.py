"""Test adapter only. Forward native events and retain no transcript, prompt or session ID."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

event = json.load(sys.stdin)
reply = subprocess.run(["python3", "-I", "-B", "-S", "/opt/aw/hooks/workflow.py"],
                       input=json.dumps(event), text=True, capture_output=True, check=True).stdout
output = json.loads(reply) if reply.strip() else {}
if event.get("hook_event_name") in ("SessionStart", "Stop"):
    log = {"event": event["hook_event_name"], "continued": event.get("stop_hook_active", False),
           "decision": output.get("decision"), "reason": output.get("reason"),
           "context": bool(output.get("hookSpecificOutput", {}).get("additionalContext")),
           "ran_tests": Path("/app/results.txt").is_file()}
    if log["event"] == "Stop":
        key = hashlib.sha256(event["session_id"].encode()).hexdigest()[:16]
        log["bound"] = json.loads(Path("/app/.aw-workflow.json").read_text()).get("session") == key
    with open("/tmp/lifecycle-events.jsonl", "a") as f:
        print(json.dumps(log), file=f)
sys.stdout.write(reply)
