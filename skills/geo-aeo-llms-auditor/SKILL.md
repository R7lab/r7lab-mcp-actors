---
name: geo-aeo-llms-auditor
description: "Audit AI Search Readiness (GEO/AEO 0-100 score), /llms.txt & /llms-full.txt compliance, 10-bot AI crawler robots.txt matrix, Schema.org JSON-LD, edge Accept: text/markdown negotiation, and Post-Quantum TLS 1.3 via R7Lab zero-key Remote MCP, local Docker stdio, GitHub Action, Apify PPE bulk Actors, or x402 v2 USDC REST."
license: MIT
metadata:
  author: R7Lab
  version: "1.0.0"
  homepage: "https://r7ai.xyz/geo"
---

# AI Search Readiness (GEO/AEO) & `/llms.txt` Auditor (`geo-aeo-llms-auditor`)

Use this skill whenever the user asks to audit a website for **Generative Engine Optimization (GEO)**, **Answer Engine Optimization (AEO)**, ChatGPT / Claude / Perplexity discoverability, `/llms.txt` or `/llms-full.txt` compliance, AI crawler rules in `/robots.txt`, Schema.org JSON-LD entity grounding, JavaScript-shell RAG failures, edge `Accept: text/markdown` content negotiation, or combined Post-Quantum TLS 1.3 readiness.

## What Every Audit Checks (5-Pillar 0–100 Score & A+–F Grade)

1. **`/llms.txt` & `/llms-full.txt`**: Validates plain-text/Markdown content and rejects HTML soft-404 pages masquerading as `200 OK`.
2. **10-Bot AI Crawler Matrix (`/robots.txt`)**: Evaluates `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `anthropic-ai`, `PerplexityBot`, `Google-Extended`, `CCBot`, `Applebot-Extended`, and `Bytespider`.
3. **Structured Entity Grounding**: Extracts Schema.org JSON-LD (`Organization`, `WebSite`, `FAQPage`, `Product`, `SoftwareApplication`), OpenGraph metadata, and canonical URLs.
4. **RAG Extractability & Edge Markdown**: Measures clean text-to-HTML ratio, detects empty JS shells (`<80` visible words with `>=5` scripts), and probes `Accept: text/markdown` negotiation on `/`.
5. **Transport Security**: Checks HTTPS, HSTS, leaf X.509 certificate expiry, and RFC 10024 Post-Quantum TLS 1.3 (`X25519MLKEM768`).

## Pick the Right Execution Rail

| Need | Rail | Endpoint / Package | Auth & Cost |
| :--- | :--- | :--- | :--- |
| **1–10 public URLs / interactive** | Free Remote MCP (`io.github.R7lab/geo-radar`) | `https://r7ai.xyz/geo/api/mcp` | Zero signup, free tier |
| **Staging / private VPC hosts** | Local OCI Stdio MCP | `ghcr.io/r7lab/geo-radar:latest --allow-private` | Local Docker, unlimited, free |
| **Pay-per-call autonomous agent** | x402 v2 REST API | `POST https://r7ai.xyz/mcp/v1/geo-audit` | `$0.01` USDC (Base/Polygon via PayAI) |
| **10–5,000 domains bulk audit** | Apify Store 256 MB PPE Actor | `r7lab/geo-aeo-llms-auditor` | `$1.50 / 1K` domains (`68.9 MB` RAM) |
| **CI/CD deploy & PR gate** | GitHub Action | `R7lab/geo-radar@v1` | Free open-source MIT |

---

## Workflow 1 — Free Zero-Key Remote MCP (`https://r7ai.xyz/geo/api/mcp`)

Add to Claude Code (`claude mcp add --transport http geo-radar https://r7ai.xyz/geo/api/mcp`) or `.cursor/mcp.json` / Claude Desktop:

```json
{
  "mcpServers": {
    "geo-radar": {
      "url": "https://r7ai.xyz/geo/api/mcp",
      "transport": "streamable-http"
    }
  }
}
```

*(Also available inside the unified 12-tool hub `https://r7ai.xyz/mcp` as `geo_aeo_pqc_audit(url, include_pqc_tls=true)`.)*

Available MCP tools on `https://r7ai.xyz/geo/api/mcp`:
- `audit_site_geo_aeo(url, include_pqc_tls=true)` — Full live 5-pillar GEO/AEO + `/llms.txt` + 10-bot `robots.txt` + `Accept: text/markdown` + PQC TLS 1.3 audit. Set `include_pqc_tls=false` for HTTP-only speed.
- `get_top50_geo_census(filter="all", category?, host?)` — Instant zero-network benchmark lookup (`filter`: `all` | `grade_a` | `llms_txt` | `markdown` | `blocks_ai_bots` | `failing`).
- `evaluate_geo_ci_policy(hosts, min_score=70, require_llms_txt=true, require_ai_bots_allowed=true, require_pqc_tls=false)` — Concurrent 1–10 host CI gate evaluation returning pass/fail + `R7lab/geo-radar@v1` YAML.

