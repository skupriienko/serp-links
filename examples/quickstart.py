"""Runnable offline quickstart for serp-links."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import google_first_page_links as serp


def main() -> None:
    sample_html = """
    <html><body>
      <a href="/url?q=https://www.facebook.com/python/&sa=U">Python</a>
      <a href="/url?q=https://www.facebook.com/psf/&sa=U">PSF</a>
    </body></html>
    """
    links = serp.extract_serp_links(sample_html, "facebook.com")
    print("Extracted links:", links)


if __name__ == "__main__":
    main()
