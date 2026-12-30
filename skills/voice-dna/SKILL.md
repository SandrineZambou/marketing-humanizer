---
name: voice-dna
description: Builds a measurable brand voice guide from real writing samples. Extracts voice traits with quoted evidence, this-not-that pairs, signature words and banned words, sentence-length and punctuation habits, formality and person, and the patterns the brand does use that an AI audit would otherwise flag. Saves it to .agents/voice-guide.md so humanize-copy and ai-slop-audit follow it. Use when the user asks to define, capture or document their brand voice, tone of voice or writing style, or when humanize-copy needs a voice guide. Not for positioning or messaging strategy (use positioning), or for imitating a specific real person's style without their consent.
---

# Voice DNA

## Purpose
Capture how this brand actually writes, from evidence, in a file short enough that an agent and a new hire both follow it. The guide describes; it does not invent a personality the brand does not have.

## Before you start
Read `.agents/brand-context.md` if it exists. Check whether `.agents/voice-guide.md` already exists: if so, offer to update it instead of starting over.

## Inputs to request
1. **Samples**: 5 to 15 texts the company considers on-brand, ideally from at least three channels (site, email, social, sales deck). Fewer than three samples: warn that the guide will be provisional.
2. **Anti-samples** (optional, very useful): one to three texts that felt off-brand, and why.
3. Who writes: founder voice, company voice, or both (they often differ; keep them separate if so).
4. Language(s) and market(s).

If the user has no samples, run the 8-question interview in `references/voice-interview.md` and mark the guide as **declared, not observed**.

## Method
1. **Clean the corpus.** Exclude texts that are mostly legal, quotes from others, or obviously agency-written if the user says so.
2. **Measure.** For the corpus, estimate: average sentence length and spread, share of questions, use of "we" vs "you" vs "I", contractions, exclamation marks, em dashes, emoji, bullet use, sentence case vs title case. If a terminal is available, `python3 scripts/slop_scan.py --stats <files>` gives these numbers.
3. **Extract traits.** Propose 3 to 4 traits (for example "direct", "dry humour"). Each trait needs two quoted lines from the samples as evidence. No evidence, no trait.
4. **Write this-not-that pairs.** For each trait, one pair: "Direct, not curt." with an example sentence of each.
5. **Vocabulary.** Signature words and phrases the brand repeats (with counts); words it never uses; category words it prefers ("customers" vs "users").
6. **Allowed patterns.** List catalogue patterns from `ai-slop-audit` the brand genuinely uses (for example, em dashes in founder posts). These will not be flagged.
7. **Channel dials.** One line per channel on how formality, length and emoji shift.
8. **Anti-samples.** If provided, name what made them off-brand in catalogue terms.
9. **Test.** Rewrite one neutral sentence ("Our new feature lets you export reports.") in the voice, three ways, and ask the user which is closest. Adjust.
10. **Save** using `templates/voice-guide.md` to `.agents/voice-guide.md` (or give the file to the user if you cannot write files).

## Rules
- Every trait is backed by quoted evidence from the samples.
- Describe the voice the samples show, not the voice the user wishes they had. If they differ, note the gap and ask which to follow.
- Do not copy a competitor's or a real person's voice. Founder voice needs the founder's own samples and agreement.
- Keep the guide under 600 words. Long guides are not followed.

## Output format
Use exactly these headings:
- `## Voice guide` the filled template.
- `## Evidence` table: trait, quoted line, source sample.
- `## Gaps and questions` what the samples did not show (for example: no examples of bad-news emails).

## Quality check
- 3 to 4 traits, each with two quotes.
- Numbers in the measured section come from the samples, not from assumptions.
- Allowed patterns listed explicitly.
- Under 600 words.

## Related skills
- `humanize-copy`: rewrites drafts in this voice.
- `ai-slop-audit`: audits against this voice.
- `brand-context` in [ai-marketing-skills](https://github.com/SandrineZambou/ai-marketing-skills): the business facts the voice talks about.
