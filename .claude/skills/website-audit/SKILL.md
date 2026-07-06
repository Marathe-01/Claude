---
name: website-audit
description: Run a structured 15-minute audit of any website the user shares — speed, SEO, AEO/AI-visibility, retention/UX, and site structure — and deliver a scorecard plus a prioritized Top-10 action plan. Use whenever the user shares a website URL, or asks to audit/analyze/review a website, or asks why a site is slow or not ranking.
---

# 15-Minute Website Audit

The user shared a website (or asked for an audit). Run the full workflow —
do not freestyle it. Read these files from the repo root first:

1. `website-audit-engine/01-workflow.md` — the timed 6-phase workflow (follow phase by phase)
2. `website-audit-engine/02-checklists.md` — pass/fail checks + scoring rubric
3. `website-audit-engine/03-report-template.md` — the exact output format

## Execution rules

1. **Fetch real data.** Use WebFetch/curl on the homepage, one collection
   page, one product page, one blog page (if any), plus `/robots.txt` and
   `/sitemap.xml`. Run the keyless PageSpeed Insights API (mobile + desktop)
   for speed metrics.
2. **Evidence or it doesn't exist.** Every finding needs a measured value or
   a quoted element from the actual fetch. If a tool fails, retry once, then
   record it under "Couldn't verify". Never invent scores, load times,
   rankings, or traffic numbers.
3. **Rank, don't dump.** Findings are ordered by impact. The Top-10 action
   plan is sorted quick-wins-first (High impact + Low effort).
4. **Be platform-aware.** Detect the platform in Phase 0 and only recommend
   fixes that are realistic on it (theme setting vs. app vs. code change).
5. **No filler.** Ban generic advice ("improve content quality"). Every
   action must name the exact change and exact location.
6. **Stay in the timebox.** 4 pages max, one PSI run per strategy. Depth
   comes from the checklists, not from crawling 50 pages.
7. If the user shares a URL with extra context ("focus on speed", "it's a
   competitor"), honor the focus but still deliver the full scorecard.

## Output

Exactly the structure in `03-report-template.md`:
TL;DR (3 bullets) → Scorecard table → ranked findings by area →
Top-10 Action Plan table → "Couldn't verify" list.

End with one line offering the two natural next steps: (a) implement the
quick wins now, or (b) deep-dive one area (speed / SEO / AEO / conversion).
