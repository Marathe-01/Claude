"""Adapter interface + shared parsing helpers."""
from __future__ import annotations

import re
from abc import ABC, abstractmethod
from typing import Optional

from ..fetcher import Fetcher
from ..models import Product

PRICE_RE = re.compile(r"(₹|Rs\.?|\$|€|£|USD|INR)\s*([\d,]+(?:\.\d{1,2})?)")

CURRENCY_MAP = {"₹": "INR", "Rs": "INR", "Rs.": "INR", "INR": "INR",
                "$": "USD", "USD": "USD", "€": "EUR", "£": "GBP"}


def parse_price(text: str) -> tuple[Optional[float], str]:
    """Extract (amount, currency) from a string like '₹1,299' or '$24.99'."""
    if not text:
        return None, ""
    m = PRICE_RE.search(text)
    if not m:
        return None, ""
    symbol, amount = m.group(1), m.group(2)
    try:
        value = float(amount.replace(",", ""))
    except ValueError:
        return None, ""
    return value, CURRENCY_MAP.get(symbol, symbol)


def parse_rating(text: str) -> Optional[float]:
    """Extract a rating out of strings like '4.3 out of 5 stars' or '4.3'."""
    if not text:
        return None
    m = re.search(r"(\d\.\d|\d)(?:\s*out of\s*5)?", text)
    if not m:
        return None
    try:
        value = float(m.group(1))
    except ValueError:
        return None
    return value if 0 <= value <= 5 else None


def parse_int(text: str) -> Optional[int]:
    if not text:
        return None
    digits = re.sub(r"[^\d]", "", text)
    return int(digits) if digits else None


def guess_brand(title: str) -> str:
    """Fallback: treat the first word of the product title as the brand."""
    words = title.strip().split()
    return words[0].strip("()[],") if words else "Unknown"


class SiteAdapter(ABC):
    """One adapter per marketplace. Returns raw products; grouping into
    competitors and strength/weakness analysis happens downstream."""

    name = "base"

    @classmethod
    @abstractmethod
    def matches(cls, url: str) -> bool:
        """Whether this adapter should handle the given URL."""

    @abstractmethod
    def scrape(self, url: str, fetcher: Fetcher,
               max_products: int, max_reviews: int) -> list[Product]:
        """Scrape products (with reviews when reachable) from the URL."""
