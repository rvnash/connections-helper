#!/usr/bin/env python3
"""Fetch NYT Connections puzzles into puzzles/YYYY-MM-DD.json.

Run daily by .github/workflows/fetch-puzzles.yml. NYT publishes puzzles a few
weeks ahead, so fetching a window of future dates means the page never waits
on this job, and a few failed runs in a row go unnoticed.

Exits non-zero only if no puzzle for today or later could be stored.
"""
import datetime
import json
import pathlib
import sys
import urllib.error
import urllib.request

DAYS_BACK = 1      # covers time zones behind UTC
DAYS_AHEAD = 14
URL = "https://www.nytimes.com/svc/connections/v2/{date}.json"
OUT_DIR = pathlib.Path(__file__).resolve().parent.parent / "puzzles"


def fetch(date):
    """Return the validated puzzle body for date, or None."""
    req = urllib.request.Request(URL.format(date=date), headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as res:
            body = res.read().decode("utf-8")
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"{date}: fetch failed ({e})")
        return None
    try:
        data = json.loads(body)
        cards = [c["content"] for cat in data["categories"] for c in cat["cards"]]
    except (ValueError, KeyError, TypeError):
        print(f"{date}: unexpected response shape")
        return None
    if data.get("print_date") != date or len(cards) != 16:
        print(f"{date}: failed validation")
        return None
    return body


def main():
    OUT_DIR.mkdir(exist_ok=True)
    today = datetime.datetime.now(datetime.timezone.utc).date()
    current = 0
    for offset in range(-DAYS_BACK, DAYS_AHEAD + 1):
        day = today + datetime.timedelta(days=offset)
        date = day.isoformat()
        path = OUT_DIR / f"{date}.json"
        body = fetch(date)
        if body is None:
            if path.exists() and offset >= 0:
                current += 1  # an earlier run already stored it
            continue
        if offset >= 0:
            current += 1
        if not path.exists() or path.read_text(encoding="utf-8") != body:
            path.write_text(body, encoding="utf-8")
            print(f"{date}: saved")
    if current == 0:
        print("No puzzle for today or later is available.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
