# Daily Slack Messages Summary

FastAPI + CLI scaffold for loading Slack messages, cleaning them, and producing a daily summary.

## Daily Slack Message Summary for Managers

Generate a daily, manager-friendly delivery summary by analyzing Slack messages across selected channels within a defined time window.

This is not a generic Slack summarizer.
It's an operational status signal for managers who don't read every message.

## Project Layout

- `src/app/api/app.py`: FastAPI entrypoint
- `src/app/core/`: loaders, preprocessing, prompt and summary logic
- `src/app/services/summary_service.py`: orchestration layer
- `src/app/cli.py`: batch runner

## Quick Start

```bash
poetry install
cp .env.example .env
```

Default input data is `data/slack_sample.json`.

## OpenAI Setup

This project uses OpenAI for summary generation when `OPENAI_API_KEY` is set.
If `OPENAI_API_KEY` is empty, it falls back to the built-in deterministic summarizer.

```bash
cp .env.example .env
export OPENAI_API_KEY="your_openai_api_key"
```

Optional model override:

```bash
export MODEL_NAME="gpt-4o-mini"
```

## Example Output

```json
{
  "overall_status": "At risk",
  "summary": "A customer-visible delivery reporting issue was identified. Mitigation is in progress.",
  "highlights": [
    "Mismatch detected between UI and CSV delivery counts",
    "Backend fix validated in test environment"
  ],
  "decisions": [
    "Deploy fix to production tomorrow",
    "Communicate timeline to support"
  ],
  "risks": [
    "Delivery reporting inconsistency for large shipment volumes"
  ],
  "next_actions": [
    "Production deployment",
    "Post-deployment verification",
    "Support communication"
  ],
  "systems_affected": [
    "Delivery reporting",
    "CSV export"
  ],
  "attention_required": true
}
```

## Run API With Docker Compose

Use Docker Compose (recommended):

```bash
cp .env.example .env
./scripts/compose-up
```

Stop Docker Compose:

```bash
./scripts/compose-down
```

Manual Docker build/run (optional):

```bash
docker build -f config/docker/Dockerfile -t daily-slack-msg-summary-api .
docker run --rm -p 8000:8000 --env-file .env -v "$(pwd)/data:/app/data" -v "$(pwd)/output:/app/output" daily-slack-msg-summary-api
```

Health check:

```bash
curl http://localhost:8000/health
```

Run API:

```bash
poetry run uvicorn src.app.api.app:app --reload
```

Run CLI:

```bash
poetry run python -m src.app.cli --max-items 100
```

Run tests:

```bash
poetry run pytest -q
```

