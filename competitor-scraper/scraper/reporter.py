"""Write the market report as JSON (machine-readable) and Markdown (human-readable)."""
from __future__ import annotations

import json
from pathlib import Path

from .models import MarketReport


def _fmt_price(value, currency: str) -> str:
    if value is None:
        return "—"
    symbol = {"INR": "₹", "USD": "$", "EUR": "€", "GBP": "£"}.get(currency, currency + " " if currency else "")
    return f"{symbol}{value:,.0f}" if value == int(value) else f"{symbol}{value:,.2f}"


def write_json(report: MarketReport, path: Path) -> Path:
    path.write_text(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
    return path


def write_markdown(report: MarketReport, path: Path) -> Path:
    lines: list[str] = []
    lines.append(f"# Competitor Report — {report.site}")
    lines.append("")
    lines.append(f"- **Source:** {report.source_url}")
    lines.append(f"- **Scraped at:** {report.scraped_at}")
    lines.append(f"- **Competitors found:** {len(report.competitors)}")
    total_products = sum(len(c.products) for c in report.competitors)
    lines.append(f"- **Products captured:** {total_products}")
    for note in report.notes:
        lines.append(f"- **Note:** {note}")
    lines.append("")

    # ---- overview table ----
    lines.append("## Competitor overview")
    lines.append("")
    lines.append("| Competitor | Listings | Avg rating | Total reviews | Price range | Best sellers |")
    lines.append("|---|---|---|---|---|---|")
    for comp in report.competitors:
        currency = next((p.currency for p in comp.products if p.currency), "")
        price_range = "—"
        if comp.min_price is not None:
            price_range = _fmt_price(comp.min_price, currency)
            if comp.max_price is not None and comp.max_price != comp.min_price:
                price_range += f" – {_fmt_price(comp.max_price, currency)}"
        lines.append(
            f"| {comp.name} | {len(comp.products)} | "
            f"{comp.avg_rating if comp.avg_rating is not None else '—'} | "
            f"{comp.total_reviews or '—'} | {price_range} | {comp.best_seller_count or '—'} |")
    lines.append("")

    # ---- best sellers across the market ----
    best_sellers = [p for c in report.competitors for p in c.products if p.is_best_seller]
    if best_sellers:
        lines.append("## Best sellers on this page")
        lines.append("")
        for p in best_sellers:
            lines.append(f"- **{p.title}** ({p.brand}) — {_fmt_price(p.price, p.currency)}"
                         + (f", {p.rating}/5" if p.rating else ""))
        lines.append("")

    # ---- per-competitor detail ----
    for comp in report.competitors:
        lines.append(f"## {comp.name}")
        lines.append("")

        lines.append("### Products")
        lines.append("")
        lines.append("| Product | Price | Rating | Reviews | Badges |")
        lines.append("|---|---|---|---|---|")
        for p in comp.products:
            title = p.title if len(p.title) <= 80 else p.title[:77] + "..."
            title_cell = f"[{title}]({p.url})" if p.url else title
            lines.append(
                f"| {title_cell} | {_fmt_price(p.price, p.currency)} | "
                f"{p.rating if p.rating is not None else '—'} | "
                f"{p.review_count if p.review_count is not None else '—'} | "
                f"{', '.join(p.badges) or '—'} |")
        lines.append("")

        if comp.strengths:
            lines.append("### Strong points")
            lines.append("")
            lines.extend(f"- {s}" for s in comp.strengths)
            lines.append("")
        if comp.weaknesses:
            lines.append("### Weaknesses")
            lines.append("")
            lines.extend(f"- {w}" for w in comp.weaknesses)
            lines.append("")

        sample_reviews = [(p, r) for p in comp.products for r in p.reviews][:5]
        if sample_reviews:
            lines.append("### Sample reviews")
            lines.append("")
            for product, review in sample_reviews:
                stars = f"{review.rating}/5 — " if review.rating is not None else ""
                text = review.text if len(review.text) <= 220 else review.text[:217] + "..."
                lines.append(f"- {stars}\"{text}\"")
            lines.append("")

    path.write_text("\n".join(lines))
    return path
