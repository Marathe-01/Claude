# Gap Analysis — What the Krisala North Hinjewadi Run Got Wrong

The Krisala X Hiranandani session produced 18 usable scripts, but the *process*
had holes that will burn you on a real campaign. Every gap below is fixed by a
specific step in the engine (noted in brackets).

---

## A. Process gaps (order of operations)

1. **Wrote before researching.** Drafting started with placeholder pricing, then
   research happened, then everything was rewritten. Wasted half the session.
   → Research FIRST, write ONCE. [Workflow steps 1–2]
2. **Primary source failed silently.** The official URL returned 403, so all
   facts (₹75.99L, Dec 2030, 105 acres, "70% green") came from third-party
   listing sites — none verified against the developer or RERA.
   → Every fact gets a source + a VERIFIED/UNVERIFIED flag. [Fact Sheet]
3. **No fact sheet artifact.** Facts lived inside the chat. Next campaign for the
   same project starts from zero again.
   → One fact sheet file per project, reused forever. [02-project-fact-sheet.md]
4. **18 scripts dumped in chat, zero saved.** No files, no naming convention, no
   versioning, nothing to hand to an editor or upload to an ads manager.
   → Scripts saved as files: `scripts/<project>/<angle>-<platform>-v1.md`.

## B. Compliance gaps (the dangerous ones)

5. **No RERA number anywhere.** MahaRERA requires the registration number and
   the MahaRERA website in every advertisement. 18/18 scripts non-compliant.
6. **Appreciation promises.** "Early buyers will have won", "sitting on
   appreciated assets", "what Hinjewadi does to prices" — ASCI/RERA treat
   assured-return and appreciation claims as violations. Investor-angle scripts
   need "historically" framing + disclaimer, or the claim goes.
7. **Unverified scarcity claims.** "Phase 1 & 2 SOLD OUT" was taken from the
   client's one-liner and third-party portals; never confirmed. If false, that's
   misleading advertising in writing, at scale.
8. **Offer with no expiry.** "Save up to ₹9 lakhs" repeated 15+ times with no
   validity date and inconsistent amounts (7.5L Ultra vs 9L Duplex vs "up to 9L"
   used loosely). Offers change weekly; scripts must carry `[OFFER + VALID TILL]`
   as a single replaceable token.
9. **No advertiser identity.** Channel partner vs developer never stated; agent
   RERA number (mandatory for channel partners in Maharashtra) absent.
10. **WhatsApp scripts ignore WhatsApp rules.** Cold-outreach tone ("Hi, wanted
    to share...") — WhatsApp Business requires opted-in users and pre-approved
    templates; unsolicited promos get numbers banned.
    → [04-compliance-checklist.md covers 5–10]

## C. Craft gaps (why the scripts underperform)

11. **No length discipline.** YouTube scripts had no duration target (30s? 60s?
    90s?), no VO/visual split, no Shorts vs in-stream distinction. Meta scripts
    ignored the 125-char visible-text cutoff and the 40-char headline. A script
    that can't be shot or uploaded as-is isn't finished.
12. **One hook per script, no variants.** Paid campaigns live on hook testing;
    each script needs 3+ alternate hooks. The LinkedIn engine already does this
    — the real estate run didn't.
13. **English only.** Pune buyer market runs on Hindi/Marathi/Hinglish for Meta
    and WhatsApp. Zero language variants produced.
14. **Missing conversion facts.** No carpet areas, no floor plans, no payment
    plan, no bank approvals, no exact distances (metro station? airport km?),
    no possession-delay objection handling for a Dec 2030 date. These are the
    questions every lead asks first.
15. **CTA/landing mismatch.** The source URL carried PPC tracking params, but no
    script specifies where its CTA points (form? call? WhatsApp?) or carries
    UTM discipline. "Click the link below" with no link defined.
16. **Personas invented after writing.** Buyer segments were reverse-engineered
    from finished scripts instead of driving which scripts got written.
    → Angle × platform matrix chosen BEFORE writing. [03, Workflow step 3]
17. **Volume over selection.** 18 scripts with heavy repetition. A campaign
    launches with 3–5; the rest is shelf inventory that goes stale when the
    offer changes. Generate what ships this week.
18. **No feedback loop.** Nothing tracks which angle/hook actually produced
    leads, so script #19 is written as blind as script #1.
    → Weekly tracking sheet. [README, "After launch"]

---

**Bottom line:** the old flow was *write → research → rewrite → dump in chat*.
The engine flow is *fact sheet → verify → pick matrix → generate → compliance
pass → ship as files*. Same 15 minutes, none of the 18 holes.
