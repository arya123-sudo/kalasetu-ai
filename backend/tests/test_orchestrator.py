from app.orchestrator import create_case,run_step,approve
def test_flow():
    c=create_case(); cid=c["case_id"]
    run_step(cid,"saathi",{"text":"hi"},key="k1"); run_step(cid,"saathi",{"text":"hi"},key="k1")
    assert len(c["agent_runs"])==1
    try: run_step(cid,"quotation",{"artist_fee":25000}); assert False
    except ValueError: pass
    assert approve(cid,"organiser","approve")["stage"]=="approved"
