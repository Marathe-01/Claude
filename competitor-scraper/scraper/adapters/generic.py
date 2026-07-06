"""Generic adapter for any other e-commerce site.

Strategy (in order of reliability):
1. JSON-LD structured data (schema.org Product / ItemList / Review) — most
   modern e-commerce sites emit this for SEO.
2. Open Graph product meta tags.
3. Heuristics: product-looking links + price patterns in surrounding text.
"""
from __future__ import annotations

import json
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from ..fetcher import Fetcher
from ..models import Product, Review
from .base import SiteAdapter, guess_brand, parse_int, parse_price, parse_rating


class GenericAdapter(SiteAdapter):
    name = "generic"

    @classmethod
    def matches(cls, url: str) -> bool:
        return True  # catch-all; registered last

    def scrape(self, url: str, fetcher: Fetcher,
               max_products: int, max_reviews: int) -> list[Product]:
        html = fetcher.get(url)
        soup = BeautifulSoup(html, "lxml")

        products = self._from_json_ld(url, soup, max_products, max_reviews)
        if products:
            return products
        product = self._from_open_graph(url, soup)
        if product:
            return [product]
        return self._from_heuristics(url, soup, max_products)

    # ---- JSON-LD -----------------------------------------------------------------

    def _from_json_ld(self, base_url: str, soup: BeautifulSoup,
                      max_products: int, max_reviews: int) -> list[Product]:
        products: list[Product] = []
        for script in soup.find_all("script", type="application/ld+json"):
            try:
                data = json.loads(script.string or "")
            except (json.JSONDecodeError, TypeError):
                continue
            for node in self._walk_nodes(data):
                node_type = node.get("@type", "")
                types = node_type if isinstance(node_type, list) else [node_type]
                if "Product" in types:
                    product = self._product_from_node(base_url, node, max_reviews)
                    if product:
                        products.append(product)
                if len(products) >= max_products:
                    return products
        return products

    def _walk_nodes(self, data):
        """Yield every dict in a JSON-LD document (handles @graph, ItemList, lists)."""
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, list):
                stack.extend(node)
            elif isinstance(node, dict):
                yield node
                for key in ("@graph", "itemListElement", "item", "mainEntity"):
                    if key in node:
                        stack.append(node[key])

    def _product_from_node(self, base_url: str, node: dict,
                           max_reviews: int) -> Product | None:
        name = node.get("name") or ""
        if not name:
            return None

        brand = node.get("brand", "")
        if isinstance(brand, dict):
            brand = brand.get("name", "")
        brand = brand or guess_brand(name)

        price = None
        currency = ""
        offers = node.get("offers") or {}
        if isinstance(offers, list):
            offers = offers[0] if offers else {}
        if isinstance(offers, dict):
            raw = offers.get("price") or offers.get("lowPrice")
            try:
                price = float(str(raw).replace(",", "")) if raw is not None else None
            except ValueError:
                price = None
            currency = offers.get("priceCurrency", "")

        rating = None
        review_count = None
        agg = node.get("aggregateRating") or {}
        if isinstance(agg, dict) and agg:
            rating = parse_rating(str(agg.get("ratingValue", "")))
            review_count = parse_int(str(agg.get("reviewCount") or agg.get("ratingCount") or ""))

        reviews: list[Review] = []
        raw_reviews = node.get("review") or []
        if isinstance(raw_reviews, dict):
            raw_reviews = [raw_reviews]
        for r in raw_reviews[:max_reviews]:
            if not isinstance(r, dict):
                continue
            r_rating = r.get("reviewRating") or {}
            author = r.get("author") or {}
            reviews.append(Review(
                rating=parse_rating(str(r_rating.get("ratingValue", ""))) if isinstance(r_rating, dict) else None,
                title=r.get("name", "") or "",
                text=r.get("reviewBody", "") or r.get("description", "") or "",
                author=author.get("name", "") if isinstance(author, dict) else str(author),
                date=r.get("datePublished", "") or "",
            ))

        product_url = node.get("url") or ""
        return Product(
            title=name, url=urljoin(base_url, product_url) if product_url else base_url,
            brand=brand, price=price, currency=currency,
            rating=rating, review_count=review_count, reviews=reviews,
        )

    # ---- Open Graph --------------------------------------------------------------

    def _from_open_graph(self, url: str, soup: BeautifulSoup) -> Product | None:
        og_type = soup.find("meta", property="og:type")
        if not og_type or "product" not in (og_type.get("content") or "").lower():
            return None
        title_meta = soup.find("meta", property="og:title")
        if not title_meta or not title_meta.get("content"):
            return None
        title = title_meta["content"]
        price_meta = soup.find("meta", property="product:price:amount") or \
            soup.find("meta", property="og:price:amount")
        currency_meta = soup.find("meta", property="product:price:currency") or \
            soup.find("meta", property="og:price:currency")
        price = None
        if price_meta and price_meta.get("content"):
            try:
                price = float(price_meta["content"].replace(",", ""))
            except ValueError:
                pass
        return Product(
            title=title, url=url, brand=guess_brand(title), price=price,
            currency=currency_meta["content"] if currency_meta and currency_meta.get("content") else "",
        )

    # ---- last-resort heuristics ----------------------------------------------------

    def _from_heuristics(self, base_url: str, soup: BeautifulSoup,
                         max_products: int) -> list[Product]:
        products: list[Product] = []
        seen: set[str] = set()
        for link in soup.select('a[href*="/product"], a[href*="/products/"], a[href*="/item"], a[href*="/dp/"], a[href*="/p/"]'):
            if len(products) >= max_products:
                break
            href = urljoin(base_url, link.get("href", "").split("?")[0])
            title = link.get("title") or link.get_text(" ", strip=True)
            if not title or len(title) < 4 or href in seen:
                continue
            seen.add(href)
            card = link.parent.parent if link.parent and link.parent.parent else link
            price, currency = parse_price(card.get_text(" ", strip=True))
            products.append(Product(
                title=title[:200], url=href, brand=guess_brand(title),
                price=price, currency=currency,
            ))
        return products
