# Live Verification Log (2026-12-25)

Every price, SKU tier, check frequency, MAP gate, and Apify pricing event in this repository was verified against live public pages or public API endpoints on `2026-12-25`.

## Verified Sources

1. **PriceSentry by Listingrail**
   - `https://pricesentry.listingrail.com/` (HTTP 200)
   - `https://pricesentry.listingrail.com/monitor/shopify` (HTTP 200)
   - `https://pricesentry.listingrail.com/pricing` (HTTP 200)
   - Verified facts: 5-URL free instant checker (no card, no login); Starter `$49/mo` (`$490/yr`, 500 SKUs), Growth `$129/mo` (`$1,290/yr`, 2,500 SKUs), Scale `$249/mo` (`$2,490/yr`, 10,000 SKUs); 4x/day checks; price, stock-out, and MAP exception flags on every paid plan; email, Slack, HMAC-signed webhooks, REST + MCP API included (`$0` surcharge); 14-day no-card trial; read-only.

2. **PricePulse: Price Monitor (by Gather)**
   - `https://trygather.ai/pulse` (HTTP 200)
   - `https://apps.shopify.com/pricepulse-3` (Shopify App Store listing; returns HTTP 429 to automated non-browser fetches, confirmed as Gather's PricePulse app via `trygather.ai/pulse` and Shopify App Store metadata).
   - Verified facts from `trygather.ai/pulse`: Free `$0/forever` (10 products, 30 links, daily checks, in-app alerts), Starter `$19/mo` (100 products, 500 links, daily checks, email + Slack), Growth `$49/mo` (500 products, 2,500 links, every 12 hours), Pro `$99/mo` (2,000 products, 10,000 links, every 6 hours, Amazon tracking). Includes stock-out alerts, MAP alerts, suggested prices, and CSV export. 14-day free trial billed through Shopify.

3. **Pricefy**
   - `https://www.pricefy.io/pricing` (HTTP 200)
   - `https://www.pricefy.io/features/map-msrp-brand-monitoring` (HTTP 200)
   - `https://www.pricefy.io/features/competitors-price-stock-alerts-reports` (HTTP 200)
   - `https://www.pricefy.io/features/shopify-price-monitoring` (HTTP 200)
   - Verified facts: Free `$0/mo` (50 SKUs, 1x/day), Starter `$49/mo` (`$37/mo` annual, 100 SKUs, 2x/day), Pro `$99/mo` (`$74/mo` annual, 2,000 SKUs, 2x/day, Dynamic Repricing), Business `$189/mo` (`$142/mo` annual, 15,000 SKUs, 2x/day, Dynamic + Autopilot Repricing, MAP/MSRP Monitoring), Enterprise `$499/mo` (`$374/mo` annual, 25,000 SKUs, MAP/MSRP Monitoring). Stock alerts delivered via Shopify admin, email, Slack, or webhooks.

4. **Shopify Competitor Price, Stock & MAP Monitor (Apify, `maitreya_buddha`)**
   - `https://apify.com/maitreya_buddha/shopify-competitor-delta-monitor` (HTTP 200)
   - `https://api.apify.com/v2/acts/maitreya_buddha~shopify-competitor-delta-monitor` (HTTP 200 JSON)
   - Verified facts: `PAY_PER_EVENT` pricing (`$0.00005` per `apify-actor-start`, `$0.002` per `delta-event` on FREE tier, down to `$0.0017` on GOLD tier; baseline and unchanged stores are `$0` in delta events). Supports price drops/increases, out-of-stock, restock, new/removed products, and MAP violations with CRITICAL/INVENTORY/CATALOG triage. Public stats on `2026-12-25`: 19 total runs, 2 total users, 30-day runs = 2 succeeded, 3 failed.

5. **Shopify Competitor Price & Stock Watch (Apify, `conceivable_truth_ece`)**
   - `https://apify.com/conceivable_truth_ece/shopify-price-stock-watch` (HTTP 200)
   - `https://api.apify.com/v2/acts/conceivable_truth_ece~shopify-price-stock-watch` (HTTP 200 JSON)
   - Verified facts: `PAY_PER_EVENT` pricing (`$0.00005` per `apify-actor-start`, `$0.001` per `variant-checked`, charged on every checked variant including baseline and unchanged observations). Supports variant price/availability changes, GTIN or custom pair matching, durable webhooks, and reseller MAP monitoring with recovery detection. Public stats on `2026-12-25`: 15 total runs, 1 total user.

6. **Shopify Price & Stock Change Monitor (Apify, `hummingops`)**
   - `https://apify.com/hummingops/shopify-price-monitor` (HTTP 200)
   - `https://api.apify.com/v2/acts/hummingops~shopify-price-monitor` (HTTP 200 JSON)
   - Verified facts: `PAY_PER_EVENT` pricing (`$0.01` per `apify-actor-start`, `$0.003` per `apify-default-dataset-item`). Tracks price drops/increases, sales, out-of-stock/back-in-stock, and new/removed products; mentions MAP monitoring as a downstream use case without a built-in MAP floor engine. Public stats on `2026-12-25`: 5 total runs, 2 total users, 30-day runs = 2 succeeded, 0 failed.

7. **DIY n8n + Apify + Gmail Template**
   - `https://community.n8n.io/t/daily-shopify-competitor-alerts-price-changes-new-products-and-stock-emailed-only-when-something-changes-free-template/328074` (HTTP 200)
   - Verified facts: 5-node daily n8n workflow calling an Apify Shopify scraper in monitoring mode and emailing price, stock, title, and new/removed product diffs via Gmail only when changes occur. Zero mentions of MAP monitoring in the template description.
