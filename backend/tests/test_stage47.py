from app.postgres_repository import PostgresCaseRepository
def test_takeover_method(): assert hasattr(PostgresCaseRepository,"takeover_expired")
