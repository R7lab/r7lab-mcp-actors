---
name: startup-research-intelligence
description: "Run B2B startup prospecting, SaaS M&A diligence, creator outreach, and AI paper-to-code research across Y Combinator (6,425+ startups/founders/jobs), TrustMRR verified SaaS MRR/multiples, Hacker News Who Is Hiring leads, Substack full-text Markdown archives, Podcast host emails & transcripts, and arXiv papers with GitHub/HuggingFace repos via R7Lab MCP, Apify PPE, and x402 v2 USDC REST."
license: MIT
metadata:
  author: R7Lab
  version: "1.0.0"
  homepage: "https://r7ai.xyz/mcp"
---

# Startup, SaaS, Creator & AI Research Intelligence (`startup-research-intelligence`)

Use this skill for end-to-end B2B lead generation, startup cohort analysis, micro-SaaS acquisition screening, engineering hiring radar, newsletter/podcast creator outreach, and SOTA AI paper discovery — all via **256 MB pure-HTTP engines** with zero browser overhead.

## Unified 6-Source Intelligence Matrix

All 6 engines are live right now with **zero signup** on `https://r7ai.xyz/mcp` (`15 free calls/hr`), unlimited **`$0.01` USDC x402 v2 REST**, and **256 MB Apify Store PPE Actors**:

