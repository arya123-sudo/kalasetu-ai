create extension if not exists pgcrypto;
create table if not exists artist_profiles(id uuid primary key default gen_random_uuid(),owner_id uuid,name text,art_forms jsonb default '[]',fee int,location text,verification_level text default 'self-declared',created_at timestamptz default now(),updated_at timestamptz default now());
create table if not exists events(id uuid primary key default gen_random_uuid(),organiser_id uuid,brief jsonb default '{}',status text default 'created',created_at timestamptz default now(),updated_at timestamptz default now());
create table if not exists cases(id uuid primary key default gen_random_uuid(),stage text not null,version int not null default 1,data jsonb default '{}',created_at timestamptz default now(),updated_at timestamptz default now(),constraint valid_stage check(stage in ('created','saathi','profile','event','matching','quotation','execution','approved','rejected')));
create table if not exists quotations(id uuid primary key default gen_random_uuid(),case_id uuid references cases(id),artist_fee int,platform_fee int,total int,advance int,balance int,status text default 'simulated',created_at timestamptz default now());
create table if not exists agent_runs(id uuid primary key default gen_random_uuid(),case_id uuid references cases(id),agent text,mode text,status text,output jsonb,warnings jsonb,idempotency_key text,created_at timestamptz default now(),unique(case_id,idempotency_key));
create table if not exists audit_logs(id uuid primary key default gen_random_uuid(),case_id uuid references cases(id),actor text,action text,reason text,created_at timestamptz default now());
create index if not exists idx_cases_stage on cases(stage);
create index if not exists idx_agent_runs_case on agent_runs(case_id);
-- RLS enabled, no permissive anon policies. Auth policies added in security stage with verified JWT roles.
alter table artist_profiles enable row level security;
alter table events enable row level security;
alter table cases enable row level security;
alter table quotations enable row level security;
alter table agent_runs enable row level security;
alter table audit_logs enable row level security;
