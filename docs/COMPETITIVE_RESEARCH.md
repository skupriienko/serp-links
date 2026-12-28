# Competitive Research — `serp-links`

## Executive Summary

Direct HTML scraping of Google search results (`requests` + `BeautifulSoup`) faces immediate anti-bot blocks, CAPTCHAs, and frequent DOM changes. As a result, production SEO and AI-agent ecosystems have shifted to (1) **managed SERP APIs** (**`SerpApi`**, **`DataForSEO`**, **`Serper`**, **`ValueSERP`**), (2) **first-party Google APIs** (**`Google Search Console API`**, **`Programmable Search JSON API`**), and (3) **TLS-fingerprinting fetchers** (**`curl_cffi`** + `BeautifulSoup`).

**`serp-links`** (`MIT`, heritage script `google_first_page_links.py`) remains valuable as a **minimal, readable single-file Python reference** for extracting and deduplicating `site:<domain>` first-page links to UTF-8 CSV without API keys or heavy frameworks.

## Key Research Findings (With Verified Primary Citations)

1. **`SerpApi` Leads Multi-Engine Schema Coverage at Higher Per-Query Cost:** Official Python SDK supporting Google Web, Maps, Scholar, Jobs, and Lens (~$25/mo starter) ([SerpApi comparison](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEuUGBWAQhr337UIpbahqilvroSA6cHkUcYjYy86IV5YP0237p5qCJknMue6Yp-amD7kOnevJc-1YvRJOxwys3WcO5ElmnbhVIpcZdYQ9-Th7soTQAbZwCwHPdLpNo9vHDBhs7MSK8BVQ==); [Serpex pricing](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEt5Rs3fCey6WqW1wKTkKf5sFXEluyBK_rbiJ293rabimLipw5yzM50YRBG_t0JpXcRANX8m7Lieckj__eLljnkXbUUME5H0GF54lBDg_ddKbBcdFc1HgM8GAAneojU_7OAn8ctMh9gu0iePs4=)).
2. **`DataForSEO` Optimizes Bulk SEO & Rank-Tracking Economics:** Pay-as-you-go credit model drops to ~$0.60/1k queries on async Standard queues alongside backlinks and keyword APIs ([DataForSEO / OpenSERP](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjd6q7xF-03sTdJ03hJPUbUCfazYsz8gtizsQZMj4E5L6sIQT0lSViDd-fq4xIODwF8UE9QFxLKNEgEQNPe0vCH4iIuKfRS-A1Vk29BVa9vvGR8qJyTe5WdAxGT2w3JQ==)).
3. **`Serper` (`serper.dev`) Targets Fast AI Agent & RAG Search:** Lightweight REST API with prepaid credit packs (~$1.00/1k down to $0.30/1k at scale) and zero monthly subscriptions ([Serper comparison](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFV7onZT5eK0IqjyKBsDef4k_uIKj7ndWPH0lo0xdOJpX_A0aZ-riMZM7mAk0I4V61Gxt5HR3KT3PNrpQdRezyBmVlCzYgelOvmC0eA1MLPRSSgJphoLK8nVKpDRLK5HbC8Ww==)).
4. **Direct `requests` Scraping Triggers Anti-Bot Walls:** Modern SEO parsers increasingly pair `curl_cffi` (TLS/JA3 browser fingerprint impersonation) with `BeautifulSoup` for allowed page extraction ([curl_cffi GitHub](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUn2uQmG46o8uHGD9NY1I9BKJbkBBq-u4D-kjBQZnpWttAvmV5LdqBVkyY4gb8BqdbGJSZAw12H8h5Y_nPQYJRFnY9tqgFbISlkCG-gAP52XZMx6Iv0_gVl_Zhy4Q6WQDHBNYtlfwPhOjx)).
5. **`Google Search Console API` Is Authoritative for Owned Domains:** Provides exact clicks, impressions, CTR, average position, and URL inspection without scraping Google SERPs ([Google Search Console API](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEbIHYMFfQV6NaociD-4pozgXZoLF1I9dMiVXgtO3CPIsZsX_Q-ZkesUz_MWO2YCd94nPSDJNLiJTIga9dLhkxDWEieq5_aUvxHd5lzfGTZjBHfXDLVvqcWZGsuG1VM8N6DAZY=)).
6. **Legacy Custom Search JSON API Is Transitioning to Enterprise Alternatives:** High-volume programmatic search increasingly migrates to `Vertex AI Search` or third-party SERP APIs ([Google Programmable Search](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFzRcnYPmlsaa-RLoExzG9FLpReyRiTprbstQf5bIm7Z20uwe9EhphhKHqixQXyuLd9kLebF3TtPKbdCaxfRlJHMCqQ30LoHRZbIZvBP5LpVJVb0CcO5f6QZyZyBn2MclJmPDza3r8lr-DIO1Oc)).

