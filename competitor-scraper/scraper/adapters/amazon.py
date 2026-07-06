"""Amazon adapter — handles search/category result pages and product pages.

Note: Amazon aggressively blocks scrapers. Expect BlockedError on repeated
use; for production volume use the Amazon Product Advertising API or a
licensed data provider. Selectors below carry fallbacks because Amazon
rotates its markup.
"""
from __future__ import annotations

from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

from ..fetcher import Fetcher
from ..models import Product, Review
from .base import SiteAdapter, guess_brand, parse_int, parse_price, parse_rating


class AmazonAdapter(SiteAdapter):
    name = "amazon"

    @classmethod
    def matches(cls, url: str) -> bool:
        host = urlparse(url).netloc.lower()
        return "amazon." in host or host.endswith("amzn.in") or host.endswith("amzn.to")

    def scrape(self, url: str, fetcher: Fetcher,
               max_products: int, max_reviews: int) -> list[Product]:
        html = fetcher.get(url)
        soup = BeautifulSoup(html, "lxml")
        if "/dp/" in url or "/gp/product/" in url:
            product = self._parse_product_page(url, soup, max_reviews)
            return [product] if product else []
        return self._parse_search_page(url, soup, fetcher, max_products, max_reviews)

    # ---- search / category pages -------------------------------------------------

    def _parse_search_page(self, base_url: str, soup: BeautifulSoup, fetcher: Fetcher,
                           max_products: int, max_reviews: int) -> list[Product]:
        cards = soup.select('div[data-component-type="s-search-result"]')
        if not cards:
            cards = soup.select("div.s-result-item[data-asin]")
        products: list[Product] = []
        for card in cards:
            if len(products) >= max_products:
                break
            title_el = card.select_one("h2 a span") or card.select_one("h2 span")
            link_el = card.select_one("h2 a") or card.select_one("a.a-link-normal")
            if not title_el:
                continue
            title = title_el.get_text(strip=True)
            href = urljoin(base_url, link_el["href"]) if link_el and link_el.get("href") else ""

            price_el = card.select_one("span.a-price span.a-offscreen")
            price, currency = parse_price(price_el.get_text() if price_el else "")

            rating_el = card.select_one("span.a-icon-alt")
            rating = parse_rating(rating_el.get_text() if rating_el else "")

            count_el = card.select_one("span.a-size-base.s-underline-text") or \
                card.select_one('a[href*="#customerReviews"] span')
            review_count = parse_int(count_el.get_text() if count_el else "")

            badges = [b.get_text(strip=True) for b in card.select("span.a-badge-text")]
            is_best = any("best seller" in b.lower() for b in badges)

            products.append(Product(
                title=title, url=href, brand=guess_brand(title),
                price=price, currency=currency, rating=rating,
                review_count=review_count, badges=badges, is_best_seller=is_best,
            ))

        # Pull reviews for the top few products only, to keep request volume polite.
        if max_reviews > 0:
            for product in products[:3]:
                if product.url:
                    try:
                        detail_html = fetcher.get(product.url)
                        detail = BeautifulSoup(detail_html, "lxml")
                        product.reviews = self._extract_reviews(detail, max_reviews)
                    except Exception:
                        continue
        return products

    # ---- product pages -----------------------------------------------------------

    def _parse_product_page(self, url: str, soup: BeautifulSoup,
                            max_reviews: int) -> Product | None:
        title_el = soup.select_one("#productTitle")
        if not title_el:
            return None
        title = title_el.get_text(strip=True)

        brand_el = soup.select_one("#bylineInfo")
        brand = brand_el.get_text(strip=True) if brand_el else guess_brand(title)
        for prefix in ("Visit the ", "Brand: "):
            if brand.startswith(prefix):
                brand = brand[len(prefix):]
        brand = brand.removesuffix(" Store").strip()

        price_el = soup.select_one("span.a-price span.a-offscreen") or \
            soup.select_one("#priceblock_ourprice")
        price, currency = parse_price(price_el.get_text() if price_el else "")

        rating_el = soup.select_one("span[data-hook='rating-out-of-text']") or \
            soup.select_one("#acrPopover span.a-icon-alt")
        rating = parse_rating(rating_el.get_text() if rating_el else "")

        count_el = soup.select_one("#acrCustomerReviewText")
        review_count = parse_int(count_el.get_text() if count_el else "")

        badges = [b.get_text(strip=True) for b in soup.select("#zeitgeistBadge_feature_div a, span.a-badge-text")]
        is_best = any("best seller" in b.lower() for b in badges)

        return Product(
            title=title, url=url, brand=brand, price=price, currency=currency,
            rating=rating, review_count=review_count, badges=badges,
            is_best_seller=is_best,
            reviews=self._extract_reviews(soup, max_reviews),
        )

    def _extract_reviews(self, soup: BeautifulSoup, max_reviews: int) -> list[Review]:
        reviews: list[Review] = []
        for block in soup.select("div[data-hook='review']")[:max_reviews]:
            rating_el = block.select_one("i[data-hook='review-star-rating'] span") or \
                block.select_one("i[data-hook='cmps-review-star-rating'] span")
            title_el = block.select_one("a[data-hook='review-title'] span:last-child") or \
                block.select_one("span[data-hook='review-title'] span")
            body_el = block.select_one("span[data-hook='review-body']")
            date_el = block.select_one("span[data-hook='review-date']")
            author_el = block.select_one("span.a-profile-name")
            reviews.append(Review(
                rating=parse_rating(rating_el.get_text() if rating_el else ""),
                title=title_el.get_text(strip=True) if title_el else "",
                text=body_el.get_text(" ", strip=True) if body_el else "",
                date=date_el.get_text(strip=True) if date_el else "",
                author=author_el.get_text(strip=True) if author_el else "",
            ))
        return reviews
