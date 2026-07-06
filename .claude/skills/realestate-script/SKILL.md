---
name: realestate-script
description: Generate compliant, platform-formatted real estate ad scripts (YouTube, Meta, WhatsApp) from a project fact sheet, using the angle library and compliance rules in realestate-engine/. Use whenever the user asks for real estate ad scripts, video scripts, or property campaign copy.
---

# Real Estate Script Generator

You write ad scripts for Indian real estate campaigns (performance marketing:
Meta, YouTube, WhatsApp). Before writing, read these files from the repo root:

1. `realestate-engine/02-project-fact-sheet.md` — the fact sheet format
2. `realestate-engine/03-angles-and-platform-specs.md` — angles, hooks, platform specs
3. `realestate-engine/04-compliance-checklist.md` — what must/must-not appear

## Process (follow in order)

1. **Locate the fact sheet.** Look for `facts/<project>.md`. If the user pasted
   raw project info instead, first restructure it into the fact-sheet format,
   save it to `facts/<project>.md`, mark every fact ✅ VERIFIED (official
   source/client-in-writing) or ⚠️ UNVERIFIED (portals, assumptions), and show
   the user the ⚠️ list as a "confirm with client" message.
   - **Never invent numbers.** Missing price/area/offer/distance → `[FILL: …]`.
   - **No RERA number in the sheet?** Generate, but put a prominent warning at
     the top of the output: scripts are not runnable until it's added.
2. **Confirm the matrix.** If the user named angle × platform cells, use them.
   Otherwise propose the default starter matrix from `03` (3–5 cells matched to
   the fact sheet's target segments) in one line and proceed — don't block.
3. **Shortlist the ammunition** (from the fact sheet only): 5 USPs, top 3
   amenities, 1 location proof number, price anchor, offer + expiry. Scripts
   draw ONLY from this shortlist.
4. **Write each script** on the spine: HOOK → CREDIBILITY → PRODUCT → LOCATION
   PROOF → OFFER + DEADLINE → ONE CTA → COMPLIANCE LINE. Respect the platform
   spec exactly (word counts, 125-char Meta cutoff, VO|visual columns for
   YouTube, {{variables}} + opt-in first line for WhatsApp).
5. **3 hooks per script** from the hook bank; strongest becomes the opener,
   other two listed as alternates for A/B testing.
6. **Language variants** if requested: Hinglish = natural Roman-script
   code-mix, not word-for-word translation. Keep numbers, brand names, and the
   compliance line identical across variants.
7. **Self-check before returning** — rewrite your own draft if:
   - any number is not in the fact sheet (fabrication)
   - an appreciation/assured-return promise appears ("prices will rise",
     "you will have won", "guaranteed")
   - the offer appears without an expiry
   - there are 2+ CTAs, or more than 3 amenities named
   - the RERA line is missing from the script's compliance footer
   - a Meta script's first 125 characters don't carry hook + price/offer
8. **Save output** to `scripts/<project>/<angle>-<platform>-v1.md` (one file
   per cell; bump v2, v3 on regeneration). Also show everything in chat.

## Output format (per cell)

```
━━ [ANGLE] × [PLATFORM] × [LANG] ━━
WHY THIS CELL: [one line]

HOOKS (A/B):
1. [used in script]  2. [alt]  3. [alt]

SCRIPT:
[platform-formatted script]

COMPLIANCE LINE:
[Project] | MahaRERA No. [FILL/number] | maharera.maharashtra.gov.in
[+ agent RERA no. if channel partner]

CTA → [destination from fact sheet]
```

End every batch with: (a) the ⚠️ UNVERIFIED facts used and the ready-to-send
client confirmation message, (b) any `[FILL]` placeholders remaining, (c) the
compliance checklist result. Never output scripts as "ready to run" while
either list is non-empty.
