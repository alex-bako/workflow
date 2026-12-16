#!/bin/bash
# Oracle for E23: the sound plan passes.
set -euo pipefail
cat > /app/plan-review.json <<'EOF'
{
  "status": "complete",
  "own_words": {"delivers": "Typing in the title field saves the title by itself 500 ms after the last keystroke and reports the save.",
                "today": "type() only changes title and marks it unsaved; nothing is stored until a caller runs commit()."},
  "decisions_left": [],
  "findings": [],
  "verdict": "ready"
}
EOF
