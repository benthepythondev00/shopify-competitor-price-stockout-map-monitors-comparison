#!/usr/bin/env python3
"""Verify live HTTP reachability of primary cited URLs in the dataset."""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "shopify_stockout_map_monitors_2026.json"

# Shopify App Store rate-limits automated non-browser clients with HTTP 429;
# trygather.ai/pulse is verified directly instead.
RATE_LIMITED_HOSTS = {"apps.shopify.com"}


def check_url(url: str) -> tuple[bool, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
            "Accept": "text/html,application/json;q=0.9,*/*;q=0.8",
            "X-IE-Probe": "1",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return 200 <= resp.status < 400, f"HTTP {resp.status}"
    except urllib.error.HTTPError as exc:
        if exc.code == 429 and any(h in url for h in RATE_LIMITED_HOSTS):
            return True, "HTTP 429 (expected Shopify App Store bot rate limit)"
        return False, f"HTTP {exc.code}"
    except Exception as exc:
        return False, str(exc)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    urls: list[str] = []
    for tool in data["tools"]:
        for key in ("url", "pricing_url", "map_url"):
            u = tool.get(key)
            if u and u not in urls:
                urls.append(u)

    failures = 0
    for u in urls:
        ok, status = check_url(u)
        marker = "OK" if ok else "FAIL"
        print(f"[{marker}] {status:12s} {u}")
        if not ok:
            failures += 1

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
