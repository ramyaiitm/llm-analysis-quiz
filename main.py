import os
import json
import logging
from fastapi import FastAPI, Request, HTTPException
from starlette.concurrency import run_in_threadpool
from pydantic import BaseModel
from typing import Optional
import solver

app = FastAPI()


def load_config():
    cfg = {}
    cfg_path = os.path.join(os.getcwd(), "config.json")
    if os.path.exists(cfg_path):
        with open(cfg_path, "r", encoding="utf-8") as f:
            cfg = json.load(f)
    # allow overrides from environment
    cfg["llm_api_key"] = os.environ.get("OPENAI_API_KEY") or cfg.get("llm_api_key")
    cfg["llm_api_url"] = os.environ.get("LLM_API_URL") or cfg.get("llm_api_url")
    return cfg


class QuizRequest(BaseModel):
    email: str
    secret: str
    url: str


@app.on_event("startup")
def startup_event():
    app.state.config = load_config()
    # Log presence of LLM API key without revealing it
    llm_key = app.state.config.get("llm_api_key")
    if llm_key:
        logging.getLogger("uvicorn").info("LLM API key: PRESENT (not shown)")
    else:
        logging.getLogger("uvicorn").warning("LLM API key: NOT CONFIGURED. Set OPENAI_API_KEY to enable LLM calls.")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/solve")
async def solve(req: QuizRequest):
    cfg = app.state.config

    # Use the validated Pydantic model so OpenAPI/Swagger shows the request body.
    body = req.dict()

    # Basic validation (Pydantic already enforces types, but double-check values)
    email = body.get("email")
    secret = body.get("secret")
    url = body.get("url")
    if not email or not secret or not url:
        raise HTTPException(status_code=400, detail="Missing required fields: email, secret, url")

    # Verify secret
    expected = cfg.get("secret")
    if expected and secret != expected:
        raise HTTPException(status_code=403, detail="Invalid secret")

    # run blocking solver in a threadpool so Playwright's sync API
    # does not run inside the asyncio event loop.
    result = await run_in_threadpool(solver.solve_quiz, body, cfg)
    return result
