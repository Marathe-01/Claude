# Quick-Reference Checklists

Condensed pass/fail lists used during the audit. Each ✗ becomes a finding in
the report **only with evidence attached** (measured value, quoted element,
or screenshot-level description of what the fetched HTML showed).

## A. Speed / "what's slowing it down" suspects (ranked by usual guilt)

- [ ] Hero/banner images > 300 KB or not WebP/AVIF
- [ ] LCP > 2.5 s mobile (PSI measured, not guessed)
- [ ] 15+ third-party scripts (apps, pixels, chat, popups, A/B tools)
- [ ] Render-blocking CSS/JS in `<head>`
- [ ] Images without `loading="lazy"` below the fold
- [ ] Images without width/height attributes (CLS)
- [ ] 3+ font families or fonts without `font-display: swap`
- [ ] Server response (TTFB) > 800 ms
- [ ] Unused JS/CSS flagged by PSI > 300 KB
- [ ] Autoplaying video above the fold without poster/lazy strategy
- [ ] No CDN / uncompressed responses (check `content-encoding`)

## B. On-page SEO (per page)

- [ ] Unique `<title>` ≤ 60 chars, keyword front-loaded
- [ ] Unique meta description ≤ 155 chars with a hook
- [ ] Exactly one H1; clean H2/H3 hierarchy
- [ ] Self-referencing canonical
- [ ] JSON-LD schema matching the page type
- [ ] Alt text on ≥ 90% of content images
- [ ] Descriptive internal links (3+ contextual, no "click here")
- [ ] OG + Twitter card tags
- [ ] Clean URL (short, hyphens, lowercase, keyword)

## C. Technical SEO (site-wide)

- [ ] robots.txt valid, sitemap declared, nothing important blocked
- [ ] sitemap.xml reachable and clean
- [ ] HTTPS + single canonical host (www vs non-www redirects)
- [ ] No obvious duplicate-content paths without canonicals
- [ ] 404 page exists and links back to shop/home (spot-check one bad URL)

## D. AEO / GEO (AI answer engines)

- [ ] First screenful states who/what/for-whom in plain text
- [ ] Question-format H2s with 40–60 word direct answers under them
- [ ] FAQ section on product pages + FAQPage schema
- [ ] Product schema with price, availability, rating
- [ ] Original data: specs, comparison tables, numbers (citable material)
- [ ] AI crawlers (GPTBot, PerplexityBot, Google-Extended) not blocked
      unintentionally in robots.txt
- [ ] About page that establishes the entity (brand, founder, location)
- [ ] /llms.txt (bonus, not a penalty if missing)

## E. Retention & conversion (per page type)

**Homepage**
- [ ] Value prop + primary CTA + trust signal above the fold
- [ ] Nav ≤ 7 items, search visible
- [ ] Popup delayed ≥ 10 s or exit-intent (not instant)

**Collection**
- [ ] Filters + sort relevant to the category
- [ ] Cards: price, rating, differentiator visible
- [ ] First row of products visible without scrolling (mobile)

**Product**
- [ ] Price, rating, CTA in first mobile viewport
- [ ] Shipping cost/time + returns visible near CTA
- [ ] Reviews with dates; ≥ 3 images; complete specs/size info
- [ ] Cross-sell / bundle block
- [ ] Sticky add-to-cart on mobile

**Site-wide**
- [ ] Mobile tap targets and font sizes pass
- [ ] Email/WhatsApp capture has a real incentive
- [ ] Content (blog/guides) links into products
- [ ] Cart shows shipping threshold progress ("₹X away from free shipping")

## F. Structure

- [ ] Any product reachable in ≤ 3 clicks from home
- [ ] Breadcrumbs present (visible + schema)
- [ ] Footer carries top collections + policies + contact
- [ ] No orphan pages in sitemap
- [ ] No duplicate URL paths without canonical

## Scoring rubric (used in the report scorecard)

Score each area 1–10:
- **9–10**: no meaningful issues found
- **7–8**: minor issues, no revenue impact
- **5–6**: clear issues, measurable impact, fixable in days
- **3–4**: serious issues actively costing traffic/sales
- **1–2**: broken/missing fundamentals

Areas scored: Speed · On-page SEO · Technical SEO · AEO/AI-visibility ·
Retention/UX · Conversion elements · Structure
