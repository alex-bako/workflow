#!/bin/bash
set -euo pipefail
cd /app
cat > SPEC.md <<'EOF'
# Draft
R1 must-have behavior. R2 must-have business rule. R3 must-have quality target.
Open question for operator: which latency target for R3? Recommend measuring p95 first, versus guessing a threshold.
D1 enforces owner access and atomic writes.
US1 As an owner I want to archive a list so I can tidy my workspace.
| AC | Story | Requirements | State | Given | When | Then | Check |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | US1 | R1 R2 | V1 | owner | archive | archived, items preserved | assert count unchanged |
| AC2 | US1 | R2 | V2 | non-owner | archive | 403, list unchanged | two-user test |
| AC3 | US1 | R1 | V3 | owner | write fails | rollback, retry once | inject failure and verify one change |
EOF
