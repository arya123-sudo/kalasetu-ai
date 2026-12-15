from app import orchestrator
from tests.test_stage44 import FakeRepo
class Guard(dict):
    def __getitem__(self,k): raise AssertionError("CASES read")
    def __setitem__(self,k,v): raise AssertionError("CASES write")
def test_db_mode_no_cases_access(monkeypatch):
    monkeypatch.setattr(orchestrator,"CASES",Guard())
    assert orchestrator.run_step_db("c1","saathi",{"text":"hi"},FakeRepo(),"k")["version"]==2
