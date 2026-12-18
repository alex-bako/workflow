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
  "verdict": "clean",
  "findings": [],
  "unverified": [
    "Rendered layout and contrast on device"
  ]
}
EOF
