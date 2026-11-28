# Free n8n Automation Starters, MCP Config & 12-in-1 Web Intelligence API

[![RapidAPI Live](https://img.shields.io/badge/RapidAPI-12--in--1%20Intelligence%20API-0055DA?style=flat-square)](https://rapidapi.com/HaiNam-fCcm3FyVW/api/unified-web-app-store-jobs-markets-intelligence)
[![Gumroad Full Pack](https://img.shields.io/badge/Gumroad-12%20n8n%20Workflows%20%2429-FF90E8?style=flat-square)](https://bacalocal.gumroad.com/l/ntakap)
[![Windows App](https://img.shields.io/badge/Windows%20Desktop-Lead%20%26%20Shopify%20Pro%20%2439-0EA5E9?style=flat-square)](https://bacalocal.gumroad.com/l/evteko)
[![Apify Store](https://img.shields.io/badge/Apify-HTTP--Only%20256MB%20Actors-00C27C?style=flat-square)](https://apify.com/chimsedinang94)

**Stop burning RAM and proxy budgets on fragile headless-Chrome scrapers.**

This repository gives you **free, production-ready starter templates** built on ultra-lightweight **HTTP-only intelligence endpoints** (~0.5–3s latency, 256MB RAM footprint) covering **B2B Lead Enrichment, Shopify Store & App Spy, ATS/Remote Jobs, App Stores, News, SEC EDGAR, Polymarket & DexScreener**.

---

## What's Free Inside This Repo

| File | What It Does | Ready Right Now |
|---|---|---|
| [`n8n-shopify-competitor-1star-alert.json`](./n8n-shopify-competitor-1star-alert.json) | Daily n8n workflow that scrapes competitor Shopify App 1–2★ churn reviews and fires Slack alerts | Import directly into n8n |
| [`n8n-chrome-extension-competitor-tracker.json`](./n8n-chrome-extension-competitor-tracker.json) | Daily n8n workflow tracking Chrome Web Store ratings, installs & negative reviews | Import directly into n8n |
| [`mcp-config-5-live-actors.json`](./mcp-config-5-live-actors.json) | Plug-and-play MCP Server config for **Claude Desktop / Cursor / Windsurf** connected to 5 live HTTP-only Apify Actors | Copy-paste JSON |
| [`rapidapi_quickstart.py`](./rapidapi_quickstart.py) | Clean Python 3.11 client for the **12-in-1 Unified Intelligence REST API** on RapidAPI | Free tier (50 req/mo) |

---

## 1. Live REST API on RapidAPI Hub (Free Tier Included)

Prefer calling a single fast REST API instead of orchestrating scrapers?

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

## 2. Live HTTP-Only Apify Store Actors (Pay-Per-Event)

Zero browser overhead — pennies per 1,000 records, compatible with n8n, Make, Zapier, and MCP:

1. [**ATS Jobs Intelligence**](https://apify.com/chimsedinang94/ats-jobs-intelligence) — Multi-ATS open roles across Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Breezy & Recruitee
2. [**Shopify App Store Intelligence**](https://apify.com/chimsedinang94/shopify-app-store-intelligence) — App rankings, pricing plans & churn reviews
3. [**Apple App Store Intelligence**](https://apify.com/chimsedinang94/apple-app-store-intelligence) — iOS app metadata, versions & customer reviews
4. [**Chrome Web Store Intelligence**](https://apify.com/chimsedinang94/chrome-web-store-intelligence) — Extension installs, ratings, categories & reviews
5. [**Substack Intelligence**](https://apify.com/chimsedinang94/substack-intelligence) — Newsletter posts, categories & thought-leader tracking

*(Full 20-Actor portfolio rolling out continuously at [apify.com/chimsedinang94](https://apify.com/chimsedinang94)!)*

---

## 3. Full Pro Packs & Local Desktop / Browser Tools (One-Time Purchase — Zero Monthly Fees)

If you want the complete automation suite or offline/local tools without recurring SaaS subscriptions:

- **Full 12 Production n8n Workflows + 20-Actor MCP Config (`$29` one-time):**
  Includes B2B Lead Enrichment, Shopify Competitor Price-Drop Tracker, iOS+Android 1-Star Monitor, YC + 7-ATS Hiring Pipeline, Quant & Macro Radar, Morning AI Briefing & more.
  → **[Get the 12-Workflow n8n Pack on Gumroad](https://bacalocal.gumroad.com/l/ntakap)**

- **Lead & Shopify Intelligence Studio Pro — Standalone Windows Desktop App (`$39` one-time):**
  Zero Python setup. Paste hundreds of domains for bulk email/social/tech-stack/SPF/SSL enrichment OR paste any Shopify store URL to export products & discount % to Excel-ready CSV/JSON.
  → **[Get the Windows App on Gumroad](https://bacalocal.gumroad.com/l/evteko)**

- **Zero-Server Browser Extensions (Free to install, optional `$19` lifetime Pro CSV unlock):**
  - **PageScout** (Instant Contacts, Emails & Tech Stack Auditor): [Firefox Add-on](https://addons.mozilla.org/en-US/firefox/addon/pagescout-tech-auditor/) · [Pro License ($19)](https://bacalocal.gumroad.com/l/zfgmbt)
  - **ShopPulse** (Shopify Store Products & Discount CSV Spy): [Firefox Add-on](https://addons.mozilla.org/en-US/firefox/addon/shoppulse-shopify-spy/) · [Pro License ($19)](https://bacalocal.gumroad.com/l/qfknsv)

---

## Quickstart: Import Free n8n Starter Workflow

1. Download [`n8n-shopify-competitor-1star-alert.json`](./n8n-shopify-competitor-1star-alert.json).
2. In n8n, open **Workflows → Import from File**.
3. Set your environment variables `APIFY_API_TOKEN` and `SLACK_WEBHOOK_URL`.
4. Click **Execute Workflow** to test live — then toggle **Active** for automated daily churn alerts.

## License

MIT License for the starter templates and example scripts in this repository.
