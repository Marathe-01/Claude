"""Flipkart adapter — handles search result pages and product pages.

Flipkart rotates its CSS class names frequently, so this adapter leans on
structural heuristics (hrefs containing /p/, ₹ price patterns, star strings)
rather than exact class names wherever possible.
"""
from __future__ import annotations

import re
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

from ..fetcher import Fetcher
from ..models import Product, Review
from .base import SiteAdapter, guess_brand, parse_int, parse_price, parse_rating

RATING_TEXT_RE = re.compile(r"^\d(\.\d)?$")


class FlipkartAdapter(SiteAdapter):
    name = "flipkart"

    @classmethod
    def matches(cls, url: str) -> bool:
        return "flipkart.com" in urlparse(url).netloc.lower()

    def scrape(self, url: str, fetcher: Fetcher,
               max_products: int, max_reviews: int) -> list[Product]:
        html = fetcher.get(url)
        soup = BeautifulSoup(html, "lxml")
        if "/p/" in urlparse(url).path:
            product = self._parse_product_page(url, soup, max_reviews)
            return [product] if product else []
        return self._parse_search_page(url, soup, max_products)

    def _parse_search_page(self, base_url: str, soup: BeautifulSoup,
                           max_products: int) -> list[Product]:
        products: list[Product] = []
        seen: set[str] = set()
        for link in soup.select('a[href*="/p/"]'):
            if len(products) >= max_products:
                break
            href = urljoin(base_url, link["href"].split("?")[0])
            if href in seen:
                continue

            # The product "card" is the nearest ancestor that contains a price.
            card = link
            for _ in range(6):
                if card.parent is None:
                    break
                card = card.parent
                if "₹" in card.get_text():
                    break

            title = link.get("title") or link.get_text(" ", strip=True)
            if not title or len(title) < 4 or "₹" in title:
                # Image-only or price-only anchors; the title lives on a sibling
                # anchor for the same product which we'll hit later in the loop.
                continue
            seen.add(href)

            text = card.get_text(" ", strip=True)
            price, currency = parse_price(text)

            rating = None
            review_count = None
            for div in card.find_all("div"):
                candidate = div.get_text(strip=True)
                if RATING_TEXT_RE.match(candidate):
                    rating = parse_rating(candidate)
                    break
            m = re.search(r"([\d,]+)\s*Ratings", text)
            if m:
                review_count = parse_int(m.group(1))

            badges = []
            if "Bestseller" in text:
                badges.append("Bestseller")

            products.append(Product(
                title=title, url=href, brand=guess_brand(title),
                price=price, currency=currency or "INR", rating=rating,
                review_count=review_count, badges=badges,
                is_best_seller="Bestseller" in badges,
            ))
        return products

    def _parse_product_page(self, url: str, soup: BeautifulSoup,
                            max_reviews: int) -> Product | None:
        title_el = soup.select_one("h1") or soup.select_one("span.B_NuCI")
        if not title_el:
            return None
        title = title_el.get_text(" ", strip=True)

        page_text = soup.get_text(" ", strip=True)
        price, currency = parse_price(page_text)

        rating = None
        m = re.search(r"(\d\.\d)\s*(?:★|out of|\s*[\d,]+\s*Ratings)", page_text)
        if m:
            rating = parse_rating(m.group(1))
        review_count = None
        m = re.search(r"([\d,]+)\s*Ratings", page_text)
        if m:
            review_count = parse_int(m.group(1))

        reviews: list[Review] = []
        # Review blocks: a rating digit followed by a title and body.
        for block in soup.select("div[class*='col'] div"):
            if len(reviews) >= max_reviews:
                break
            digit = block.find("div", string=RATING_TEXT_RE)
            body = block.find("p")
            if digit and body:
                text = body.get_text(" ", strip=True)
                if len(text) > 20:
                    reviews.append(Review(rating=parse_rating(digit.get_text(strip=True)),
                                          text=text))

        return Product(
            title=title, url=url, brand=guess_brand(title),
            price=price, currency=currency or "INR", rating=rating,
            review_count=review_count, reviews=reviews,
            is_best_seller="Bestseller" in page_text[:5000],
        )