## Named Competitor Profiles

### 1. `SerpApi`
- **Architecture:** Managed multi-engine SERP scraping API with an official Python SDK (`serpapi`).
- **Strengths:** Deep structured JSON across Google Web, Maps, Scholar, Jobs, and Lens; handles anti-bot/CAPTCHAs automatically.
- **Weaknesses:** Higher monthly subscription pricing (~$25/mo starter) than credit-based alternatives.

### 2. `DataForSEO`
- **Architecture:** Enterprise SEO data API suite offering async Standard Queue and Live SERP endpoints plus backlinks and keyword metrics.
- **Strengths:** Lowest bulk cost (~$0.60/1k queries async); non-expiring credits; comprehensive SEO data beyond SERPs.
- **Weaknesses:** Higher integration complexity due to async task queuing and polling.

### 3. `Serper` (`serper.dev`)
- **Architecture:** Fast REST API returning Google JSON results from prepaid credit packs.
- **Strengths:** Low latency, simple `requests.post()` integration, no recurring subscription lock-in.
- **Weaknesses:** Narrower vertical/engine coverage than `SerpApi` or `DataForSEO`.

### 4. `Google Search Console API`
- **Architecture:** Official Google REST API (`searchconsole` v1) for verified owned properties.
- **Strengths:** Authoritative ground-truth clicks, impressions, position, and indexing status with zero anti-bot friction.
- **Weaknesses:** Restricted to domains you own/verify; 2–3 day data lag and query-anonymity thresholds.

## 10-Dimension Competitive Comparison Matrix

| Dimension | **`serp-links` (Heritage)** | **`SerpApi`** | **`DataForSEO`** | **`Serper`** | **`GSC API`** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Cost / API Key** | Free (no key) | ~$25+/mo | ~$0.60/1k async | ~$1.00/1k credits | Free (OAuth) |
| **2. Anti-Bot / CAPTCHA Handling** | No | Yes (managed) | Yes (managed) | Yes (managed) | N/A (official) |
| **3. Structured SERP JSON** | CSV URL list | Yes (rich) | Yes (rich) | Yes (clean) | Analytics JSON |
| **4. Multi-Vertical (Maps/Jobs)** | No | Yes | Yes | Partial | No |
| **5. Setup Complexity** | Single script | Low (SDK) | Medium (async) | Very low | Medium (OAuth) |
| **6. Production Reliability** | Low (rate limits) | High | High | High | High |
| **7. Third-Party Domains** | Yes (demo) | Yes | Yes | Yes | No (owned only) |
| **8. Historical Rank / Backlinks** | No | No | Yes | No | 16 months GSC |
| **9. Local / Open Source** | Yes (`MIT`) | Client SDK only | Examples only | REST only | Client SDK |
| **10. Dependencies** | `requests`/`bs4`/`pandas` | `serpapi` | `requests` | `requests` | Google API client |

## Detailed Trade-Off Analysis

### 1. Heritage Learning Script vs. Managed SERP APIs
- `serp-links` demonstrates HTML parsing, regex URL cleanup, and CSV export in 80 readable lines (`google_first_page_links.py`).
- For production rank tracking or AI-agent search, managed APIs (`SerpApi`, `Serper`, `DataForSEO`) absorb proxy rotation, CAPTCHA solving, and DOM drift.

### 2. Owned Properties vs. External Competitor Domains
- Always use **`Google Search Console API`** for properties you own; reserve managed SERP APIs for external competitor queries.

## When Competitors Are Strictly Superior

- **Choose `SerpApi`** for production multi-engine SERP extraction with rich parsed schemas and minimal glue code.
- **Choose `DataForSEO`** for high-volume rank tracking, backlinks, and bulk async SEO pipelines.
- **Choose `Serper`** for fast, low-cost Google JSON search inside AI agents and RAG pipelines.
- **Choose `Google Search Console API`** for authoritative analytics and indexing status on your own websites.

## References Index

