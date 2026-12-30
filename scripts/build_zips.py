#!/usr/bin/env python3
"""Build one .zip per skill in ./dist, ready to upload in Claude.ai (Settings > Capabilities > Skills)."""
import pathlib, zipfile
root = pathlib.Path(__file__).resolve().parent.parent
out = root / "dist"; out.mkdir(exist_ok=True)
for d in sorted((root / "skills").iterdir()):
    if not (d / "SKILL.md").exists():
        continue
    with zipfile.ZipFile(out / f"{d.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(d.rglob("*")):
            if f.is_file() and "evals" not in f.parts:
                z.write(f, f"{d.name}/{f.relative_to(d)}")
print(f"Built {len(list(out.glob('*.zip')))} zips in dist/")
