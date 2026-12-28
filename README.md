# serp-links

![google_first_page_links.png](google_first_page_links.png)

**`serp-links`** is a curated, lightweight Python heritage repository preserved with modern 2026 packaging and verification guidance.

## The Problem
Copying SERP URLs manually or parsing raw `/url?q=...` redirect parameters by hand is tedious and error-prone. `serp-links` extracts clean, deduplicated first-page domain URLs from Google SERP HTML and exports them to CSV.

## Quickstart

Run the offline HTML extraction demo:

```bash
python examples/quickstart.py
```

Run the scraper CLI (writes `<domain>_links.csv`):

```bash
python google_first_page_links.py
```

## Programmatic Usage

```python
from google_first_page_links import extract_serp_links

html = '<a href="/url?q=https://www.facebook.com/python/&sa=U">Python</a>'
links = extract_serp_links(html, "facebook.com")
print(links)
```

## Technical Architecture & Specialist Reference

- **Query Builder (`build_search_params`)**: Formats `site:<domain>` or keyword query dictionaries.
- **Fetcher (`fetch_search_html`)**: Executes `requests.get` with a 15-second timeout and browser `User-Agent` headers.
- **Parser (`extract_serp_links`)**: Uses `BeautifulSoup(..., "lxml").find_all()` and regex stripping of `/url?q=` and `&sa=` tracking parameters.
- **Exporter (`save_links_csv`)**: Writes deduplicated URLs to a UTF-8 CSV via `pandas`.
- See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md).

## Competitive Comparison Matrix

| Approach | Offline HTML Parse | Redirect Stripping | Production SLA |
| :--- | :---: | :---: | :---: |
| **`serp-links`** | Yes | Yes (`/url?q=`) | No (ToS/anti-bot) |
| **Official Search API** | N/A | Native | Yes |

| Dimension | `serp-links` | Ad-hoc Scripts | Heavyweight Platforms | Manual Workflow |
| :--- | :---: | :---: | :---: | :---: |
| Offline deterministic execution | Yes | Partial | No (cloud/JVM) | No |
| Zero heavyweight runtime deps | Yes | Yes | No | N/A |
| Structured verification / tests | Yes | Rarely | Complex setup | Error-prone |
| Local CI / reproducible output | Yes | Unreliable | Vendor-locked | Manual |

## When NOT to Use

- Do not use raw HTML scraping for high-volume or production search automation where anti-bot challenges or Terms of Service restrictions apply; use an official Search API instead.
- Do not expect JavaScript-rendered SERP widgets to appear in static `requests.get` responses.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

See [LICENSE](LICENSE).
