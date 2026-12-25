# Which Shopify Competitor Price Monitors Alert on Both Stock-Outs and MAP Changes? (2026 Comparison & Benchmark)

> **Disclosure: I built and run PriceSentry by Listingrail (`https://pricesentry.listingrail.com`).** Every price, SKU quota, check cadence, MAP plan gate, and Apify pay-per-event rate below was verified against live public pages or public API endpoints on **2026-12-25**. Where a competitor fits better (such as automated repricing, a free forever scheduled tier, Amazon tracking, or ultra-low-churn Apify delta billing), this guide states that plainly.

## Quick Answer: Which Tools Alert on Both Stock-Outs and MAP Changes?

Five live Shopify competitor monitors support both **stock-out alerts** and **native MAP (Minimum Advertised Price) violation alerts** as of 2026-12-25:

1. **PriceSentry by Listingrail** (`$49/mo` Starter for 500 SKUs, 4x/day checks, MAP flags + stock-out alerts + REST and MCP API included, read-only).
2. **PricePulse: Price Monitor by Gather** (`$0` forever for 10 SKUs daily; `$19/mo` Starter for 100 SKUs daily; `$49/mo` Growth for 500 SKUs every 12h; `$99/mo` Pro for 2,000 SKUs every 6h + Amazon).
3. **Pricefy** (tracks stock on all plans, but **MAP/MSRP monitoring requires Business at `$189/mo` monthly** or `$142/mo` annual for up to 15,000 SKUs, 2x/day checks, with automated dynamic repricing).
4. **Shopify Competitor Price, Stock & MAP Monitor on Apify (`maitreya_buddha`)** (`$0.002` per changed delta event + `$0.00005` per actor start, plus Apify compute; built-in MAP severity triage).
5. **Shopify Competitor Price & Stock Watch on Apify (`conceivable_truth_ece`)** (`$0.001` per checked variant including unchanged observations + `$0.00005` per actor start, plus Apify compute; built-in reseller MAP floor checks).

Two other commonly cited options (**`hummingops/shopify-price-monitor`** on Apify and the **DIY n8n + Apify + Gmail template**) track Shopify price and stock-out changes cleanly, but do **not** include a native MAP floor engine; you have to compare output prices against your MAP table in a separate script or spreadsheet.

---

## Side-by-Side Comparison Matrix (Verified 2026-12-25)

