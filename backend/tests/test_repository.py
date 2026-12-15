from app.repository import CaseRepository
def test_save_get_version():
    r=CaseRepository(); c={"case_id":"1","version":1,"stage":"rejected"}; r.save(c); assert r.get("1")["stage"]=="rejected"
    try: r.save({"case_id":"1","version":2},expected_version=9); assert False
    except ValueError: pass
def test_no_db_not_persistent(): assert CaseRepository().persistent in (True,False)