- [SerpApi vs DataForSEO vs Serper — API Serpent](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEuUGBWAQhr337UIpbahqilvroSA6cHkUcYjYy86IV5YP0237p5qCJknMue6Yp-amD7kOnevJc-1YvRJOxwys3WcO5ElmnbhVIpcZdYQ9-Th7soTQAbZwCwHPdLpNo9vHDBhs7MSK8BVQ==)
- [SERP API Pricing Comparison — Serpex](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEt5Rs3fCey6WqW1wKTkKf5sFXEluyBK_rbiJ293rabimLipw5yzM50YRBG_t0JpXcRANX8m7Lieckj__eLljnkXbUUME5H0GF54lBDg_ddKbBcdFc1HgM8GAAneojU_7OAn8ctMh9gu0iePs4=)
- [DataForSEO / OpenSERP Overview](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjd6q7xF-03sTdJ03hJPUbUCfazYsz8gtizsQZMj4E5L6sIQT0lSViDd-fq4xIODwF8UE9QFxLKNEgEQNPe0vCH4iIuKfRS-A1Vk29BVa9vvGR8qJyTe5WdAxGT2w3JQ==)
- [Serper AI-Agent Search Overview](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFV7onZT5eK0IqjyKBsDef4k_uIKj7ndWPH0lo0xdOJpX_A0aZ-riMZM7mAk0I4V61Gxt5HR3KT3PNrpQdRezyBmVlCzYgelOvmC0eA1MLPRSSgJphoLK8nVKpDRLK5HbC8Ww==)
- [Google Search Console API Docs](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEbIHYMFfQV6NaociD-4pozgXZoLF1I9dMiVXgtO3CPIsZsX_Q-ZkesUz_MWO2YCd94nPSDJNLiJTIga9dLhkxDWEieq5_aUvxHd5lzfGTZjBHfXDLVvqcWZGsuG1VM8N6DAZY=)
- [Google Programmable Search JSON API](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFzRcnYPmlsaa-RLoExzG9FLpReyRiTprbstQf5bIm7Z20uwe9EhphhKHqixQXyuLd9kLebF3TtPKbdCaxfRlJHMCqQ30LoHRZbIZvBP5LpVJVb0CcO5f6QZyZyBn2MclJmPDza3r8lr-DIO1Oc)
- [curl_cffi (GitHub)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUn2uQmG46o8uHGD9NY1I9BKJbkBBq-u4D-kjBQZnpWttAvmV5LdqBVkyY4gb8BqdbGJSZAw12H8h5Y_nPQYJRFnY9tqgFbISlkCG-gAP52XZMx6Iv0_gVl_Zhy4Q6WQDHBNYtlfwPhOjx)

## Appendix: Repository & Heritage Notes

- **Canonical File:** `google_first_page_links.py` (80 lines).
- **Functions:** `build_search_params`, `fetch_search_html`, `extract_serp_links`, `save_links_csv`, `main`.
- **Sample Output:** `facebook.com_links.csv` (headerless UTF-8 CSV).
- **Screenshot:** `google_first_page_links.png`.
- **License:** `MIT` (`LICENSE`).
- **Track:** `heritage` (`serp-links`).
- **Dependencies:** `requests`, `beautifulsoup4`, `lxml`, `pandas`.
- **Tests:** `tests/` directory for fixture-based extraction tests.
- **Pre-Commit:** `.pre-commit-config.yaml` configured.
- **Production Path:** Migrate live rank-tracking to `SerpApi`, `Serper`, or `DataForSEO`.
- **Owned-Site Path:** Use `Google Search Console API` (`searchconsole` v1).
- **Anti-Bot Reality:** Unauthenticated `requests.get()` to Google faces CAPTCHAs.
- **Link Cleaning:** Strips `&amp.+`, `&sa=.+`, and `^/url\?q=` Google wrappers.
- **Deduplication:** Order-preserving deduplication retains first-page rank order.
- **Timeout Guard:** Explicit `timeout=15` prevents hung requests.
- **Language Header:** `Accept-Language: en-US,en;q=0.9,uk-UA;q=0.8`.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` aligned with `docs/ARCHITECTURE.md` and this file.
- **Review Cadence:** Re-check SERP API pricing tiers periodically.
- **Source Verification:** Primary links verified via web search against Google, SerpApi, DataForSEO, and Serper comparisons.
- **Non-Goal:** Does not solve CAPTCHAs or bypass anti-bot protections.
- **Educational Value:** Clear 80-line example of HTTP fetch + HTML parse + CSV export.
- **Encoding Note:** Writes UTF-8 without index or header row.
- **URL Prefix Note:** Currently matches `https://www.{domain}/` verbatim.
- **Changelog:** Maintained in `CHANGELOG.md`.
- **Examples:** Included under `examples/`.
- **Status:** Preserved clean heritage utility.
