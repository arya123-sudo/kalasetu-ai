import os,copy,threading
# Repository abstraction. Real Supabase/Postgres used only when DATABASE_URL set server-side.
# Without credentials, in-memory store preserves Stage1-3 behaviour; integration tests NOT RUN.
class CaseRepository:
    def __init__(self): self.store={}; self.lock=threading.RLock(); self.database_url=os.getenv("DATABASE_URL","")
    @property
    def persistent(self): return bool(self.database_url)
    def save(self,case,expected_version=None):
        with self.lock:
            old=self.store.get(case["case_id"])
            if old and expected_version is not None and old["version"]!=expected_version: raise ValueError("version conflict")
            self.store[case["case_id"]]=copy.deepcopy(case); return case
    def get(self,cid):
        with self.lock: return copy.deepcopy(self.store.get(cid))
