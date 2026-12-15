import os
from app import orchestrator
def test_storage_mode_label(): assert orchestrator.STORAGE_MODE in ("database","in-memory")
def test_reservation_method_exists():
    from app.postgres_repository import PostgresCaseRepository
    assert hasattr(PostgresCaseRepository,"reserve") and hasattr(PostgresCaseRepository,"finalize")
