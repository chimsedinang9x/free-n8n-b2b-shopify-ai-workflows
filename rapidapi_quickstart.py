"""Quickstart Python example for the 12-in-1 Unified Intelligence API on RapidAPI.

Get a free API key (50 requests/month free tier):
https://rapidapi.com/HaiNam-fCcm3FyVW/api/unified-web-app-store-jobs-markets-intelligence

Usage:
    export RAPIDAPI_KEY="your_key_here"
    python rapidapi_quickstart.py
"""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request

RAPIDAPI_HOST = "unified-web-app-store-jobs-markets-intelligence.p.rapidapi.com"


def call_endpoint(path: str, params: dict[str, str]) -> dict:
    api_key = os.getenv("RAPIDAPI_KEY", "").strip()
    if not api_key:
        raise SystemExit("Set RAPIDAPI_KEY environment variable first.")

    query = urllib.parse.urlencode(params)
    url = f"https://{RAPIDAPI_HOST}{path}?{query}"
    req = urllib.request.Request(
        url,
        headers={
            "x-rapidapi-key": api_key,
            "x-rapidapi-host": RAPIDAPI_HOST,
        },
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    domain = sys.argv[1] if len(sys.argv) > 1 else "apify.com"
    data = call_endpoint("/v1/website/contacts", {"url": domain, "crawl_contact": "true"})
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
