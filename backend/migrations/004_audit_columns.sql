alter table audit_logs add column if not exists reservation_id text;
alter table audit_logs add column if not exists owner_token text;
alter table audit_logs add column if not exists fencing_token bigint;
alter table audit_logs add column if not exists previous_state text;
alter table audit_logs add column if not exists new_state text;
alter table audit_logs add column if not exists event_type text;
-- created_at already exists from 001; existing rows remain compatible with null new columns.
create index if not exists idx_audit_case_event on audit_logs(case_id,event_type);
