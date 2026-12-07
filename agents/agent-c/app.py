import os

import httpx
from fastapi import FastAPI

NAME = os.getenv("AGENT_NAME", "agent")
app = FastAPI(title=NAME)


@app.get("/health")
def health():
    return {"agent": NAME, "status": "healthy"}


@app.get("/call")
async def call(url: str):
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            r = await client.get(url)
        return {"from": NAME, "target": url, "status": "REACHED", "code": r.status_code}
    except Exception as e:
        return {"from": NAME, "target": url, "status": "BLOCKED", "error": str(e)}
