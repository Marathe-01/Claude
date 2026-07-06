# Audit Report Template

The audit's output ALWAYS follows this exact structure. Keep it skimmable:
the user should get the picture from the TL;DR + scorecard + Top-10 table
alone. Everything else is supporting detail.

---

```
# Website Audit — [domain] — [date]
Platform: [Shopify/WordPress/…] · Pages audited: [list] · Time: 15-min pass

## TL;DR (3 bullets max)
- [The single biggest thing slowing the site / costing money]
- [The single biggest SEO/AEO gap]
- [The single biggest retention/conversion gap]

## Scorecard
| Area                  | Score /10 | One-line verdict |
|-----------------------|-----------|------------------|
| Speed                 |           |                  |
| On-page SEO           |           |                  |
| Technical SEO         |           |                  |
| AEO / AI visibility   |           |                  |
| Retention & UX        |           |                  |
| Conversion elements   |           |                  |
| Structure             |           |                  |

## 1. What's slowing the website down (ranked)
For each item: **Problem → Evidence (measured) → Fix → Expected gain**
1. …
2. …

## 2. SEO fixes (ranked)
Same format. Split into: per-page fixes / site-wide fixes.

## 3. AEO / AI-visibility fixes (ranked)
Same format.

## 4. Retention & conversion fixes (ranked, by page)
Homepage: …
Collection: …
Product: …
Site-wide: …

## 5. Structure changes
Current hierarchy → recommended hierarchy (only if a change is warranted).

## Top-10 Action Plan (hand this to a developer/VA as-is)
| # | Action (exact change, exact location) | Area | Impact | Effort | Metric it moves |
|---|----------------------------------------|------|--------|--------|-----------------|
| 1 |                                        |      | High   | Low    | LCP / CTR / CR  |
…ordered: quick wins (High-impact + Low-effort) first.

## Couldn't verify
[Anything blocked/unreachable — listed honestly, with what tool failed.]
```

---

## Rules for filling it in

- Every "Evidence" cell must contain a number, a quote, or an element the
  audit actually fetched (e.g., "PSI mobile LCP 4.8 s", "title tag is
  'Home – MyStore' on all 3 pages", "hero.jpg = 2.4 MB").
- Impact/Effort are relative to THIS site and platform (a Shopify theme
  setting = Low effort; a re-platform = never recommended in a 15-min audit).
- Max 10 actions in the plan. If there are 30 findings, the other 20 live in
  sections 1–5, not in the plan.
- No filler advice ("create quality content", "improve user experience").
  If an action isn't specific enough for a developer to start today, rewrite
  it or cut it.
```
