# R7Lab 256MB Pure-HTTP Apify Actors & MCP Tools

[![Apify Profile](https://img.shields.io/badge/Apify_Store-r7lab-00C795?style=flat-square&logo=apify)](https://apify.com/r7lab)
[![MCP Compatible](https://img.shields.io/badge/MCP-mcp.apify.com-6366F1?style=flat-square)](https://mcp.apify.com)
[![Memory](https://img.shields.io/badge/Memory-256MB_Pure_HTTP-10B981?style=flat-square)](#benchmarks)

Ultra-lightweight **256 MB pure-HTTP** data extraction & intelligence Actors built for AI Agents (Claude Desktop, Cursor, Windsurf, Cline via Apify Hosted MCP) and automated Python/Node.js pipelines — **zero headless browser overhead, 16× lower compute footprint** than 4 GB Playwright/Puppeteer scrapers.

---

> **Try it free in your browser (zero login)**: Audit any single domain for GEO/AEO, `/llms.txt`, AI crawler `robots.txt`, Schema.org & Post-Quantum TLS 1.3 live at [**r7ai.xyz/geo**](https://r7ai.xyz/geo) — then use `r7lab/geo-aeo-llms-auditor` below for bulk 1,000+ domain runs or Claude/Cursor MCP.

## Live Cloud-Verified Actor Fleet

| Actor | Use Case | Cloud Peak RAM | Live Run Cost | Apify Store |
| :--- | :--- | :---: | :---: | :--- |
| ![GEO](assets/geo-aeo-llms-auditor.png) **`r7lab/geo-aeo-llms-auditor`** | Bulk AI Search Readiness (GEO/AEO), `/llms.txt`, AI crawler `robots.txt` (`GPTBot`/`ClaudeBot`/`PerplexityBot`), Schema.org JSON-LD & RFC 10024 Post-Quantum TLS 1.3 auditor | **68.9 MB** | `~$0.00013` | [`apify.com/r7lab/geo-aeo-llms-auditor`](https://apify.com/r7lab/geo-aeo-llms-auditor) |
| ![ARB](assets/prediction-markets-arb-api.png) **`r7lab/prediction-markets-arb-api`** | Unified prediction markets feed, cross-venue YES probability arbitrage scanner & Kalshi orderbook depth across **Kalshi v2 + Polymarket Gamma + Manifold** | **82–106 MB** | `~$0.00013` | [`apify.com/r7lab/prediction-markets-arb-api`](https://apify.com/r7lab/prediction-markets-arb-api) |
| ![MRR](assets/trustmrr-revenue-scraper.png) **`r7lab/trustmrr-revenue-scraper`** | TrustMRR verified startup MRR, 30d/all-time revenue, 14,000+ startup directory, `/acquire` M&A asking multiples & founder X/Twitter leads | **77–100 MB** | `~$0.00011` | [`apify.com/r7lab/trustmrr-revenue-scraper`](https://apify.com/r7lab/trustmrr-revenue-scraper) |
| ![NAVER](assets/naver-blog-finance-scraper.png) **`r7lab/naver-blog-finance-scraper`** | Korean **Naver Blog** full-text extractor (SmartEditor ONE, tags, images, KST timestamps) & **Naver Finance** KOSPI/KOSDAQ rankings, fundamentals (PER/PBR/EPS/52W), investor flows & live news | **58–79 MB** | `~$0.00012` | [`apify.com/r7lab/naver-blog-finance-scraper`](https://apify.com/r7lab/naver-blog-finance-scraper) |
| ![MUSINSA](assets/musinsa-commerce-scraper.png) **`r7lab/musinsa-commerce-scraper`** | **Musinsa (무신사)** Korea #1 K-fashion pure-JSON scraper: real-time category rankings with live viewer/buyer counts, keyword search with KRW discounts, and verified customer reviews with sizing surveys | **46–81 MB** | `~$0.00010` | [`apify.com/r7lab/musinsa-commerce-scraper`](https://apify.com/r7lab/musinsa-commerce-scraper) |

---

## 1-Minute MCP Setup (Claude Desktop / Cursor / Windsurf)

Connect any R7Lab Actor directly to your AI coding or research assistant through Apify's official Hosted MCP Server (`https://mcp.apify.com`):

```json
{
  "mcpServers": {
    "r7lab-apify-tools": {
      "url": "https://mcp.apify.com/?actors=r7lab/geo-aeo-llms-auditor,r7lab/prediction-markets-arb-api,r7lab/trustmrr-revenue-scraper,r7lab/naver-blog-finance-scraper,r7lab/musinsa-commerce-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

See [`examples/claude_desktop_config.json`](examples/claude_desktop_config.json) for ready-to-paste config.

---

## Python SDK Quickstart

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

# 1. Audit domains for GEO/AEO, llms.txt & Post-Quantum TLS 1.3
run = client.actor("r7lab/geo-aeo-llms-auditor").call(
    run_input={"urls": ["https://stripe.com", "https://openai.com"], "includePqcTls": True},
    memory_mbytes=256,
)
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["domain"], row["ai_readiness_score"], row["has_llms_txt"], row["pqc_tls_ready"])

# 2. Scan live Kalshi vs Polymarket vs Manifold divergences
arb_run = client.actor("r7lab/prediction-markets-arb-api").call(
    run_input={"mode": "arbitrage", "venues": ["kalshi", "polymarket", "manifold"], "minArbSpreadPct": 3.0},
    memory_mbytes=256,
)
for sig in client.dataset(arb_run["defaultDatasetId"]).iterate_items():
    print(sig["venue_a"], sig["prob_a"], "vs", sig["venue_b"], sig["prob_b"], f"diff={sig['prob_diff_pct']}%")
```

Full examples for all 5 Actors are in [`examples/python_quickstart.py`](examples/python_quickstart.py).

---

## Benchmarks

Every Actor in this collection was engineered by reverse-engineering clean HTTP/JSON/XHR endpoints instead of spinning up 4 GB Chromium containers:

- **Memory footprint**: **46–106 MB peak RSS** (runs comfortably inside Apify's lowest 256 MB memory tier).
- **Cold-start + execution**: **0.2–4.5 seconds** for typical payloads.
- **Explicit JSON Schema**: All 5 Actors ship strict `input_schema.json` + typed `dataset_schema.json` fields and Overview views so MCP agents invoke parameters cleanly without hallucinating keys.

---

## Related Open-Source Infrastructure by R7Lab

- **[PQC-Radar](https://github.com/R7lab/pqc-radar)** ([Live Web Prober](https://pqc.r7ai.xyz)) — Zero-dependency RFC 8446 5-group Post-Quantum TLS 1.3 (ML-KEM / RFC 10024), SSH KEXINIT, and GitHub Action CI regression gate (`R7lab/pqc-radar@v1`).

## License

MIT License for documentation, configs, icons, and SDK examples in this companion repository.
