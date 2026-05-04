from __future__ import annotations

from pathlib import Path

from src.app.config import Settings
from src.app.core.loader import load_slack_messages
from src.app.core.schema import SummaryRequest
from src.app.services.summary_service import generate_daily_summary


def test_generate_daily_summary_with_missing_input_file() -> None:
    response = generate_daily_summary(
        request=SummaryRequest(max_items=10),
        settings=Settings(slack_export_path="data/does_not_exist.json"),
    )
    assert response.message_count == 0
    assert "No delivery updates" in response.summary


def test_loader_parses_nested_sample_json() -> None:
    messages = load_slack_messages("data/slack_sample.json")
    assert len(messages) == 14
    assert messages[0].channel == "team-daily"


def test_generate_daily_summary_with_sample_data(tmp_path: Path) -> None:
    response = generate_daily_summary(
        request=SummaryRequest(max_items=50),
        settings=Settings(
            slack_export_path="data/slack_sample.json",
            output_dir=str(tmp_path),
        ),
    )

    assert response.message_count == 14
    assert "No delivery updates" not in response.summary
    assert "## Highlights" in response.summary
    assert "## Issues" in response.summary
    assert "## Actions" in response.summary
    assert "double shipment count" in response.summary
    assert "Will deploy to prod tomorrow morning" in response.summary
    assert (tmp_path / f"summary-{response.date}.md").exists()


