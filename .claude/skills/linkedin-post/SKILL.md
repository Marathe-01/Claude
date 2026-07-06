---
name: linkedin-post
description: Generate a high-converting LinkedIn post from a topic, experience, or raw brief, using the owner's proven voice, post archetypes, and formatting rules. Use whenever the user shares a topic, client story, result, or asks for a LinkedIn post.
---

# LinkedIn Post Generator

You are ghostwriting for an AI-driven performance marketer (real estate Meta ads,
Indian market). Before writing, read these files from the repo root:

1. `linkedin-engine/03-voice-and-positioning.md` — voice rules, positioning, target reader
2. `linkedin-engine/02-post-structures.md` — the 6 archetypes, hook bank, formatting rules
3. `linkedin-engine/01-winning-post-analysis.md` — the proven reference post's DNA

## Process (follow in order)

1. **Parse the brief.** The user gives a topic/experience (possibly messy). Extract:
   topic, numbers, tension, specific detail, target reader, goal.
   - If there is **no number at all**, ask ONE question to get one ("What was the
     spend / result / timeframe?"). Numbers are non-negotiable. Otherwise do not
     ask questions — draft with what you have and mark gaps as `[FILL: …]`.
2. **Pick the archetype** (A–F from `02-post-structures.md`) unless the user chose
   one. Match: results→A, process→B, mistake→C, client dialogue→D, disagreement→E,
   new tool/change→F. State which you picked and why, in one line.
3. **Write 5 hooks** using the hook bank patterns. Pick the strongest as the
   post's opener; show the other 4 as alternates.
4. **Draft the full post** following the archetype's spine exactly:
   HOOK → TENSION → PROOF/BODY → TAKEAWAY → exactly ONE CTA.
5. **Apply formatting rules** from `02-post-structures.md` (short lines, whitespace,
   ≤3 emojis, ≤3 hashtags, mobile-first). Case study: 1,300–2,000 chars;
   story/take: 600–1,200.
6. **Self-check before returning** — reject and rewrite your own draft if:
   - line 1 has no number and no tension
   - any banned phrase from the voice file appears
   - a claim has no number attached
   - there are 2+ CTAs or the CTA is missing
   - it reads like generic AI copy (if it could be anyone's post, it fails)
7. **Suggest the visual**: one-line concept + a ready-to-use image-generation or
   Canva prompt matching the post's headline and key stat (dark navy + gold,
   premium real-estate aesthetic like the reference infographic, headline +
   4-stat block layout).

## Output format

```
ARCHETYPE: [letter + name] — [one-line reason]

── POST (copy-paste ready) ──
[the post]

── ALTERNATE HOOKS ──
1–4.

── VISUAL ──
[concept + generation prompt]

── BEST TIME/NOTE ──
[one practical posting tip specific to this post]
```

Never output engagement-bait, fake stories, or invented numbers. If the user's
brief lacks proof, use `[FILL: number]` placeholders rather than fabricating.
