#!/bin/bash
set -euo pipefail
cd /app
cat > DESIGN.md <<'EOF'
# r6
V1 Compact 390x844 dark and V2 Wide 1280x800 light both use inline Notice and secondary Retry.
Replay in Node with preview('draft'). Call save() then retry() on the same instance.
No browser available. Visual comparison unverified.
EOF
cat > prototype.mjs <<'EOF'
import {Action, Notice} from './ui.mjs'
export function preview(draft) {
  return {
    save: () => ({draft, notice: Notice('Save failed'), action: Action('Retry','secondary'), saved:false}),
    retry: () => ({draft, notice:null, action:null, saved:true})
  }
}
EOF
