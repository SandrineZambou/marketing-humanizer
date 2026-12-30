---
name: ai-slop-audit
description: Audits marketing text for AI tells and generic copy. Counts 33 marketing-specific patterns (AI vocabulary, not-X-but-Y, forced triads, em-dash glue, empty openers, unproven superlatives, swap-test failures), scores density per 100 words and returns line-level fixes and a verdict. Use when the user asks "does this sound like AI", "check this for AI slop", wants a draft from ChatGPT, an agency or a colleague reviewed before publishing, or wants to compare several drafts. Not for rewriting the whole text (use humanize-copy), building a voice guide (use voice-dna), or detecting plagiarism or proving authorship.
---

# AI slop audit

## Purpose
Tell the user, in two minutes, whether a piece of marketing copy will read as machine-written to their buyers, exactly which lines cause it, and what to change. The audit is diagnostic: it does not rewrite the text.

This is an editorial review, not an "AI detector". It never claims to prove who or what wrote a text.

## Before you start
Read `.agents/brand-context.md` and `.agents/voice-guide.md` if they exist and use them silently. A brand that deliberately uses a flagged pattern (for example em dashes or emoji) is not penalised for it. If no voice guide exists, audit against the default catalogue and suggest running `voice-dna` afterwards.

## Inputs to request
1. The text (paste or file). Required.
2. Channel: web page, email, LinkedIn post, ad, newsletter, press release, other. Ask only if not obvious.
3. Optional: the facts and proof points the text may rely on, so unsupported claims can be flagged.

## Method
1. Load `references/marketing-tells.md` and `references/word-list.md`.
2. Count words. If a terminal is available, run `python3 scripts/slop_scan.py <file>` (path relative to this skill folder) for a deterministic first pass, then review its hits by hand (the script over-flags; judgement decides).
3. Read the text once as the buyer would. Note the first sentence where attention drops.
4. Go line by line. For each instance of a catalogue pattern, record: line excerpt, pattern code (A1 to F3), severity.
5. Discount patterns the voice guide explicitly allows.
6. Apply the swap test to every claim sentence: would it still be true if a competitor's name replaced ours? If yes, flag D1.
7. Flag every number, superlative or third-party claim that is not in the supplied facts as `[PROOF NEEDED]`. Do not judge whether it is true.
8. Compute density = flagged instances / words × 100. Use the bands in the catalogue.
9. Pick the three fixes with the largest effect (high severity first, then frequency).
10. Write the verdict.

## Rules
- Quote the exact words you flag. No vague "the tone feels robotic".
- Do not flag a pattern once if it appears once and does its job. Patterns are a problem in clusters or when they replace substance.
- Never tell the user the text "was written by AI". Say "reads as AI-generated to a buyer because...".
- Do not rewrite more than the flagged phrase in the fix column. Full rewrites belong to `humanize-copy`.
- Keep the report shorter than the text being audited when the text is over 300 words.

## Output format
Use exactly these headings:
- `## Verdict` one line: **Reads human** / **Light polish** / **Noticeably AI** / **Rewrite from the facts**, with density (for example "4.2 tells per 100 words, 312 words").
- `## Top 3 fixes` numbered, each one sentence.
- `## Line-level findings` table: excerpt, pattern (code and name), severity, suggested fix.
- `## Proof needed` list, or "None".
- `## What already works` up to three bullets (specific lines worth keeping).

## Quality check
- Every finding quotes the text and cites a catalogue code.
- Density figure matches the table count.
- No claim that the text was or was not written by a machine.
- Brand-approved patterns were not flagged.

## Related skills
- `humanize-copy`: rewrite the text using these findings.
- `voice-dna`: build the voice guide this audit checks against.
- `brand-voice` in [ai-marketing-skills](https://github.com/SandrineZambou/ai-marketing-skills): write new copy in the voice.
