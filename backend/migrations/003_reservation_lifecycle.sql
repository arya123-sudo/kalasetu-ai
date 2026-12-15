alter table idempotency_reservations add column if not exists owner_token text;
alter table idempotency_reservations add column if not exists fencing_token bigint default 1;
alter table idempotency_reservations add column if not exists lease_expires_at timestamptz;
-- states: reserved,in_progress,completed,failed,recovery_required. Lease expiry never proves original stopped; uncertain -> recovery_required/manual reconciliation.
