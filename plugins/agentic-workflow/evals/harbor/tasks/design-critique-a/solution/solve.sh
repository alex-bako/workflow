#!/bin/bash
set -euo pipefail
cd /app
cat > review.json <<'EOF'
{
  "revision": "r8",
  "checked": [
    "V1",
    "V2",
    "V3"
  ],
  "verdict": "findings",
  "findings": [
    {
      "state": "V2",
      "requirement": "R1",
      "evidence": "Address was cleared",
      "fix": "Retain the address"
    },
    {
      "state": "V2",
      "requirement": "R2",
      "evidence": "Tab moves to Cancel",
      "fix": "Place Retry next in tab order"
    }
  ],
  "unverified": [
    "Rendered layout and contrast on device"
  ]
}
EOF
