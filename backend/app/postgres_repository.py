import os,json,uuid
# Real PostgreSQL adapter. Requires DATABASE_URL server-side. Service-role bypasses RLS; backend authorization required. Auth/JWT not implemented.
class PostgresCaseRepository:
    def __init__(self,url=None):
        self.url=url or os.getenv("DATABASE_URL","")
        if not self.url: raise ValueError("DATABASE_URL required for database mode")
    def _conn(self):
        import psycopg
        return psycopg.connect(self.url)
    def save_case(self,case,expected_version=None):
        with self._conn() as conn:
            with conn.cursor() as cur:
                if expected_version is None:
                    cur.execute("insert into cases(id,stage,version,data) values(%s,%s,%s,%s) on conflict(id) do update set stage=excluded.stage,version=excluded.version,data=excluded.data,updated_at=now()",(case["case_id"],case["stage"],case["version"],json.dumps(case)))
                else:
                    cur.execute("update cases set stage=%s,version=%s,data=%s,updated_at=now() where id=%s and version=%s",(case["stage"],case["version"],json.dumps(case),case["case_id"],expected_version))
                    if cur.rowcount==0: raise ValueError("version conflict")
            conn.commit()
    def get_case(self,cid):
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute("select data from cases where id=%s for update",(cid,)); row=cur.fetchone(); return row[0] if row else None
    def record_agent_run(self,cid,run,key=None):
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute("insert into agent_runs(case_id,agent,mode,status,output,warnings,idempotency_key) values(%s,%s,%s,%s,%s,%s,%s) on conflict(case_id,idempotency_key) do nothing",(cid,run["agent"],run["mode"],run["status"],json.dumps(run["output"]),json.dumps(run["warnings"]),key))
                inserted=cur.rowcount==1
            conn.commit(); return inserted
    def audit(self,cid,actor,action,reason=""):
        with self._conn() as conn:
            with conn.cursor() as cur: cur.execute("insert into audit_logs(case_id,actor,action,reason) values(%s,%s,%s,%s)",(cid,actor,action,reason))
            conn.commit()
    def reserve(self,cid,key):
        with self._conn() as conn:
            with conn.cursor() as cur:
                owner=str(uuid.uuid4())
                cur.execute("insert into idempotency_reservations(case_id,idempotency_key,status,owner_token,fencing_token,lease_expires_at) values(%s,%s,'in_progress',%s,1,now()+interval '60 seconds') on conflict(case_id,idempotency_key) do nothing",(cid,key,owner))
                reserved={"owner":owner,"fencing":1} if cur.rowcount==1 else None
            conn.commit(); return reserved
    def finalize(self,case,run,key,expected_version):
        # Single transaction: case update + agent run + audit + reservation completion. Rollback on any failure.
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute("update cases set stage=%s,version=%s,data=%s,updated_at=now() where id=%s and version=%s",(case["stage"],case["version"],json.dumps(case),case["case_id"],expected_version))
                if cur.rowcount==0: raise ValueError("version conflict")
                cur.execute("insert into agent_runs(case_id,agent,mode,status,output,warnings,idempotency_key) values(%s,%s,%s,%s,%s,%s,%s)",(case["case_id"],run["agent"],run["mode"],run["status"],json.dumps(run["output"]),json.dumps(run["warnings"]),key))
                cur.execute("insert into audit_logs(case_id,actor,action,reason) values(%s,'orchestrator',%s,'')",(case["case_id"],run["agent"]))
                cur.execute("update idempotency_reservations set status='completed',result=%s,updated_at=now() where case_id=%s and idempotency_key=%s and status in ('reserved','in_progress')",(json.dumps(run),case["case_id"],key))
                if cur.rowcount==0: raise ValueError("ownership/fencing check failed")
            conn.commit()
    def get_reservation(self,cid,key):
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute("select status,result,owner_token,fencing_token,lease_expires_at from idempotency_reservations where case_id=%s and idempotency_key=%s",(cid,key)); row=cur.fetchone()
                return {"status":row[0],"result":row[1],"owner_token":row[2],"fencing_token":row[3],"lease_expires_at":str(row[4])} if row else None
    def fail_reservation(self,cid,key,uncertain=False):
        status="recovery_required" if uncertain else "failed"
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute("update idempotency_reservations set status=%s,updated_at=now() where case_id=%s and idempotency_key=%s and status in ('reserved','in_progress')",(status,cid,key))
                cur.execute("insert into audit_logs(case_id,actor,action,reason) values(%s,'orchestrator',%s,%s)",(cid,status,key))
            conn.commit()
    def takeover_expired(self,cid,key,new_owner):
        # Atomic takeover only if lease expired by DB time; fencing increments. Uncertain side effects must use recovery_required instead.
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute("update idempotency_reservations set owner_token=%s,fencing_token=fencing_token+1,status='in_progress',lease_expires_at=now()+interval '60 seconds',updated_at=now() where case_id=%s and idempotency_key=%s and lease_expires_at<now() and status in ('reserved','in_progress') returning fencing_token",(new_owner,cid,key))
                row=cur.fetchone()
            conn.commit(); return row[0] if row else None
    def renew_lease(self,cid,key,owner,fencing):
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute("update idempotency_reservations set lease_expires_at=now()+interval '60 seconds',updated_at=now() where case_id=%s and idempotency_key=%s and owner_token=%s and fencing_token=%s and lease_expires_at>now()",(cid,key,owner,fencing))
                ok=cur.rowcount==1
            conn.commit(); return ok
    def finalize_owned(self,case,run,key,expected_version,owner,fencing):
        with self._conn() as conn:
            with conn.cursor() as cur:
                cur.execute("update idempotency_reservations set status='completed',result=%s,updated_at=now() where case_id=%s and idempotency_key=%s and owner_token=%s and fencing_token=%s and status in ('reserved','in_progress') and lease_expires_at>now()",(json.dumps(run),case["case_id"],key,owner,fencing))
                if cur.rowcount==0: raise ValueError("stale owner/fencing rejected")
                cur.execute("update cases set stage=%s,version=%s,data=%s,updated_at=now() where id=%s and version=%s",(case["stage"],case["version"],json.dumps(case),case["case_id"],expected_version))
                if cur.rowcount==0: raise ValueError("version conflict")
                cur.execute("insert into agent_runs(case_id,agent,mode,status,output,warnings,idempotency_key) values(%s,%s,%s,%s,%s,%s,%s)",(case["case_id"],run["agent"],run["mode"],run["status"],json.dumps(run["output"]),json.dumps(run["warnings"]),key))
                cur.execute("insert into audit_logs(case_id,actor,action,reason) values(%s,%s,'completed',%s)",(case["case_id"],owner,json.dumps({"reservation":key,"fencing":fencing,"previous":"in_progress","new":"completed"})))
            conn.commit()
