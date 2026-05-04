from __future__ import annotations

from fastapi import FastAPI

from src.app.core.schema import SummaryRequest
from src.app.services.summary_service import generate_daily_summary

app = FastAPI(title="Daily Delivery Summary API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/summary")
def create_summary(request: SummaryRequest) -> dict[str, object]:
    response = generate_daily_summary(request=request)
    return response.model_dump()

