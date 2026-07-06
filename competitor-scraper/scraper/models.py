"""Data models shared across the scraping workflow."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Optional


@dataclass
class Review:
    rating: Optional[float] = None
    title: str = ""
    text: str = ""
    author: str = ""
    date: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Product:
    title: str
    url: str = ""
    brand: str = ""
    price: Optional[float] = None
    currency: str = ""
    rating: Optional[float] = None
    review_count: Optional[int] = None
    is_best_seller: bool = False
    badges: list[str] = field(default_factory=list)
    reviews: list[Review] = field(default_factory=list)

    def to_dict(self) -> dict:
        d = asdict(self)
        return d


@dataclass
class Competitor:
    """A competitor = a brand/seller observed on the target page."""
    name: str
    products: list[Product] = field(default_factory=list)
    strengths: list[str] = field(default_factory=list)
    weaknesses: list[str] = field(default_factory=list)

    # Computed metrics (filled in by the analyzer)
    avg_rating: Optional[float] = None
    total_reviews: int = 0
    best_seller_count: int = 0
    min_price: Optional[float] = None
    max_price: Optional[float] = None

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class MarketReport:
    source_url: str
    site: str
    scraped_at: str
    competitors: list[Competitor] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)
