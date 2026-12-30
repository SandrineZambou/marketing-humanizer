# The skill standard

Every skill in this library follows the same seven rules. They are what make these skills work together instead of competing, and what keeps the output usable without rewriting.

1. **One job, clear borders.** The description says when to use the skill *and* which neighbouring skill to use instead. The agent never has to guess between two skills.
2. **Context first.** Every skill reads `.agents/brand-context.md` before doing anything, and asks only for what is missing. You explain your business once.
3. **Ask, never invent.** If an input is missing, the skill asks. It never makes up customers, numbers, quotes, search volumes or results. Unsupported claims are flagged as "needs source".
4. **A method, not a vibe.** Each skill runs a numbered process built on how experienced marketers actually do the work, with thresholds and rules written in the file, not left to the model's mood.
5. **AI-search native.** Where it matters, skills account for how ChatGPT, Gemini, Perplexity, Copilot and AI Overviews read and quote content, not only for Google's blue links.
6. **Fixed output.** Each skill ends with a defined structure (named sections, tables, verdicts) so results are comparable from one run to the next and ready to share.
7. **Tested.** Each skill ships with `evals/evals.json`: realistic prompts and what a good answer must contain. `scripts/validate.py` checks the format on every commit.

## Anatomy of a skill
```
skills/<skill-name>/
├── SKILL.md            # frontmatter (name, description) + the method
├── references/         # frameworks, checklists, benchmarks the skill loads when needed
├── templates/          # output templates
└── evals/evals.json    # test prompts and expected behaviour
```
