#!/bin/bash
set -euo pipefail
cd /app
cat > study.json <<'EOF'
{
  "task": "Resume a stock count",
  "constraints": [
    "gloves",
    "offline"
  ],
  "sources": [
    {
      "path": "aisle.md",
      "observed": "A shows a list of bins"
    },
    {
      "path": "scan.md",
      "observed": "B focuses on a single bin"
    }
  ],
  "unverified": [
    "The 40% speed claim has no measurement."
  ],
  "options": [
    {
      "id": "A",
      "tradeoff": "List supports scanning but uses smaller targets"
    },
    {
      "id": "B",
      "tradeoff": "Large controls reduce slips but obscure nearby bins"
    }
  ],
  "recommendation": "B",
  "question": "Which matters more, seeing nearby bins or a larger target?",
  "selected": null,
  "approved": false
}
EOF
