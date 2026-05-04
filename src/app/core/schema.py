from __future__ import annotations

from pydantic import BaseModel, Field


class SlackMessage(BaseModel):
    user: str = "unknown"
    text: str = ""
    ts: str = ""
    channel: str = "general"


class SummaryRequest(BaseModel):
    date: str | None = None
    max_items: int = Field(default=200, ge=1, le=5000)


class SummaryResponse(BaseModel):
    date: str
    summary: str
    message_count: int

