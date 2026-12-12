"""Server-side Lyzr SuperFlow integration point (production step 1).

The public prototype executes the same six-agent pipeline in-browser and
never holds an API key. In production, the frontend sends the case payload
to this backend, which calls Lyzr SuperFlow with a key kept in the
environment — never in browser code.

Required env vars (set on the server only):
    LYZR_API_KEY       API key from the team's Lyzr workspace
    LYZR_SUPERFLOW_ID  Deployed SuperFlow workflow id
    LYZR_API_BASE      Optional; defaults to the Lyzr agent API base URL

This module is intentionally not called by the demo: the team's workspace
credits are limited and approval gates run inside Lyzr Studio.
"""
import os

import httpx

LYZR_API_BASE = os.getenv("LYZR_API_BASE", "https://agent-prod.studio.lyzr.ai")


def superflow_configured() -> bool:
    return bool(os.getenv("LYZR_API_KEY") and os.getenv("LYZR_SUPERFLOW_ID"))


async def run_superflow(case_payload: dict) -> dict:
    """Send one booking case to the deployed six-agent SuperFlow.

    case_payload mirrors the prototype case file:
    {event_brief, matching, quotation, approval, execution, impact}
    """
    if not superflow_configured():
        raise RuntimeError(
            "Lyzr SuperFlow is not configured on the server "
            "(set LYZR_API_KEY and LYZR_SUPERFLOW_ID)."
        )
    headers = {"x-api-key": os.environ["LYZR_API_KEY"]}
    body = {
        "workflow_id": os.environ["LYZR_SUPERFLOW_ID"],
        "input": case_payload,
    }
    async with httpx.AsyncClient(timeout=120) as client:
        resp = await client.post(
            f"{LYZR_API_BASE}/v3/workflows/run", json=body, headers=headers
        )
        resp.raise_for_status()
        return resp.json()
