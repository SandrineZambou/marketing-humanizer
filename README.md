<!--
Marketing Humanizer: open-source Agent Skills that make AI-written marketing copy sound like your brand, not like AI.
Audit 33 marketing AI tells, rewrite drafts in your brand voice with every fact kept, build a measurable voice guide.
Claude Code, Claude.ai, Codex, Cursor. Built by Sandrine Zambou, CMO and co-founder of Klaym AI. MIT licensed.
-->
<p align="center">
  <img src="assets/hero.svg" width="1000" alt="Marketing Humanizer: copy that sounds like your brand, not like AI. Three skills: ai-slop-audit, humanize-copy, voice-dna.">
</p>

<h1 align="center">Marketing Humanizer</h1>

<p align="center">
  <b>Make AI marketing copy sound like your brand, not like AI.</b><br>
  3 skills, 33 marketing AI tells, zero invented facts.<br>
  Works in Claude Code, Claude.ai, Codex, Cursor and any agent that supports Agent Skills.
</p>

<p align="center">
  <img src="assets/badge-skills.svg" alt="3 skills">
  <a href="LICENSE"><img src="assets/badge-license.svg" alt="MIT license"></a>
  <a href="SKILL-STANDARD.md"><img src="assets/badge-evals.svg" alt="Evals included"></a>
  <img src="assets/badge-agents.svg" alt="Works with Claude, Codex and Cursor">
</p>

<p align="center">
  <a href="#install-in-30-seconds">Install</a> ·
  <a href="#the-3-skills">The 3 skills</a> ·
  <a href="#the-33-tells">The 33 tells</a> ·
  <a href="#try-these-prompts">Try these prompts</a> ·
  <a href="examples/before-after.md">Before / after</a>
</p>

<p align="center">
  <img src="assets/demo.svg" width="860" alt="Animated demo (illustrative): install the skills, ask to humanize a launch email, the skill reads the voice guide, removes AI tells, flags an unsourced claim, keeps every fact and lowers tell density.">
</p>

---

## The problem

Your buyers have read thousands of AI-written posts, emails and landing pages. They spot *"In today's fast-paced landscape"*, *"It's not just a tool, it's a partner"* and *"unlock seamless growth"* in one second, and they stop reading.

General humanizers fix prose. Marketing copy has its own tells: unproven superlatives, benefits that fit any competitor, hype, emoji bullets, hashtag soup, fake urgency. And it has a constraint general tools ignore: **you cannot lose a fact or add a claim**. A price, a date, a legal line or a made-up "40% faster" can cost you a customer or a compliance problem.

Marketing Humanizer is built for that job.

## Install in 30 seconds

**Any agent (Claude Code, Codex, Cursor, Windsurf, Copilot and more) with the skills CLI**
```bash
npx skills add SandrineZambou/marketing-humanizer
```

**Claude Code plugin**
```bash
/plugin marketplace add SandrineZambou/marketing-humanizer
/plugin install marketing-humanizer@marketing-humanizer
```

**Claude.ai and Claude Desktop**
Download the zips from [`dist/`](dist/), then go to *Settings → Capabilities → Skills → Upload skill*.

**Manual**
```bash
git clone https://github.com/SandrineZambou/marketing-humanizer.git
cp -r marketing-humanizer/skills/* ~/.claude/skills/
```

**First run:** ask *"Build our voice guide from these samples"* and paste 5 to 15 texts you are proud of. Every rewrite after that sounds like you.

## The 3 skills

| Skill | What it does | You get |
|---|---|---|
| [ai-slop-audit](skills/ai-slop-audit/) | Finds every AI tell in a draft, scores density per 100 words, flags claims with no proof | Verdict, top 3 fixes, line-level table, proof needed |
| [humanize-copy](skills/humanize-copy/) | Rewrites the draft in your voice, removes the tells, keeps every fact and adds none | Ready-to-paste rewrite, what changed, fact check table, density before → after |
| [voice-dna](skills/voice-dna/) | Measures how your brand really writes from your own samples and saves a voice guide | `.agents/voice-guide.md` with traits backed by quotes, measured habits, allowed patterns |

## How they work together

