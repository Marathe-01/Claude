# The 15-Minute Website Audit Workflow

Time-boxed, phase-by-phase. Every phase produces findings with **evidence**
(a URL + a measured value or a quote from the page). No evidence = the finding
is dropped. Never invent scores, load times, or traffic numbers.

**Hard rules (apply to every phase):**
- Fetch and look at the real pages. Never audit from memory or assumptions.
- If a check can't be run (page blocked, API down), write "Couldn't verify" —
  never fill the gap with a guess.
- Every problem must come with: what it is → why it hurts → the exact fix.
- Findings are ranked by impact, not listed in the order they were found.

---

## Phase 0 — Intake & Recon (minute 0–1)

- Take the URL the user shared. Fetch the homepage.
- Detect the platform: Shopify (`cdn.shopify.com`, `/collections/`), WordPress
  (`wp-content`), Webflow, Wix, Framer, Next.js, custom. This decides which
  fixes are realistic (e.g., Shopify apps vs. code changes).
- Pick the audit set (4 pages max):
  1. Homepage
  2. One collection/category page (from the main nav)
  3. One product/service page (a best-seller if identifiable, else the first)
  4. Blog/content page if one exists (for the AEO phase)
- Fetch `/robots.txt` and `/sitemap.xml` in the same pass — needed in Phase 2.

## Phase 1 — Speed: what is slowing the site down (minute 1–4)

- Run PageSpeed Insights (keyless API) for the homepage, **mobile first**:
  `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<URL>&strategy=mobile`
  then `&strategy=desktop`. If time allows, also run the product page (mobile).
- Record from the response: Performance score, **LCP, CLS, INP/TBT**, and the
  top items under `lighthouseResult.audits` opportunities (render-blocking
  resources, unused JS/CSS, image savings, server response time).
- From the fetched HTML, count and flag:
  - Number of `<script>` tags and third-party domains (apps, pixels, chat
    widgets, popups) — each third-party script is a suspect.
  - Images: missing `loading="lazy"`, no width/height (causes CLS), formats
    (PNG/JPG where WebP/AVIF should be), obviously oversized hero images.
  - Fonts: number of font files/families, missing `font-display: swap`.
  - Render-blocking CSS/JS in `<head>`.
- Output of this phase: a ranked "what's slowing it down" list with the
  measured cost of each item (e.g., "hero image 2.4 MB → est. 1.8 s of LCP").
- If the PSI API fails twice, say so and fall back to HTML-level evidence only
  (page weight, script count, image sizes). Do NOT quote made-up scores.

## Phase 2 — SEO: on-page & technical (minute 4–7)

For **each of the 4 pages**, check:
- `<title>`: present, unique, ≤60 chars, contains the primary keyword,
  front-loaded.
- Meta description: present, unique, ≤155 chars, has a reason to click.
- Exactly **one H1**; heading hierarchy is logical (H1→H2→H3, no skips).
- Canonical tag present and self-referencing (or correctly pointed).
- Structured data (`application/ld+json`): Organization/WebSite on homepage,
  Product + Offer + AggregateRating on product pages, BreadcrumbList,
  ItemList on collections, Article/FAQPage on blog.
- Image `alt` text: sample 10 images, report the % missing/generic.
- Internal linking: does the page link to related products/collections/posts
  with descriptive anchor text (not "click here")?
- Open Graph + Twitter card tags (affects CTR from shares).

Site-wide (from Phase 0 fetches):
- `robots.txt`: not blocking important paths; sitemap declared.
- `sitemap.xml`: exists, reachable, no obvious junk (tag pages, params).
- URL quality: lowercase, hyphenated, short, keyword-bearing; no `?id=123`
  or deep `/collections/all/products/x?variant=...` duplication.
- HTTPS everywhere; www/non-www and trailing-slash consistency (spot-check
  one redirect).

## Phase 3 — AEO / GEO: getting cited by AI answer engines (minute 7–9)

(This is the "AGO" goal: being the answer ChatGPT, Perplexity, and Google AI
Overviews pull from.)
- Does content give **direct answers**? Look for: question-formatted H2s,
  a 40–60 word direct answer immediately under each question heading,
  FAQ blocks on product pages.
- `FAQPage` / `HowTo` / `Product` schema present where the content exists.
- Entity clarity: does the homepage state in plain text **who this brand is,
  what it sells, and for whom** in the first screenful? (AI engines summarize;
  vague hero copy = misrepresented brand.)
- Is there original, specific info an AI would cite — specs, comparisons,
  numbers, tables — or only generic marketing copy?
- Check `/llms.txt` (nice-to-have; note if absent, don't overweight it).
- `robots.txt` isn't blocking GPTBot/PerplexityBot/Google-Extended *if the
  brand wants AI visibility* — flag either way as a decision for the owner.

## Phase 4 — Retention & conversion UX (minute 9–12)

Judge each page against its one job. Evidence = quote the actual copy/element.

**Homepage — job: route the visitor in 5 seconds**
- Above the fold: a clear value proposition (what + for whom + why you),
  one primary CTA, and trust signals (reviews count, press, guarantees).
- Nav ≤7 items; search visible (critical for stores with many SKUs).
- No autoplaying carousels burying the message; no instant popup before the
  visitor has seen the page (flag popup timing).

**Collection page — job: help them choose fast**
- Filters/sorting exist and match the category (size, price, use-case).
- Product cards show price + rating + a differentiator; images consistent.
- Category has intro text (SEO) but not pushing products below the fold.

**Product page — job: remove every reason to hesitate**
- Above the fold: name, price, availability, rating, CTA visible without
  scrolling (on mobile viewport especially).
- Shipping cost/time and return policy visible near the CTA (the #1
  abandonment reason is surprise costs).
- Reviews present and recent; photos zoomable; size/spec info complete.
- Cross-sells / "pairs with" for AOV and session depth.

**Site-wide retention**
- Mobile: tap targets, sticky add-to-cart, readable font sizes.
- Speed findings from Phase 1 (slow = the biggest retention killer; connect
  the two explicitly).
- Email/WhatsApp capture with an actual incentive, not "subscribe to
  newsletter".
- Content loop: blog/guides that link into products (reason to come back).

## Phase 5 — Structure & architecture (minute 12–13)

- Draw the actual hierarchy from the nav + sitemap:
  Home → Collections → Products (should be ≤3 clicks to any product).
- Breadcrumbs on product/collection pages (UX + BreadcrumbList schema).
- Orphan-page smell test: pages in the sitemap that nothing links to.
- Footer: does it carry the SEO load (top collections, policies, contact,
  about) or is it empty/bloated?
- Duplicate paths (Shopify: `/products/x` vs `/collections/y/products/x` —
  check canonical handles it).

## Phase 6 — Score, prioritize, deliver (minute 13–15)

- Fill the report template (`03-report-template.md`): TL;DR, scorecard,
  ranked findings, Top-10 action plan.
- Prioritize with **Impact × Effort**: quick wins (high impact, low effort)
  first. Tie every action to the metric it moves (LCP, CTR, conversion,
  return visits).
- The user should be able to hand the Top-10 table to a developer/VA as-is:
  each row says exactly what to change, where, and why.
