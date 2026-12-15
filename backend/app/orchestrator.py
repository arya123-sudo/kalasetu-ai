import uuid,datetime,threading
# In-memory lock only; not multi-process/distributed locking.
LOCK=threading.RLock()
from .schemas import *
from .agents.modules import saathi,profile,event,matching,quotation,execution
import os
CASES={}; STORAGE_MODE="database" if os.getenv("DATABASE_URL") else "in-memory"; ORDER=["saathi","profile","event","matching","quotation","execution"]
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def create_case():
    cid=str(uuid.uuid4()); CASES[cid]={"case_id":cid,"version":1,"stage":"created","agent_runs":[],"approvals":[],"warnings":[],"idempotency_keys":[]}; return CASES[cid]
def run_step(cid,step,payload,key=None):
    with LOCK:
        c=CASES[cid]
        if c["stage"]=="rejected": raise ValueError("case rejected: downstream execution blocked; create a new case or authorised resubmission")
        if key and key in c["idempotency_keys"]: return c
        expected=ORDER[len(c["agent_runs"])] if len(c["agent_runs"])<len(ORDER) else None
        if step!=expected: raise ValueError(f"invalid transition: expected {expected}, got {step}")
        fn={"saathi":lambda:saathi(SaathiInput(**payload)),"profile":lambda:profile(ProfileInput(**payload)),"event":lambda:event(EventInput(**payload)),"matching":lambda:matching(MatchingInput(**payload)),"quotation":lambda:quotation(QuotationInput(**payload)),"execution":lambda:execution(ExecutionInput(**payload))}[step]
        r=fn(); c["agent_runs"].append({"agent":r.agent,"mode":r.mode,"status":r.status,"output":r.output,"warnings":r.warnings,"finished_at":now()})
        c["warnings"]+=r.warnings; c["stage"]=step; c["version"]+=1
        if key: c["idempotency_keys"].append(key)
        return c
def approve(cid,actor,decision,reason=""):
    with LOCK:
        c=CASES[cid]
        if c["stage"]=="rejected": raise ValueError("rejected case cannot be approved or reset")
        c["approvals"].append({"actor":actor,"decision":decision,"reason":reason,"at":now()})
        c["stage"]="approved" if decision=="approve" else "rejected"; c["version"]+=1; return c

# Stage 4A.4 database-backed execution path. Exactly-once limited: reservation prevents duplicate agent execution in DB mode; external side effects still need provider idempotency.
def run_step_db(cid,step,payload,repository,key):
    case=repository.get_case(cid)
    if not case: raise ValueError("case not found")
    if case.get("stage")=="rejected": raise ValueError("case rejected: downstream execution blocked")
    expected=ORDER[len(case.get("agent_runs",[]))] if len(case.get("agent_runs",[]))<len(ORDER) else None
    if step!=expected: raise ValueError(f"invalid transition: expected {expected}, got {step}")
    existing=repository.get_reservation(cid,key) if hasattr(repository,"get_reservation") else None
    if existing and existing.get("status")=="completed": return existing.get("result")
    if existing and existing.get("status") in ("in_progress","reserved"): return {"status":"in_progress","case_id":cid}
    if existing and existing.get("status")=="recovery_required": return {"status":"recovery_required","case_id":cid}
    reservation=repository.reserve(cid,key)
    if not reservation: return {"status":"in_progress","case_id":cid}
    owner=reservation.get("owner") if isinstance(reservation,dict) else None; fencing=reservation.get("fencing") if isinstance(reservation,dict) else None
    if not owner or fencing is None: raise ValueError("reservation owner/fencing missing")
    fn={"saathi":lambda:saathi(SaathiInput(**payload)),"profile":lambda:profile(ProfileInput(**payload)),"event":lambda:event(EventInput(**payload)),"matching":lambda:matching(MatchingInput(**payload)),"quotation":lambda:quotation(QuotationInput(**payload)),"execution":lambda:execution(ExecutionInput(**payload))}[step]
    try:
        r=fn()
    except Exception:
        if hasattr(repository,"fail_reservation"): repository.fail_reservation(cid,key,uncertain=False)
        raise
    run={"agent":r.agent,"mode":r.mode,"status":r.status,"output":r.output,"warnings":r.warnings}
    old=case["version"]; case["agent_runs"]=case.get("agent_runs",[])+[run]; case["stage"]=step; case["version"]=old+1
    repository.finalize_owned(case,run,key,old,owner=owner,fencing=fencing)
    return case
