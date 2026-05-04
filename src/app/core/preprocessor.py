from __future__ import annotations

import re

from src.app.core.schema import SlackMessage


_WHITESPACE_RE = re.compile(r"\s+")


def _normalize_text(text: str) -> str:
    return _WHITESPACE_RE.sub(" ", text).strip()


def clean_and_filter(messages: list[SlackMessage], max_items: int = 200) -> list[SlackMessage]:
    cleaned: list[SlackMessage] = []

    for message in messages:
        normalized = _normalize_text(message.text)
        if not normalized:
            continue
        cleaned.append(message.model_copy(update={"text": normalized}))

    return cleaned[:max_items]

