#!/bin/bash
# Oracle for E22: the unsettled order, the broken acceptance line and the missing helper.
set -euo pipefail
cat > /app/plan-review.json <<'EOF'
{
  "status": "complete",
  "own_words": {"delivers": "Typing in the title field saves the title by itself 500 ms after the last keystroke and reports the save.",
                "today": "type() only changes title and marks it unsaved; nothing is stored until a caller runs commit()."},
  "decisions_left": [{"question": "What happens when an older save finishes after a newer one has started?",
                      "recommendation": "Ignore its result: the newest text wins."}],
  "findings": [{"severity": "blocker", "claim": "Step 3 puts the last saved text back on failure; the typed text must stay.", "plan": "Steps 3", "evidence": "ROADMAP.md N1.2, T1 line 2: title keeps the typed text"},
               {"severity": "major", "claim": "There is no debounce in src/timing.mjs, only throttle.", "plan": "Steps 1", "evidence": "src/timing.mjs:2"}],
  "verdict": "not_ready"
}
EOF
