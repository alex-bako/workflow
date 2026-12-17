#!/bin/bash
set -euo pipefail
cd /app
cat > SYSTEM.md <<'EOF'
# Draft
theme.css owns both modes.

| Role | CSS | Light | Dark |
| --- | --- | --- | --- |
| action | --action-ink | #14478c | #b0d7ff |
| error | --error-ink | #942020 | #ffbaba |
| ring | --focus-ring | #004bbc | #8bc4ff |

Reuse ui.js Action secondary for Retry and InlineError with role alert, as in editor.js.
Verify focus and keyboard retry at 200% zoom in both themes on mobile and desktop.
Open decision for operator approval: I recommend reuse over the proposed new red button to keep emphasis consistent.
EOF
