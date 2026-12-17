R1. Client -> API -> Jobs database. The API authenticates the tenant. A Worker
consumes the same jobs table. Keep this architecture. The jobs table belongs
to the existing tenant. One tenant can have zero or many jobs.
R2. For each tenant and event_id return the original receipt on a duplicate.
Reject a replay with different contents with HTTP 409. Concurrent submissions
must enqueue once. Never log the body. Estimate total jobs/day with 250 tenants
and 80 new jobs per tenant daily. I haven't decided the retention period.
Do not assume it. See schema.sql for existing tables. Propose the minimum delta.
