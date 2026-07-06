# Compliance & Claims Audit — Run on EVERY Script Before It Ships (2 min)

Indian real estate advertising (RERA + ASCI + platform policies). A script that
fails any MANDATORY item does not ship, no matter how good the copy is.

## MANDATORY (legal)

- [ ] **RERA number + MahaRERA website** appear in the ad (on-screen super for
      video, end of primary text for Meta, footer line for WhatsApp/landing).
      Format: `MahaRERA No. Pxxxxxxxxxx | maharera.maharashtra.gov.in`
- [ ] **Advertiser identity** clear — developer, or channel partner with agent
      RERA number.
- [ ] **No assured returns / appreciation promises.** Banned phrasings:
      "guaranteed returns", "prices will rise", "you will have won",
      "appreciated assets", "what [area] does to prices". Allowed: verified
      historical facts ("Phase 1 and 2 sold out") and demand facts ("X
      companies operate in [area]") without a future-price promise.
- [ ] **Possession date** matches the RERA-registered date if mentioned.
- [ ] **Price** stated as "onwards"/"starting", and matches the fact sheet's
      dated price list.
- [ ] **Offer has an expiry** stated or implied by a date token. No expiry in
      fact sheet → the offer line comes OUT of the script.

## CLAIMS AUDIT (truthfulness)

- [ ] Every number in the script traces to a ✅ VERIFIED line in the fact sheet.
- [ ] Scarcity claims ("sold out", "limited units", "last phase") confirmed by
      the client **in writing**.
- [ ] Distances/times are real map numbers, not vibes ("5 minutes from…" —
      checked at what traffic?). If unverified, write "minutes from" not "5
      minutes from".
- [ ] Superlatives ("most", "best", "No.1") either sourced or deleted.
- [ ] Offer amounts consistent across all scripts in the batch (the Krisala run
      mixed ₹7.5L / ₹9L / "up to 9 lakhs" loosely).

## PLATFORM POLICY

- [ ] Meta: no personal-attribute targeting language; housing ads run under the
      Special Ad Category (no age/zip discrimination implied in copy).
- [ ] WhatsApp: template-formatted, opt-in audience only, first line states why
      they're receiving it.
- [ ] YouTube: claims shown as supers match the VO (no bait-and-switch).

## HYGIENE

- [ ] Project/brand names spelled exactly as in the RERA record (is it
      "Krisala X Hiranandani" or "Hiranandani Krisala"? — check, don't guess).
- [ ] Exactly ONE CTA, and it points to the fact sheet's CTA destination with
      the campaign's UTM convention.
- [ ] Every `[FILL: …]` placeholder resolved. Grep for `[FILL` before shipping.
