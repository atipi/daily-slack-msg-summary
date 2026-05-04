from __future__ import annotations

from src.app.core.schema import SlackMessage

SYSTEM_PROMPT = (
    "You are a delivery summary assistant. Produce concise daily updates with key "
    "deliveries, blockers, and next steps."
)


def build_summary_prompt(messages: list[SlackMessage]) -> str:
    if not messages:
        return "No messages found for this period."

    lines = [f"- {message.user}: {message.text}" for message in messages]
    body = "\n".join(lines)
    return "Summarise the following Slack updates:\n\n" + body