| Source | MCP Tool (`https://r7ai.xyz/mcp`) | x402 v2 REST (`$0.01` USDC) | Apify PPE Actor (256 MB) | Key Signals Returned |
| :--- | :--- | :--- | :--- | :--- |
| **Y Combinator (6,425+)** | `ycombinator_startup_intel` | `/mcp/v1/yc-startups` | [`r7lab/yc-startup-intelligence-scraper`](https://apify.com/r7lab/yc-startup-intelligence-scraper) (**LIVE `$0.50/1K`**) | Startups through W26/2027, batch stats, founder X/LinkedIn, salary-banded jobs |
| **TrustMRR (14K+ SaaS)** | `trustmrr_revenue_intel` | `/mcp/v1/trustmrr` | [`r7lab/trustmrr-revenue-scraper`](https://apify.com/r7lab/trustmrr-revenue-scraper) (`$0.40/1K`) | Stripe-verified MRR, 30d/all-time rev, `/acquire` asking multiples, founder X handles |
| **Hacker News** | `hacker_news_intel` | `/mcp/v1/hacker-news` | [`r7lab/hacker-news-intelligence-api`](https://apify.com/r7lab/hacker-news-intelligence-api) (`$0.40/1K`) | Firebase feeds, Algolia search, structured `Who is hiring?` leads (salary/remote/emails), comment trees |
| **Substack** | `substack_intel` | `/mcp/v1/substack` | [`r7lab/substack-newsletter-scraper`](https://apify.com/r7lab/substack-newsletter-scraper) (`$0.60/1K`) | `*.substack.com` & custom-domain archives, clean full-text Markdown, 35 category leaderboards, search |
| **Podcasts & RSS** | `podcast_rss_intel` | `/mcp/v1/podcast-rss` | [`r7lab/podcast-rss-directory-scraper`](https://apify.com/r7lab/podcast-rss-directory-scraper) (`$0.50/1K`) | Apple Podcasts directory, SSRF-safe RSS/Atom episodes, MP3/VTT transcripts, `<itunes:owner>` emails |
| **arXiv AI/ML Papers** | `arxiv_papers_intel` | `/mcp/v1/arxiv-papers` | [`r7lab/arxiv-research-papers-scraper`](https://apify.com/r7lab/arxiv-research-papers-scraper) (`$0.50/1K`) | Official Atom search, daily category radar, GitHub/HuggingFace repo extraction, Crossref DOI citations |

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

*(Dedicated single-source MCP endpoints are also available at `https://r7ai.xyz/yc/api/mcp`, `/mrr/api/mcp`, `/hn/api/mcp`, `/substack/api/mcp`, `/podcast/api/mcp`, and `/arxiv/api/mcp`.)*

---

## High-Leverage Multi-Source Playbooks

### Playbook A — Funded Startup & Hiring Lead Generation (YC + HN + TrustMRR)
1. **Pull active YC cohort targets**: Call `ycombinator_startup_intel(mode="search", query="agents", batch="W26", hiring_only=true, max_items=10)` then enrich top slugs with `mode="company_detail", slug="<slug>"` for founder X/LinkedIn and open roles.
2. **Cross-reference active engineering demand**: Call `hacker_news_intel(mode="who_is_hiring", remote_only=true, query="Rust OR Python", limit=10)` to extract company names, salary bands, remote flags, and direct hiring emails.
3. **Screen revenue-verified SaaS & M&A comps**: Call `trustmrr_revenue_intel(mode="for_sale", min_mrr_usd=1000, max_multiple=4.5, max_items=10)` (or `mode="leaderboard"` for market sizing).

### Playbook B — Creator, Newsletter & Podcast Sponsorship Outreach
1. **Extract verified podcast host emails**: Call `podcast_rss_intel(mode="podcast_leads", queries=["AI startups", "developer tools"], country="US", only_with_email=true, only_active=true, limit=10)` to collect verified `<itunes:owner>` outreach emails, active feed status, and recent episode topics.
2. **Pull top paid Substack writers**: Call `substack_intel(mode="leaderboard", category="technology", ranking="paid", limit=10)` and fetch full-text Markdown of key essays via `substack_intel(mode="archive", publication="newsletter.pragmaticengineer.com", include_body=true, limit=5)`.

### Playbook C — SOTA AI Paper-to-Code Radar (arXiv + HN + Substack)
1. **Find new papers shipping open-source code**: Call `arxiv_papers_intel(mode="search", query="post-quantum OR reasoning", categories=["cs.AI", "cs.LG"], with_code_only=true, include_crossref_citations=true, limit=10)` (or `mode="category_latest"` for daily feeds, `mode="paper_ids"` for DOI citation checks).
2. **Measure developer & researcher reception**: Cross-check paper titles/repos via `hacker_news_intel(mode="search", query="<paper or repo>", min_points=50, limit=10)` and `substack_intel(mode="search", query="<topic>", content_type="posts", limit=10)`.

---

## Pay-Per-Call x402 v2 REST (`$0.01` USDC, Zero Account)

When hitting the 15 calls/hr free MCP limit or building autonomous pipelines, call any endpoint directly with `x402-fetch` / `X-PAYMENT` on Base (`eip155:8453`) or Polygon (`eip155:137`) via PayAI Facilitator:

- **Catalog**: [`https://r7ai.xyz/.well-known/x402`](https://r7ai.xyz/.well-known/x402) · [x402scan Listing (`b9a9f5ab`)](https://www.x402scan.com/server/b9a9f5ab-7e7d-495c-84e3-fb55700a2902)

```bash
# YC W26 hiring startups ($0.01 USDC)
curl -i -X POST https://r7ai.xyz/mcp/v1/yc-startups \
  -H "Content-Type: application/json" \
  -d '{"mode":"search","query":"agents","batch":"W26","hiring_only":true,"max_items":25}'

# TrustMRR verified SaaS for sale <= 4.5x ARR ($0.01 USDC)
curl -i -X POST https://r7ai.xyz/mcp/v1/trustmrr \
  -H "Content-Type: application/json" \
  -d '{"mode":"for_sale","min_mrr_usd":1000,"max_multiple":4.5,"max_items":25}'

# Podcast outreach leads with verified host emails ($0.01 USDC)
curl -i -X POST https://r7ai.xyz/mcp/v1/podcast-rss \
  -H "Content-Type: application/json" \
  -d '{"mode":"podcast_leads","queries":["AI startups"],"country":"US","only_with_email":true,"limit":10}'

# arXiv AI papers with GitHub/HuggingFace repos ($0.01 USDC)
curl -i -X POST https://r7ai.xyz/mcp/v1/arxiv-papers \
  -H "Content-Type: application/json" \
  -d '{"mode":"search","query":"large language model","categories":["cs.AI"],"with_code_only":true,"limit":10}'
```

---

## Bulk 1,000+ Record Pipelines (Apify PPE & Live 1-Click YC Tasks)

For full-batch exports (e.g., all 6,425 YC companies or hundreds of RSS/Substack archives), run at 256 MB RAM on Apify:
- Live YC 1-Click Tasks: [`r7lab/yc-ai-startups-hiring-leads`](https://apify.com/r7lab/yc-startup-intelligence-scraper/yc-ai-startups-hiring-leads) · [`r7lab/yc-batch-analytics-report`](https://apify.com/r7lab/yc-startup-intelligence-scraper/yc-batch-analytics-report) · [`r7lab/yc-founder-linkedin-x-extractor`](https://apify.com/r7lab/yc-startup-intelligence-scraper/yc-founder-linkedin-x-extractor)

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")
run = client.actor("r7lab/yc-startup-intelligence-scraper").call(
    run_input={"mode": "search", "batches": ["W26", "F25"], "hiringOnly": True, "enrichFoundersAndJobs": True, "maxItems": 200},
    memory_mbytes=256,
)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
```