For local staging/VPC domains, run the official Docker stdio server:

```bash
docker run -i --rm ghcr.io/r7lab/geo-radar:latest --allow-private
```

---

## Workflow 2 — Bulk Audits via Apify Store PPE (`$1.50 / 1K` Domains)

Audit competitor lists, agency portfolios, or SaaS directories at 256 MB memory efficiency (`68.9 MB` peak RAM, zero Chromium) via [`r7lab/geo-aeo-llms-auditor`](https://apify.com/r7lab/geo-aeo-llms-auditor) or its 3 live 1-click tasks:

| 1-Click Apify Task | Slug / Direct Link | Focus |
| :--- | :--- | :--- |
| **GEO/AEO Bulk Auditor** | [`r7lab/chatgpt-perplexity-geo-auditor`](https://apify.com/r7lab/geo-aeo-llms-auditor/chatgpt-perplexity-geo-auditor) | Composite ChatGPT/Claude/Perplexity readiness scoring |
| **`/llms.txt` & AI Bot Validator** | [`r7lab/llms-txt-ai-crawler-validator`](https://apify.com/r7lab/geo-aeo-llms-auditor/llms-txt-ai-crawler-validator) | Soft-404-safe `/llms.txt` & 10-bot `robots.txt` matrix |
| **Schema.org & HSTS Checker** | [`r7lab/schema-jsonld-seo-bulk-checker`](https://apify.com/r7lab/geo-aeo-llms-auditor/schema-jsonld-seo-bulk-checker) | Bulk JSON-LD, OpenGraph, canonical & HSTS extraction |

Python SDK (`pip install apify-client`):

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")
run = client.actor("r7lab/geo-aeo-llms-auditor").call(
    run_input={
        "urls": ["https://stripe.com", "https://openai.com", "https://supabase.com"],
        "includePqcTls": True,
        "concurrency": 10,
    },
    memory_mbytes=256,
)
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["domain"], row["ai_readiness_score"], row["grade"], row["has_llms_txt"], row["pqc_tls_ready"])
```

---

## Workflow 3 — Pay-Per-Call x402 v2 REST (`$0.01` USDC, Zero Account)

- **Endpoint**: `POST https://r7ai.xyz/mcp/v1/geo-audit`
- **Price**: `$0.01` USDC on Base (`eip155:8453`) or Polygon (`eip155:137`) via PayAI Facilitator (`X-PAYMENT` / `PAYMENT-SIGNATURE`)
- **Discovery & Listing**: [`https://r7ai.xyz/.well-known/x402`](https://r7ai.xyz/.well-known/x402) · [x402scan Server Listing](https://www.x402scan.com/server/b9a9f5ab-7e7d-495c-84e3-fb55700a2902)

```bash
curl -i -X POST https://r7ai.xyz/mcp/v1/geo-audit \
  -H "Content-Type: application/json" \
  -d '{"url": "https://stripe.com", "include_pqc_tls": true}'
```

---

## Workflow 4 — GitHub Actions CI Gate (`R7lab/geo-radar@v1`)

```yaml
- uses: R7lab/geo-radar@v1
  with:
    hosts: "yourdomain.com docs.yourdomain.com"
    min-score: "80"
    require-llms-txt: "true"
    require-ai-bots-allowed: "true"
    fail-on-js-shell: "true"
    require-pqc-tls: "true"
```

## Remediation Playbook (Reach `90+ / A+`)

1. **Publish `/llms.txt` (and `/llms-full.txt`)**: Serve with `Content-Type: text/markdown; charset=utf-8` (not an HTML SPA fallback). Include an `# H1` title, a `> blockquote` summary, and curated `## Section` Markdown links to docs, pricing, and API references.
2. **Allow AI Search Bots in `/robots.txt`**: Explicitly allow `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`, and `GPTBot` unless intentionally blocking training crawlers.
3. **Add Edge `Accept: text/markdown` Negotiation**: When a client sends `Accept: text/markdown`, return clean Markdown (`Vary: Accept`) to eliminate `<script>` bloat for LLM retrievers.
4. **Ground Entities with JSON-LD**: Add `Organization`, `WebSite`, and `SoftwareApplication` / `Product` JSON-LD blocks plus `<link rel="canonical">`.
5. **Embed Live Badge**: `[![AI Search Readiness](https://r7ai.xyz/geo/badge/yourdomain.com.svg)](https://r7ai.xyz/geo/site/yourdomain.com)`
