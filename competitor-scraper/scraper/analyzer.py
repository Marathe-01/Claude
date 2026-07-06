"""Turn raw scraped products into competitor profiles.

Competitors are grouped by brand. Strengths/weaknesses come from two signals:
1. Quantitative: ratings, review volume, price position vs. market median,
   best-seller badges.
2. Qualitative: theme keywords in review text, split by review sentiment
   (>= 4 stars = positive evidence, <= 2 stars = negative evidence).
"""
from __future__ import annotations

import statistics
from collections import Counter, defaultdict

from .models import Competitor, Product

# theme -> keywords to look for in review text
REVIEW_THEMES = {
    "product quality": ["quality", "well made", "well-made", "sturdy", "durable",
                        "flimsy", "cheap material", "broke", "broken", "defective"],
    "value for money": ["value", "worth", "overpriced", "affordable", "expensive",
                        "price", "cheap"],
    "delivery & packaging": ["delivery", "shipping", "arrived", "packaging",
                             "package", "damaged in transit", "late"],
    "ease of use": ["easy to use", "easy to install", "simple", "intuitive",
                    "complicated", "confusing", "difficult", "instructions"],
    "performance": ["performance", "fast", "slow", "battery", "lag", "powerful",
                    "efficient", "stopped working"],
    "look & design": ["design", "look", "looks", "color", "colour", "stylish",
                      "beautiful", "ugly"],
    "size & fit": ["fit", "fits", "size", "sizing", "too small", "too big",
                   "too large", "comfortable"],
    "customer service": ["customer service", "support", "return", "refund",
                         "replacement", "warranty"],
}

NEGATIVE_ONLY = {"flimsy", "cheap material", "broke", "broken", "defective",
                 "overpriced", "damaged in transit", "late", "complicated",
                 "confusing", "difficult", "slow", "lag", "stopped working",
                 "ugly", "too small", "too big", "too large"}


def group_by_brand(products: list[Product]) -> list[Competitor]:
    by_brand: dict[str, list[Product]] = defaultdict(list)
    for product in products:
        brand = (product.brand or "Unknown").strip().title()
        by_brand[brand].append(product)
    competitors = [Competitor(name=brand, products=items)
                   for brand, items in by_brand.items()]
    # Biggest presence first
    competitors.sort(key=lambda c: len(c.products), reverse=True)
    return competitors


def _market_median_price(products: list[Product]) -> float | None:
    prices = [p.price for p in products if p.price]
    return statistics.median(prices) if prices else None


def _review_theme_signals(competitor: Competitor) -> tuple[Counter, Counter]:
    """Count positive vs negative theme mentions across the brand's reviews."""
    positive: Counter = Counter()
    negative: Counter = Counter()
    for product in competitor.products:
        for review in product.reviews:
            text = review.text.lower()
            if not text:
                continue
            is_negative = review.rating is not None and review.rating <= 2
            is_positive = review.rating is not None and review.rating >= 4
            for theme, keywords in REVIEW_THEMES.items():
                for keyword in keywords:
                    if keyword not in text:
                        continue
                    if keyword in NEGATIVE_ONLY or is_negative:
                        negative[theme] += 1
                    elif is_positive:
                        positive[theme] += 1
                    break  # count each theme once per review
    return positive, negative


def analyze(competitors: list[Competitor]) -> list[Competitor]:
    all_products = [p for c in competitors for p in c.products]
    market_median = _market_median_price(all_products)

    for comp in competitors:
        ratings = [p.rating for p in comp.products if p.rating]
        prices = [p.price for p in comp.products if p.price]
        comp.avg_rating = round(statistics.mean(ratings), 2) if ratings else None
        comp.total_reviews = sum(p.review_count or 0 for p in comp.products)
        comp.best_seller_count = sum(1 for p in comp.products if p.is_best_seller)
        comp.min_price = min(prices) if prices else None
        comp.max_price = max(prices) if prices else None

        strengths: list[str] = []
        weaknesses: list[str] = []

        # -- quantitative signals --
        if comp.avg_rating is not None:
            if comp.avg_rating >= 4.3:
                strengths.append(f"Excellent average rating ({comp.avg_rating}/5)")
            elif comp.avg_rating >= 4.0:
                strengths.append(f"Solid average rating ({comp.avg_rating}/5)")
            elif comp.avg_rating < 3.5:
                weaknesses.append(f"Low average rating ({comp.avg_rating}/5)")

        if comp.total_reviews >= 10000:
            strengths.append(f"Very high review volume ({comp.total_reviews:,}) — strong market trust")
        elif comp.total_reviews >= 1000:
            strengths.append(f"Established review base ({comp.total_reviews:,} reviews)")
        elif 0 < comp.total_reviews < 100:
            weaknesses.append(f"Thin review base ({comp.total_reviews}) — weak social proof")

        if comp.best_seller_count:
            strengths.append(f"Holds {comp.best_seller_count} best-seller badge(s)")

        if market_median and comp.min_price:
            if comp.min_price <= market_median * 0.8:
                strengths.append(
                    f"Price advantage: entry price {comp.min_price:,.0f} is well below "
                    f"market median {market_median:,.0f}")
            elif comp.min_price >= market_median * 1.3:
                weaknesses.append(
                    f"Premium-priced: entry price {comp.min_price:,.0f} vs market "
                    f"median {market_median:,.0f} — vulnerable on price")

        if len(comp.products) >= 5:
            strengths.append(f"Broad presence on this page ({len(comp.products)} listings)")
        elif len(comp.products) == 1:
            weaknesses.append("Single listing only — limited shelf presence here")

        # -- qualitative signals from reviews --
        positive, negative = _review_theme_signals(comp)
        for theme, count in positive.most_common(3):
            if count >= 2:
                strengths.append(f"Customers praise {theme} ({count} mentions)")
        for theme, count in negative.most_common(3):
            if count >= 2:
                weaknesses.append(f"Customers complain about {theme} ({count} mentions)")

        comp.strengths = strengths
        comp.weaknesses = weaknesses
    return competitors
