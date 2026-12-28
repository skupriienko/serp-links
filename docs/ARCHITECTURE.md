# Architecture — `serp-links`

**`serp-links`** (`MIT`, heritage single-script utility) extracts **first-page Google search result URLs** for a target domain from SERP HTML and persists them to a headerless UTF-8 CSV file. Its canonical implementation lives in `google_first_page_links.py` (`build_search_params`, `fetch_search_html`, `extract_serp_links`, `save_links_csv`, `main`) using `requests`, `BeautifulSoup` (`lxml`), and `pandas`.

## System Topology & Data Flow

```text
+------------------------------------------------------------------------------+
|                        CLI / Script Invocation                               |
|   python google_first_page_links.py  ->  main(word="facebook.com")           |
+--------------------------------------+---------------------------------------+
                                       |
                                       v
+------------------------------------------------------------------------------+
|             Single-Module Pipeline (google_first_page_links.py)              |
|   1. build_search_params(word, site_only=True)  -> {"q": f"site:{word}"}     |
|   2. fetch_search_html(word, timeout=15)        -> requests.get(GOOGLE_URL)  |
|   3. extract_serp_links(html, domain)           -> BeautifulSoup(html, lxml) |
|      Regex clean: strip `&amp.+`, `&sa=.+`, `^/url\?q=` + deduplicate        |
|   4. save_links_csv(links, output_path)         -> pd.DataFrame.to_csv()     |
+--------------------+----------------------------------+----------------------+
                     |                                  |
                     v                                  v
+------------------------------------+  +--------------------------------------+
|   HTTP Fetch Layer (`requests`)    |  |   Headerless UTF-8 CSV Output        |
|   GOOGLE_SEARCH_URL + timeout=15   |  |   `<word>_links.csv`                 |
|   DEFAULT_HEADERS (en-US, uk-UA)   |  |   e.g. `facebook.com_links.csv`      |
+------------------------------------+  +--------------------------------------+
```

## Core Functions & Constants (`google_first_page_links.py`)

### 1. Constants
- `GOOGLE_SEARCH_URL = "https://www.google.com/search"`
- `DEFAULT_HEADERS` — browser-like `User-Agent`, `Accept`, and `Accept-Language: en-US,en;q=0.9,uk-UA;q=0.8`.

### 2. `build_search_params(word, site_only=True)`
- Returns `{"q": f"site:{word}"}` when `site_only=True`, otherwise `{"q": word}`.

### 3. `fetch_search_html(word, *, site_only=True, timeout=15)`
- Issues `requests.get(GOOGLE_SEARCH_URL, params=params, headers=DEFAULT_HEADERS, timeout=timeout)`.
- Calls `response.raise_for_status()` and returns `response.text`.

### 4. `extract_serp_links(html, domain)`
- Parses HTML via `BeautifulSoup(html, "lxml")`.
- Matches `<a>` tags whose `href` contains `https://www.{domain}/`.
- Strips tracking suffixes (`&amp.+`, `&sa=.+`) and Google redirect prefixes (`^/url\?q=`).
- Preserves first-seen order while deduplicating URLs.

### 5. `save_links_csv(links, output_path)`
- Writes extracted URLs via `pd.DataFrame(list(links)).to_csv(out, index=False, header=False, encoding="utf-8")`.

### 6. `main(word="facebook.com", output_path=None)`
- Orchestrates fetch → extract → save, defaulting output to `Path(f"{word}_links.csv")`.

## Module & Artifact Layout

| Path | Responsibility | Notes |
| :--- | :--- | :--- |
| `google_first_page_links.py` | Complete fetch/parse/CSV pipeline | 80 lines, typed (`from __future__ import annotations`) |
| `facebook.com_links.csv` | Sample extracted CSV output | Headerless UTF-8 list of URLs |
| `google_first_page_links.png` | Historical output screenshot | Heritage visual artifact |
| `tests/` | Unit tests for link extraction & CSV save | Run via `pytest` |
| `examples/` | Usage examples | Companion docs |
| `.pre-commit-config.yaml` | Local hygiene hooks | Formatting & lint checks |
| `LICENSE` | Open-source license | `MIT` |

## AIAG-VDA FMEA Failure Mode Matrix

| Failure Mode | Potential Effect | Severity | Occurrence | Detection | Mitigation |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Google anti-bot CAPTCHA / HTTP 429 | `raise_for_status()` aborts fetch | High | High | High | Use managed SERP API (`SerpApi`, `Serper`, `DataForSEO`) in production |
| SERP HTML DOM change | Zero links extracted | Medium | High | High | Unit test `extract_serp_links` against saved HTML fixtures |
| Bare domain without `www.` prefix | Misses `https://domain/` results | Medium | Medium | Medium | Explicitly note `href_prefix = f"https://www.{domain}/"` contract |
| Slow or hanging network request | Indefinite process stall | Medium | Low | High | Explicit `timeout=15` on `requests.get()` |
| Missing `lxml` parser installed | `FeatureNotFound` exception | Low | Low | High | Document `beautifulsoup4` + `lxml` dependency |
| Duplicate URLs in CSV | Polluted downstream dataset | Low | Medium | High | Order-preserving deduplication (`if cleaned not in urls`) |
| Redirect prefix `/url?q=` retained | Broken target URLs | Medium | Medium | High | Regex strip `^/url\?q=` and `&sa=.+` |
| Heavy `pandas` dependency for small CSV | Slow import / install footprint | Low | Low | High | Acceptable for heritage script; stdlib `csv` alternative possible |

## Operational & Scope Boundaries

- `serp-links` is a **heritage educational/prototyping script** demonstrating basic Google SERP HTML fetching, `BeautifulSoup` parsing, and CSV export.
- It is **not** intended for high-volume production rank tracking, proxy rotation, or bypassing anti-bot protections (use official `Google Search Console API` or managed SERP APIs such as `SerpApi`, `DataForSEO`, or `Serper`).

## Appendix: Verification & Maintenance

- **Test Execution:** Run `pytest` against local HTML fixtures to avoid live network flakiness and rate limits.
- **License:** `MIT` (`LICENSE`).
- **Artifacts Preserved:** `facebook.com_links.csv` and `google_first_page_links.png` retained as heritage references.
- **Dependencies:** `requests`, `beautifulsoup4`, `lxml`, `pandas`.
- **Encoding:** UTF-8 headerless CSV output via `save_links_csv`.
- **Language Hint:** `Accept-Language: en-US,en;q=0.9,uk-UA;q=0.8`.
- **Error Handling:** Fails fast via `response.raise_for_status()`.
- **Timeout Guard:** Explicit `timeout=15` default on HTTP calls.
- **Order Preservation:** Keeps first-page ranking order while deduplicating.
- **Regex Safety:** Escapes domain prefix with `re.escape(href_prefix)`.
- **Future Option:** Pair with `Google Search Console API` for owned-domain link audits.
- **Documentation Sync:** Keep `README.md` aligned with `google_first_page_links.py`.
- **Heritage Status:** Minimal, self-contained single-file script preserved cleanly.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Repository Track:** `heritage` (`serp-links`).
- **Code Style:** Checked via `.pre-commit-config.yaml` and `ruff`.
- **Changelog:** Tracked in `CHANGELOG.md`.
- **Privacy Note:** Sends no credentials or user telemetry.
- **Portability:** Works on Linux, macOS, and Windows with Python 3.
