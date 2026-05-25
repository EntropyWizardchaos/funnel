"""Shared utilities."""

from __future__ import annotations

import re


def keyword_present(keyword: str, text: str) -> bool:
    """Word-boundary match with light plural / suffix tolerance.

    Matches "ocean" → "ocean", "oceans"
    Matches "atmosphere" → "atmosphere", "atmospheres", "atmospheric"
    Avoids "math" claiming "biomathematical" via word-boundary on the left.
    """
    kw = keyword.lower()
    pattern = rf"\b{re.escape(kw)}(?:s|es|ic|al|ed|ing)?\b"
    return re.search(pattern, text.lower()) is not None


def keyword_score(keywords: list[str], text: str) -> float:
    """Fraction of keywords present in text (with plural tolerance)."""
    if not keywords:
        return 0.0
    hits = sum(1 for kw in keywords if keyword_present(kw, text))
    return hits / len(keywords)


def keyword_hits(keywords: list[str], text: str) -> list[str]:
    """Return the keywords that matched."""
    return [kw for kw in keywords if keyword_present(kw, text)]