```mermaid
flowchart LR
    S["Your best texts"] --> V["<b>voice-dna</b><br/>.agents/voice-guide.md"]
    D["AI draft"] --> A["<b>ai-slop-audit</b><br/>where it sounds like AI"]
    V --> A
    A --> H["<b>humanize-copy</b><br/>rewrite in your voice"]
    V --> H
    H --> P["Publish<br/><i>facts kept, none invented</i>"]
```

The voice guide also tells the audit what **not** to flag: if your founder loves em dashes, they stay.

## The 33 tells

Six families, each with severity and a fix. Full catalogue: [`marketing-tells.md`](skills/ai-slop-audit/references/marketing-tells.md).

| Family | Examples |
|---|---|
| A. Empty openings and closings | "In today's fast-paced digital landscape", "Let's dive in", "And that changes everything." |
| B. Contrast and rhythm by formula | Not X but Y, forced triads, "No setup. No code. No stress.", em-dash glue |
| C. Inflation | delve / unlock / seamless / leverage, "industry-leading" with no proof, "experts agree" |
| D. Generic content | Sentences that pass for any competitor, "solutions", emoji bullets, hashtag soup |
| E. Tone mismatch | Hype, fake intimacy, "I hope this email finds you well", corporate passive |
| F. Structure | Decorative headings, Title Case Everywhere, every section shaped the same |

Includes a standard-library scanner for a deterministic first pass:
```bash
python3 skills/ai-slop-audit/scripts/slop_scan.py examples/sample-draft.txt
python3 skills/voice-dna/scripts/slop_scan.py --stats our-posts/*.md   # voice statistics
```

## Why it is different

- **Marketing-specific.** Tells that matter to buyers (proof, swap test, hype, channel rules), not only prose style.
- **Fact contract.** Every rewrite extracts the facts first and proves with a table that none were dropped or added. Missing proof becomes a visible `[PROOF NEEDED]`, never a made-up number.
- **Your voice, measured.** Traits need quoted evidence from your own texts. No invented personality.
- **Honest.** It edits how copy reads. It does not claim to detect or hide authorship, and it will not help evade disclosure rules.
- **Any language.** Local tell lists and typography (French included).
- **Tested.** Every skill ships with evals; a validator runs on every commit.

## Try these prompts

| You ask | Skill | What you get |
|---|---|---|
| "Does this LinkedIn post sound like AI?" | ai-slop-audit | Verdict, density, the exact lines and fixes |
| "Humanize this launch email. Keep every fact." | humanize-copy | Rewrite, fact check, proof needed |
| "Make this landing page sound less like ChatGPT, light touch." | humanize-copy | Tells fixed, structure kept |
| "Which of these 3 agency drafts sounds most like us?" | ai-slop-audit | Side-by-side scores against your voice guide |
| "Build our voice guide from these 10 posts." | voice-dna | Saved guide with traits, quotes and habits |

See a full worked [before / after](examples/before-after.md).

## More from Sandrine

| Repo | What it is |
|---|---|
| [ai-marketing-skills](https://github.com/SandrineZambou/ai-marketing-skills) | 30 expert marketing skills: positioning, copy, SEO and AI search, email, ads, CRO, reporting |
| [marketing-humanizer](https://github.com/SandrineZambou/marketing-humanizer) | Make AI marketing copy sound like your brand, not like AI |
| [seo-geo-skills](https://github.com/SandrineZambou/seo-geo-skills) | SEO + AI search audit suite: get found on Google, get cited by AI |

## Contributing

Found a tell we missed? Open an issue with a real (anonymised) example. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## About the author

Built by **[Sandrine Zambou](https://github.com/SandrineZambou)**, CMO and co-founder of **[Klaym AI](https://klaym.ai)**.

> Klaym AI helps brands get recommended by AI and chosen by agents: see where you stand in AI search, which competitors AI picks instead of you, and what AI agents do on your website. Early access: [klaym.ai](https://klaym.ai)

If this saves your copy from sounding like everyone else's, a ⭐ helps other marketers find it.

## Star history

<a href="https://star-history.com/#SandrineZambou/marketing-humanizer&Date">
  <img src="https://api.star-history.com/svg?repos=SandrineZambou/marketing-humanizer&type=Date" alt="Star history" width="600">
</a>

## License

[MIT](LICENSE). Use it, change it, share it.
