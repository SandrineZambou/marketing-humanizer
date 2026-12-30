---
name: humanize-copy
description: Rewrites AI-sounding marketing copy so it reads like the brand wrote it, keeps every fact and removes AI tells (AI vocabulary, not-X-but-Y, forced triads, em-dash glue, hype, generic claims). Works on web pages, emails, LinkedIn posts, ads, newsletters and press releases, in English and other languages, and shows what changed and why. Use when the user asks to humanize, de-AI, make it sound less like ChatGPT, make it sound like us, or polish a draft written with an AI tool. Not for writing from a blank page with no draft (use brand-voice or copywriting), auditing without rewriting (use ai-slop-audit), or hiding AI use where disclosure is required.
---

# Humanize copy

## Purpose
Turn a draft that sounds machine-written into copy a buyer reads as written by a person at this company, without adding a single claim and without losing a single fact.

## Before you start
Read `.agents/brand-context.md` and `.agents/voice-guide.md` if they exist. The voice guide wins over the default rules below: if the brand uses dashes, emoji or exclamation marks, keep them. If no voice guide exists, ask for two or three texts the company considers on-brand, or offer to run `voice-dna` first. If the user wants a result now, use the neutral default voice (plain, specific, confident, no hype) and say so.

## Inputs to request
1. The draft. Required.
2. Channel and audience, if not obvious.
3. Hard constraints: length limit, mandatory wording, legal lines, keywords to keep for SEO.
4. Intensity: **light** (fix tells only, keep structure), **standard** (default: fix tells, tighten, reorder if needed) or **rebuild** (extract facts, rewrite from them).

## Method
1. **Extract the facts.** List every claim, number, name, feature, offer, date and call to action in the draft. This list is the contract: the rewrite contains all of them and nothing new.
2. **Diagnose.** Run the `ai-slop-audit` method quickly (catalogue in `references/marketing-tells.md`). Note density.
3. **Choose intensity.** If the user did not say: density under 3 → light; 3 to 6 → standard; over 6 → rebuild.
4. **Find the point.** Write, for yourself, the one sentence the reader must remember. The first line of the rewrite gets to it fast.
5. **Rewrite**, applying in this order:
   a. Delete empty openers, staged run-ups and summary closers (A1 to A6).
   b. Replace AI vocabulary with plain words (`references/word-list.md`).
   c. Turn not-X-but-Y and fragment stacks into direct statements (B1, B3).
   d. Cut triads to the items that are true and specific (B2).
   e. Replace vague benefits with the concrete outcome from the fact list (C4). If the fact list has no concrete outcome, insert `[PROOF NEEDED: the measurable result]` instead of inventing one.
   f. Make every claim pass the swap test (D1): attach it to a product detail, a customer word or a number from the fact list.
   g. Vary sentence length; read the rhythm aloud in your head.
   h. Apply the voice guide: vocabulary, person (we/you), formality, punctuation habits, banned words.
6. **Check the contract.** Tick every item of the fact list against the rewrite. Nothing missing, nothing added.
7. **Re-audit.** Density of the rewrite must be under 1.5 per 100 words, or explain why not (for example, mandatory legal wording).
8. **Channel fit.** Respect the channel length and format (see `references/channel-rules.md`).

## Rules
- Never invent facts, numbers, customers, quotes or results. Missing proof becomes a visible placeholder.
- Never remove a legal line, disclaimer, price condition or mandatory wording.
- Keep SEO keywords the user listed, in natural positions.
- Do not swap one tic for another (replacing every em dash with a semicolon, every "unlock" with "open up").
- Do not make the copy longer to sound human. Human marketing copy is usually shorter than AI copy.
- Do not help pass off AI-written text as human where disclosure is required by law, platform rules or the user's employer or school.
- For other languages, use the local equivalents of the patterns and keep local typography (French: spaces before ; : ! ?, vous or tu as the voice guide says).

## Output format
Use exactly these headings:
- `## Rewrite` the final text, ready to paste.
- `## What changed` three to six bullets, each naming a pattern removed and one example (before → after).
- `## Fact check` table: fact from the draft, kept (yes/no), where.
- `## Proof needed` list of placeholders, or "None".
- `## Density` before → after, in tells per 100 words.

## Quality check
- All facts kept, none added (the fact check table proves it).
- No word from the word list unless the voice guide allows it.
- Rewrite is not longer than the draft unless the user asked.
- The first sentence carries the point.

## Related skills
- `ai-slop-audit`: diagnosis only.
- `voice-dna`: build the voice guide this skill follows.
- `copywriting` and `brand-voice` in [ai-marketing-skills](https://github.com/SandrineZambou/ai-marketing-skills): write from a brief instead of a draft.
