import re


def count_headings(html: str) -> dict:
    """Count <h1>, <h2>, and <h3> tags in the given HTML string.

    The search is case‑insensitive and returns a dictionary with keys
    ``'h1'``, ``'h2'`` and ``'h3'`` mapping to the respective counts. If a
    particular heading level is not present, its count is ``0``.
    """
    counts = {"h1": 0, "h2": 0, "h3": 0}
    for level in counts:
        pattern = rf"<\s*{level}\b[^>]*>"
        counts[level] = len(re.findall(pattern, html, flags=re.IGNORECASE))
    return counts
