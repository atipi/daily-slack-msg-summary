from __future__ import annotations

from collections.abc import Sequence

from src.app.core.prompts import SYSTEM_PROMPT, build_summary_prompt
from src.app.core.schema import SlackMessage

ISSUE_KEYWORDS = (
    "mismatch",
    "customer",
    "visible",
    "double",
    "risk",
    "blocker",
    "issue",
    "problem",
)

ACTION_KEYWORDS = (
    "fix",
    "eta",
    "test",
    "deploy",
    "tomorrow",
    "communicate",
    "will",
    "create",
)

HIGHLIGHT_KEYWORDS = (
    "went fine",
    "looks good",
    "no sla impact",
    "ok",
)


def _is_issue(text: str) -> bool:
    lowered = text.lower()
    return any(keyword in lowered for keyword in ISSUE_KEYWORDS)


def _is_action(text: str) -> bool:
    lowered = text.lower()
    return any(keyword in lowered for keyword in ACTION_KEYWORDS)


def _is_highlight(text: str) -> bool:
    lowered = text.lower()
    return any(keyword in lowered for keyword in HIGHLIGHT_KEYWORDS)


def _format_message(message: SlackMessage) -> str:
    return f"[{message.channel}] {message.user}: {message.text}"


def _format_section(title: str, items: list[str]) -> str:
    if not items:
        return f"## {title}\n- None"
    lines = "\n".join(f"- {item}" for item in items)
    return f"## {title}\n{lines}"


def _safe_openai_summary_text(response: object) -> str | None:
    try:
        choices: Sequence[object] = getattr(response, "choices")
        if not choices:
            return None
        message = getattr(choices[0], "message", None)
        content = getattr(message, "content", None)
        if not isinstance(content, str):
            return None
        cleaned = content.strip()
        return cleaned or None
    except Exception:
        return None


def _summarise_with_openai(
    messages: list[SlackMessage],
    model_name: str,
    openai_api_key: str,
) -> str | None:
    try:
        from openai import OpenAI
    except ImportError:
        return None

    prompt = build_summary_prompt(messages)

    try:
        client = OpenAI(api_key=openai_api_key)
        completion = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
        )
    except Exception:
        return None

    return _safe_openai_summary_text(completion)


def summarise_messages(
    messages: list[SlackMessage],
    model_name: str = "gpt-4o-mini",
    openai_api_key: str | None = None,
) -> str:
    """Generate a deterministic standup-style summary from cleaned messages."""
    if not messages:
        return "# Daily Delivery Summary\n\nNo delivery updates were found."

    if openai_api_key:
        openai_summary = _summarise_with_openai(
            messages=messages,
            model_name=model_name,
            openai_api_key=openai_api_key,
        )
        if openai_summary:
            return openai_summary

    highlights: list[str] = []
    issues: list[str] = []
    actions: list[str] = []
    seen: set[str] = set()

    for message in messages:
        formatted = _format_message(message)
        if formatted in seen:
            continue
        seen.add(formatted)

        if _is_issue(message.text):
            issues.append(formatted)
            continue
        if _is_action(message.text):
            actions.append(formatted)
            continue
        if _is_highlight(message.text):
            highlights.append(formatted)
            continue

        highlights.append(formatted)

    sections = [
        "# Daily Delivery Summary",
        f"_Model setting: {model_name}_",
        _format_section("Highlights", highlights),
        _format_section("Issues", issues),
        _format_section("Actions", actions),
    ]
    return "\n\n".join(sections)

