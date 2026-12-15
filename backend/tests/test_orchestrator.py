from app.orchestrator import create_case,run_step,approve
def test_flow():
    c=create_case(); cid=c["case_id"]
    run_step(cid,"saathi",{"text":"hi"},key="k1"); run_step(cid,"saathi",{"text":"hi"},key="k1")
    assert len(c["agent_runs"])==1
    try: run_step(cid,"quotation",{"artist_fee":25000}); assert False
    except ValueError: pass
    assert approve(cid,"organiser","approve")["stage"]=="approved"
import threading
from app.orchestrator import create_case,run_step,approve
def test_rejection_blocks():
    c=create_case(); run_step(c["case_id"],"saathi",{"text":"hi"}); approve(c["case_id"],"artist","reject",reason="unavailable")
    assert c["approvals"][-1]["reason"]=="unavailable"
    for fn in [lambda:run_step(c["case_id"],"profile",{}),lambda:approve(c["case_id"],"organiser","approve")]:
        try: fn(); assert False
        except ValueError: pass
def test_concurrent_idempotent():
    c=create_case(); ts=[threading.Thread(target=lambda:run_step(c["case_id"],"saathi",{"text":"hi"},key="same")) for _ in range(8)]
    [t.start() for t in ts]; [t.join() for t in ts]; assert len(c["agent_runs"])==1
