# Specification: `serp-links`

## Purpose
Extract first-page domain-matched URLs from Google Search Engine Results Page (SERP) HTML and export them to UTF-8 CSV.

## Public Functions (`google_first_page_links.py`)
- `build_search_params(word: str, site_only: bool = True) -> dict[str, str]`
- `fetch_search_html(word: str, *, site_only: bool = True, timeout: int = 15) -> str`
- `extract_serp_links(html: str, domain: str) -> list[str]`
- `save_links_csv(links: Sequence[str], output_path: str | Path) -> Path`
- `main(word: str = "facebook.com", output_path: str | Path | None = None) -> Path`

## Invariants
1. Importing the module performs zero network requests.
2. Uses `BeautifulSoup.find_all` (Python 3.11+ / bs4 4.12+ compatible).
3. Enforces explicit `timeout=15` and standard browser headers on HTTP requests.
