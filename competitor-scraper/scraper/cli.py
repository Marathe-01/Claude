"""Command-line entry point.

Usage:
    python run.py "<url>" [--max-products 20] [--max-reviews 10] [--render] ...
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from .adapters import get_adapter
from .analyzer import analyze, group_by_brand
from .fetcher import BlockedError, Fetcher
from .models import MarketReport
from .reporter import write_json, write_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="competitor-scraper",
        description="Scrape a marketplace page (Amazon, Flipkart, or any site) "
                    "and produce a competitor analysis report.")
    parser.add_argument("url", help="Search/category/product page URL to analyze")
    parser.add_argument("--max-products", type=int, default=20,
                        help="Max products to capture (default: 20)")
    parser.add_argument("--max-reviews", type=int, default=10,
                        help="Max reviews per product (default: 10)")
    parser.add_argument("--delay", type=float, default=3.0,
                        help="Seconds between requests (default: 3.0; keep it polite)")
    parser.add_argument("--output-dir", default="output",
                        help="Directory for reports (default: ./output)")
    parser.add_argument("--render", action="store_true",
                        help="Render pages with a headless browser (needs playwright; "
                             "use for JavaScript-heavy sites)")
    parser.add_argument("--ignore-robots", action="store_true",
                        help="Skip robots.txt check (only for pages you have permission to scrape)")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if not urlparse(args.url).scheme:
        args.url = "https://" + args.url

    fetcher = Fetcher(delay=args.delay, respect_robots=not args.ignore_robots,
                      render=args.render)
    adapter = get_adapter(args.url)
    site = urlparse(args.url).netloc
    print(f"[*] Site: {site}  (adapter: {adapter.name})")
    print(f"[*] Scraping up to {args.max_products} products, "
          f"{args.max_reviews} reviews each ...")

    notes: list[str] = []
    try:
        products = adapter.scrape(args.url, fetcher,
                                  max_products=args.max_products,
                                  max_reviews=args.max_reviews)
    except BlockedError as exc:
        print(f"[!] Blocked: {exc}", file=sys.stderr)
        print("[!] Try again later, lower --delay traffic (raise the value), "
              "use --render, or switch to the site's official API.", file=sys.stderr)
        return 2

    if not products:
        print("[!] No products found on this page. If the site is JavaScript-heavy, "
              "retry with --render.", file=sys.stderr)
        return 1

    print(f"[*] Captured {len(products)} products. Analyzing ...")
    competitors = analyze(group_by_brand(products))

    report = MarketReport(
        source_url=args.url,
        site=site,
        scraped_at=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        competitors=competitors,
        notes=notes,
    )

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    slug = site.replace(".", "-")
    json_path = write_json(report, out_dir / f"report-{slug}-{stamp}.json")
    md_path = write_markdown(report, out_dir / f"report-{slug}-{stamp}.md")

    print(f"[+] {len(competitors)} competitors identified: "
          + ", ".join(c.name for c in competitors[:8])
          + (" ..." if len(competitors) > 8 else ""))
    print(f"[+] JSON report:     {json_path}")
    print(f"[+] Markdown report: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
