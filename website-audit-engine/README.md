# Website Audit Engine — 15-Minute Structural Audit

Paste a website URL → get a full audit of what's slowing it down, what to fix
for SEO and AI-search visibility (AEO/GEO), what's hurting retention, and
what to change in the site structure — as a scorecard + Top-10 action plan.

## How to use (the manual)

- **Trigger it:** just paste a website URL in chat (e.g. `https://brand.com`).
  That alone runs the audit. You can also type `/website-audit https://brand.com`.
- **Add focus (optional):** `https://brand.com — focus on speed` or
  `— it's a competitor, compare positioning`. The full scorecard still comes;
  your focus area gets the depth.
- **Wait ~15 min:** the audit fetches the homepage, a collection page, a
  product page, a blog page, robots.txt, sitemap.xml, and runs Google
  PageSpeed (mobile + desktop). Real data only — nothing is guessed.
- **Read the report top-down:**
  - **TL;DR** — the 3 things that matter most.
  - **Scorecard** — 7 areas scored /10 so you can track progress over time.
  - **Ranked findings** — each one: problem → evidence → fix → expected gain.
  - **Top-10 Action Plan** — a table you can hand to a developer/VA as-is,
    sorted quick-wins-first with the metric each fix moves.
  - **Couldn't verify** — anything the tools couldn't reach (honesty section).
- **Act on it:** reply "do the quick wins" for implementation guidance, or
  "deep-dive speed/SEO/AEO/conversion" to expand one area.
- **Re-audit after fixing:** paste the same URL again in 2–4 weeks and
  compare scorecards — that's your progress tracker.

## What the audit covers

- **Speed** — PageSpeed scores, LCP/CLS/INP, heavy images, third-party
  scripts, fonts, render-blocking code → the ranked "what's slowing it down" list.
- **On-page SEO** — titles, metas, H1s, schema markup, alt text, internal links.
- **Technical SEO** — robots.txt, sitemap, canonicals, URL quality, HTTPS.
- **AEO / GEO (AI visibility)** — whether ChatGPT/Perplexity/AI Overviews can
  find, understand, and cite the site: direct-answer content, FAQ schema,
  entity clarity, AI-crawler access.
- **Retention & conversion UX** — homepage/collection/product judged against
  their one job each; trust signals, shipping visibility, mobile UX, capture.
- **Structure** — click depth, breadcrumbs, nav, footer, duplicate URLs.

## Files

| File | What it is |
|------|-----------|
| `01-workflow.md` | The timed 6-phase workflow (minute-by-minute) |
| `02-checklists.md` | Pass/fail checklists + the 1–10 scoring rubric |
| `03-report-template.md` | The exact report structure every audit follows |
| `.claude/skills/website-audit/SKILL.md` | The skill that triggers on any URL |

## Quality guarantees built in

- Every finding must carry **evidence** (a measured number or a quoted
  element from the actual page) — no evidence, no finding.
- Failed checks are reported as "Couldn't verify", never papered over.
- Generic filler advice is banned; every action names the exact change and
  exact location.
- Max 10 items in the action plan — prioritized, not a dump.
