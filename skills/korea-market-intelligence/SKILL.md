---
name: korea-market-intelligence
description: "Query live Korean crypto, e-commerce, and equity intelligence: Upbit/Bithumb/Coinone Kimchi Premium + Hana Bank USD/KRW FX + Hyperliquid/OKX/Kraken perp funding, Musinsa K-Fashion rankings & verified reviews, and Naver Blog SmartEditor ONE full-text + Naver Finance KOSPI/KOSDAQ fundamentals via R7Lab MCP, Apify PPE, and $0.01 x402 v2 USDC REST."
license: MIT
metadata:
  author: R7Lab
  version: "1.0.0"
  homepage: "https://r7ai.xyz/kimchi"
---

# Korea Crypto, K-Fashion & Equity Market Intelligence (`korea-market-intelligence`)

Use this skill whenever the user asks for real-time **Korean Kimchi Premium (%)**, Upbit/Bithumb/Coinone KRW domestic spreads, multi-venue crypto perp funding & basis, **Musinsa (무신사)** K-Fashion trend rankings/pricing/reviews, **Naver Blog** Korean consumer sentiment, or **Naver Finance KOSPI/KOSDAQ** stock fundamentals and investor flows.

All three engines run from **Seoul-native pure-HTTP infrastructure** (`46–81 MB` peak RAM, zero headless browsers) — delivering `546` KRW crypto pairs + `930` global perps in `~1.1s`.

## Live 3-Engine Korea Intelligence Matrix

