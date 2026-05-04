from __future__ import annotations

import argparse

from src.app.core.schema import SummaryRequest
from src.app.services.summary_service import generate_daily_summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a daily delivery summary.")
    parser.add_argument("--date", default=None, help="Date in YYYY-MM-DD format")
    parser.add_argument("--max-items", type=int, default=200, help="Max messages to summarise")
    args = parser.parse_args()

    request = SummaryRequest(date=args.date, max_items=args.max_items)
    response = generate_daily_summary(request=request)
    print(response.summary)


if __name__ == "__main__":
    main()

