from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.app.core.schema import SlackMessage


def _to_message(item: dict[str, Any], fallback_channel: str = "general") -> SlackMessage:
    return SlackMessage(
        user=str(item.get("user", "unknown")),
        text=str(item.get("text", "")),
        ts=str(item.get("ts", "")),
        channel=str(item.get("channel", fallback_channel)),
    )


def load_slack_messages(file_path: str) -> list[SlackMessage]:
    path = Path(file_path)
    if not path.exists():
        return []

    payload = json.loads(path.read_text(encoding="utf-8"))

    messages: list[SlackMessage] = []

    if isinstance(payload, list):
        for item in payload:
            if isinstance(item, dict):
                messages.append(_to_message(item))
        return messages

    if isinstance(payload, dict):
        channels = payload.get("channels", [])
        if not isinstance(channels, list):
            return messages

        for channel_item in channels:
            if not isinstance(channel_item, dict):
                continue

            channel_name = str(channel_item.get("name", "general"))
            channel_messages = channel_item.get("messages", [])
            if not isinstance(channel_messages, list):
                continue

            for item in channel_messages:
                if isinstance(item, dict):
                    messages.append(_to_message(item, fallback_channel=channel_name))

    return messages

