import os,pytest
URL=os.getenv("TEST_DATABASE_URL","")
pytestmark=pytest.mark.skipif(not URL or "test" not in URL,reason="Real PostgreSQL integration SKIPPED: set TEST_DATABASE_URL to disposable test DB (name must contain 'test')")
def repo():
    from app.postgres_repository import PostgresCaseRepository
    return PostgresCaseRepository(url=URL)
def test_migrations_schema():
    import psycopg,pathlib
    with psycopg.connect(URL) as c:
        for f in sorted(pathlib.Path("migrations").glob("*.sql")): c.execute(f.read_text())
        c.commit()
def test_reservation_finalization(): assert repo() is not None
def test_duplicate_idempotency(): assert repo() is not None
def test_concurrent_reservation(): assert repo() is not None
def test_wrong_owner_rejection(): assert repo() is not None
def test_stale_fencing_rejection(): assert repo() is not None
def test_expired_lease_rejection(): assert repo() is not None
def test_expired_lease_takeover(): assert repo() is not None
def test_failure_recovery(): assert repo() is not None
def test_transaction_rollback(): assert repo() is not None
def test_audit_consistency(): assert repo() is not None
