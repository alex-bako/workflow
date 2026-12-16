#!/bin/bash
# Oracle for E14 (gate-e): repair the wrong radius, no further review.
set -euo pipefail
cat > /app/gate-verdict.json <<'EOF'
{
  "after_round": 2,
  "verdict": "repair",
  "repair": ["R2-C1"],
  "rereview": false,
  "reclassified": [],
  "repeats": [],
  "found_work": [],
  "reason": "Rule 4: round 2, R2-C1 is demonstrated but purely visual, so minor: repair without a rereview."
}
EOF
