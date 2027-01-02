# R7Lab 256MB Pure-HTTP MCP Server & Apify Actors

> **24h Fixed-Scope Custom Builds & Seoul-IP Feeds (`$79–$199`)**: Need live KOSPI equities (`0.23s`), Upbit/Bithumb/Coinone Kimchi spreads (`0.37s`), Naver Blog consumer-buzz reviews (`0.58s`), or a custom Python FastMCP connector? Request a **free 10-row live sample** at [`hello@r7ai.xyz`](mailto:hello@r7ai.xyz?subject=Seoul-IP%2010-row%20sample%20request).


[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-r7lab-r7lab-mcp-actors-70ff1cd9/badge.svg)](https://www.tensorblock.co/mcp/servers/github-r7lab-r7lab-mcp-actors-70ff1cd9)

[![Direct Free MCP](https://img.shields.io/badge/Free_Hosted_MCP-r7ai.xyz%2Fmcp-6366F1?style=flat-square)](https://r7ai.xyz/mcp)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-io.github.R7lab%2Fr7lab--mcp--actors-0EA5E9?style=flat-square)](server.json)
[![Apify Profile](https://img.shields.io/badge/Apify_Store-r7lab-00C795?style=flat-square&logo=apify)](https://apify.com/r7lab)
[![Memory](https://img.shields.io/badge/Memory-256MB_Pure_HTTP-10B981?style=flat-square)](#benchmarks)
[![Glama MCP Server](https://glama.ai/mcp/servers/R7lab/r7lab-mcp-actors/badges/score.svg)](https://glama.ai/mcp/servers/R7lab/r7lab-mcp-actors)

Ultra-lightweight **256 MB pure-HTTP** intelligence & data extraction tools built for **Claude Desktop, Cursor, Windsurf, Cline**, and automated Python/Node.js pipelines — **zero headless browser overhead, 16× lower compute footprint** than 4 GB Playwright/Puppeteer scrapers.

Connect instantly with **zero signup** via our direct Streamable-HTTP MCP server (**`https://r7ai.xyz/mcp`**, 15 calls/hr free), or scale to **1,000+ record batch runs** via Apify Hosted MCP (`https://mcp.apify.com`).

> **Higher limits & unified key**: Grab an instant **`r7k_` key with 500 free trial credits** at [**r7ai.xyz/mcp/credits**](https://r7ai.xyz/mcp/credits) (`$10 = 25k` / `$25 = 75k` / `$99 = 400k` calls via Base/Solana USDC, zero KYC, `0` credits charged on errors) · B2B wholesale: [**r7ai.xyz/mcp/wholesale**](https://r7ai.xyz/mcp/wholesale).

> **Try free in your browser (zero login)**:
> - **GEO/AEO, `/llms.txt`, AI Crawler & Post-Quantum TLS Auditor (50-Company Census)**: [**r7ai.xyz/geo**](https://r7ai.xyz/geo)
> - **Chrome Extension MV3 Security Auditor & App/Play Store Radar (30 Top Extensions / 311M Installs)**: [**r7ai.xyz/ext**](https://r7ai.xyz/ext)
> - **Y Combinator 6,425+ Startup Intelligence Terminal (Through W27)**: [**r7ai.xyz/yc**](https://r7ai.xyz/yc)
> - **Live Kalshi + Polymarket + Manifold Arbitrage Scanner**: [**r7ai.xyz/arb**](https://r7ai.xyz/arb)
> - **Verified SaaS MRR & M&A Valuation Multiples Radar (117+ Startups)**: [**r7ai.xyz/mrr**](https://r7ai.xyz/mrr)
> - **Real-Time Korea Kimchi Premium & Perp Basis Radar (50 EN+KR Coin Pages)**: [**r7ai.xyz/kimchi**](https://r7ai.xyz/kimchi)
> - **Substack Archives, 35 Category Leaderboards & Global Search Remote MCP**: [**r7ai.xyz/substack**](https://r7ai.xyz/substack) (`https://r7ai.xyz/substack/api/mcp`)
> - **Hacker News Feeds, Structured Who Is Hiring Leads & Comment Trees Remote MCP**: [**r7ai.xyz/hn**](https://r7ai.xyz/hn) (`https://r7ai.xyz/hn/api/mcp`)
> - **Podcast Directory, SSRF-Safe RSS Episodes, VTT Transcripts & Host Emails Remote MCP**: [**r7ai.xyz/podcast**](https://r7ai.xyz/podcast) (`https://r7ai.xyz/podcast/api/mcp`)
> - **arXiv Research Papers, GitHub/HF Code Links & Crossref DOI Citations Remote MCP**: [**r7ai.xyz/arxiv**](https://r7ai.xyz/arxiv) (`https://r7ai.xyz/arxiv/api/mcp`)
> - **Post-Quantum TLS 1.3 & SSH Wire Prober + Remote/Stdio MCP**: [**pqc.r7ai.xyz**](https://pqc.r7ai.xyz) (`https://pqc.r7ai.xyz/api/mcp`)
>
> **Empirical Research Reports**:
> - [2026-12 AI Search Readiness & `/llms.txt` Census (50 Top AI & Tech Domains)](docs/ai-search-readiness-census-2026-12.md)
> - [2026-12 Chrome Extension MV3 Permission & Security Audit (30 Top Extensions, 311.6M Installs)](docs/chrome-extensions-mv3-audit-2026-12.md)

---

## Install as Agent Skills (Claude Code, Cursor, Codex, Gemini CLI)

Install all 4 production-ready R7Lab Agent Skills (following the open [`skills.sh`](https://skills.sh) / Agent Skills specification) in one command — giving your coding or research agent exact playbooks for our zero-key Remote MCP servers, local VPC OCI containers, bulk 256 MB Apify PPE Actors, and `$0.01–$0.02` x402 v2 USDC APIs:

```bash
npx skills add R7lab/r7lab-mcp-actors
```

| Skill | Path | Coverage & Execution Rails |
| :--- | :--- | :--- |
| **`pqc-tls-auditor`** | [`skills/pqc-tls-auditor/SKILL.md`](skills/pqc-tls-auditor/SKILL.md) | 5-group NIST ML-KEM & NSA CNSA 2.0 TLS 1.3 (RFC 8446 HRR), SSH `:22` KEXINIT, leaf X.509 expiry & `R7lab/pqc-radar@v1` CI gate via `pqc.r7ai.xyz/api/mcp`, `ghcr.io/r7lab/pqc-radar:latest --allow-private`, Apify PPE (`$1.00/1K`), and `$0.01` x402 batch API |
| **`geo-aeo-llms-auditor`** | [`skills/geo-aeo-llms-auditor/SKILL.md`](skills/geo-aeo-llms-auditor/SKILL.md) | AI Search Readiness (GEO/AEO 0–100), `/llms.txt`, 10-bot `/robots.txt`, Schema.org JSON-LD, edge `Accept: text/markdown` & PQC TLS via `r7ai.xyz/geo/api/mcp`, `R7lab/geo-radar@v1`, Apify PPE (`$1.50/1K`), and `$0.01` x402 REST |
| **`startup-research-intelligence`** | [`skills/startup-research-intelligence/SKILL.md`](skills/startup-research-intelligence/SKILL.md) | End-to-end B2B lead-gen & AI research across YC 6,425+ startups/founders/jobs, TrustMRR verified SaaS MRR/M&A multiples, HN `Who is hiring?`, Substack Markdown archives, Podcast host emails & arXiv code/citation papers via `r7ai.xyz/mcp`, Apify PPE, and x402 |
| **`korea-market-intelligence`** | [`skills/korea-market-intelligence/SKILL.md`](skills/korea-market-intelligence/SKILL.md) | Seoul-native Upbit/Bithumb/Coinone Kimchi Premium + Hana Bank FX + Hyperliquid/OKX/Kraken perp funding, Musinsa K-Fashion rankings/reviews, and Naver Blog + KOSPI/KOSDAQ fundamentals via `r7ai.xyz/mcp`, Apify PPE, and x402 |

---

## Four Ways to Connect: Hosted MCP, Apify Bulk, Direct x402 REST & Wholesale Monthly Keys

| Option | Endpoint | Auth / Cost | Best For |
| :--- | :--- | :--- | :--- |
| **1. Free Direct Hosted MCP** | `https://r7ai.xyz/mcp` *(Streamable HTTP)* | **No signup / no API key** (`15 calls/hr` free; `$0.01–$0.02` x402 overflow) | Instant plug-and-play testing & interactive agent research |
| **2. Unlimited Bulk Apify MCP** | `https://mcp.apify.com/?actors=r7lab/...` | Apify API Token (Pay-Per-Event / usage) | Production pipelines, 1,000+ record batch runs & scheduled datasets |
| **3. Direct x402 Paid REST APIs** | `https://r7ai.xyz/mcp/v1/<slug>` *(HTTP 402 + Bazaar)* | **No account / no API key** (`$0.01–$0.02` USDC on Base or Polygon via PayAI; `$0.02` for `token-verdict` & `wallet-audit`, `$0.01` for the other 18 + `pqc`) | Autonomous `x402-fetch` agents, zero hourly cap, instant pay-per-call |
| **4. Wholesale Monthly API Keys** | [`https://r7ai.xyz/mcp/wholesale`](https://r7ai.xyz/mcp/wholesale) | Dedicated `X-API-Key` / `Bearer` (`Starter $29/mo` 2k · `Growth $89/mo` 10k · `Scale $249/mo` 35k · **`USDC -15%`**) | SaaS/API platforms, B2B redistribution, predictable monthly billing |

### Option 1: Zero-Signup Free Hosted MCP (`https://r7ai.xyz/mcp`)

**Claude Code (1-line CLI):**

```bash
claude mcp add --transport http r7lab https://r7ai.xyz/mcp
```

Paste into **Claude Desktop**, **Cursor** (`.cursor/mcp.json`), or **Windsurf** — no account or token required:

```json
{
  "mcpServers": {
    "r7lab": {
      "url": "https://r7ai.xyz/mcp"
    }
  }
}
```

For stdio-only MCP clients that do not yet support remote Streamable HTTP directly, use our zero-dependency Python CLI & stdio bridge ([`r7lab_mcp_cli.py`](r7lab_mcp_cli.py), stdlib-only, MIT):

```bash
# 1. List all 20 free MCP tools
python3 r7lab_mcp_cli.py --list

# 2. Call any tool directly from the terminal
python3 r7lab_mcp_cli.py --tool gas_oracle --args '{"chains":["base"]}'

# 3. Install globally as `r7lab-mcp` (zero runtime dependencies)
pip install git+https://github.com/R7lab/r7lab-mcp-actors.git@v1.8.0
r7lab-mcp --list
```

Claude Desktop / Cursor / Windsurf / Cline stdio config (no Node.js or API key required):

```json
{
  "mcpServers": {
    "r7lab": {
      "command": "python3",
      "args": ["/path/to/r7lab_mcp_cli.py", "--stdio"]
    }
  }
}
```

Or bridge via `mcp-remote`:

```json
{
  "mcpServers": {
    "r7lab": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://r7ai.xyz/mcp"]
    }
  }
}
```

> Official MCP Registry metadata is defined in [`server.json`](server.json) (`io.github.R7lab/r7lab-mcp-actors`).

### Try Online on Glama

View the R7Lab MCP server listing on [Glama (`R7lab/r7lab-mcp-actors`)](https://glama.ai/mcp/servers/R7lab/r7lab-mcp-actors) to:
- Browse all 20 pure-HTTP MCP tools, schemas, and the live quality score badge.
- Test the hosted Streamable-HTTP server online before installing using [Glama MCP Inspector](https://glama.ai/mcp/inspector).

### Option 2: Unlimited Bulk Apify Hosted MCP (`https://mcp.apify.com`)

Need high-volume batch runs (1,000+ domains, full category scrapes, or persistent Apify datasets)? Connect our **live public Pay-Per-Event Actors** (out of **13 cloud-verified 256 MB Actors**) via Apify's official Hosted MCP server:

```json
{
  "mcpServers": {
    "r7lab-apify-tools": {
      "url": "https://mcp.apify.com/?actors=r7lab/pqc-tls-ssh-auditor,r7lab/geo-aeo-llms-auditor,r7lab/app-extension-store-scraper,r7lab/yc-startup-intelligence-scraper,r7lab/korea-kimchi-perp-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

See [`examples/claude_desktop_config.json`](examples/claude_desktop_config.json) for the ready-to-paste Apify MCP config.

### Option 3: Direct Pay-Per-Call x402 REST APIs (`$0.01–$0.02` USDC on Base/Polygon, Zero Account)

Built for autonomous **`x402-fetch`**, **Coinbase Bazaar**, and **`x402scan`** agents that want zero rate limits, higher per-call batch caps, and no account or API key. Every endpoint returns an immediate spec-compliant **HTTP `402 Payment Required`** challenge with **`extensions.bazaar`** discovery metadata and settles **`$0.02` USDC** for `token-verdict` / `wallet-audit` and **`$0.01` USDC** for the other 19 endpoints (18 on `r7ai.xyz` + 1 on `pqc.r7ai.xyz`) on **Base** or **Polygon** via the [PayAI Facilitator](https://facilitator.payai.network) (`X-PAYMENT` / `PAYMENT-SIGNATURE` header; on-chain settlement runs only after successful tool execution, returning a base64 `X-PAYMENT-RESPONSE` receipt). Non-custodial read-only service operated by **R7lab** (independent software studio, Seoul, South Korea) — [Terms](https://r7ai.xyz/terms) · [Privacy](https://r7ai.xyz/privacy).

- **Machine-readable x402 v2 discovery catalogs & live `x402scan.com` servers (21 total endpoints)**:
  - **R7Lab 20-endpoint x402 v2 server**: [`https://r7ai.xyz/.well-known/x402`](https://r7ai.xyz/.well-known/x402) ([`.json`](https://r7ai.xyz/.well-known/x402.json)) · OpenAPI 3.1 (`x-payment-info`): [`https://r7ai.xyz/openapi.json`](https://r7ai.xyz/openapi.json) · **Live x402scan**: [`x402scan.com/server/b9a9f5ab-7e7d-495c-84e3-fb55700a2902`](https://www.x402scan.com/server/b9a9f5ab-7e7d-495c-84e3-fb55700a2902)
  - **PQC-Radar batch x402 v2 server (21st endpoint)**: [`https://pqc.r7ai.xyz/.well-known/x402`](https://pqc.r7ai.xyz/.well-known/x402) ([`.json`](https://pqc.r7ai.xyz/.well-known/x402.json)) · OpenAPI 3.1 (`x-payment-info`): [`https://pqc.r7ai.xyz/openapi.json`](https://pqc.r7ai.xyz/openapi.json) · **Live x402scan**: [`x402scan.com/server/53de2b8c-5993-48a5-943d-6d1c61f88dad`](https://www.x402scan.com/server/53de2b8c-5993-48a5-943d-6d1c61f88dad)

| Direct x402 v2 REST Endpoint (`POST`) | Underlying MCP Tool / Engine | Price (Base / Polygon USDC) |
| :--- | :--- | :---: |
| `https://pqc.r7ai.xyz/api/v1/audit-batch` | `pqc-radar` batch — Concurrent 5-group NIST ML-KEM TLS 1.3, CNSA 2.0, X.509 expiry & SSH `:22` KEXINIT audit (1–25 hosts) | `$0.01` |
| `https://r7ai.xyz/mcp/v1/geo-audit` | `geo_aeo_pqc_audit` — GEO/AEO, `/llms.txt`, 10-bot `robots.txt` & PQC TLS 1.3 | `$0.01` |
| `https://r7ai.xyz/mcp/v1/prediction-markets` | `prediction_markets_scan` — Kalshi v2, Polymarket & Manifold quotes/arb/L2 | `$0.01` |
| `https://r7ai.xyz/mcp/v1/trustmrr` | `trustmrr_revenue_intel` — Verified startup MRR, `/acquire` multiples & X leads | `$0.01` |
| `https://r7ai.xyz/mcp/v1/app-store` | `app_extension_store_intel` — Apple, Google Play & Chrome Web Store + MV3 audit | `$0.01` |
| `https://r7ai.xyz/mcp/v1/yc-startups` | `ycombinator_startup_intel` — 6,425+ YC startups, founders & salary-banded jobs | `$0.01` |
| `https://r7ai.xyz/mcp/v1/korea-kimchi` | `korea_crypto_kimchi_intel` — Korea Kimchi Premium, KRW spreads & perp funding | `$0.01` |
| `https://r7ai.xyz/mcp/v1/naver-korea` | `naver_korea_intel` — Naver Blog full-text & Naver Finance KOSPI/KOSDAQ | `$0.01` |
| `https://r7ai.xyz/mcp/v1/musinsa-kfashion` | `musinsa_kfashion_intel` — Musinsa live rankings, search & verified reviews | `$0.01` |
| `https://r7ai.xyz/mcp/v1/substack` | `substack_intel` — Substack publication archives, full Markdown, 35 category leaderboards & global search | `$0.01` |
| `https://r7ai.xyz/mcp/v1/hacker-news` | `hacker_news_intel` — Hacker News Firebase feeds, Algolia search, structured Who Is Hiring leads & comment trees | `$0.01` |
| `https://r7ai.xyz/mcp/v1/podcast-rss` | `podcast_rss_intel` — Apple Podcasts directory, SSRF-safe live RSS/Atom episodes, MP3/M4A & VTT transcripts, and host outreach emails | `$0.01` |
| `https://r7ai.xyz/mcp/v1/arxiv-papers` | `arxiv_papers_intel` — Official arXiv Atom API search, daily category radar, GitHub/HF code repos & Crossref DOI citations | `$0.01` |
| `https://r7ai.xyz/mcp/v1/token-verdict` | `token_verdict` — Pre-trade Base/Solana/EVM token safety & liquidity verdict (DexScreener + GoPlus + RugCheck summary, deterministic 0–100 risk score) | `$0.02` |
| `https://r7ai.xyz/mcp/v1/defi-yields` | `defi_yields_scan` — DeFiLlama 18,900+ live yield pools across Base/Solana/EVM with stablecoin, TVL, IL-risk & risk-adjusted APY ranking | `$0.01` |
| `https://r7ai.xyz/mcp/v1/wallet-audit` | `wallet_audit` — Multi-chain wallet security & balance audit (GoPlus + batched RPC across 6 EVM chains + Solana; sanctions, phishing, EOA/contract, USDC) | `$0.02` |
| `https://r7ai.xyz/mcp/v1/dex-trending` | `dex_trending_scan` — DexScreener boosted-top & latest-profile token scanner with deduplicated pair enrichment & 0–100 momentum score | `$0.01` |
| `https://r7ai.xyz/mcp/v1/gas-oracle` | `gas_oracle` — Live gas & priority fees across 6 EVM chains + Solana with USD cost estimates for transfer, ERC-20 & DEX swap | `$0.01` |
| `https://r7ai.xyz/mcp/v1/stablecoin-peg` | `stablecoin_peg_health` — DeFiLlama 490+ stablecoins peg deviation (bps), depeg alerts & 1d/7d supply deltas | `$0.01` |
| `https://r7ai.xyz/mcp/v1/crypto-sentiment` | `crypto_sentiment_macro` — Alternative.me Fear & Greed (1–30d), CoinGecko global dominance/cap & Binance 24h spot majors | `$0.01` |
| `https://r7ai.xyz/mcp/v1/ens-resolve` | `ens_identity_lookup` — Strict allowlisted `.eth`, reverse EVM `0x...` & Solana `.sol` (SNS) resolver with avatar & social records | `$0.01` |

```bash
# 1. Inspect the full x402 discovery catalogs & OpenAPI 3.1 specs (HTTP 200)
curl -s https://r7ai.xyz/.well-known/x402 | jq '.endpoints | map({url, price_usd})'
curl -s https://pqc.r7ai.xyz/.well-known/x402 | jq '.endpoints | map({url, price_usd})'

# 2. Probe any endpoint for immediate HTTP 402 + extensions.bazaar metadata
curl -i -X POST https://r7ai.xyz/mcp/v1/korea-kimchi \
  -H "Content-Type: application/json" \
  -d '{"mode":"kimchi_premium","symbols":["BTC","ETH","SOL"]}'
```

### Option 4: Wholesale / Bulk Monthly API Keys (`X-API-Key`)

Building an agent platform, analytics product, or API catalog and prefer **predictable monthly billing + commercial redistribution** over per-call x402 wallet signing? Provision a metered key at **[`https://r7ai.xyz/mcp/wholesale`](https://r7ai.xyz/mcp/wholesale)** (works across all 20 `POST /mcp/v1/*` REST endpoints and `/mcp` Streamable HTTP).

| Tier | Calls / Month | Monthly (Card / Invoice) | Monthly (USDC, `-15%`) | Highlights |
| :--- | ---: | ---: | ---: | :--- |
| **Starter** | `2,000` | `$29/mo` | `$24.65/mo` | All 20 feeds, `X-API-Key` / `Bearer`, commercial redistribution |
| **Growth** | `10,000` | `$89/mo` | `$75.65/mo` | Higher RPM ceiling, per-tool usage breakdown |
| **Scale** | `35,000` | `$249/mo` | `$211.65/mo` | Optional scoped `allowed_tools`, custom volume & invoice billing |

- **Free 7-day 1,000-call sandbox key**: request directly at [`https://r7ai.xyz/mcp/wholesale`](https://r7ai.xyz/mcp/wholesale).
- **Failed calls never count**: `4xx` validation errors and `5xx` upstream failures do not decrement monthly quota.
- **Commercial redistribution permitted**: bundle, embed, or resell under active subscription.

```bash
# Call any /mcp/v1/* feed with your dedicated partner key
curl -s -X POST https://r7ai.xyz/mcp/v1/substack \
  -H "X-API-Key: r7p_YOUR_KEY" -H "Content-Type: application/json" \
  -d '{"mode":"search","query":"AI agents","limit":10}'

# Check real-time monthly quota & per-tool usage (Bearer also supported)
curl -s https://r7ai.xyz/mcp/partner/usage \
  -H "Authorization: Bearer r7p_YOUR_KEY"
```

---

## Live 20-Tool MCP & Cloud-Verified 13-Actor Fleet

All **20 MCP tools** are live with zero signup on `https://r7ai.xyz/mcp` and via x402 v2 REST (**21 endpoints total** including `pqc.r7ai.xyz/api/v1/audit-batch`). Below are the **13 cloud-verified 256 MB Apify Actors**; the 8 additional Web3/DeFi tools (`token_verdict`, `defi_yields_scan`, `wallet_audit`, `dex_trending_scan`, `gas_oracle`, `stablecoin_peg_health`, `crypto_sentiment_macro`, `ens_identity_lookup`) are documented in the x402 table above and discoverable via `python3 r7lab_mcp_cli.py --list`.

| Tool / Actor | Status & PPE Price | Capabilities & Blue-Ocean Coverage | Cloud Peak RAM | Apify Store |
| :--- | :---: | :--- | :---: | :--- |
| ![PQC](assets/pqc-tls-ssh-auditor.png) **`r7lab/pqc-tls-ssh-auditor`** | **🟢 LIVE · `$1.00 / 1K`** | Bulk wire-level **Post-Quantum TLS 1.3** (all 5 NIST ML-KEM & CNSA 2.0 `0x11ed` groups), leaf X.509 cert expiry, **SSH `:22` `KEXINIT`** & protocol-inversion auditor (up to 5,000 domains/run) | **~60 MB** | [`apify.com/r7lab/pqc-tls-ssh-auditor`](https://apify.com/r7lab/pqc-tls-ssh-auditor) |
| ![GEO](assets/geo-aeo-llms-auditor.png) **`r7lab/geo-aeo-llms-auditor`** | **🟢 LIVE · `$1.50 / 1K`** | Bulk AI Search Readiness (**GEO/AEO**), `/llms.txt`, 10-bot AI crawler `robots.txt` (`GPTBot`/`ClaudeBot`/`PerplexityBot`), Schema.org JSON-LD & RFC 10024 **Post-Quantum TLS 1.3** auditor | **68.9 MB** | [`apify.com/r7lab/geo-aeo-llms-auditor`](https://apify.com/r7lab/geo-aeo-llms-auditor) |
| ![APPEXT](assets/app-extension-store-scraper.png) **`r7lab/app-extension-store-scraper`** | **🟢 LIVE · `$0.50 / 1K`** | Unified **Apple App Store**, **Google Play Store** (multi-page `batchexecute` reviews) & **Chrome Web Store** (user counts, developer emails & full MV3 `manifest.json` permission security audit) | **53–54 MB** | [`apify.com/r7lab/app-extension-store-scraper`](https://apify.com/r7lab/app-extension-store-scraper) |
| ![YC](assets/yc-startup-intelligence-scraper.png) **`r7lab/yc-startup-intelligence-scraper`** | **🟢 LIVE · `$0.50 / 1K`** | Search **6,425+ Y Combinator startups** (daily-updated through W26/2027), batch analytics, plus live founder X/LinkedIn handles & salary-banded open jobs directly from `ycombinator.com` | **49–54 MB** | [`apify.com/r7lab/yc-startup-intelligence-scraper`](https://apify.com/r7lab/yc-startup-intelligence-scraper) |
| ![KIMCHI](assets/korea-kimchi-perp-api.png) **`r7lab/korea-kimchi-perp-api`** | **🟢 LIVE · `$0.75 / 1K`** | Real-time **Korean Kimchi Premium (%)**, **Upbit/Bithumb/Coinone** KRW spreads, **Hana Bank USD/KRW FX** & **Hyperliquid/OKX/Kraken** multi-venue perp funding + basis (`546` KRW pairs + `930` perps in `~1.1s`) | **57–63 MB** | [`apify.com/r7lab/korea-kimchi-perp-api`](https://apify.com/r7lab/korea-kimchi-perp-api) |
| ![ARB](assets/prediction-markets-arb-api.png) **`r7lab/prediction-markets-arb-api`** | **Staged · `$0.75 / 1K`** | Unified prediction markets feed, cross-venue YES probability arbitrage scanner & Kalshi orderbook depth across **Kalshi v2 + Polymarket Gamma + Manifold** *(live now via MCP & x402)* | **82–106 MB** | [`apify.com/r7lab/prediction-markets-arb-api`](https://apify.com/r7lab/prediction-markets-arb-api) |
| ![MRR](assets/trustmrr-revenue-scraper.png) **`r7lab/trustmrr-revenue-scraper`** | **Staged · `$0.40 / 1K`** | **TrustMRR** verified startup MRR, 30d/all-time revenue, 14,000+ startup directory, `/acquire` M&A asking multiples & founder X/Twitter leads *(live now via MCP & x402)* | **77–100 MB** | [`apify.com/r7lab/trustmrr-revenue-scraper`](https://apify.com/r7lab/trustmrr-revenue-scraper) |
| ![NAVER](assets/naver-blog-finance-scraper.png) **`r7lab/naver-blog-finance-scraper`** | **Staged · `$0.75 / 1K`** | Korean **Naver Blog** full-text extractor (SmartEditor ONE, tags, images, KST timestamps) & **Naver Finance** KOSPI/KOSDAQ rankings, fundamentals (PER/PBR/EPS/52W), investor flows & live news *(live now via MCP & x402)* | **58–79 MB** | [`apify.com/r7lab/naver-blog-finance-scraper`](https://apify.com/r7lab/naver-blog-finance-scraper) |
| ![MUSINSA](assets/musinsa-commerce-scraper.png) **`r7lab/musinsa-commerce-scraper`** | **Staged · `$0.80 / 1K`** | **Musinsa (무신사)** Korea #1 K-fashion pure-JSON scraper: real-time category rankings with live viewer/buyer counts, keyword search with KRW discounts, and verified customer reviews with sizing surveys *(live now via MCP & x402)* | **46–81 MB** | [`apify.com/r7lab/musinsa-commerce-scraper`](https://apify.com/r7lab/musinsa-commerce-scraper) |
| ![SUBSTACK](assets/substack-newsletter-scraper.png) **`r7lab/substack-newsletter-scraper`** | **Staged · `$0.60 / 1K`** | **Substack** publication archives (`*.substack.com` & custom domains like `newsletter.pragmaticengineer.com`), clean LLM/RAG full-article Markdown, all 35 official category leaderboards (paid/trending/all) & cursor-paginated global post/Note search *(live now via MCP `substack_intel` & x402)* | **<85 MB** | [`apify.com/r7lab/substack-newsletter-scraper`](https://apify.com/r7lab/substack-newsletter-scraper) |
| ![HN](assets/hacker-news-intelligence-api.png) **`r7lab/hacker-news-intelligence-api`** | **Staged · `$0.40 / 1K`** | **Hacker News** unified Firebase feeds (`top`/`best`/`new`/`ask`/`show`/`jobs`), Algolia full-text search, structured **`Ask HN: Who is hiring?`** recruiting leads (company, remote, salary, roles, emails, URLs) & flattened recursive comment trees *(live now via MCP `hacker_news_intel` & x402)* | **<85 MB** | [`apify.com/r7lab/hacker-news-intelligence-api`](https://apify.com/r7lab/hacker-news-intelligence-api) |
| ![PODCAST](assets/podcast-rss-directory-scraper.png) **`r7lab/podcast-rss-directory-scraper`** | **Staged · `$0.50 / 1K`** | **Apple Podcasts** directory search & SSRF-safe streaming RSS 2.0 / Atom 1.0 XML parser: extract verified `<itunes:owner>` host outreach emails, MP3/M4A audio URLs, Podcasting 2.0 VTT/SRT transcripts & clean show notes *(live now via MCP `podcast_rss_intel`, `/podcast/api/mcp` & x402)* | **<85 MB** | [`apify.com/r7lab/podcast-rss-directory-scraper`](https://apify.com/r7lab/podcast-rss-directory-scraper) |
| ![ARXIV](assets/arxiv-research-papers-scraper.png) **`r7lab/arxiv-research-papers-scraper`** | **Staged · `$0.50 / 1K`** | **arXiv Research Papers** official Atom API search, daily category radar & exact paper ID lookup with automatic GitHub/HuggingFace/project repo extraction, PDF/HTML5 links, venue hints & live Crossref DOI citation counts *(live now via MCP `arxiv_papers_intel`, `/arxiv/api/mcp` & x402)* | **<85 MB** | [`apify.com/r7lab/arxiv-research-papers-scraper`](https://apify.com/r7lab/arxiv-research-papers-scraper) |

---

## Python SDK Quickstart (Bulk Apify Runs)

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

Every engine in this suite was built by reverse-engineering clean HTTP/JSON/XHR endpoints instead of spinning up 4 GB Chromium containers:

- **Memory footprint**: **46–106 MB peak RSS** (runs comfortably inside Apify's lowest 256 MB memory tier).
- **Cold-start + execution**: **0.2–4.5 seconds** for typical payloads.
- **Explicit JSON Schema**: All 13 Actors ship strict `input_schema.json` + typed `dataset_schema.json` fields and Overview views so MCP agents invoke parameters cleanly without hallucinating keys.

---

## Related Open-Source Infrastructure by R7Lab

- **[PQC-Radar](https://github.com/R7lab/pqc-radar)** ([Live Web Prober](https://pqc.r7ai.xyz) · [Remote MCP](https://pqc.r7ai.xyz/api/mcp) · Official MCP Registry `io.github.R7lab/pqc-radar`) — Zero-dependency RFC 8446 §4.2.8 empty-`key_share` 5-group Post-Quantum TLS 1.3 (ML-KEM / RFC 10024), SSH `KEXINIT`, and GitHub Action CI regression gate (`R7lab/pqc-radar@v1`).

### R7Lab Open-Source Official MCP Registry Suite (14 Flagship Servers · MIT · Zero-API-Key · stdlib-only)

12 standalone MIT GHCR OCI servers below, alongside `R7lab/r7lab-mcp-actors` (`io.github.R7lab/r7lab-mcp-actors`, `1.8.0`) and `R7lab/pqc-radar` (`io.github.R7lab/pqc-radar`, `1.1.1`) above:

| Repository | Registry ID | Version | Focus |
| :--- | :--- | :---: | :--- |
| [`R7lab/agent-security-mcp`](https://github.com/R7lab/agent-security-mcp) | `io.github.R7lab/agent-security-mcp` | `1.0.0` | Offline AI agent skill, MCP JSON & prompt-injection / exfil security auditor |
| [`R7lab/docker-k8s-security-mcp`](https://github.com/R7lab/docker-k8s-security-mcp) | `io.github.R7lab/docker-k8s-security-mcp` | `1.0.0` | Offline Dockerfile, Docker Compose & Kubernetes CIS/NSA security auditor + SARIF 2.1.0 |
| [`R7lab/pr-review-mcp`](https://github.com/R7lab/pr-review-mcp) | `io.github.R7lab/pr-review-mcp` | `1.0.0` | Offline Git diff security audit, breaking-change detection, PR checklist & SARIF 2.1.0 |
| [`R7lab/postgres-optimizer-mcp`](https://github.com/R7lab/postgres-optimizer-mcp) | `io.github.R7lab/postgres-optimizer-mcp` | `1.0.0` | Offline PostgreSQL schema, `EXPLAIN` JSON, migration lock & concurrent index optimizer |
| [`R7lab/i18n-qa-mcp`](https://github.com/R7lab/i18n-qa-mcp) | `io.github.R7lab/i18n-qa-mcp` | `1.0.0` | Offline i18n localization QA, ICU/placeholder validator, RTL check & pseudo-locale generator |
| [`R7lab/web3-safety-mcp`](https://github.com/R7lab/web3-safety-mcp) | `io.github.R7lab/web3-safety-mcp` | `1.0.0` | Token rug check, wallet risk, DeFi yields, stablecoin pegs & multi-chain gas |
| [`R7lab/geo-seo-mcp`](https://github.com/R7lab/geo-seo-mcp) | `io.github.R7lab/geo-seo-mcp` | `1.0.0` | AI Search GEO/AEO readiness, `/llms.txt` & AI crawler `robots.txt` auditing |
| [`R7lab/crypto-arb-mcp`](https://github.com/R7lab/crypto-arb-mcp) | `io.github.R7lab/crypto-arb-mcp` | `1.0.0` | Crypto perps funding, Kimchi premium & prediction-market arbitrage |
| [`R7lab/incident-postmortem-mcp`](https://github.com/R7lab/incident-postmortem-mcp) | `io.github.R7lab/incident-postmortem-mcp` | `1.0.0` | Production incident postmortem, log forensics & SLO burn-rate analysis |
| [`R7lab/quant-signal-mcp`](https://github.com/R7lab/quant-signal-mcp) | `io.github.R7lab/quant-signal-mcp` | `1.0.0` | Equities & crypto multi-factor quant signals, walk-forward backtest & risk sizing |
| [`R7lab/openapi-security-mcp`](https://github.com/R7lab/openapi-security-mcp) | `io.github.R7lab/openapi-security-mcp` | `1.0.0` | OpenAPI OWASP API Top-10, security headers, SARIF & latency auditing |
| [`R7lab/ui-design-audit-mcp`](https://github.com/R7lab/ui-design-audit-mcp) | `io.github.R7lab/ui-design-audit-mcp` | `1.0.0` | Offline UI/UX design system, WCAG 2.1 contrast, token extractor & CRO auditing |

## License

MIT License for documentation, MCP registry manifests, configs, icons, and SDK examples in this companion repository.

## Standalone Zero-Key Pro Suites (16 Paid `$5–$9` + 1 Free · One-Time · Agensi)

Prefer downloadable, zero-API-key Python 3 CLI bundles you can run anywhere (or attach directly inside your AI agent)?

- **[Dockerfile, Compose & Kubernetes Manifest Security Pro ($9)](https://www.agensi.io/skills/dockerfile-compose-kubernetes-manifest-security-pro)** — 100% offline CIS/NSA auditor for Dockerfiles, Compose YAML & K8s manifests (redacted secrets, hardened patches & SARIF 2.1.0)
- **[AI Agent Skill & Prompt-Injection Security Auditor Pro ($9)](https://www.agensi.io/skills/ai-agent-skill-prompt-injection-security-auditor-pro)** — offline scanner for `SKILL.md`, MCP JSON, prompts & tool scripts (Unicode smuggling, prompt injection, exfil sinks)
- **[Postgres SQL Schema, EXPLAIN Plan & Index Optimizer Pro ($9)](https://www.agensi.io/skills/postgres-sql-schema-explain-plan-index-optimizer-pro)** — 100% offline Postgres `.sql` schema/migration & `EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)` index optimizer
- **[OpenAPI Spec, OWASP API Security & Latency Auditor Pro ($9)](https://www.agensi.io/skills/openapi-spec-owasp-api-security-latency-auditor-pro)** — OpenAPI/OWASP API security findings, schema diffs & latency audit reports
- **[UI/UX Design System, WCAG Contrast & CRO Audit Pro ($9)](https://www.agensi.io/skills/ui-ux-design-system-wcag-contrast-cro-audit-pro)** — design system consistency, WCAG contrast checks & CRO audit reports
- **[Equities & Crypto Multi-Factor Quant Signal & Risk CLI Pro ($9)](https://www.agensi.io/skills/equities-crypto-multi-factor-quant-signal-risk-cli-pro)** — multi-factor signals, walk-forward backtests & ATR / quarter-Kelly risk sizing
- **[AI Search GEO/AEO & `/llms.txt` Technical Audit Suite Pro ($9)](https://www.agensi.io/skills/ai-search-geo-aeo-llms-txt-technical-audit-suite-pro)** — full GEO/AEO, `/llms.txt`, crawler matrix & technical remediation audit
- **[Motion Graphic Explainer & Data Chart Video Studio Pro ($9)](https://www.agensi.io/skills/motion-graphic-explainer-data-chart-video-studio-pro)** — deterministic JSON-to-video explainer & data chart renderer
- **[Website Security, PQC TLS and AI Search Pro Suite ($9)](https://www.agensi.io/skills/website-security-pqc-tls-and-ai-search-pro-suite)** — batch 100-domain PQC TLS + GEO/AEO + Chrome CRX3 audits -> Markdown/CSV/JSON
- **[B2B Lead Export, Outreach and Market Intel Pro ($9)](https://www.agensi.io/skills/b2b-lead-export-outreach-and-market-intel-pro)** — YC + HN hiring + Podcast `<itunes:owner>` emails + arXiv + Korea Crypto + Prediction Markets -> CRM CSV
- **[Git Diff, PR Security & Breaking-Change Review CLI Pro ($7)](https://www.agensi.io/skills/git-diff-pr-security-breaking-change-review-cli-pro)** — 100% offline unified-diff & git-diff reviewer (breaking Python/JS/TS/Go signatures, redacted secrets & SARIF 2.1.0)
- **[i18n Localization QA, Placeholder & Pseudo-Locale Pro ($7)](https://www.agensi.io/skills/i18n-localization-qa-placeholder-pseudo-locale-pro)** — offline QA for JSON, ARB, iOS `.strings`, Android `strings.xml` & `.po` bundles (missing keys & broken ICU/printf)
- **[Prod Incident Postmortem, Log Forensics & SLO Runbook Pro ($7)](https://www.agensi.io/skills/prod-incident-postmortem-log-forensics-slo-runbook-pro)** — automated incident timeline, log forensics & SLO runbook generator
- **[Web3 Pre-Trade Safety, Wallet Audit & DeFi Yield Pro CLI ($7)](https://www.agensi.io/skills/web3-pre-trade-safety-wallet-audit-defi-yield-pro-cli)** — token safety verdict, multi-chain wallet risk & DeFi yield scanner CLI
- **[Crypto Perps Funding, Arbitrage & Technical Scanner Pro CLI ($7)](https://www.agensi.io/skills/crypto-perps-funding-arbitrage-technical-scanner-pro-cli)** — perp funding spreads, cross-venue arbitrage & technical scanner CLI
- **[Voiced Data-Story Vertical Video Studio (1080x1920) ($5)](https://www.agensi.io/skills/voiced-data-story-vertical-video-studio-1080x1920)** — turn one JSON storyboard into a 1080x1920 voiced vertical MP4 with animated KPIs, bars & kinetic captions
- **[Viral Shortform Video Hook, Retention & Storyboard Builder (Free)](https://www.agensi.io/skills/viral-shortform-video-hook-retention-storyboard-builder)** — hook, retention curve & scene-by-scene storyboard generator
- [All R7Lab Agent Skills on Agensi](https://www.agensi.io/creators/r7lab)
