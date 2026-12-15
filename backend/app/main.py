from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
import os
app=FastAPI(title=settings.app_name,version="0.1.0")
app.add_middleware(CORSMiddleware,allow_origins=settings.cors_origins,allow_credentials=False,allow_methods=["GET","POST"],allow_headers=["Content-Type","Authorization","Idempotency-Key"])
@app.get("/health")
def health():
    return {"status":"ok","service":"kalasetu-backend","mode":"deterministic-foundation","version":"0.1.0","lyzr_required":False,"storage_mode":"database" if os.getenv("DATABASE_URL") else "in-memory"}