| Vertical | MCP Tool (`https://r7ai.xyz/mcp`) | x402 v2 REST (`$0.01` USDC) | Apify PPE Actor (256 MB) | Live Coverage |
| :--- | :--- | :--- | :--- | :--- |
| **Kimchi Premium & Perp Basis** | `korea_crypto_kimchi_intel` | `/mcp/v1/korea-kimchi` | [`r7lab/korea-kimchi-perp-api`](https://apify.com/r7lab/korea-kimchi-perp-api) (**LIVE `$0.75/1K`**) | Upbit/Bithumb/Coinone KRW pairs, Hana Bank USD/KRW FX, Hyperliquid/OKX/Kraken/Binance funding & L2 |
| **Musinsa K-Fashion** | `musinsa_kfashion_intel` | `/mcp/v1/musinsa-kfashion` | [`r7lab/musinsa-commerce-scraper`](https://apify.com/r7lab/musinsa-commerce-scraper) (`$0.80/1K`) | Real-time category rankings, live viewer/buyer engagement, KRW discount search, verified sizing reviews |
| **Naver Blog & KOSPI/KOSDAQ** | `naver_korea_intel` | `/mcp/v1/naver-korea` | [`r7lab/naver-blog-finance-scraper`](https://apify.com/r7lab/naver-blog-finance-scraper) (`$0.75/1K`) | Naver Blog SmartEditor ONE full-text + KST timestamps; KOSPI/KOSDAQ rankings, PER/PBR/EPS/52W, investor flows & news |

---

## Step 1 — Connect Zero-Key Remote MCP

**Claude Code (1 command):**
```bash
claude mcp add --transport http r7lab https://r7ai.xyz/mcp
```

**Claude Desktop / Cursor (`.cursor/mcp.json`) / Windsurf:**
```json
{
  "mcpServers": {
    "r7lab": {
      "url": "https://r7ai.xyz/mcp"
    }
  }
}
```

*(Dedicated Kimchi & Perp MCP endpoint is also live at `https://r7ai.xyz/kimchi/api/mcp`; live web radar at `https://r7ai.xyz/kimchi`.)*

---

## Exact MCP Tool Parameters & Playbooks

### Playbook A — Kimchi Premium, Domestic KRW Arb & Perp Funding Screen
Use `korea_crypto_kimchi_intel`:
- **Live Kimchi Premium**: `mode="kimchi_premium"`, `symbols=["BTC","ETH","XRP","SOL"]` (omit for full market), `sort_by="kimchi_premium_desc"` (or `"volume_usd"`, `"kimchi_premium_asc"`), `min_volume_usd_m=1.0`, `max_items=10`.
- **Upbit vs Bithumb vs Coinone Spreads**: `mode="domestic_arb"`, `sort_by="domestic_spread_desc"`, `min_volume_usd_m=1.0`.
- **Orderbook Slippage Check**: `mode="orderbook"`, `symbols=["BTC","XRP"]`.
- **Cross-Venue Perp Funding Carry**: `mode="funding_matrix"`, `sort_by="funding_abs_desc"`, `max_items=10` (compares Hyperliquid, OKX, Kraken, Binance annualized funding & basis).

### Playbook B — K-Fashion Brand Demand + Korean Consumer Sentiment (Musinsa + Naver Blog)
1. **Top trending K-Fashion SKUs**: Call `musinsa_kfashion_intel(mode="rankings", category_code="000", gender="A", max_items=10)` (`gender`: `"A"` all, `"M"` men, `"F"` women; `category_code="000"` overall, `"001"` tops, `"002"` outerwear, `"003"` pants, `"103"` shoes).
2. **Search brand pricing & inspect verified buyer fit reviews**: Call `musinsa_kfashion_intel(mode="search", keyword="Matin Kim", max_items=10)` -> take top `goods_no` -> call `musinsa_kfashion_intel(mode="reviews", goods_no="<goods_no>", max_items=10)`.
3. **Cross-check Korean blog buzz**: Call `naver_korea_intel(mode="blog_search", query="마뗑킴 후기", include_full_text=true, max_items=5)` for full SmartEditor ONE post text, tags, and KST dates.

### Playbook C — KOSPI/KOSDAQ Fundamentals + Domestic Retail Sentiment
1. **Market movers**: Call `naver_korea_intel(mode="finance_market", market="KOSPI", max_items=10)` (or `market="KOSDAQ"`).
2. **Exact ticker deep dive**: Call `naver_korea_intel(mode="finance_stock", stock_codes=["005930", "000660", "035420"], max_items=5)` (6-digit KRX codes: Samsung Electronics `005930`, SK Hynix `000660`, NAVER `035420`) to retrieve PER, PBR, EPS, 52-week range, foreign/institutional flows, and Korean headlines.

---

## Pay-Per-Call x402 v2 REST (`$0.01` USDC, Zero Account)

Zero rate limits and zero signup via Base (`eip155:8453`) or Polygon (`eip155:137`) USDC (`X-PAYMENT` / `PAYMENT-SIGNATURE`, PayAI Facilitator):

- **Catalog**: [`https://r7ai.xyz/.well-known/x402`](https://r7ai.xyz/.well-known/x402) · [x402scan Listing (`b9a9f5ab`)](https://www.x402scan.com/server/b9a9f5ab-7e7d-495c-84e3-fb55700a2902)

```bash
# Live Kimchi Premium + Hana Bank FX ($0.01 USDC)
curl -i -X POST https://r7ai.xyz/mcp/v1/korea-kimchi \
  -H "Content-Type: application/json" \
  -d '{"mode":"kimchi_premium","symbols":["BTC","ETH","XRP","SOL"],"sort_by":"volume_usd","max_items":20}'

# Musinsa live category rankings ($0.01 USDC)
curl -i -X POST https://r7ai.xyz/mcp/v1/musinsa-kfashion \
  -H "Content-Type: application/json" \
  -d '{"mode":"rankings","category_code":"000","gender":"A","max_items":25}'

# Naver Finance KOSPI snapshot ($0.01 USDC)
curl -i -X POST https://r7ai.xyz/mcp/v1/naver-korea \
  -H "Content-Type: application/json" \
  -d '{"mode":"finance_market","market":"KOSPI","max_items":20}'
```

---

## Bulk Pipelines & 1-Click Live Apify Tasks

For scheduled snapshots, backtest datasets, or 1,000+ SKU/stock runs at 256 MB RAM:

| 1-Click Live Apify Task | Slug / Direct Link | Focus |
| :--- | :--- | :--- |
| **Upbit/Bithumb Kimchi Tracker** | [`r7lab/upbit-bithumb-kimchi-premium`](https://apify.com/r7lab/korea-kimchi-perp-api/upbit-bithumb-kimchi-premium) | Real-time BTC/altcoin Kimchi Premium vs global spot |
| **KRW Domestic Arb Scanner** | [`r7lab/korean-won-crypto-arbitrage-scanner`](https://apify.com/r7lab/korea-kimchi-perp-api/korean-won-crypto-arbitrage-scanner) | Upbit vs Bithumb vs Coinone KRW price dislocations |
| **Multi-Venue Perp Funding API** | [`r7lab/hyperliquid-okx-perp-funding-rates`](https://apify.com/r7lab/korea-kimchi-perp-api/hyperliquid-okx-perp-funding-rates) | Hyperliquid, OKX, Kraken & Binance funding & basis |

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")
run = client.actor("r7lab/korea-kimchi-perp-api").call(
    run_input={"mode": "kimchi_premium", "minVolumeUsd": 1_000_000, "sortBy": "kimchi_premium_desc", "maxItems": 50},
    memory_mbytes=256,
)
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["symbol"], f"{row.get('kimchi_premium_pct')}%", row.get("upbit_krw"))
```
