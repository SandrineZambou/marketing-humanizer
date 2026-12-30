# Contributing

Thank you for helping make these skills better.

## Good contributions
- A fix where a skill gave a wrong or outdated instruction (platform limits, Google documentation changes, legal rules). Please link the source.
- A real-world example that shows a better method.
- A new eval case that catches a weak answer.
- A new AI tell (with a real example) for the catalogue, or a new skill that fits the library and follows [the skill standard](SKILL-STANDARD.md).

## How
1. Fork the repo and create a branch.
2. Edit or add the skill in `skills/<skill-name>/`.
3. Run `python3 scripts/validate.py`.
4. Open a pull request explaining the problem you saw and how the change fixes it.

## Rules
- English, plain language, short sentences.
- No invented data or unsourced statistics.
- No promotional content for third-party tools inside skills. Tools can be named as options when they are standard in the field.
