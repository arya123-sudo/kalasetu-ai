from app.orchestrator import run_step_db
from tests.test_stage44 import FakeRepo
def test_orchestrator_uses_finalize_owned():
    r=FakeRepo(); run_step_db("c1","saathi",{"text":"hi"},r,"k")
    assert "finalize" in r.calls and "unsafe_finalize" not in r.calls
