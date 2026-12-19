"""Extract first-page search result links for a target domain from Google SERP HTML."""

from __future__ import annotations

import re
from collections.abc import Sequence
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

GOOGLE_SEARCH_URL = "https://www.google.com/search"
DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9,uk-UA;q=0.8",
}


def build_search_params(word: str, site_only: bool = True) -> dict[str, str]:
    """Build Google search query parameters."""
    query = f"site:{word}" if site_only else word
    return {"q": query}


def fetch_search_html(
    word: str,
    *,
    site_only: bool = True,
    timeout: int = 15,
) -> str:
    """Fetch raw Google SERP HTML for ``word`` with an explicit timeout."""
    params = build_search_params(word, site_only=site_only)
    response = requests.get(
        GOOGLE_SEARCH_URL,
        params=params,
        headers=DEFAULT_HEADERS,
        timeout=timeout,
    )
    response.raise_for_status()
    return response.text


def extract_serp_links(html: str, domain: str) -> list[str]:
    """Parse anchor tags matching ``domain`` from Google SERP HTML."""
    soup = BeautifulSoup(html, "lxml")
    href_prefix = f"https://www.{domain}/"
    pattern = re.compile(re.escape(href_prefix))
    urls: list[str] = []
    for link in soup.find_all("a", href=pattern):
        href = str(link.get("href", ""))
        cleaned = re.sub(r"&amp.+", "", href)
        cleaned = re.sub(r"&sa=.+", "", cleaned)
        cleaned = re.sub(r"^/url\?q=", "", cleaned)
        if cleaned and cleaned not in urls:
            urls.append(cleaned)
    return urls


def save_links_csv(links: Sequence[str], output_path: str | Path) -> Path:
    """Persist extracted links to a headerless UTF-8 CSV file."""
    out = Path(output_path)
    pd.DataFrame(list(links)).to_csv(out, index=False, header=False, encoding="utf-8")
    return out


def main(word: str = "facebook.com", output_path: str | Path | None = None) -> Path:
    """Fetch first-page links for ``word`` and write them to CSV."""
    html = fetch_search_html(word)
    links = extract_serp_links(html, word)
    target = Path(output_path) if output_path else Path(f"{word}_links.csv")
    return save_links_csv(links, target)


if __name__ == "__main__":
    main()
