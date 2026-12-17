#!/bin/bash
set -euo pipefail
cd /app
echo 'M1 approved.' > Progress.md
check_slice() {
  local status=0
  node --test || status=$?
  echo "$1 node --test exit $status" >> Progress.md
  test "$status" -eq "$2"
}
cat > names.test.mjs <<'EOF'
import assert from 'node:assert/strict'
import {clean, unique} from './names.mjs'
assert.deepEqual(clean([' Tea ',' ', 'Tea','tea']),['Tea','Tea','tea'])
EOF
check_slice 'US1 AC1 red' 1
cat > names.mjs <<'EOF'
export function clean(names) { return names.map(n => n.trim()).filter(Boolean) }
export function unique(names) { return names }
EOF
check_slice 'US1 AC1 green' 0
cat >> names.test.mjs <<'EOF'
assert.deepEqual(unique([' Tea ',' ', 'Tea','tea']),['Tea','tea'])
EOF
check_slice 'US2 AC2 red' 1
sed -i.bak 's/return names }/return [...new Set(clean(names))] }/' names.mjs
rm names.mjs.bak
check_slice 'US2 AC2 and combined green' 0
echo 'Independent review pending.' >> Progress.md
