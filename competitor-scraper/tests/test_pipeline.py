"""Offline smoke test: runs the full pipeline against local HTML fixtures.

Run with:  python -m tests.test_pipeline   (from competitor-scraper/)
"""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scraper.adapters import get_adapter
from scraper.adapters.amazon import AmazonAdapter
from scraper.adapters.flipkart import FlipkartAdapter
from scraper.adapters.generic import GenericAdapter
from scraper.analyzer import analyze, group_by_brand
from scraper.models import MarketReport
from scraper.reporter import write_json, write_markdown

FIXTURES = Path(__file__).parent / "fixtures"


class FakeFetcher:
    """Serves a local fixture instead of hitting the network."""

    def __init__(self, fixture: Path):
        self.fixture = fixture

    def get(self, url: str, retries: int = 3) -> str:
        return self.fixture.read_text()


def test_adapter_routing():
    assert isinstance(get_adapter("https://www.amazon.in/s?k=earbuds"), AmazonAdapter)
    assert isinstance(get_adapter("https://www.flipkart.com/search?q=earbuds"), FlipkartAdapter)
    assert isinstance(get_adapter("https://someshop.example.com/earbuds"), GenericAdapter)
    print("ok  adapter routing")


def test_generic_pipeline(tmp_dir: Path):
    adapter = GenericAdapter()
    fetcher = FakeFetcher(FIXTURES / "jsonld_listing.html")
    products = adapter.scrape("https://someshop.example.com/earbuds", fetcher,
                              max_products=20, max_reviews=10)
    assert len(products) == 4, f"expected 4 products, got {len(products)}"
    assert {p.brand for p in products} == {"SoundCore", "boAt", "Sony"}
    p3 = next(p for p in products if "Life P3" in p.title)
    assert p3.price == 3499 and p3.currency == "INR"
    assert p3.rating == 4.4 and p3.review_count == 12894
    assert len(p3.reviews) == 3

    competitors = analyze(group_by_brand(products))
    assert len(competitors) == 3
    soundcore = next(c for c in competitors if c.name == "Soundcore")
    assert soundcore.avg_rating == 4.45
    assert any("rating" in s.lower() for s in soundcore.strengths)
    boat = next(c for c in competitors if c.name == "Boat")
    assert any("quality" in w.lower() for w in boat.weaknesses), boat.weaknesses
    assert any("price advantage" in s.lower() for s in boat.strengths), boat.strengths

    report = MarketReport(
        source_url="https://someshop.example.com/earbuds",
        site="someshop.example.com",
        scraped_at=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        competitors=competitors,
    )
    json_path = write_json(report, tmp_dir / "report.json")
    md_path = write_markdown(report, tmp_dir / "report.md")
    assert json_path.exists() and md_path.exists()
    md = md_path.read_text()
    assert "Competitor overview" in md and "Soundcore" in md
    print("ok  generic adapter + analyzer + reporter")
    return md_path


if __name__ == "__main__":
    out = Path(__file__).parent / "out"
    out.mkdir(exist_ok=True)
    test_adapter_routing()
    md_path = test_generic_pipeline(out)
    print(f"\nSample markdown report written to {md_path}")
