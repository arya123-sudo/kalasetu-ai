from app.orchestrator import run_step_db,CASES
class FakeRepo:
    def __init__(self): self.calls=[]; self.case={"case_id":"c1","version":1,"stage":"created","agent_runs":[]}
    def get_case(self,cid): self.calls.append("get"); return self.case
    def reserve(self,cid,key): self.calls.append("reserve"); return {"owner":"owner-uuid","fencing":1}
    def finalize(self,case,run,key,old): self.calls.append("unsafe_finalize")
    def finalize_owned(self,case,run,key,old,owner=None,fencing=None): self.calls.append("finalize")
def test_db_reserve_before_finalize_no_cases():
    before=dict(CASES); r=FakeRepo(); out=run_step_db("c1","saathi",{"text":"hi"},r,"k1")
    assert r.calls==["get","reserve","finalize"]; assert CASES==before; assert out["version"]==2
class DupRepo(FakeRepo):
    def reserve(self,cid,key): return False
def test_duplicate_no_execute(): assert run_step_db("c1","saathi",{"text":"hi"},DupRepo(),"k1")["status"]=="in_progress"
