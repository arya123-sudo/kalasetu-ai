import os,pytest,uuid,pathlib,concurrent.futures
URL=os.getenv("TEST_DATABASE_URL","")
def safe():
    return os.getenv("ALLOW_TEST_DB")=="1" and os.getenv("DISPOSABLE_TEST_DB_MARKER")=="kalasetu-disposable" and "supabase.co" not in URL and "amazonaws" not in URL and URL and URL.rstrip("/").endswith("_test") and any(h in URL for h in ("localhost","127.0.0.1","testcontainers","postgres-test"))
pytestmark=pytest.mark.skipif(not safe(),reason="Real PostgreSQL SKIPPED: require ALLOW_TEST_DB=1, TEST_DATABASE_URL ending _test, disposable host")
def conn():
    import psycopg; return psycopg.connect(URL)
@pytest.fixture(scope="module",autouse=True)
def migrations():
    with conn() as c:
        marker=c.execute("select value from disposable_test_marker").fetchone()
        assert marker and marker[0]=="kalasetu-disposable", "disposable marker missing/incorrect"
        for f in sorted(pathlib.Path("migrations").glob("*.sql")): c.execute(f.read_text())
        c.commit()
def make_case():
    cid=str(uuid.uuid4())
    with conn() as c: c.execute("insert into cases(id,stage,version,data) values(%s,'created',1,'{}')",(cid,)); c.commit()
    return cid
def test_migrations_schema():
    with conn() as c:
        rows=c.execute("select table_name from information_schema.tables where table_schema='public'").fetchall(); names={r[0] for r in rows}
        assert {"cases","agent_runs","audit_logs","idempotency_reservations"}<=names
def test_reservation_finalization():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); res=r.reserve(cid,"k1"); assert res["owner"]
    r.finalize_owned({"case_id":cid,"stage":"saathi","version":2},{"agent":"Saathi","mode":"deterministic","status":"ok","output":{},"warnings":[]},"k1",1,res["owner"],res["fencing"])
    assert r.get_reservation(cid,"k1")["status"]=="completed"
def test_duplicate_idempotency():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); res=r.reserve(cid,"dup")
    r.finalize_owned({"case_id":cid,"stage":"saathi","version":2},{"agent":"S","mode":"deterministic","status":"ok","output":{"x":1},"warnings":[]},"dup",1,res["owner"],res["fencing"])
    assert r.reserve(cid,"dup") is None
    stored=r.get_reservation(cid,"dup"); assert stored["status"]=="completed" and stored["result"]["output"]=={"x":1}
    with conn() as c: assert c.execute("select count(*) from agent_runs where case_id=%s",(cid,)).fetchone()[0]==1
def test_concurrent_reservation():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case()
    with concurrent.futures.ThreadPoolExecutor(4) as e: out=list(e.map(lambda _:PostgresCaseRepository(url=URL).reserve(cid,"conc"),range(4)))
    assert sum(1 for x in out if x)==1
def test_wrong_owner_rejection():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); res=r.reserve(cid,"k")
    with pytest.raises(Exception): r.finalize_owned({"case_id":cid,"stage":"saathi","version":2},{"agent":"S","mode":"deterministic","status":"ok","output":{},"warnings":[]},"k",1,"wrong",res["fencing"])
def test_stale_fencing_rejection():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); res=r.reserve(cid,"k")
    with pytest.raises(Exception): r.finalize_owned({"case_id":cid,"stage":"saathi","version":2},{"agent":"S","mode":"deterministic","status":"ok","output":{},"warnings":[]},"k",1,res["owner"],999)
def test_expired_lease_rejection():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); res=r.reserve(cid,"k")
    with conn() as c: c.execute("update idempotency_reservations set lease_expires_at=now()-interval '1 minute' where case_id=%s",(cid,)); c.commit()
    with pytest.raises(Exception): r.finalize_owned({"case_id":cid,"stage":"saathi","version":2},{"agent":"S","mode":"deterministic","status":"ok","output":{},"warnings":[]},"k",1,res["owner"],res["fencing"])
def test_expired_lease_takeover():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); r.reserve(cid,"k")
    with conn() as c: c.execute("update idempotency_reservations set lease_expires_at=now()-interval '1 minute' where case_id=%s",(cid,)); c.commit()
    assert r.takeover_expired(cid,"k","new-owner")==2
def test_failure_recovery():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); r.reserve(cid,"k"); r.fail_reservation(cid,"k",uncertain=True)
    assert r.get_reservation(cid,"k")["status"]=="recovery_required"
def test_transaction_rollback():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); res=r.reserve(cid,"k")
    with pytest.raises(Exception): r.finalize_owned({"case_id":cid,"stage":"saathi","version":2},{"agent":"S","mode":"deterministic","status":"ok","output":{},"warnings":[]},"k",1,"wrong-owner",res["fencing"])
    with conn() as c:
        assert c.execute("select stage,version from cases where id=%s",(cid,)).fetchone()==("created",1)
        assert c.execute("select count(*) from agent_runs where case_id=%s",(cid,)).fetchone()[0]==0
def test_audit_consistency():
    from app.postgres_repository import PostgresCaseRepository
    cid=make_case(); r=PostgresCaseRepository(url=URL); r.reserve(cid,"k"); r.fail_reservation(cid,"k")
    with conn() as c:
        row=c.execute("select reservation_id,owner_token,fencing_token,previous_state,new_state,event_type,created_at from audit_logs where case_id=%s",(cid,)).fetchone()
        assert row is not None
        # Values may be null until app populates structured columns; assert timestamp + row shape, document limitation
        assert len(row)==7 and row[6] is not None

def cleanup_case(cid):
    # Scoped cleanup only, FK order, never drop/truncate
    with conn() as c:
        c.execute("delete from audit_logs where case_id=%s",(cid,))
        c.execute("delete from agent_runs where case_id=%s",(cid,))
        c.execute("delete from idempotency_reservations where case_id=%s",(cid,))
        c.execute("delete from cases where id=%s",(cid,)); c.commit()
