"""Server-side Lyzr SuperFlow integration (production step 1).

Official API (docs.lyzr.ai, verified 12 Dec 2026):
    Base:     https://inference.studio.lyzr.ai/api
    Execute:  POST /workflows/execute   {workflow_id, input: [{...}], environment: "live"}
    Status:   GET  /executions/{id}     -> status, node_outputs, pending_approval
    Approve:  POST /approvals/{id}/resolve  {approved: true, data: {}}
    Auth:     x-api-key header on every request

The public prototype also has a runtime connector panel where the team can
paste the API key into the browser session (never stored in code). In
production this backend holds the key instead:

    LYZR_API_KEY       API key from the team's Lyzr workspace (server env only)
    LYZR_SUPERFLOW_ID  Deployed workflow id (default: team's SuperFlow)
"""
import os

import httpx

LYZR_API_BASE = os.getenv("LYZR_API_BASE", "https://inference.studio.lyzr.ai/api")
DEFAULT_WORKFLOW_ID = "d02471c2-3008-4186-902f-f8d18027b011"


def _headers() -> dict:
    key = os.getenv("LYZR_API_KEY")
    if not key:
        raise RuntimeError("LYZR_API_KEY is not set on the server.")
    return {"x-api-key": key, "Content-Type": "application/json"}


def workflow_id() -> str:
    return os.getenv("LYZR_SUPERFLOW_ID", DEFAULT_WORKFLOW_ID)


async def list_workflows() -> dict:
    """Connection test — lists workflows, consumes no execution credits."""
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(f"{LYZR_API_BASE}/workflows", headers=_headers())
        resp.raise_for_status()
        return resp.json()


async def execute_superflow(trigger_input: dict, environment: str = "live") -> dict:
    """Start the six-agent SuperFlow. Returns {execution_id, status}."""
    body = {
        "workflow_id": workflow_id(),
        "input": [trigger_input],
        "environment": environment,
    }
    async with httpx.AsyncClient(timeout=60) as client:
        resp = await client.post(
            f"{LYZR_API_BASE}/workflows/execute", json=body, headers=_headers()
        )
        resp.raise_for_status()
        return resp.json()


async def execution_status(execution_id: str) -> dict:
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            f"{LYZR_API_BASE}/executions/{execution_id}", headers=_headers()
        )
        resp.raise_for_status()
        return resp.json()


async def resolve_approval(approval_id: str, approved: bool, data: dict | None = None) -> dict:
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            f"{LYZR_API_BASE}/approvals/{approval_id}/resolve",
            json={"approved": approved, "data": data or {}},
            headers=_headers(),
        )
        resp.raise_for_status()
        return resp.json()
