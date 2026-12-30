#!/usr/bin/env python3
"""Validate every skill in ./skills against the Agent Skills format and this repo's standard."""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "skills"
REQUIRED_SECTIONS = ["## Purpose", "## Before you start", "## Related skills"]
errors = []
for d in sorted(p for p in ROOT.iterdir() if p.is_dir()):
    f = d / "SKILL.md"
    if not f.exists():
        errors.append(f"{d.name}: missing SKILL.md"); continue
    s = f.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", s, re.S)
    if not m:
        errors.append(f"{d.name}: missing frontmatter"); continue
    fm = dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))
    if fm.get("name") != d.name:
        errors.append(f"{d.name}: name '{fm.get('name')}' must match folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d.name) or len(d.name) > 64:
        errors.append(f"{d.name}: invalid name")
    desc = fm.get("description", "")
    if not desc or len(desc) > 1024:
        errors.append(f"{d.name}: description missing or over 1024 characters ({len(desc)})")
    if "Use when" not in desc or "Not for" not in desc:
        errors.append(f"{d.name}: description must say 'Use when' and 'Not for'")
    for sec in REQUIRED_SECTIONS:
        if sec not in s and not (sec == "## Before you start" and d.name == "brand-context"):
            errors.append(f"{d.name}: missing section {sec}")
    for ref in re.findall(r"`((?:references|reference|templates)/[^`]+\.md)`", s):
        if not (d / ref).exists():
            errors.append(f"{d.name}: referenced file {ref} not found")
    ev = d / "evals" / "evals.json"
    if not ev.exists():
        errors.append(f"{d.name}: missing evals/evals.json")
    else:
        json.loads(ev.read_text(encoding="utf-8"))
print("\n".join(errors) if errors else f"OK: {len(list(ROOT.iterdir()))} skills valid")
sys.exit(1 if errors else 0)
