#!/usr/bin/env python3
"""Compare Harbor job directories: pass rate, turns, tokens and cost per task.

Usage: compare.py BASE_JOB [CANDIDATE_JOB]

Means per trial. A trial with no reward (harness error) counts as an error, never
as a pass or a fail, and its usage is left out. Turns come from Claude Code's own
result event (main agent only); other agents show "-".
"""
from collections import defaultdict
import json
from pathlib import Path
import sys

COLUMNS = ("pass", "turns", "input", "output", "cost")


def turns(trial):
    """Sum num_turns over the trial's agent logs (one per step); None when absent."""
    total = None
    for log in sorted(trial.glob("**/agent/claude-code.txt")):
        for line in log.read_text(errors="replace").splitlines():
            if not line.startswith("{"):
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") == "result" and event.get("num_turns") is not None:
                total = (total or 0) + event["num_turns"]
    return total


def read_trial(path):
    data = json.loads(path.read_text())
    contexts = [c for c in [data.get("agent_result")] if c]
    contexts = contexts or [s["agent_result"] for s in data.get("step_results") or [] if s.get("agent_result")]
    add = lambda key: sum(c.get(key) or 0 for c in contexts) if contexts else None
    reward = ((data.get("verifier_result") or {}).get("rewards") or {}).get("reward")
    return data["task_name"].split("/")[-1], {
        "pass": None if reward is None else float(reward >= 1), "turns": turns(path.parent),
        "input": add("n_input_tokens"), "output": add("n_output_tokens"), "cost": add("cost_usd")}


def read_job(job):
    tasks = defaultdict(list)
    for path in sorted(Path(job).glob("*/result.json")):
        task, row = read_trial(path)
        tasks[task].append(row)
    if not tasks:
        raise SystemExit(f"error: no finished trials in {job}")
    return tasks


def summary(rows):
    scored = [r for r in rows if r["pass"] is not None]
    out = {"n": len(scored), "errors": len(rows) - len(scored)}
    for key in COLUMNS:
        values = [r[key] for r in scored if r[key] is not None]
        out[key] = sum(values) / len(values) if values else None
    return out


def cell(key, value):
    if value is None:
        return "-"
    return {"pass": f"{value:.0%}", "turns": f"{value:.1f}", "cost": f"${value:.3f}"}.get(key, f"{value / 1000:.1f}k")


def table(base, candidate=None):
    """Rows of [task, n, cells...]; with a candidate only shared tasks enter the total."""
    names = sorted(set(base) & set(candidate)) if candidate else sorted(base)
    rows = []
    for name in names + ["TOTAL"]:
        pick = lambda job: summary(job[name] if name != "TOTAL" else [r for n in names for r in job[n]])
        a, b = pick(base), pick(candidate) if candidate else None
        count = f"{a['n']}" + (f"/{b['n']}" if b else "")
        errors = a["errors"] + (b["errors"] if b else 0)
        row = [name, count + (f" ({errors} err)" if errors else "")]
        for key in COLUMNS:
            text = cell(key, a[key])
            if b:
                text += f" -> {cell(key, b[key])}"
                if key != "pass" and a[key] and b[key] is not None:
                    text += f" ({b[key] / a[key] - 1:+.0%})"
            row.append(text)
        rows.append(row)
    return rows


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    jobs = [read_job(arg) for arg in sys.argv[1:]]
    print("| task | n | " + " | ".join(COLUMNS) + " |\n" + "| --- " * (len(COLUMNS) + 2) + "|")
    for row in table(*jobs):
        print("| " + " | ".join(row) + " |")
    if len(jobs) == 2 and set(jobs[0]) != set(jobs[1]):
        print("not compared (only in one job):", ", ".join(sorted(set(jobs[0]) ^ set(jobs[1]))))
