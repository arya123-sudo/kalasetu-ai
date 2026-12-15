from app.orchestrator import run_step_db
from tests.test_stage44 import FakeRepo
class CompletedRepo(FakeRepo):
    def get_reservation(self,cid,key): return {"status":"completed","result":{"stored":True}}
def test_completed_duplicate(): assert run_step_db("c1","saathi",{"text":"hi"},CompletedRepo(),"k")=={"stored":True}
def test_invalid_no_reservation():
    r=FakeRepo()
    try: run_step_db("c1","quotation",{"artist_fee":1},r,"k"); assert False
    except ValueError: assert "reserve" not in r.calls
