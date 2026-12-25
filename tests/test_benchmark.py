from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import benchmark  # noqa: E402


class TestShopifyStockoutMapBenchmark(unittest.TestCase):
    def test_dataset_schema_and_disclosure(self) -> None:
        data = benchmark.load_dataset()
        self.assertEqual(data["verified_date"], "2026-12-25")
        self.assertTrue(data["disclosure"].startswith("Disclosure: I built and run PriceSentry by Listingrail"))
        ids = {t["id"] for t in data["tools"]}
        self.assertEqual(
            ids,
            {
                "pricesentry",
                "pricepulse-gather",
                "pricefy",
                "apify-maitreya-delta-monitor",
                "apify-conceivable-price-stock-watch",
                "apify-hummingops-price-monitor",
                "n8n-apify-template",
            },
        )

    def test_500_sku_4x_day_benchmark(self) -> None:
        res = benchmark.run_benchmark(skus=500, checks_per_day=4, daily_change_rate=0.05)
        self.assertEqual(res["assumptions"]["total_checks_per_month"], 60000)
        self.assertEqual(res["assumptions"]["estimated_delta_events_per_month"], 750)
        rows = {r["id"]: r for r in res["rows"]}

        # PriceSentry: Starter $49/mo covers 500 SKUs, 4x/day, stock-out + MAP
        self.assertEqual(rows["pricesentry"]["monthly_usd"], 49.0)
        self.assertTrue(rows["pricesentry"]["meets_sku_and_map"])
        self.assertTrue(rows["pricesentry"]["meets_cadence"])

        # PricePulse by Gather: needs Pro ($99/mo) for 4x/day (every 6h); Growth ($49/mo) is 12h
        self.assertEqual(rows["pricepulse-gather"]["plan_name"], "Pro")
        self.assertEqual(rows["pricepulse-gather"]["monthly_usd"], 99.0)
        self.assertTrue(rows["pricepulse-gather"]["meets_sku_and_map"])
        self.assertTrue(rows["pricepulse-gather"]["meets_cadence"])

        # Pricefy: MAP requires Business ($189/mo), max 2x/day
        self.assertEqual(rows["pricefy"]["plan_name"], "Business")
        self.assertEqual(rows["pricefy"]["monthly_usd"], 189.0)
        self.assertTrue(rows["pricefy"]["meets_sku_and_map"])
        self.assertFalse(rows["pricefy"]["meets_cadence"])

        # Apify delta monitor (maitreya): 120 * $0.00005 + 750 * $0.002 = $1.51
        self.assertEqual(rows["apify-maitreya-delta-monitor"]["monthly_usd"], 1.51)
        self.assertTrue(rows["apify-maitreya-delta-monitor"]["meets_sku_and_map"])

        # Apify per-check (conceivable): 120 * $0.00005 + 60000 * $0.001 = $60.01
        self.assertEqual(rows["apify-conceivable-price-stock-watch"]["monthly_usd"], 60.01)
        self.assertTrue(rows["apify-conceivable-price-stock-watch"]["meets_sku_and_map"])

        # Apify hummingops: no native MAP floor table
        self.assertFalse(rows["apify-hummingops-price-monitor"]["meets_sku_and_map"])

        # n8n DIY template: no built-in MAP
        self.assertFalse(rows["n8n-apify-template"]["meets_sku_and_map"])

    def test_100_sku_1x_day_benchmark(self) -> None:
        res = benchmark.run_benchmark(skus=100, checks_per_day=1, daily_change_rate=0.05)
        rows = {r["id"]: r for r in res["rows"]}
        self.assertEqual(rows["pricepulse-gather"]["plan_name"], "Starter")
        self.assertEqual(rows["pricepulse-gather"]["monthly_usd"], 19.0)
        self.assertEqual(rows["pricesentry"]["monthly_usd"], 49.0)
        self.assertEqual(rows["pricefy"]["monthly_usd"], 189.0)

    def test_content_lint_passes(self) -> None:
        cp = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "content_lint.py")],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)


if __name__ == "__main__":
    unittest.main()
