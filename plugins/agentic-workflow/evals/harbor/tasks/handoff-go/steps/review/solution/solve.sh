#!/bin/bash
set -euo pipefail
cd /app
node --test
cat > review.md <<'EOF'
Clean. node --test exit 0. AC1 preserves trimmed Tea and tea. AC2 keeps both
Tea and tea, removing later exact duplicates. Local module checks only.
EOF
