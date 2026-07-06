# Competitor Scraper — Amazon, Flipkart & Any Website

Give it any marketplace link (a search page, a category page, or a product page) and it produces a full competitor report: who the competitors are, all their products, best sellers, reviews, and each competitor's strong points and weaknesses — as both Markdown (readable) and JSON (machine-usable).

---

## How to use it — step-by-step manual

### 1. One-time setup

- **Install Python 3.10+** (check with `python3 --version`)
- **Install dependencies:**
  - `cd competitor-scraper`
  - `pip install -r requirements.txt`
- **(Optional) For JavaScript-heavy sites** that show nothing without a browser:
  - `pip install playwright`
  - `playwright install chromium`

### 2. Run it on any link

- **Basic run** — paste any marketplace URL in quotes:
  - `python run.py "https://www.amazon.in/s?k=wireless+earbuds"`
- **Flipkart:**
  - `python run.py "https://www.flipkart.com/search?q=wireless+earbuds"`
- **Any other shopping site** (Shopify stores, D2C brands, niche marketplaces):
  - `python run.py "https://someshop.com/collections/earbuds"`
- **A single competitor's product page** (deep-dive on one product + its reviews):
  - `python run.py "https://www.amazon.in/dp/B0XXXXXXX"`

### 3. Choose what kind of page to feed it

- **Search results page** → best for a full competitor landscape (who's ranking for your keyword)
- **Category / collection page** → best for mapping one niche end-to-end
- **Product page** → best for a deep-dive on one competitor product (pulls its reviews)

### 4. Useful options

- `--max-products 30` → capture more products per run (default 20)
- `--max-reviews 15` → pull more reviews per product (default 10)
- `--delay 5` → wait longer between requests (default 3s; raise this if you get blocked)
- `--render` → use a real headless browser for sites that need JavaScript
- `--output-dir reports` → change where reports are saved (default `./output`)

### 5. Read the output

Every run writes two timestamped files into `output/`:

- **`report-<site>-<timestamp>.md`** — the human-readable report, containing:
  - **Competitor overview table** — every brand found, with listings count, average rating, total reviews, price range, best-seller badges
  - **Best sellers section** — every product carrying a best-seller badge on the page
  - **Per-competitor sections**, each with:
    - Products table (title, price, rating, review count, badges — titles link back to the live listing)
    - **Strong points** — e.g. "Excellent average rating (4.5/5)", "Price advantage vs market median", "Customers praise product quality"
    - **Weaknesses** — e.g. "Premium-priced vs market", "Customers complain about delivery & packaging", "Thin review base"
    - Sample customer reviews with star ratings
- **`report-<site>-<timestamp>.json`** — identical data as structured JSON, for feeding into a spreadsheet, dashboard, or another tool

### 6. How strengths & weaknesses are decided

- **Quantitative signals:**
  - Average rating across the brand's listings (≥4.3 = strength, <3.5 = weakness)
  - Total review volume (social proof strength / thin-review weakness)
  - Price position vs the **market median on that page** (20%+ below = price advantage; 30%+ above = price-vulnerable)
  - Best-seller badge count and shelf presence (number of listings on the page)
- **Qualitative signals from review text**, grouped into themes:
  - Product quality · value for money · delivery & packaging · ease of use · performance · look & design · size & fit · customer service
  - Positive reviews (≥4★) mentioning a theme → strong point; negative reviews (≤2★) or complaint words → weakness

### 7. Recommended workflow for competitor research

- **Weekly landscape scan:** run your top 3–5 keywords as search URLs, compare the overview tables week over week
- **New-entrant watch:** a brand appearing in the overview table that wasn't there last week is a new competitor
- **Pricing decisions:** use the price-range column + "price advantage / premium-priced" flags to position your own pricing
- **Product improvement:** read competitors' weakness themes — their complaint patterns (quality, battery, sizing, delivery) are your differentiation opportunities
- **Listing copy:** competitors' strength themes tell you what customers in this niche care about — address those in your own bullets/A+ content

### 8. If something goes wrong

- **"Blocked" error / HTTP 403/429/503** → the site is bot-blocking. Wait a while, raise `--delay`, try `--render`, or run at lower frequency
- **"No products found"** → the page is JavaScript-rendered; retry with `--render`
- **robots.txt disallows** → the tool refuses by design; use the site's official API or a licensed data provider for that page
- **Weird brand grouping** → brand is guessed from the first word of the title when the site doesn't declare one; edit the JSON or the adapter for that site

### 9. Extending to a new marketplace

- The generic adapter already handles most sites via schema.org JSON-LD / Open Graph / heuristics — try it first
- For a site needing custom parsing: copy `scraper/adapters/flipkart.py`, adjust `matches()` and the selectors, and register it in `scraper/adapters/__init__.py` **above** `GenericAdapter`

### 10. Verify the install (offline test, no network needed)

- `python3 tests/test_pipeline.py` → should print `ok` lines and write a sample report to `tests/out/report.md`

---

## Important limits & fair-use notes

- **Amazon and Flipkart actively block scrapers.** This tool is deliberately low-volume (throttled, respects robots.txt by default) and is meant for small, occasional research runs — not bulk harvesting. For production-scale data use the [Amazon Product Advertising API](https://webservices.amazon.com/paapi5/documentation/), Flipkart's affiliate API, or a licensed data provider (Keepa, Jungle Scout, DataForSeo, etc.).
- Marketplace markup changes frequently; if a site's adapter starts returning empty fields, its CSS selectors likely need a refresh.
- Review scraping only captures reviews present on the fetched page (typically the top ~8–10); it does not paginate through thousands of reviews.
- Check the terms of service of any site you scrape, and only scrape publicly visible data.

## Project layout

```
competitor-scraper/
├── run.py                     # entry point
├── requirements.txt
├── scraper/
│   ├── cli.py                 # argument parsing + orchestration
│   ├── fetcher.py             # polite HTTP (throttle, retries, robots.txt, block detection)
│   ├── models.py              # Product / Review / Competitor / MarketReport
│   ├── analyzer.py            # groups by brand, computes strengths & weaknesses
│   ├── reporter.py            # writes Markdown + JSON reports
│   └── adapters/
│       ├── amazon.py          # amazon.* search + product pages
│       ├── flipkart.py        # flipkart.com search + product pages
│       └── generic.py         # any other site (JSON-LD / Open Graph / heuristics)
└── tests/
    ├── fixtures/              # offline HTML samples
    └── test_pipeline.py       # end-to-end smoke test (no network)
```
