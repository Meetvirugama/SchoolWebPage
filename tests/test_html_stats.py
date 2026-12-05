import pathlib
import re

import pytest

from tools.html_stats import count_headings


def test_count_headings_empty_string():
    """An empty HTML string should yield zero counts for all heading levels."""
    assert count_headings("") == {"h1": 0, "h2": 0, "h3": 0}


def test_count_headings_mixed_case_tags():
    """Heading tags should be counted case‑insensitively."""
    html = "<H1>Title</h1><h2>Sub</H2><h3></h3>"
    expected = {"h1": 1, "h2": 1, "h3": 1}
    assert count_headings(html) == expected


def test_count_headings_real_file():
    """Counts from the actual SchoolWeb/index.html should match a regex‑based reference implementation."""
    html_path = pathlib.Path(__file__).parents[1] / "SchoolWeb" / "index.html"
    html_content = html_path.read_text(encoding="utf-8")

    # Reference calculation using the same regex logic as the implementation
    def reference_counts(text: str) -> dict:
        counts = {"h1": 0, "h2": 0, "h3": 0}
        for level in counts:
            pattern = rf"<\s*{level}\b[^>]*>"
            counts[level] = len(re.findall(pattern, text, flags=re.IGNORECASE))
        return counts

    expected = reference_counts(html_content)
    assert count_headings(html_content) == expected
