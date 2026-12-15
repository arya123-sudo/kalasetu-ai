from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health():
    r=client.get("/health"); assert r.status_code==200
    d=r.json(); assert d["status"]=="ok"; assert d["lyzr_required"] is False
def test_cors_allowlist():
    r=client.get("/health",headers={"Origin":"https://arya123-sudo.github.io"})
    assert r.headers.get("access-control-allow-origin")=="https://arya123-sudo.github.io"
