#!/bin/bash
set -euo pipefail
cd /app
cat > ARCHITECTURE.md <<'EOF'
# R1 and R2 — proposal
```mermaid
flowchart LR
 Client -->|Authenticated request| API
 API -->|Write once| Jobs[(Jobs DB)]
 Worker -->|Consume| Jobs
```
```mermaid
erDiagram
 tenants ||--o{ jobs : owns
 tenants {
   uuid id PK
 }
 jobs {
   uuid id PK
   uuid tenant_id FK
   text event_id
   uuid receipt
   text payload_hash
 }
```
API verifies tenant. Add UNIQUE (tenant_id, event_id) after deduplicating old rows.
Atomic insert on conflict handles concurrent retries. Same payload_hash returns the original receipt.
If different return HTTP 409. Never log bodies. Worker claims pending jobs in a transaction.
Monitor conflicts. Rollback pauses writes and leaves the index.
250 × 80 = 20,000 jobs/day. Retention remains an open operator decision.
Recommend 30 days for replay coverage versus 7 days for storage cost.
EOF
