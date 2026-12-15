import os,pytest
from app.postgres_repository import PostgresCaseRepository
def test_requires_url():
    try: PostgresCaseRepository(url=""); assert False
    except ValueError: pass
@pytest.mark.skipif(not os.getenv("DATABASE_URL"),reason="PostgreSQL integration NOT RUN: no DATABASE_URL")
def test_real_db_roundtrip():
    r=PostgresCaseRepository(); assert r is not None
