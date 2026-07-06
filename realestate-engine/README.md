# Real Estate Script Engine — Working Manual

A system for turning any real estate project into shoot-ready, compliant ad
scripts (YouTube / Meta / WhatsApp) in **15 minutes** — analyse → list the
details → generate the scripts.

Built from the Krisala X Hiranandani (North Hinjewadi) session. That run
produced 18 scripts but had 18 process holes; this engine closes them
(see `01-gap-analysis.md`).

---

## What's in the box

| File | What it is | When you touch it |
|---|---|---|
| `01-gap-analysis.md` | What the Krisala run got wrong + the fix for each | Read once |
| `02-project-fact-sheet.md` | The analyse-and-list-details template | **Fill once per project** |
| `03-angles-and-platform-specs.md` | 10 angles, hook bank, platform format rules | Reference |
| `04-compliance-checklist.md` | RERA/ASCI/claims audit | Every batch, 2 min |
| `.claude/skills/realestate-script/SKILL.md` | The generator Claude runs | Never (automatic) |
| `facts/<project>.md` | Your filled fact sheets | One per project, reuse forever |
| `scripts/<project>/` | Generated scripts as files | Output lands here |

## What you need per batch

- A **filled fact sheet** (or 10 minutes to fill one — first time per project only)
- The **RERA number** — no RERA no. = no ads, full stop
- The **current offer + expiry date** in writing from the client
- Which **3–5 matrix cells** (angle × platform) this week's campaign needs

---

## ⏱ The 15-Minute Workflow

### Minutes 0–5 — ANALYSE (research + verify)
*Skip to minute 5 if the project's fact sheet already exists — that's the payoff.*

1. Open `02-project-fact-sheet.md`, copy the template to `facts/<project>.md`.
2. Pull facts in this order: **official site/brochure → MahaRERA portal →
   client's message**. Portals (99acres etc.) only to cross-check, flagged ⚠️.
3. If the official site is down (Krisala's 403), message the client for the
   brochure — do NOT let portal numbers become ad claims silently.
4. Mark every line ✅ VERIFIED or ⚠️ UNVERIFIED. Send the client one message
   listing all ⚠️ items for confirmation.

### Minutes 5–7 — LIST THE DETAILS (selection, not collection)
5. From the fact sheet, shortlist: **5 USPs, top 3 amenities, 1 location proof
   number, the offer + expiry, the price anchor.** This shortlist is what the
   scripts are allowed to use — everything else stays in the fact sheet.
6. Pick this week's matrix: 3–5 angle × platform cells from
   `03-angles-and-platform-specs.md` (default starter matrix is in that file).
   Not 18 scripts — 3–5 that will actually run this week.

### Minutes 7–12 — CREATE THE SCRIPTS
7. In Claude Code, in this repo:

   ```
   /realestate-script  facts/<project>.md — cells: price-hook×meta,
   urgency×meta, family×youtube-60, prestige×whatsapp — languages: EN + Hinglish
   ```

   (Or paste the fact sheet and name the cells in plain words.)
8. You get, per cell: 3 hooks, the full script in platform format (VO/visual
   columns for YouTube, primary/headline/description blocks for Meta, template
   variables for WhatsApp), the compliance line, saved to
   `scripts/<project>/<angle>-<platform>-v1.md`.

### Minutes 12–14 — COMPLIANCE PASS
9. Run `04-compliance-checklist.md` on the batch. Non-negotiables: RERA line
   present, no appreciation promises, offer expiry stated, every number traces
   to a ✅ fact, zero `[FILL]` placeholders left.

### Minutes 14–15 — SHIP
10. Read each hook out loud — would it stop YOU mid-scroll? Reorder if not.
11. Hand off: scripts folder to the editor/media buyer, ⚠️-confirmation
    message to the client, CTA/UTM per the fact sheet.

---

## After launch (the feedback loop the old run never had)

Track weekly in a simple sheet: **script → angle → platform → hook used →
spend → leads → CPL → site visits.** After 2–3 weeks you'll know which
angle × platform cell prints leads for this project — generate variants of
the winner, kill the losers. Script #19 should never be as blind as script #1.

When the offer changes (it will), update ONE line in the fact sheet and
regenerate — that's why scripts quote the fact sheet instead of hardcoding.

## FAQ

**"The client only sent a one-liner and a URL."** That's what happened with
Krisala. Fill what you can, flag everything ⚠️, and send the confirmation
message *before* generating — 2 minutes of asking beats 18 non-compliant scripts.

**"I need all 10 angles."** You don't. You need the 3 that match this week's
audience and budget. Generate more only when the tracker says an angle is dead.

**"No RERA number yet (pre-launch)?"** Ads say "RERA registration applied for"
only if that's factually true and the client confirms in writing — and no price
or possession claims until registered. When in doubt, wait for the number.

**"Scripts sound samey across projects."** Feed better specifics: one real
carpet-area number, one named employer nearby, one true scarcity fact beats
ten adjectives. The fact sheet quality caps the script quality.