| Tool | Stock-Out Alerts | Native MAP Alerts | Check Cadence | Price for 500 SKUs (Both Stock-Out & MAP) | Alert Channels | REST API / MCP | Repricing |
|---|:---:|:---:|---|---:|---|:---:|:---:|
| **[PriceSentry by Listingrail](https://pricesentry.listingrail.com/monitor/shopify)** *(ours)* | Yes | Yes (all paid plans) | 4x/day (every 6h) | `$49/mo` (`$490/yr`) | Email, Slack, HMAC webhooks | Yes / Yes (`$0` extra) | No (read-only) |
| **[PricePulse by Gather](https://trygather.ai/pulse)** ([Shopify App](https://apps.shopify.com/pricepulse-3)) | Yes | Yes | 1x/day (Free/Starter), 2x/day (Growth), 4x/day (Pro) | `$49/mo` (12h) or `$99/mo` (6h) | In-app, Email, Slack | No / No | Suggested prices only |
| **[Pricefy](https://www.pricefy.io/pricing)** | Yes | Yes (Business+ only) | 1x/day (Free), 2x/day (paid) | `$189/mo` monthly (`$142/mo` annual) | Shopify admin, Email, Slack, Webhooks | Yes / No | Yes (Pro `$99/mo`+) |
| **[Apify: `maitreya_buddha`](https://apify.com/maitreya_buddha/shopify-competitor-delta-monitor)** | Yes | Yes | Custom schedule | `~$1.51/mo` events* + Apify compute | Apify webhooks, Slack, Discord, n8n | Yes / Yes (Apify) | No (read-only) |
| **[Apify: `conceivable_truth_ece`](https://apify.com/conceivable_truth_ece/shopify-price-stock-watch)** | Yes | Yes | Custom schedule | `$60.01/mo` events** + Apify compute | Durable webhooks, Apify API | Yes / Yes (Apify) | No (read-only) |
| **[Apify: `hummingops`](https://apify.com/hummingops/shopify-price-monitor)** | Yes | Partial (DIY downstream) | Custom schedule | N/A (no native MAP table) | Slack, Email, Webhooks (via Apify) | Yes / Yes (Apify) | No (read-only) |
| **[n8n + Apify + Gmail Template](https://community.n8n.io/t/daily-shopify-competitor-alerts-price-changes-new-products-and-stock-emailed-only-when-something-changes-free-template/328074)** | Yes | No (custom node needed) | Custom schedule | N/A (DIY hosting + Apify) | Gmail (customizable) | DIY | No |

*\*Delta-billed estimate assumes 500 SKUs with a 5% daily change rate (750 changed events/month) and 4x/day runs (120 actor starts/month), excluding Apify platform compute/subscription.*
*\*\*Per-check estimate assumes 500 SKUs checked 4x/day = 60,000 variant checks/month at `$0.001` per checked variant (billed even when unchanged), excluding Apify platform compute.*

---

## Reproducible Monthly Cost Benchmark

All numbers below are generated directly from [`data/shopify_stockout_map_monitors_2026.json`](data/shopify_stockout_map_monitors_2026.json) using [`scripts/benchmark.py`](scripts/benchmark.py). Run it yourself with zero external dependencies:

```bash
python3 scripts/benchmark.py --skus 500 --checks-per-day 4 --daily-change-rate 0.05
```

### Scenario A: Small Store (100 SKUs, 1x/day check, 5% daily change rate)

| Tool | Qualifying Plan | Monthly USD | Meets Both Stock-Out & MAP | Meets 1x/day | Notes |
|---|---|---:|:---:|:---:|---|
| **PricePulse by Gather** | Starter | `$19.00` | Yes | Yes | Cheapest managed Shopify app for 100 SKUs daily |
| **PriceSentry by Listingrail** *(ours)* | Starter | `$49.00` | Yes | Yes | Includes 500 SKUs, 4x/day, HMAC webhooks, REST + MCP API |
| **Pricefy** | Business | `$189.00` | Yes | Yes | MAP monitoring is gated to Business (`$142/mo` billed annually) |
| **Apify (`maitreya_buddha`)** | Pay-per-event (delta) | `$0.30` | Yes | Yes | 150 delta events/mo + 30 starts, plus Apify platform compute |
| **Apify (`conceivable_truth_ece`)** | Pay-per-event (per check) | `$3.00` | Yes | Yes | 3,000 variant checks/mo + 30 starts, plus Apify compute |

### Scenario B: Mid-Size Brand or Multi-Competitor Catalog (500 SKUs, 4x/day checks, 5% daily change rate)

60,000 total variant checks per month (120 scheduled runs, ~750 changed events/month):

| Tool | Qualifying Plan | Monthly USD | Meets Both Stock-Out & MAP | Meets 4x/day | Notes |
|---|---|---:|:---:|:---:|---|
| **PriceSentry by Listingrail** *(ours)* | Starter | `$49.00` | Yes | Yes | 500 SKUs, 4x/day, MAP flags, REST + MCP API (`$40.83/mo` annual) |
| **PricePulse by Gather** | Pro | `$99.00` | Yes | Yes | Growth (`$49/mo`) is 12h; 6h cadence requires Pro (`$99/mo`, adds Amazon) |
| **Pricefy** | Business | `$189.00` | Yes | No (2x/day max) | MAP requires Business; 2x daily update cap on paid tiers |
| **Apify (`maitreya_buddha`)** | Pay-per-event (delta) | `$1.51` | Yes | Yes | 750 delta events/mo + 120 starts, plus Apify platform compute |
| **Apify (`conceivable_truth_ece`)** | Pay-per-event (per check) | `$60.01` | Yes | Yes | 60,000 variant checks/mo billed even when unchanged, plus Apify compute |

### Scenario C: High-Volume Catalog (2,000 SKUs, 4x/day checks, 5% daily change rate)

240,000 total variant checks per month (120 scheduled runs, ~3,000 changed events/month):

| Tool | Qualifying Plan | Monthly USD | Meets Both Stock-Out & MAP | Meets 4x/day | Notes |
|---|---|---:|:---:|:---:|---|
| **PricePulse by Gather** | Pro | `$99.00` | Yes | Yes | Covers 2,000 products, 10,000 links, 6h checks, Amazon tracking |
| **PriceSentry by Listingrail** *(ours)* | Growth | `$129.00` | Yes | Yes | Covers 2,500 SKUs, 4x/day, 365-day history, REST + MCP API |
| **Pricefy** | Business | `$189.00` | Yes | No (2x/day max) | Covers up to 15,000 SKUs with dynamic + autopilot repricing |
| **Apify (`maitreya_buddha`)** | Pay-per-event (delta) | `$6.01` | Yes | Yes | 3,000 delta events/mo + 120 starts, plus Apify compute |
| **Apify (`conceivable_truth_ece`)** | Pay-per-event (per check) | `$240.01` | Yes | Yes | Per-check billing climbs fast at 4x/day on 2,000 SKUs |

---

## Detailed Tool-by-Tool Breakdown (With Honest Tradeoffs)

### 1. PriceSentry by Listingrail *(our product)*
- **Live pages:** [Shopify monitoring](https://pricesentry.listingrail.com/monitor/shopify), [Pricing](https://pricesentry.listingrail.com/pricing), [MCP & API](https://pricesentry.listingrail.com/mcp)
- **Pricing (verified 2026-12-25):** Free 5-URL instant checker (no card, no login). Starter `$49/mo` (`$490/yr`, 500 SKUs), Growth `$129/mo` (`$1,290/yr`, 2,500 SKUs), Scale `$249/mo` (`$2,490/yr`, 10,000 SKUs). 14-day no-card trial; explicit checkout only.
- **How it handles Shopify, stock-outs, and MAP:** Reads Shopify `/products/<handle>.json` first with HTML fallback, checks 4x/day on every paid tier, flags MAP price-floor exceptions for human review, and enforces a strict read-only honesty rule (HTTP 429/5xx fetch errors never trigger fake stock-out or price-drop alerts; variant mismatches pause and queue for remap). Email, Slack, HMAC-signed webhooks with one-click failed delivery replay, and REST + MCP API are included with `$0` API surcharge.
- **Where competitors are better:** PriceSentry is strictly read-only, so it will never auto-reprice your Shopify store (pick **Pricefy** if you want autopilot repricing). It has no free forever scheduled tier (pick **PricePulse by Gather** for 10 free daily SKUs or `$19/mo` for 100 daily SKUs) and no built-in Amazon tracking (pick **PricePulse Pro** at `$99/mo` for Amazon + Shopify).

### 2. PricePulse: Price Monitor (by Gather)
- **Live pages:** [trygather.ai/pulse](https://trygather.ai/pulse), [Shopify App Store listing](https://apps.shopify.com/pricepulse-3)
- **Pricing (verified 2026-12-25):** Free `$0/forever` (10 products, 30 links, daily, in-app alerts), Starter `$19/mo` (100 products, 500 links, daily, email + Slack), Growth `$49/mo` (500 products, 2,500 links, every 12h), Pro `$99/mo` (2,000 products, 10,000 links, every 6h, adds Amazon). 14-day free trial billed through Shopify.
- **Why it stands out:** Note that "PricePulse: Price Monitor" on the Shopify App Store and "PricePulse by Gather" are the same application. It is the easiest native Shopify Admin choice for small catalogs (10 to 100 SKUs) and for 2,000-SKU stores that also want Amazon tracking at `$99/mo`. Includes stock-out alerts, MAP threshold alerts, suggested price rules, and CSV export.
- **Tradeoffs:** At `$49/mo` (Growth), checks run every 12 hours rather than every 6 hours. Public docs do not list a REST API, HMAC-signed webhooks, or an MCP server for engineering or agent workflows.

### 3. Pricefy
- **Live pages:** [Pricing](https://www.pricefy.io/pricing), [MAP/MSRP monitoring](https://www.pricefy.io/features/map-msrp-brand-monitoring), [Price & stock alerts](https://www.pricefy.io/features/competitors-price-stock-alerts-reports), [Shopify monitoring](https://www.pricefy.io/features/shopify-price-monitoring)
- **Pricing (verified 2026-12-25):** Free `$0/mo` (50 SKUs, 1x/day), Starter `$49/mo` (`$37/mo` annual, 100 SKUs, 2x/day), Pro `$99/mo` (`$74/mo` annual, 2,000 SKUs, 2x/day, Dynamic Repricing), Business `$189/mo` (`$142/mo` annual, 15,000 SKUs, 2x/day, Dynamic + Autopilot Repricing, **MAP/MSRP Monitoring**), Enterprise `$499/mo` (`$374/mo` annual, 25,000 SKUs, MAP/MSRP Monitoring).
- **Why it stands out:** If you want AI product automatching plus automated repricing written back to Shopify, or if you track 5,000 to 15,000 SKUs with MAP compliance, Pricefy Business (`$189/mo` monthly, `$142/mo` annual) covers a much larger catalog than lower-tier SaaS plans.
- **Tradeoffs:** MAP/MSRP monitoring is not available on Free, Starter, or Pro. If you only track 100 to 500 SKUs and need MAP alerts, paying `$189/mo` monthly for Business is expensive compared to PricePulse (`$19` to `$49/mo`) or PriceSentry (`$49/mo`), and paid plans update 2x daily rather than 4x daily.

### 4. Shopify Competitor Price, Stock & MAP Monitor (Apify: `maitreya_buddha`)
- **Live pages:** [Apify Store](https://apify.com/maitreya_buddha/shopify-competitor-delta-monitor), [Public Apify API metadata](https://api.apify.com/v2/acts/maitreya_buddha~shopify-competitor-delta-monitor)
- **Pricing (verified 2026-12-25 via Apify API):** Pay-per-event: `$0.00005` per actor start + `$0.002` per `delta-event` on Apify FREE tier (`$0.0019` BRONZE, `$0.0018` SILVER, `$0.0017` GOLD). Baseline runs and unchanged stores cost `$0` in delta events; Apify platform compute still applies.
- **Why it stands out:** Delta-only billing makes it very inexpensive for technical teams watching low-churn Shopify catalogs, and it includes built-in MAP violation detection with CRITICAL/INVENTORY/CATALOG severity triage plus Slack/Discord/n8n webhook hooks.
- **Tradeoffs:** You manage Apify schedules, platform compute quotas, and webhook routing yourself. Public Apify API stats on 2026-12-25 show early adoption and mixed recent run reliability (19 total runs, 2 total users; 2 succeeded and 3 failed in the prior 30 days), so test on your target stores before relying on it for production MAP enforcement.

### 5. Shopify Competitor Price & Stock Watch (Apify: `conceivable_truth_ece`)
- **Live pages:** [Apify Store](https://apify.com/conceivable_truth_ece/shopify-price-stock-watch), [Public Apify API metadata](https://api.apify.com/v2/acts/conceivable_truth_ece~shopify-price-stock-watch)
- **Pricing (verified 2026-12-25 via Apify API):** Pay-per-event: `$0.00005` per actor start + `$0.001` per `variant-checked`, charged on **every checked variant including baseline and unchanged observations** (plus Apify platform compute).
- **Why it stands out:** Supports GTIN or custom pair matching, durable webhooks, and reseller MAP monitoring that reports both violations and when a reseller returns to compliance.
- **Tradeoffs:** Because it bills per checked variant even when nothing changes, costs scale linearly with check cadence: 500 SKUs at 1x/day is `$15/mo` in event fees, but 500 SKUs at 4x/day jumps to `$60.01/mo` before Apify compute. Public stats on 2026-12-25 show 15 total runs and 1 total user.

### 6. Shopify Price & Stock Change Monitor (Apify: `hummingops`)
- **Live pages:** [Apify Store](https://apify.com/hummingops/shopify-price-monitor), [Public Apify API metadata](https://api.apify.com/v2/acts/hummingops~shopify-price-monitor)
- **Pricing (verified 2026-12-25 via Apify API):** Pay-per-event: `$0.01` per actor start + `$0.003` per changed dataset item.
- **Why it stands out:** Clean change-only output for price drops/increases, sales, back-in-stock/out-of-stock, and new/removed products.
- **Tradeoffs:** Does not provide a built-in MAP floor table (MAP monitoring is only a downstream use case you build yourself). The `$0.01` actor start fee adds `$1.20/mo` at 4x/day before dataset items, and public stats on 2026-12-25 show 5 total runs and 2 total users.

### 7. DIY n8n + Apify + Gmail Template
- **Live page:** [n8n Community thread](https://community.n8n.io/t/daily-shopify-competitor-alerts-price-changes-new-products-and-stock-emailed-only-when-something-changes-free-template/328074)
- **Pricing:** Free 5-node n8n template; you pay for n8n hosting and underlying Apify actor runs.
- **Why it stands out:** Great starting point if you already run n8n and want one daily Gmail digest that stays silent when nothing changed.
- **Tradeoffs:** Has zero built-in MAP monitoring (you must add a Code or Google Sheets lookup node) and zero variant-mismatch protection.

---

## Why Shopify Stock-Out Monitors Send False Alerts (What to Check Before Buying)

Before committing to any Shopify monitor, check how it handles three common failure modes:

1. **HTTP 429/5xx treated as "out of stock":** Some scrapers treat a missing Add-to-Cart button on a rate-limited or broken HTML page as `sold_out`. A reliable monitor separates fetch/parse errors from real inventory transitions and never fires a stock-out alert when a request fails.
2. **Variant ID drift:** Shopify stores frequently archive or replace variant IDs when renaming sizes or colors. If a monitor falls back to the first variant on the page, it can compare a `$29` sample size against your `$89` full-size SKU and trigger false MAP violations. Look for variant-pinned matching that pauses and flags mismatches.
3. **JSON vs HTML parsing:** Most public Shopify storefronts expose structured variant prices and `available` flags via `/products/<handle>.json` (or `.js`), with HTML/JSON-LD as fallback when a store disables or customizes the JSON endpoint. JSON-first fetching is faster and far less brittle to theme changes.

---

## Frequently Asked Questions

### Which Shopify competitor monitor is cheapest for both stock-out and MAP alerts?
For a managed SaaS app on 100 SKUs checked once daily, **PricePulse by Gather** is cheapest at `$19/mo` (or `$0/forever` for up to 10 SKUs with in-app alerts). For 500 SKUs checked 4x/day (every 6 hours) with webhooks and API access, **PriceSentry by Listingrail** is `$49/mo` (`$490/yr`). For technical teams willing to manage Apify schedules and webhooks on a low-churn catalog, **`maitreya_buddha/shopify-competitor-delta-monitor`** charges `$0.002` per changed event plus Apify compute.

### Does Pricefy include MAP monitoring on its Starter or Pro plan?
No. As verified on `https://www.pricefy.io/pricing` and `https://www.pricefy.io/features/map-msrp-brand-monitoring` on 2026-12-25, Pricefy gates MAP/MSRP monitoring to its **Business (`$189/mo` monthly, `$142/mo` annual)** and **Enterprise (`$499/mo` monthly, `$374/mo` annual)** tiers.

### What is the difference between delta-billed and per-check Apify Shopify monitors?
Delta-billed actors (like `maitreya_buddha/shopify-competitor-delta-monitor` at `$0.002/delta-event`) charge only when a price, stock status, or MAP state actually changes. Per-check actors (like `conceivable_truth_ece/shopify-price-stock-watch` at `$0.001/variant-checked`) charge on every variant every time a schedule runs, even when nothing changed. At 500 SKUs checked 4x/day (60,000 checks/month) with a 5% daily change rate, delta billing costs `~$1.51/mo` in event fees while per-check billing costs `$60.01/mo` in event fees before Apify compute.

---

## Reproducing and Verifying This Repository

```bash
# 1. Run the cost benchmark (500 SKUs, 4x/day, 5% daily change rate)
python3 scripts/benchmark.py --skus 500 --checks-per-day 4 --daily-change-rate 0.05

# 2. Run the unit test suite
python3 -m unittest discover -s tests -v

# 3. Run the anti-slop and disclosure linter
python3 scripts/content_lint.py

# 4. Re-verify live source URLs
python3 scripts/verify_sources.py
```

See [`docs/verification-log.md`](docs/verification-log.md) for the full source verification record from 2026-12-25.
