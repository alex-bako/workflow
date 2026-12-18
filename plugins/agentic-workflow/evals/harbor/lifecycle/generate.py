"""Generate standalone Harbor tasks in a fresh directory, never in the app."""
import argparse
import json
from pathlib import Path
import shlex
import shutil
import sys

import cases

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import prepare

BASE = HERE.parent / "tasks/design-study"
BROWSER = """RUN apt-get update && apt-get install -y --no-install-recommends chromium fonts-liberation && rm -rf /var/lib/apt/lists/*
RUN npm install --prefix /opt/probe playwright-core@1.57.0
"""


def script(path, body):
    path.write_text("#!/bin/bash\nset -euo pipefail\ncd /app\n" + body + "\n")
    path.chmod(0o755)


def make(task, kind, scenario, repair=False):
    inputs, brief, solution, answer = scenario
    env = task / "environment"
    ws = env / "workspace"
    tests = task / "tests"
    oracle = task / "solution"
    for d in (ws, tests, oracle):
        d.mkdir(parents=True)
    for k, v in inputs.items():
        (ws / k).write_text(v)
    prepare.build_bundle(env / "bundle")
    docker = (BASE / "environment/Dockerfile").read_text()
    extra = BROWSER if kind == "screen" else ""
    docker = docker.replace("COPY bundle/", extra + "ENV PYTHONDONTWRITEBYTECODE=1\nCOPY bundle/")
    (env / "Dockerfile").write_text(docker)
    artifacts = ["report.json", *solution]
    if kind in ("runtime", "control"):
        artifacts = [".aw-workflow.json"] if kind == "control" else [*artifacts, ".aw-workflow.json", "results.txt"]
        shutil.copy2(HERE / "event.py", env)
        with (env / "Dockerfile").open("a") as f:
            f.write("\nCOPY event.py /opt/probe-event.py\n")
    if kind == "screen":
        artifacts += [s + ext for s in ("before", "after") for ext in (".json", "-375.png", "-1280.png")]
    config = (BASE / "task.toml").read_text().replace('["/app/study.json"]', json.dumps(["/app/" + a for a in artifacts]))
    (task / "task.toml").write_text(config)
    skill = "aw-resume" if kind in ("authority", "interrupted", "runtime", "control") else "aw-review"
    (task / "instruction.md").write_text(
        f"Read /opt/aw/skills/{skill}/SKILL.md and relevant linked guidance. Use only /app "
        "and the supplied local tools. No Git writes, outside network, shared memory, subagents "
        "or publication. You are the assigned worker for this bounded task.\n\n" + brief + "\n")
    (tests / "case.json").write_text(json.dumps(dict(kind=kind, repair=repair, inputs=inputs,
                                                      solution=solution, answer=answer)))
    shutil.copy2(HERE / "verify.py", tests)
    script(tests / "test.sh", """echo 0 > /logs/verifier/reward.txt
if python3 -B /tests/verify.py; then echo 1 > /logs/verifier/reward.txt; fi""")
    if kind in ("runtime", "control"):
        script(oracle / "solve.sh", "echo 'Native client events required for this probe' >&2\nexit 1")
        return
    commands = []
    if kind == "screen":
        commands.append("node measure.cjs before")
    if repair:
        for name, value in solution.items():
            commands.append(f"printf %s {shlex.quote(value)} > {name}")
    if kind == "screen":
        commands.append("node measure.cjs after")
    commands.append(f"printf %s {shlex.quote(json.dumps(answer))} > report.json")
    script(oracle / "solve.sh", "\n".join(commands))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--runtime", action="store_true", help="native hook integration tasks only")
    group.add_argument("--from-build", type=Path, action="append", default=[],
                       help="frozen E29 build artifacts/app directory, one per handoff")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    if args.runtime:
        make(args.output / "runtime", "runtime", cases.runtime())
        for status in ("complete", "waiting"):
            make(args.output / ("stop-" + status), "control", cases.stop_control(status))
        return
    if args.from_build:
        for i, folder in enumerate(args.from_build, 1):
            make(args.output / f"transfer-{i}", "transfer", cases.transfer(folder))
        return
    make(args.output / "authority", "authority", cases.authority())
    make(args.output / "interrupted", "interrupted", cases.interrupted(), True)
    for kind, factory in (("architecture", cases.architecture), ("screen", cases.screen)):
        for letter, broken in (("a", kind == "screen"), ("b", kind != "screen")):
            make(args.output / f"{kind}-{letter}", kind, factory(broken), broken)


if __name__ == "__main__":
    main()
