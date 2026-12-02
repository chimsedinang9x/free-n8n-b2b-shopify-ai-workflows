# Free n8n Automation Starters, 20-Actor MCP Config, B2B Lead Samples & 12-in-1 Intelligence API

[![Apify Store 20/20](https://img.shields.io/badge/Apify-20%2F20%20Live%20Actors-00C27C?style=flat-square)](https://apify.com/chimsedinang94)
[![RapidAPI Live](https://img.shields.io/badge/RapidAPI-12--in--1%20Intelligence%20API-0055DA?style=flat-square)](https://rapidapi.com/HaiNam-fCcm3FyVW/api/unified-web-app-store-jobs-markets-intelligence)
[![B2B Data Pack](https://img.shields.io/badge/B2B%20Data-5%2C733%20Verified%20Leads%20%2449-10B981?style=flat-square)](https://bacalocal.gumroad.com/l/fzhbrf)
[![Windows App](https://img.shields.io/badge/Windows%20Desktop-Lead%20%26%20Shopify%20Pro%20%2439-0EA5E9?style=flat-square)](https://bacalocal.gumroad.com/l/evteko)
[![Gumroad n8n Pack](https://img.shields.io/badge/Gumroad-12%20n8n%20Workflows%20%2429-FF90E8?style=flat-square)](https://bacalocal.gumroad.com/l/ntakap)

**Stop burning RAM and proxy budgets on fragile headless-Chrome scrapers.**

This repository gives you **free, production-ready starter templates, a verified 25-company B2B lead sample CSV, and plug-and-play MCP / n8n configs** powered by ultra-lightweight **HTTP-only intelligence endpoints** (~0.5–3s latency, 256MB RAM footprint) covering **B2B Lead Enrichment, Shopify Stores & Apps, 7+ ATS Job Boards, App Stores, News, SEC EDGAR, Polymarket & DexScreener**.

---

## What's Free Inside This Repo

| File | What It Does | Ready Right Now |
|---|---|---|
| [`b2b-data/free_sample_25_verified_b2b_leads.csv`](./b2b-data/free_sample_25_verified_b2b_leads.csv) | **Free 25-company B2B lead sample** with verified same-domain corporate emails, social profiles & tech stacks | Open in Excel / Google Sheets |
| [`mcp-config-20-actors.json`](./mcp-config-20-actors.json) | Plug-and-play **20-Actor MCP Server config** for **Claude Desktop / Cursor / Windsurf** | Copy-paste JSON |
| [`mcp-config-5-live-actors.json`](./mcp-config-5-live-actors.json) | Lightweight 5-Actor starter MCP config | Copy-paste JSON |
| [`n8n-shopify-competitor-1star-alert.json`](./n8n-shopify-competitor-1star-alert.json) | Daily n8n workflow scraping competitor Shopify App 1–2★ churn reviews → Slack alert | Import directly into n8n |
| [`n8n-chrome-extension-competitor-tracker.json`](./n8n-chrome-extension-competitor-tracker.json) | Daily n8n workflow tracking Chrome Web Store ratings, installs & negative reviews | Import directly into n8n |
| [`rapidapi_quickstart.py`](./rapidapi_quickstart.py) | Clean Python 3.11 client for the **12-in-1 Unified Intelligence REST API** on RapidAPI | Free tier (50 req/mo) |

---

## 1. Live REST API on RapidAPI Hub (Free Tier Included)

Prefer calling one fast REST API instead of orchestrating scrapers?

- **RapidAPI Hub:** [Unified Web, App Store, Jobs & Markets Intelligence API](https://rapidapi.com/HaiNam-fCcm3FyVW/api/unified-web-app-store-jobs-markets-intelligence)
- **Plans:** Free (`$0/mo`, 50 req) · Pro (`$19/mo`, 5,000 req) · Ultra (`$49/mo`, 25,000 req) · Mega (`$149/mo`, 100,000 req)
- **12 Live `/v1/*` Endpoints:**
  - `GET /v1/website/contacts` — Emails, phones, social profiles, 25+ tech signals & SEO snapshot
  - `GET /v1/domain/intel` — RDAP registration, DNS, SPF/DMARC posture & SSL certificate expiry
  - `GET /v1/shopify/products` — Public Shopify store catalog, prices, compare-at discount % & stock status
  - `GET /v1/google-play/app` & `GET /v1/google-play/reviews` — Android app metadata & star-filtered reviews
  - `GET /v1/apple-store/search` — iOS App Store ratings, prices & metadata
  - `GET /v1/jobs/ats` & `GET /v1/jobs/remote` — Greenhouse, Lever, Ashby, Workable, Remotive, Arbeitnow & more
  - `GET /v1/news/google` — Structured Google News RSS intelligence
  - `GET /v1/sec/filings` — Live SEC EDGAR 10-K, 10-Q, 8-K & Form 4 filings
  - `GET /v1/markets/polymarket` & `GET /v1/markets/dexscreener` — Live prediction odds & DEX token liquidity

```bash
export RAPIDAPI_KEY="your_rapidapi_key_here"
python rapidapi_quickstart.py
```

---

## 2. All 20 Live HTTP-Only Apify Store Actors (`PAY_PER_EVENT`)

Zero headless browser overhead — pennies per 1,000 records, categorized for n8n, Make, Zapier & MCP:

### B2B Leads, Startups & Domains
1. [**Website Contacts, Emails & Tech Auditor**](https://apify.com/chimsedinang94/website-contact-tech-intelligence) — Extract emails, phones, social links & 25+ tech signals
2. [**Y Combinator Startups & Hiring Intelligence**](https://apify.com/chimsedinang94/yc-startups-intelligence) — Funded YC companies, batches, team sizes & hiring flags
3. [**Domain WHOIS/RDAP, DNS & SSL Checker**](https://apify.com/chimsedinang94/domain-whois-rdap-intelligence) — Registration dates, DNS TXT/SPF/DMARC & SSL expiry
4. [**Multi-ATS Jobs & Hiring Signals (7 ATS APIs)**](https://apify.com/chimsedinang94/ats-jobs-intelligence) — Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee & Breezy
5. [**Remote Jobs Intelligence**](https://apify.com/chimsedinang94/remote-jobs-intelligence) — Remotive, Jobicy, Arbeitnow & remote engineering roles

### E-Commerce & App Stores
6. [**Shopify Store Products, Prices & Discounts**](https://apify.com/chimsedinang94/shopify-store-products-intelligence) — Storefront catalogs, variant prices, compare-at discounts & stock
7. [**Shopify App Store & Reviews Intelligence**](https://apify.com/chimsedinang94/shopify-app-store-intelligence) — App rankings, pricing plans & 1–5★ churn reviews
8. [**Apple App Store & Reviews Intelligence**](https://apify.com/chimsedinang94/apple-app-store-intelligence) — iOS app metadata, multi-country ratings & reviews
9. [**Google Play Store Apps & Reviews**](https://apify.com/chimsedinang94/google-play-store-intelligence) — Android app details, installs & review sentiment
10. [**Chrome Web Store Extensions & Reviews**](https://apify.com/chimsedinang94/chrome-web-store-intelligence) — Extension installs, ratings, categories & reviews

### AI, Dev, News, Quant & Research
11. [**Polymarket & DexScreener Quant Intelligence**](https://apify.com/chimsedinang94/polymarket-dexscreener-intelligence) — Live prediction odds & DEX token liquidity/volume
12. [**SEC EDGAR Company Filings (10-K/8-K/Form 4)**](https://apify.com/chimsedinang94/sec-edgar-filings-intelligence) — Structured SEC corporate filings & insider alerts
13. [**Hugging Face Models, Datasets & Spaces**](https://apify.com/chimsedinang94/huggingface-ai-intelligence) — Trending open-source models, downloads & likes
14. [**GitHub Trending Repositories & Releases**](https://apify.com/chimsedinang94/github-repo-intelligence) — Stars, velocity, languages & release feeds
15. [**Hacker News Stories & Show HN**](https://apify.com/chimsedinang94/hacker-news-intelligence) — Stories, Show HN launches & nested comments
16. [**Google News & Multi-Feed RSS Intelligence**](https://apify.com/chimsedinang94/google-news-rss-intelligence) — Topic-filtered news & RSS aggregation
17. [**Substack Newsletters & Posts**](https://apify.com/chimsedinang94/substack-intelligence) — Newsletter metadata, posts & engagement
18. [**Apple Podcasts & RSS Episodes**](https://apify.com/chimsedinang94/podcasts-rss-intelligence) — Podcast shows, episode audio URLs & transcripts
19. [**Academic Papers (arXiv & Crossref)**](https://apify.com/chimsedinang94/academic-research-intelligence) — Preprints, DOIs, authors & abstracts
20. [**ClinicalTrials.gov Studies & Sponsors**](https://apify.com/chimsedinang94/clinical-trials-intelligence) — Trial phases, sponsors, eligibility & contacts

---

## 3. Full Pro Packs, B2B Datasets & Local Tools (One-Time — Zero Monthly SaaS Fees)

- **2026 Verified B2B Leads Data Pack — 5,733 Real Companies (`$49` one-time):**
  5,292 Active YC Funded Startups + 230 Actively-Hiring YC Startups (106 verified same-domain corporate emails + tech stack) + 170 Actively-Hiring Tech Companies + 41 Shopify App SaaS Vendors + 3 Cold Email Templates. *(Download our free 25-lead sample CSV above first!)*
  → **[Get the 5,733-Lead B2B Data Pack on Gumroad](https://bacalocal.gumroad.com/l/fzhbrf)**

- **Lead & Shopify Intelligence Studio Pro — Standalone Windows Desktop App (`$39` one-time):**
  Zero Python setup. Paste hundreds of domains for bulk email/social/tech-stack/SPF/SSL enrichment OR paste any Shopify store URL to export products & discount % to Excel-ready CSV/JSON (built-in free trial included).
  → **[Get the Windows App on Gumroad](https://bacalocal.gumroad.com/l/evteko)**

- **Full 12 Production n8n Workflows + 20-Actor MCP Config (`$29` one-time):**
  Includes B2B Lead Enrichment, Shopify Competitor Price-Drop Tracker, iOS+Android 1-Star Monitor, YC + 7-ATS Hiring Pipeline, Quant & Macro Radar, Morning AI Briefing & full 20-Actor MCP config.
  → **[Get the 12-Workflow n8n Pack on Gumroad](https://bacalocal.gumroad.com/l/ntakap)**

- **Live Firefox Browser Extensions (Free on Mozilla Add-ons — Optional `$19` Pro CSV Unlock):**
  - **PageScout** (Instant Contacts, Emails & Tech Stack Auditor): [Install Free on Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/pagescout-tech-auditor/) · [Pro License ($19)](https://bacalocal.gumroad.com/l/zfgmbt)
  - **ShopPulse** (Shopify Store Products & Discount CSV Spy): [Install Free on Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/shoppulse-shopify-spy/) · [Pro License ($19)](https://bacalocal.gumroad.com/l/qfknsv)

---

## Quickstart: Import Free n8n Starter Workflow

1. Download [`n8n-shopify-competitor-1star-alert.json`](./n8n-shopify-competitor-1star-alert.json).
2. In n8n, open **Workflows → Import from File**.
3. Set your environment variables `APIFY_API_TOKEN` and `SLACK_WEBHOOK_URL`.
4. Click **Execute Workflow** to test live — then toggle **Active** for automated daily churn alerts.

## License

MIT License for the starter templates and example scripts in this repository.
