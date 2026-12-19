"""Offline unit tests for google_first_page_links."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

import google_first_page_links as serp

SAMPLE_SERP_HTML = """
<html>
  <body>
    <a href="/url?q=https://www.facebook.com/python/&amp;sa=U&amp;ved=2ahUKEwi">Python</a>
    <a href="/url?q=https://www.facebook.com/Meta/&sa=U">Meta</a>
    <a href="https://www.example.com/other">Other</a>
  </body>
</html>
"""


def test_build_search_params() -> None:
    assert serp.build_search_params("facebook.com", site_only=True) == {
        "q": "site:facebook.com"
    }
    assert serp.build_search_params("python", site_only=False) == {"q": "python"}


def test_extract_serp_links_cleans_google_redirect() -> None:
    links = serp.extract_serp_links(SAMPLE_SERP_HTML, "facebook.com")
    assert links == [
        "https://www.facebook.com/python/",
        "https://www.facebook.com/Meta/",
    ]


def test_save_links_csv_and_main_mocked(tmp_path: Path) -> None:
    mock_resp = MagicMock()
    mock_resp.text = SAMPLE_SERP_HTML
    mock_resp.raise_for_status.return_value = None

    out_csv = tmp_path / "links.csv"
    with patch("requests.get", return_value=mock_resp):
        result_path = serp.main(word="facebook.com", output_path=out_csv)

    assert result_path == out_csv
    content = out_csv.read_text(encoding="utf-8").strip().splitlines()
    assert content == [
        "https://www.facebook.com/python/",
        "https://www.facebook.com/Meta/",
    ]
