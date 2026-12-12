import time
import os
import secrets
import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, Header, HTTPException, Request
from pydantic import BaseModel, Field
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from slowapi import _rate_limit_exceeded_handler

from src import rag
from src.reliability import CircuitBreaker
from src.response import build_response
from security.guardrails import check_prompt_safety
from monitoring.metrics import record_request, get_metrics

circuit_breaker = CircuitBreaker(failure_threshold=3, recovery_timeout=30)


limiter = Limiter(key_func=get_remote_address)



@asynccontextmanager
async def lifespan(app: FastAPI):
    await asyncio.to_thread(rag.ingest)
    yield


app = FastAPI(
    title="Day 19 AI Helpdesk Capstone",
    description="RAG-based IT Helpdesk Assistant with security checks",
    version="1.0.0",
    lifespan=lifespan
)

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/metrics")
def metrics_dashboard():
    return get_metrics()


@app.post("/ask")
@limiter.limit("5/minute")
async def ask_question(
    request: Request,
    body: AskRequest,
    x_api_key: str = Header(default="")
):
    expected_key = os.getenv("API_KEY", "day19-demo-key")

    if not secrets.compare_digest(x_api_key, expected_key):
        raise HTTPException(
            status_code=401, detail="Invalid or missing API key")

    safety = check_prompt_safety(body.question)

    if not safety["allowed"]:
        raise HTTPException(status_code=400, detail=safety["reason"])

    if not circuit_breaker.allow_request():
        raise HTTPException(status_code=503, detail="Service temporarily unavailable. Please retry later.")

    start_time = time.perf_counter()

    try:
        results = await asyncio.to_thread(rag.retrieve, body.question, 3)
        response = build_response(body.question, results)
        circuit_breaker.record_success()
    except Exception:
        circuit_breaker.record_failure()
        raise HTTPException(status_code=503, detail="RAG service temporarily unavailable.")

    latency_ms = (time.perf_counter() - start_time) * 1000

    record_request(
        endpoint="/ask",
        latency_ms=latency_ms,
        estimated_cost_usd=0.0
    )

    return response

