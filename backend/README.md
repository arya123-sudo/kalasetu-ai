# KalaSetu AI Backend (Stage 1 foundation)
Independent FastAPI backend. Lyzr is not required. No secrets in repo.
## Run locally
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
curl http://127.0.0.1:8000/health
```
## Test
```bash
cd backend && python -m pytest -q
```
Frontend remains unchanged; feature-flag integration is a later approved stage.
