from __future__ import annotations

from datetime import date
from pathlib import Path

from src.app.config import Settings, get_settings
from src.app.core.loader import load_slack_messages
from src.app.core.preprocessor import clean_and_filter
from src.app.core.schema import SummaryRequest, SummaryResponse
from src.app.core.summariser import summarise_messages


def generate_daily_summary(
    request: SummaryRequest | None = None,
    settings: Settings | None = None,
) -> SummaryResponse:
    req = request or SummaryRequest()
    cfg = settings or get_settings()

    messages = load_slack_messages(cfg.slack_export_path)
    cleaned_messages = clean_and_filter(messages, max_items=req.max_items)
    summary = summarise_messages(
        cleaned_messages,
        model_name=cfg.model_name,
        openai_api_key=cfg.openai_api_key,
    )

    summary_date = req.date or date.today().isoformat()
    output_dir = Path(cfg.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / f"summary-{summary_date}.md").write_text(summary, encoding="utf-8")

    return SummaryResponse(
        date=summary_date,
        summary=summary,
        message_count=len(cleaned_messages),
    )

