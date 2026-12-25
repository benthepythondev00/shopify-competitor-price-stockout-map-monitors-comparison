#!/usr/bin/env python3
"""Reproducible cost and capability benchmark for Shopify stock-out + MAP monitors.

Usage:
    python3 scripts/benchmark.py
    python3 scripts/benchmark.py --skus 500 --checks-per-day 4 --daily-change-rate 0.05 --json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "shopify_stockout_map_monitors_2026.json"


def load_dataset() -> dict[str, Any]:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def evaluate_tool(
    tool: dict[str, Any],
    skus: int,
    checks_per_day: int,
    daily_change_rate: float,
    require_map: bool = True,
    days_per_month: int = 30,
) -> dict[str, Any]:
    total_checks_month = skus * checks_per_day * days_per_month
    runs_per_month = checks_per_day * days_per_month
    # Daily change rate applies per day across the tracked SKU catalog
    changed_events_month = round(skus * daily_change_rate * days_per_month)

    model = tool["pricing_model"]
    row: dict[str, Any] = {
        "id": tool["id"],
        "name": tool["name"],
        "is_ours": tool["is_ours"],
        "stock_out_alerts": tool["stock_out_alerts"],
        "map_alerts": tool["map_alerts"],
        "rest_api": tool["rest_api"],
        "mcp_server": tool["mcp_server"],
        "plan_name": None,
        "monthly_usd": None,
        "annual_monthly_equiv_usd": None,
        "meets_sku_and_map": False,
        "meets_cadence": False,
        "notes": "",
    }

    if model == "tiered_saas":
        eligible = [
            t for t in tool["tiers"]
            if t["max_skus"] >= skus and (not require_map or t["includes_map"])
        ]
        # Prefer the cheapest tier that also meets checks_per_day if available; else cheapest eligible
        cadence_match = [t for t in eligible if t["checks_per_day"] >= checks_per_day]
        chosen = cadence_match[0] if cadence_match else (eligible[0] if eligible else None)
        if chosen is not None:
            row["plan_name"] = chosen["name"]
            row["monthly_usd"] = round(float(chosen["monthly_usd"]), 2)
            row["annual_monthly_equiv_usd"] = round(float(chosen["annual_usd"]) / 12.0, 2)
            row["meets_sku_and_map"] = True
            row["meets_cadence"] = chosen["checks_per_day"] >= checks_per_day
            if not row["meets_cadence"]:
                row["notes"] = f"Max {chosen['checks_per_day']}x/day on {chosen['name']} (requested {checks_per_day}x/day)"
            else:
                row["notes"] = f"{chosen['name']} ({chosen['max_skus']:,} SKUs, {chosen['checks_per_day']}x/day)"
        else:
            row["notes"] = "No public tier covers this SKU count + MAP requirement"

    elif model == "apify_delta_event":
        start_cost = runs_per_month * float(tool["actor_start_usd"])
        delta_cost = changed_events_month * float(tool["event_usd"])
        total = round(start_cost + delta_cost, 2)
        row["plan_name"] = "Pay-per-event (delta)"
        row["monthly_usd"] = total
        row["annual_monthly_equiv_usd"] = total
        row["meets_sku_and_map"] = bool(tool.get("includes_map")) or not require_map
        row["meets_cadence"] = True
        suffix = "no native MAP floor table" if not tool.get("includes_map") else "plus Apify platform compute"
        row["notes"] = f"{changed_events_month:,} delta events/mo + {runs_per_month} starts ({suffix})"

    elif model == "apify_per_check":
        start_cost = runs_per_month * float(tool["actor_start_usd"])
        check_cost = total_checks_month * float(tool["event_usd"])
        total = round(start_cost + check_cost, 2)
        row["plan_name"] = "Pay-per-event (per check)"
        row["monthly_usd"] = total
        row["annual_monthly_equiv_usd"] = total
        row["meets_sku_and_map"] = bool(tool.get("includes_map")) or not require_map
        row["meets_cadence"] = True
        row["notes"] = f"{total_checks_month:,} variant checks/mo + {runs_per_month} starts (plus Apify compute)"

    elif model == "diy":
        row["plan_name"] = "DIY self-hosted"
        row["monthly_usd"] = None
        row["annual_monthly_equiv_usd"] = None
        row["meets_sku_and_map"] = not require_map
        row["meets_cadence"] = True
        row["notes"] = "Template free; requires n8n hosting + Apify usage + custom MAP code node"

    return row


def run_benchmark(skus: int = 500, checks_per_day: int = 4, daily_change_rate: float = 0.05) -> dict[str, Any]:
    data = load_dataset()
    rows = [
        evaluate_tool(tool, skus=skus, checks_per_day=checks_per_day, daily_change_rate=daily_change_rate)
        for tool in data["tools"]
    ]
    return {
        "verified_date": data["verified_date"],
        "assumptions": {
            "skus": skus,
            "checks_per_day": checks_per_day,
            "days_per_month": 30,
            "total_checks_per_month": skus * checks_per_day * 30,
            "daily_change_rate": daily_change_rate,
            "estimated_delta_events_per_month": round(skus * daily_change_rate * 30),
        },
        "rows": rows,
    }


def format_markdown(result: dict[str, Any]) -> str:
    a = result["assumptions"]
    lines = [
        f"Benchmark: {a['skus']:,} SKUs, {a['checks_per_day']}x/day ({a['total_checks_per_month']:,} checks/mo, "
        f"{int(a['daily_change_rate'] * 100)}% daily change rate = {a['estimated_delta_events_per_month']:,} delta events/mo)",
        "",
        "| Tool | Plan / Model | Monthly USD | Both Stock-Out & MAP | Meets Cadence | Notes |",
        "|---|---|---:|:---:|:---:|---|",
    ]
    for r in result["rows"]:
        price = f"${r['monthly_usd']:.2f}" if r["monthly_usd"] is not None else "Custom / DIY"
        both = "Yes" if r["meets_sku_and_map"] else "No"
        cadence = "Yes" if r["meets_cadence"] else "No"
        lines.append(f"| {r['name']} | {r['plan_name'] or 'N/A'} | {price} | {both} | {cadence} | {r['notes']} |")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skus", type=int, default=500)
    parser.add_argument("--checks-per-day", type=int, default=4)
    parser.add_argument("--daily-change-rate", type=float, default=0.05)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    result = run_benchmark(
        skus=args.skus,
        checks_per_day=args.checks_per_day,
        daily_change_rate=args.daily_change_rate,
    )
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
