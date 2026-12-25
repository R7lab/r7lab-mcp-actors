# AI Search Readiness Census (Dec 2026): Auditing `/llms.txt`, 10 AI Crawlers, Schema.org & Post-Quantum TLS 1.3 Across 50 Tech & AI Domains

- **Captured:** `2026-12-25T11:58:35Z`
- **Sample:** `50` AI labs, developer platforms, and high-traffic tech domains (`50/50` reachable over HTTPS; `47/50` HTTP `200`, `3/50` edge WAF HTTP `403`)
- **Engine:** `r7lab/geo-aeo-llms-auditor` (pure-Python async HTTP + RFC 8446 TLS wire prober, zero headless browser, `9.19s` total wall-clock for all 50 domains)
- **Live Interactive Leaderboard & 50 Per-Domain SSR Reports:** [https://r7ai.xyz/geo](https://r7ai.xyz/geo)
- **Raw Machine-Readable Census JSON:** [https://r7ai.xyz/geo/api/census](https://r7ai.xyz/geo/api/census)

---

## Executive Summary

Across 50 prominent AI, developer-infrastructure, and consumer-tech apex domains audited on `2026-12-25`, machine-readable AI search hygiene has moved well past early-adopter territory — yet exhibits sharp structural paradoxes between developer-infrastructure vendors, consumer platforms, and frontier AI labs themselves:

| Metric | Empirical Result (`2026-12-25`) | Notes |
| :--- | :---: | :--- |
| **Domains Audited / Reachable** | **50 / 50 (100.0%)** | `47` returned HTTP `200` on `/`; `3` returned WAF HTTP `403` (`x.ai`, `perplexity.ai`, `midjourney.com`) |
| **Mean / Median AI Readiness Score** | **80.7 / 89.5** *(out of 100)* | Exact mean `80.72`, std dev `18.45`, range `33`–`100` |
| **Grade Distribution** | **19 A+ · 6 A · 5 B · 4 C · 11 D · 5 F** | `50.0%` (`25/50`) earn `A` or `A+` (`>=90`) |
| **Valid `/llms.txt` Adoption** | **37 / 50 (74.0%)** | HTML soft-404s rejected (`netflix.com` returned HTTP `200` `text/html`) |
| **Valid `/llms-full.txt` Adoption** | **15 / 50 (30.0%)** | Full single-shot Markdown corpora |
| **Schema.org JSON-LD on Homepage** | **30 / 50 (60.0%)** | `>=1` valid `<script type="application/ld+json">` block with `@type` |
| **Allow Core 3 (`GPTBot` + `ClaudeBot` + `PerplexityBot`)** | **47 / 50 (94.0%)** | `50/50` (`100%`) allow live citation bots (`OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`) |
| **Domains Blocking `>=1` AI Bot in `/robots.txt`** | **8 / 50 (16.0%)** | Highest: `spotify.com` (`7/10`), `figma.com` (`5/10`), `netflix.com` (`4/10`), `airbnb.com` (`3/10`) |
| **Post-Quantum TLS 1.3 (`X25519MLKEM768`)** | **48 / 50 (96.0%)** | Only `2/50` classical-only TLS 1.3 (`X25519`): `github.com` and `netflix.com` |
| **Edge `Content-Type: text/markdown` on `/`** | **6 / 50 (12.0%)** | `neon.tech`, `resend.com`, `sentry.io`, `elevenlabs.io`, `fireworks.ai`, `netlify.com` |
| **JavaScript-Shell Warning (`<100` words, heavy JS)** | **1 / 50 (2.0%)** | `airbnb.com` (`60` static words, `58` `<script>` tags, `0.0005` text-to-HTML ratio) |

### Mean Score Across the 5 Audit Pillars

| Pillar | Max Points | Mean | Median | Min | Max |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 1. `/llms.txt` & `/llms-full.txt` Compliance | 25 | `17.00` | `22.0` | `0` | `25` |
| 2. AI Crawler Openness & Sitemap (`/robots.txt`) | 20 | `19.08` | `20.0` | `7` | `20` |
| 3. Structured Data (JSON-LD, Canonical, OG, Twitter) | 20 | `13.90` | `20.0` | `0` | `20` |
| 4. Content & RAG Extractability | 20 | `16.26` | `18.0` | `3` | `20` |
| 5. HTTPS, Post-Quantum TLS 1.3 (ML-KEM) & HSTS | 15 | `14.48` | `15.0` | `11` | `15` |

---

## 10-Bot AI Crawler Policy Matrix (`/robots.txt`, RFC 9309)

We parsed `/robots.txt` on all 50 apex domains (`49/50` returned HTTP `200`; `midjourney.com` returned HTTP `403`, and `48/50` declared at least one `Sitemap:` directive — `twilio.com` and `midjourney.com` omitted it). `15/50` domains explicitly configure rules for at least one AI crawler user-agent.

| AI Crawler User-Agent | Primary Role | Allowed (Total) | Explicit `Allow` | Default Allowed | Blocked | Blocked % | Blocking Domains |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`OAI-SearchBot`** | Live search citation | **50 / 50** | 10 | 40 | **0** | `0.0%` | — |
| **`ChatGPT-User`** | User-initiated fetch | **50 / 50** | 12 | 38 | **0** | `0.0%` | — |
| **`PerplexityBot`** | Live search citation | **50 / 50** | 12 | 38 | **0** | `0.0%` | — |
| **`anthropic-ai`** | Training / legacy | **48 / 50** | 4 | 44 | **2** | `4.0%` | `spotify.com`, `netflix.com` |
| **`GPTBot`** | Model training | **47 / 50** | 9 | 38 | **3** | `6.0%` | `airbnb.com`, `figma.com`, `spotify.com` |
| **`ClaudeBot`** | Model training / crawl | **47 / 50** | 8 | 39 | **3** | `6.0%` | `airbnb.com`, `figma.com`, `spotify.com` |
| **`Google-Extended`** | Gemini / Vertex training | **47 / 50** | 7 | 40 | **3** | `6.0%` | `together.ai`, `figma.com`, `spotify.com` |
| **`CCBot`** | Common Crawl | **47 / 50** | 4 | 43 | **3** | `6.0%` | `figma.com`, `spotify.com`, `netflix.com` |
| **`Applebot-Extended`** | Apple Intelligence | **47 / 50** | 5 | 42 | **3** | `6.0%` | `airbnb.com`, `spotify.com`, `netflix.com` |
| **`Bytespider`** | ByteDance crawler | **44 / 50** | 2 | 42 | **6** | `12.0%` | `modal.com`, `postman.com`, `github.com`, `figma.com`, `spotify.com`, `netflix.com` |

**Takeaway:** **Zero domains (`0/50`) block live search/citation bots (`OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`).** Every single `Disallow` rule in the dataset selectively targets training or bulk-scraping bots (`Bytespider` is the single most blocked crawler at `12.0%`).

---

## Key Empirical Findings

### 1. The AI Lab Irony: Developer Infra Scores `95–100`, While Major AI Labs Trail on Their Root Domains

The sharpest split in the dataset is between **AI/developer infrastructure vendors** (vector DBs, cloud platforms, orchestration frameworks) and **frontier AI model labs** on their primary apex domains:

- **Top AI & Dev-Infra Leaders (`95–100 A+`):**
  - [`qdrant.tech`](https://r7ai.xyz/geo/site/qdrant.tech) (`100/100 A+`) — independent top scorer alongside R7Lab's calibration baseline [`pqc.r7ai.xyz`](https://r7ai.xyz/geo/site/pqc.r7ai.xyz) (`100/100 A+`). Qdrant serves a `32,175`-byte `/llms.txt` (`108` links), `131,957`-byte `/llms-full.txt`, `8` Schema.org types, `0/10` blocked bots, clean SSR HTML (`978` words, `0.0546` text-to-HTML ratio), and `X25519MLKEM768` TLS 1.3.
  - [`deepmind.google`](https://r7ai.xyz/geo/site/deepmind.google) (`99/100 A+`) and [`supabase.com`](https://r7ai.xyz/geo/site/supabase.com) (`99/100 A+`, `99.5 KB` `/llms.txt` with `967` links + `/llms-full.txt`) both lose only `1` point for text-to-HTML ratio (`0.0328` and `0.0234` vs the `0.05` full-credit threshold).
  - [`runwayml.com`](https://r7ai.xyz/geo/site/runwayml.com) (`98/100 A+`, redirects to `runway.com`), [`llamaindex.ai`](https://r7ai.xyz/geo/site/llamaindex.ai) (`97/100 A+`), [`mistral.ai`](https://r7ai.xyz/geo/site/mistral.ai) (`95/100 A+`), and [`cursor.com`](https://r7ai.xyz/geo/site/cursor.com) (`95/100 A+`, `75.8 KB` `/llms.txt` with `628` links) all maintain clean root-domain AI readiness.
- **Frontier AI Labs & Model Hubs Lagging on Root Domains:**
  - [`anthropic.com`](https://r7ai.xyz/geo/site/anthropic.com) (`73/100 C`) — allows `10/10` AI crawlers, ships `Organization` JSON-LD, and speaks `X25519MLKEM768`, but returns HTTP `404` on `https://www.anthropic.com/llms.txt` (`0/25` on the `/llms.txt` pillar) and has a low `0.0114` text-to-HTML ratio across `74` `<script>` tags.
  - [`scale.com`](https://r7ai.xyz/geo/site/scale.com) (`70/100 C`) — HTTP `404` on `/llms.txt` and `0` static `<h1>` tags.
  - [`huggingface.co`](https://r7ai.xyz/geo/site/huggingface.co) (`64/100 D`) — HTTP `404` on `/llms.txt` and `0` Schema.org JSON-LD blocks on the homepage.
  - [`groq.com`](https://r7ai.xyz/geo/site/groq.com) (`60/100 D`) — HTTP `404` on `/llms.txt`, `0` JSON-LD blocks, and no `<link rel="canonical">`.
  - [`openai.com`](https://r7ai.xyz/geo/site/openai.com) (`60/100 D`) — HTTP `404` on `/llms.txt`, `0` JSON-LD blocks, `0` static `<h1>` headings (`16` `<h2>` tags), `154` `<script>` tags, and a `0.0084` text-to-HTML ratio (`611` visible words).
  - [`x.ai`](https://r7ai.xyz/geo/site/x.ai) (`46/100 F`), [`perplexity.ai`](https://r7ai.xyz/geo/site/perplexity.ai) (`38/100 F`), and [`midjourney.com`](https://r7ai.xyz/geo/site/midjourney.com) (`33/100 F`) — all three block non-browser HTTP clients at the edge with **WAF HTTP `403`** (see Scope Limits below).

*Important context:* Several labs host technical documentation and `/llms.txt` files on separate developer subdomains (e.g., `docs.*` or `platform.*`). Because answer engines and automated agents routinely probe the canonical root domain first, omitting a root `/llms.txt` (or redirect to a docs `/llms.txt`) still creates an avoidable discovery gap.

### 2. The Surgical AI Crawler Blockers: "Block Training, Explicitly Allow Citation"

Consumer-brand and design/media platforms show a deliberate two-tier `robots.txt` strategy — blocking training crawlers while explicitly whitelisting real-time search/citation bots:

- [`spotify.com`](https://r7ai.xyz/geo/site/spotify.com) (`47/100 F`, redirects to `open.spotify.com`) — explicitly configures rules for all `10/10` tracked bots: **blocks `7/10`** (`GPTBot`, `ClaudeBot`, `anthropic-ai`, `Google-Extended`, `CCBot`, `Applebot-Extended`, `Bytespider`), while **explicitly allowing `3/10`** (`OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`). Also lacks `/llms.txt`, JSON-LD, and a static `<h1>` (`0.0038` text-to-HTML ratio).
- [`figma.com`](https://r7ai.xyz/geo/site/figma.com) (`64/100 D`) — **blocks `5/10`** (`GPTBot`, `ClaudeBot`, `Google-Extended`, `CCBot`, `Bytespider`), while **explicitly allowing `3/10`** (`OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`). Also lacks `/llms.txt` and ships `133` `<script>` tags (`0.0020` text-to-HTML ratio).
- [`netflix.com`](https://r7ai.xyz/geo/site/netflix.com) (`45/100 F`) — **blocks `4/10`** (`anthropic-ai`, `CCBot`, `Applebot-Extended`, `Bytespider`), explicitly allows `6/10` (`GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`), serves an **HTTP `200` `text/html` soft-404 on `/llms.txt`**, omits JSON-LD and `<link rel="canonical">`, and remains on **classical TLS 1.3 `X25519`** (`TLS13_CLASSICAL_ONLY`).
- [`airbnb.com`](https://r7ai.xyz/geo/site/airbnb.com) (`65/100 D`) — **blocks `3/10`** (`GPTBot`, `ClaudeBot`, `Applebot-Extended`), explicitly allows `OAI-SearchBot`, `ChatGPT-User`, `anthropic-ai`, and `PerplexityBot`, lacks `/llms.txt`, and triggers the **census's sole JavaScript-shell warning** (`60` visible static words across `58` `<script>` tags; `0.0005` text-to-HTML ratio).
- **Single-bot blockers (`4` sites):** [`github.com`](https://r7ai.xyz/geo/site/github.com) (`82/100 B`), [`modal.com`](https://r7ai.xyz/geo/site/modal.com) (`96/100 A+`), and [`postman.com`](https://r7ai.xyz/geo/site/postman.com) (`96/100 A+`) block only `Bytespider`; [`together.ai`](https://r7ai.xyz/geo/site/together.ai) (`91/100 A`) blocks only `Google-Extended`.

### 3. Emerging Pattern: 6 Domains (`12%`) Now Serve Live `Content-Type: text/markdown` Directly on `/`

One unexpected empirical discovery came from our HTTP client's standard `Accept` header (`text/html,application/xhtml+xml,text/plain,text/markdown;q=0.9,*/*;q=0.8`). Six developer-focused domains actively content-negotiated on the root URL and returned **raw Markdown (`Content-Type: text/markdown`) instead of HTML**:

| Domain | Final URL | Response `Content-Type` | Bytes | Words | Text Ratio | `X-Robots-Tag` | `/llms.txt` + Full | Score (Grade) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| [`neon.tech`](https://r7ai.xyz/geo/site/neon.tech) | `https://neon.com/` | `text/markdown; charset=utf-8` | `7,132` | `926` | `0.9517` | `noindex` | Yes + Full | `69` (D) |
| [`resend.com`](https://r7ai.xyz/geo/site/resend.com) | `https://resend.com` | `text/markdown; charset=utf-8` | `17,038` | `2,144` | `0.9941` | — | Yes + Full | `69` (D) |
| [`sentry.io`](https://r7ai.xyz/geo/site/sentry.io) | `https://sentry.io` | `text/markdown` | `976` | `112` | `0.9559` | — | Yes + Full | `67` (D) |
| [`elevenlabs.io`](https://r7ai.xyz/geo/site/elevenlabs.io) | `https://elevenlabs.io` | `text/markdown; charset=utf-8` | `14,811` | `1,492` | `0.9734` | `noindex` | Yes | `66` (D) |
| [`fireworks.ai`](https://r7ai.xyz/geo/site/fireworks.ai) | `https://fireworks.ai` | `text/markdown; charset=utf-8` | `8,652` | `1,114` | `0.9943` | `noindex` | Yes | `66` (D) |
| [`netlify.com`](https://r7ai.xyz/geo/site/netlify.com) | `https://www.netlify.com/` | `text/markdown; charset=utf-8` | `7,734` | `719` | `0.9575` | — | Yes | `66` (D) |

**Why they scored `66–69 (D)` despite strong AI engineering:** All 6 ship valid `/llms.txt` (`22–25/25`), allow `10/10` AI crawlers (`20/20`), and speak `X25519MLKEM768` (`15/15`). Because their edge CDN/framework responded with raw Markdown rather than HTML, HTML-only checks (`<script type="application/ld+json">`, `<link rel="canonical">`, OpenGraph, `<title>`, `<meta name="description">`, `<h1>`) evaluated to `0/20` on Structured Data and `7–9/20` on Content/RAG — and three (`neon.com`, `elevenlabs.io`, `fireworks.ai`) intentionally sent `X-Robots-Tag: noindex` on the Markdown representation to prevent search engines from duplicate-indexing it.

This is a genuine measurement finding for the GEO/AEO tooling ecosystem: **edge `Accept: text/markdown` negotiation is now live on `12%` of leading tech domains**, and HTML-centric SEO/GEO auditors need a dedicated Markdown-representation scoring path (or dual HTML + Markdown probes) so agent-first sites aren't penalized for stripping HTML `<head>` metadata.

### 4. `/llms.txt` Adoption Quality & Soft-404 Traps

Among the `37/50` (`74.0%`) domains with a valid `/llms.txt`:
- **Format compliance is high:** `37/37` include a top-level `# H1` title, `36/37` include a `>` blockquote summary, and `35/37` include `>=3` Markdown links. Outliers: [`cohere.com`](https://r7ai.xyz/geo/site/cohere.com) (`4,805` bytes, `0` Markdown links -> `18/25`) and [`replicate.com`](https://r7ai.xyz/geo/site/replicate.com) (`3,408` bytes, `1` Markdown link -> `17/25`).
- **Media type:** `34/37` serve `text/plain`; only `3/37` serve `text/markdown` (`pqc.r7ai.xyz`, `render.com`, `replicate.com`).
- **Size distribution:** Median `18,138` bytes (`2,408` bytes minimum on `pqc.r7ai.xyz` up to `617,398` bytes / `2,486` Markdown links on [`datadoghq.com`](https://r7ai.xyz/geo/site/datadoghq.com), followed by [`supabase.com`](https://r7ai.xyz/geo/site/supabase.com) at `99,508` bytes / `967` links and [`cursor.com`](https://r7ai.xyz/geo/site/cursor.com) at `75,786` bytes / `628` links).
- **Soft-404 catch:** [`netflix.com`](https://r7ai.xyz/geo/site/netflix.com) returns **HTTP `200 OK`** for `https://www.netflix.com/llms.txt` with `Content-Type: text/html; charset=utf-8`. Naive `status == 200` scripts falsely count it as adopted; our validator rejects HTML MIME types and DOM bodies (`rejection_reason: html_content_type`).

### 5. Post-Quantum TLS 1.3 (`96%`) & Security Posture

- **`48 / 50` (`96.0%`)** negotiate RFC 10024 hybrid Post-Quantum TLS 1.3 **`X25519MLKEM768` (`0x11ec`)** on port `443`.
- Only **`2 / 50` (`4.0%`)** remain `TLS13_CLASSICAL_ONLY` (`X25519`): [`github.com`](https://r7ai.xyz/geo/site/github.com) (`82/100 B`) and [`netflix.com`](https://r7ai.xyz/geo/site/netflix.com) (`45/100 F`). This aligns with our sibling [PQC-Radar wire census](https://github.com/R7lab/pqc-radar/blob/main/docs/wire-census-2026-12.md) noting GitHub's HTTPS-vs-SSH protocol inversion.
- **`44 / 50` (`88.0%`)** send `Strict-Transport-Security` (HSTS) on their resolved root response; `6/50` omit HSTS (`fly.io`, `planetscale.com`, `railway.com`, `together.ai`, `langchain.com`, and WAF-403 `midjourney.com`).

---

## Methodology & Explicit Scope Limits

### Scoring Rubric (`0–100` Composite, Transparent Point Weights)

1. **`/llms.txt` & `/llms-full.txt` (`25 pts`):** Valid non-HTML `/llms.txt` (`+12`), `# H1` title (`+3`), `>` blockquote summary (`+3`), `>=3` Markdown links (`+4`; `1–2` links `+2`), valid `/llms-full.txt` (`+3`). Soft-404 rejection explicitly fails any HTTP `!= 200`, `text/html` / `application/json` MIME type, or HTML DOM prefix (`<!doctype`, `<html`, `<head`, `<body`, `<script`, etc.).
2. **AI Crawlers & Sitemap (`20 pts`):** RFC 9309 longest-match `Allow`/`Disallow` evaluation on `/` across 10 AI crawlers (`round(allowed / 10 * 18)` pts) + `Sitemap:` directive in `/robots.txt` (`+2`).
3. **Structured Data (`20 pts`):** Valid Schema.org JSON-LD (`+7`, plus `+3` for `>=2` types or high-value GEO entity types like `Organization`/`WebSite`/`SoftwareApplication`/`FAQPage`), `<link rel="canonical">` (`+4`), OpenGraph metadata (`+4` complete / `+2` partial), Twitter Card tags (`+2` / `+1`).
4. **Content & RAG Extractability (`20 pts`):** HTTP `200` (`+4`), `<title>` (`+3`), `<meta name="description">` (`+3`), single static `<h1>` (`+3`; multiple `+1`), `>=1` `<h2>` (`+2`), static text volume without JS-shell warning (`+3` for `>=150` words; `+1` for `50–149`), text-to-HTML ratio (`+2` for `>=0.05`; `+1` for `>=0.02`).
5. **HTTPS, Post-Quantum TLS 1.3 & Security (`15 pts`):** HTTPS reachable (`+4`), TLS 1.3 (`+2`), pure-Python **RFC 8446 §4.2.8 empty-`key_share` `ClientHello` -> `HelloRetryRequest`** ML-KEM probe verifying `0x11ec`/`0x11eb`/`0x11ed`/`0x0202`/`0x0201` with PQ-only fallback (`+4`), verified leaf certificate with `>14` days remaining (`+2`), HSTS header (`+3`).
- **Display Grades:** `A+` (`>=95`), `A` (`90–94`), `B` (`80–89`), `C` (`70–79`), `D` (`60–69`), `F` (`<60`).

### Explicit Scope Limits (Read Before Interpreting Individual Scores)

1. **Root / apex domain only:** Each audit targets `https://<host>` and follows HTTP redirects (e.g., `runwayml.com` -> `runway.com`, `notion.so` -> `www.notion.com`, `neon.tech` -> `neon.com`). Documentation subdomains such as `docs.anthropic.com` or `platform.openai.com` are not crawled separately unless explicitly submitted to the single-domain auditor.
2. **WAF HTTP `403` disclosure (`x.ai`, `perplexity.ai`, `midjourney.com`):** All three returned HTTP `403` to our non-browser HTTP client (`GeoAeoLlmsAuditor/1.0`). Their `F` grades measure **non-browser crawler accessibility at the edge**, not what a logged-in human sees in Chrome. Notably, `x.ai` and `perplexity.ai` still served HTTP `200` `/robots.txt` (with `0/10` bots blocked), whereas `midjourney.com` returned HTTP `403` on `/`, `/llms.txt`, and `/robots.txt`.
3. **Edge `Accept: text/markdown` content negotiation (`6` domains):** Because our client advertises `text/markdown;q=0.9` in `Accept`, `neon.tech`, `resend.com`, `sentry.io`, `elevenlabs.io`, `fireworks.ai`, and `netlify.com` served raw Markdown instead of HTML on `/`, causing HTML-only JSON-LD/meta/heading checks to score `0/20` and `7–9/20`. We flag all six explicitly in the table below.
4. **First-party calibration baseline:** `#1` [`pqc.r7ai.xyz`](https://r7ai.xyz/geo/site/pqc.r7ai.xyz) (`100/100`) is R7Lab's own reference site included as an implementation baseline alongside independent `100/100` leader [`qdrant.tech`](https://r7ai.xyz/geo/site/qdrant.tech).

---

## Complete 50-Company Empirical Census Table (`2026-12-25`)

Sorted in exact leaderboard order (`score` descending, `blocked_bots` ascending, `host` ascending). Every domain links directly to its live interactive per-host SSR report at `https://r7ai.xyz/geo/site/<host>`.

| Rank | Domain (Live Report) | Score | Grade | `/llms.txt` | `/llms-full.txt` | Blocked Bots | JSON-LD | PQC TLS 1.3 | Empirical Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | [`pqc.r7ai.xyz`](https://r7ai.xyz/geo/site/pqc.r7ai.xyz) | **100** | A+ | Yes | Yes | 0/10 | Yes (7) | ML-KEM | R7Lab baseline |
| 2 | [`qdrant.tech`](https://r7ai.xyz/geo/site/qdrant.tech) | **100** | A+ | Yes | Yes | 0/10 | Yes (8) | ML-KEM | — |
| 3 | [`deepmind.google`](https://r7ai.xyz/geo/site/deepmind.google) | **99** | A+ | Yes | Yes | 0/10 | Yes (6) | ML-KEM | — |
| 4 | [`supabase.com`](https://r7ai.xyz/geo/site/supabase.com) | **99** | A+ | Yes | Yes | 0/10 | Yes (9) | ML-KEM | — |
| 5 | [`render.com`](https://r7ai.xyz/geo/site/render.com) | **98** | A+ | Yes | Yes | 0/10 | Yes (6) | ML-KEM | — |
| 6 | [`runwayml.com`](https://r7ai.xyz/geo/site/runwayml.com) | **98** | A+ | Yes | Yes | 0/10 | Yes (6) | ML-KEM | — |
| 7 | [`datadoghq.com`](https://r7ai.xyz/geo/site/datadoghq.com) | **97** | A+ | Yes | No | 0/10 | Yes (10) | ML-KEM | — |
| 8 | [`llamaindex.ai`](https://r7ai.xyz/geo/site/llamaindex.ai) | **97** | A+ | Yes | No | 0/10 | Yes (2) | ML-KEM | — |
| 9 | [`apify.com`](https://r7ai.xyz/geo/site/apify.com) | **96** | A+ | Yes | No | 0/10 | Yes (8) | ML-KEM | — |
| 10 | [`cloudflare.com`](https://r7ai.xyz/geo/site/cloudflare.com) | **96** | A+ | Yes | Yes | 0/10 | Yes (4) | ML-KEM | — |
| 11 | [`fly.io`](https://r7ai.xyz/geo/site/fly.io) | **96** | A+ | Yes | Yes | 0/10 | Yes (8) | ML-KEM | — |
| 12 | [`weaviate.io`](https://r7ai.xyz/geo/site/weaviate.io) | **96** | A+ | Yes | No | 0/10 | Yes (8) | ML-KEM | — |
| 13 | [`modal.com`](https://r7ai.xyz/geo/site/modal.com) | **96** | A+ | Yes | Yes | 1/10 | Yes (2) | ML-KEM | — |
| 14 | [`postman.com`](https://r7ai.xyz/geo/site/postman.com) | **96** | A+ | Yes | Yes | 1/10 | Yes (6) | ML-KEM | — |
| 15 | [`cursor.com`](https://r7ai.xyz/geo/site/cursor.com) | **95** | A+ | Yes | No | 0/10 | Yes (4) | ML-KEM | — |
| 16 | [`mistral.ai`](https://r7ai.xyz/geo/site/mistral.ai) | **95** | A+ | Yes | No | 0/10 | Yes (6) | ML-KEM | — |
| 17 | [`notion.so`](https://r7ai.xyz/geo/site/notion.so) | **95** | A+ | Yes | No | 0/10 | Yes (4) | ML-KEM | — |
| 18 | [`pinecone.io`](https://r7ai.xyz/geo/site/pinecone.io) | **95** | A+ | Yes | No | 0/10 | Yes (6) | ML-KEM | — |
| 19 | [`vercel.com`](https://r7ai.xyz/geo/site/vercel.com) | **95** | A+ | Yes | No | 0/10 | Yes (8) | ML-KEM | — |
| 20 | [`planetscale.com`](https://r7ai.xyz/geo/site/planetscale.com) | **94** | A | Yes | No | 0/10 | Yes (2) | ML-KEM | — |
| 21 | [`stripe.com`](https://r7ai.xyz/geo/site/stripe.com) | **94** | A | Yes | No | 0/10 | Yes (7) | ML-KEM | — |
| 22 | [`twilio.com`](https://r7ai.xyz/geo/site/twilio.com) | **94** | A | Yes | No | 0/10 | Yes (3) | ML-KEM | — |
| 23 | [`railway.com`](https://r7ai.xyz/geo/site/railway.com) | **93** | A | Yes | No | 0/10 | Yes (8) | ML-KEM | — |
| 24 | [`cohere.com`](https://r7ai.xyz/geo/site/cohere.com) | **91** | A | Yes | No | 0/10 | Yes (1) | ML-KEM | 0 links in `/llms.txt` |
| 25 | [`together.ai`](https://r7ai.xyz/geo/site/together.ai) | **91** | A | Yes | No | 1/10 | Yes (3) | ML-KEM | — |
| 26 | [`shopify.com`](https://r7ai.xyz/geo/site/shopify.com) | **88** | B | Yes | Yes | 0/10 | No | ML-KEM | — |
| 27 | [`slack.com`](https://r7ai.xyz/geo/site/slack.com) | **86** | B | Yes | No | 0/10 | No | ML-KEM | — |
| 28 | [`linear.app`](https://r7ai.xyz/geo/site/linear.app) | **85** | B | Yes | No | 0/10 | No | ML-KEM | — |
| 29 | [`github.com`](https://r7ai.xyz/geo/site/github.com) | **82** | B | Yes | Yes | 1/10 | No | Classical | Classical `X25519` |
| 30 | [`langchain.com`](https://r7ai.xyz/geo/site/langchain.com) | **80** | B | Yes | No | 0/10 | No | ML-KEM | — |
| 31 | [`replicate.com`](https://r7ai.xyz/geo/site/replicate.com) | **77** | C | Yes | No | 0/10 | No | ML-KEM | — |
| 32 | [`discord.com`](https://r7ai.xyz/geo/site/discord.com) | **74** | C | No | No | 0/10 | Yes (9) | ML-KEM | — |
| 33 | [`anthropic.com`](https://r7ai.xyz/geo/site/anthropic.com) | **73** | C | No | No | 0/10 | Yes (1) | ML-KEM | — |
| 34 | [`scale.com`](https://r7ai.xyz/geo/site/scale.com) | **70** | C | No | No | 0/10 | Yes (2) | ML-KEM | — |
| 35 | [`neon.tech`](https://r7ai.xyz/geo/site/neon.tech) | **69** | D | Yes | Yes | 0/10 | No | ML-KEM | Edge `text/markdown` + `noindex` |
| 36 | [`resend.com`](https://r7ai.xyz/geo/site/resend.com) | **69** | D | Yes | Yes | 0/10 | No | ML-KEM | Edge `text/markdown` |
| 37 | [`sentry.io`](https://r7ai.xyz/geo/site/sentry.io) | **67** | D | Yes | Yes | 0/10 | No | ML-KEM | Edge `text/markdown` |
| 38 | [`elevenlabs.io`](https://r7ai.xyz/geo/site/elevenlabs.io) | **66** | D | Yes | No | 0/10 | No | ML-KEM | Edge `text/markdown` + `noindex` |
| 39 | [`fireworks.ai`](https://r7ai.xyz/geo/site/fireworks.ai) | **66** | D | Yes | No | 0/10 | No | ML-KEM | Edge `text/markdown` + `noindex` |
| 40 | [`netlify.com`](https://r7ai.xyz/geo/site/netlify.com) | **66** | D | Yes | No | 0/10 | No | ML-KEM | Edge `text/markdown` |
| 41 | [`airbnb.com`](https://r7ai.xyz/geo/site/airbnb.com) | **65** | D | No | No | 3/10 | Yes (2) | ML-KEM | JS shell (60w) |
| 42 | [`huggingface.co`](https://r7ai.xyz/geo/site/huggingface.co) | **64** | D | No | No | 0/10 | No | ML-KEM | — |
| 43 | [`figma.com`](https://r7ai.xyz/geo/site/figma.com) | **64** | D | No | No | 5/10 | Yes (2) | ML-KEM | — |
| 44 | [`groq.com`](https://r7ai.xyz/geo/site/groq.com) | **60** | D | No | No | 0/10 | No | ML-KEM | — |
| 45 | [`openai.com`](https://r7ai.xyz/geo/site/openai.com) | **60** | D | No | No | 0/10 | No | ML-KEM | — |
| 46 | [`spotify.com`](https://r7ai.xyz/geo/site/spotify.com) | **47** | F | No | No | 7/10 | No | ML-KEM | — |
| 47 | [`x.ai`](https://r7ai.xyz/geo/site/x.ai) | **46** | F | No | No | 0/10 | No | ML-KEM | WAF HTTP 403 |
| 48 | [`netflix.com`](https://r7ai.xyz/geo/site/netflix.com) | **45** | F | No (soft-404) | No | 4/10 | No | Classical | HTTP 200 HTML `/llms.txt`; Classical `X25519` |
| 49 | [`perplexity.ai`](https://r7ai.xyz/geo/site/perplexity.ai) | **38** | F | No | No | 0/10 | No | ML-KEM | WAF HTTP 403 |
| 50 | [`midjourney.com`](https://r7ai.xyz/geo/site/midjourney.com) | **33** | F | No | No | 0/10 | No | ML-KEM | WAF HTTP 403 |

---

## Reproducibility & Programmatic Access

Every audit in this census can be re-run live on any public domain or scaled to thousands of hosts using the exact same pure-Python `256 MB` engine:

### 1. Free Single-Domain Web Auditor, Live Leaderboard & SVG Badges (No Login)
- **Web Auditor & Leaderboard:** [https://r7ai.xyz/geo](https://r7ai.xyz/geo)
- **Per-Domain Live SSR Reports:** `https://r7ai.xyz/geo/site/<host>` (e.g., [`https://r7ai.xyz/geo/site/qdrant.tech`](https://r7ai.xyz/geo/site/qdrant.tech))
- **Live Census JSON Snapshot:** `curl -s https://r7ai.xyz/geo/api/census | jq '.summary'`
- **Embeddable SVG Status Badge:** `https://r7ai.xyz/geo/badge/<host>.svg`

### 2. Free Zero-Signup Hosted MCP (`https://r7ai.xyz/mcp`, `15 calls/hr` free)
Published in the Official MCP Registry as `io.github.R7lab/r7lab-mcp-actors` — exposes tool **`geo_aeo_pqc_audit`** (`{"url": "openai.com", "include_pqc_tls": true}`):

```bash
claude mcp add --transport http r7lab https://r7ai.xyz/mcp
```

Or drop into Claude Desktop / Cursor (`.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "r7lab": {
      "url": "https://r7ai.xyz/mcp"
    }
  }
}
```

### 3. Direct Pay-Per-Call x402 REST API (`$0.01` USDC on Base or Polygon, Zero Account)
For autonomous `x402-fetch` agents with no hourly rate limit (`POST https://r7ai.xyz/mcp/v1/geo-audit`, returning HTTP `402` with `extensions.bazaar` metadata and settling `$0.01` USDC via PayAI only on successful execution):

```bash
curl -i -X POST https://r7ai.xyz/mcp/v1/geo-audit \
  -H "Content-Type: application/json" \
  -d '{"url":"https://openai.com","include_pqc_tls":true}'
```

### 4. Bulk 1,000+ Domain Audits via Apify Actor (`68.9 MB` Peak RAM)
Run bulk site-wide or portfolio GEO/AEO + PQC TLS audits on Apify Cloud (`~$0.00013` compute per batch inside the `256 MB` tier) at [https://apify.com/r7lab/geo-aeo-llms-auditor](https://apify.com/r7lab/geo-aeo-llms-auditor):

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")
run = client.actor("r7lab/geo-aeo-llms-auditor").call(
    run_input={
        "urls": ["https://qdrant.tech", "https://openai.com", "https://spotify.com"],
        "includePqcTls": True,
    },
    memory_mbytes=256,
)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["domain"], item["ai_readiness_score"], item["has_llms_txt"], item["pqc_tls_ready"])
```
