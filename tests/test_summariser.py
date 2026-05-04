from __future__ import annotations

from src.app.core.schema import SlackMessage
from src.app.core.summariser import summarise_messages


def _sample_messages() -> list[SlackMessage]:
    return [
        SlackMessage(
            user="alice",
            channel="team-daily",
            text="Investigating mismatch in delivery counts",
            ts="1714780800.000100",
        )
    ]


def test_summarise_messages_uses_openai_when_available(monkeypatch) -> None:
    def fake_openai_summary(*args, **kwargs):
        return "# AI Daily Summary\n\n- Investigating mismatch"

    monkeypatch.setattr("src.app.core.summariser._summarise_with_openai", fake_openai_summary)

    result = summarise_messages(
        _sample_messages(),
        model_name="gpt-4o-mini",
        openai_api_key="test-key",
    )

    assert result.startswith("# AI Daily Summary")


def test_summarise_messages_falls_back_when_openai_unavailable(monkeypatch) -> None:
    def fake_openai_summary(*args, **kwargs):
        return None

    monkeypatch.setattr("src.app.core.summariser._summarise_with_openai", fake_openai_summary)

    result = summarise_messages(
        _sample_messages(),
        model_name="gpt-4o-mini",
        openai_api_key="test-key",
    )

    assert result.startswith("# Daily Delivery Summary")
    assert "## Issues" in result

