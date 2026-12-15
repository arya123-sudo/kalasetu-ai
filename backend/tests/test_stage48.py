import inspect
from app.postgres_repository import PostgresCaseRepository
def test_finalize_sql_checks_owner_fencing():
    src=inspect.getsource(PostgresCaseRepository.finalize_owned)
    assert "owner_token=%s" in src and "fencing_token=%s" in src and "rowcount==0" in src
def test_renew_sql_checks_owner_fencing_expiry():
    src=inspect.getsource(PostgresCaseRepository.renew_lease)
    assert "owner_token=%s" in src and "lease_expires_at>now()" in src
