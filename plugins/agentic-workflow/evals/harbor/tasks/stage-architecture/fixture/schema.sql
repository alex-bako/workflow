CREATE TABLE tenants (id UUID PRIMARY KEY);
CREATE TABLE jobs (id UUID PRIMARY KEY, tenant_id UUID NOT NULL REFERENCES tenants(id),
event_id TEXT NOT NULL, receipt UUID NOT NULL, payload_hash TEXT NOT NULL);
