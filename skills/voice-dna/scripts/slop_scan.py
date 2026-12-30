#!/usr/bin/env python3
"""slop_scan: deterministic first pass for AI tells in marketing copy.

Usage:
  python3 slop_scan.py draft.md            # findings + density
  python3 slop_scan.py --stats a.md b.md   # voice statistics for voice-dna
  cat draft.txt | python3 slop_scan.py -   # read stdin

It over-flags on purpose. A human (or the agent) decides what is really a problem.
Standard library only.
"""
import re, sys, statistics, pathlib

WORDS = ["delve", "elevate", "unlock", "unleash", "seamless", "seamlessly", "robust", "leverage",
         "empower", "game-changer", "game-changing", "revolutionize", "revolutionise", "revolutionary",
         "cutting-edge", "state-of-the-art", "tapestry", "landscape", "realm", "testament", "pivotal",
         "crucial", "navigate", "embark", "journey", "harness", "supercharge", "turbocharge",
         "streamline", "transformative", "holistic", "synergy", "foster", "meticulous", "meticulously",
         "comprehensive", "ever-evolving", "plethora", "myriad", "boasts", "nestled", "world-class",
         "industry-leading", "best-in-class", "next level", "look no further"]
PATTERNS = [
    ("A1", "era opener", r"\bin (today's|the|this) (fast-paced|ever-changing|ever-evolving|digital|modern)\b"),
    ("A3", "staged run-up", r"\b(here's the thing|let's dive in|let's be honest|the truth is|buckle up)\b"),
    ("A4", "summary closer", r"\b(in conclusion|at the end of the day|ultimately,)"),
    ("B1", "not X but Y", r"\b(it's|it is|this is|that's)\s+not\s+(just\s+)?(a|an|about)\b[^.!?]{0,60}[.,;]\s*(it's|it is|but)\b"),
    ("B7", "colon or question reveal", r"\bthe (secret|result|answer|truth|catch)[?:]"),
    ("C2", "unproven superlative", r"\b(the best|the ultimate|world-class|industry-leading|best-in-class|unparalleled|unmatched)\b"),
    ("C3", "significance claim", r"\b(plays? a (crucial|pivotal|vital|key) role|is a testament to|marks? a (pivotal|turning) )"),
    ("C5", "borrowed authority", r"\b(experts (agree|say)|studies show|research shows)\b"),
    ("D3", "imaginary customer", r"\b(imagine a world|picture this)\b"),
    ("E3", "email pleasantry", r"\b(hope this (email )?finds you well|i hope you're doing well)\b"),
    ("E5", "sycophantic opener", r"^(great question|absolutely|certainly)!"),
]

def read(p):
    return sys.stdin.read() if p == "-" else pathlib.Path(p).read_text(encoding="utf-8")

def sentences(t):
    return [s for s in re.split(r"(?<=[.!?])\s+|\n{2,}", t) if s.strip()]

def scan(text):
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        for w in WORDS:
            if re.search(r"\b" + re.escape(w) + r"(s|es|d|ed|ing)?\b", low):
                hits.append((i, "C1", "AI vocabulary", w))
        for code, name, rx in PATTERNS:
            for m in re.finditer(rx, low):
                hits.append((i, code, name, m.group(0)))
        for m in re.finditer(r"\b(\w+), (\w+),? and (\w+)\b", low):
            hits.append((i, "B2", "triad (check)", m.group(0)))
        if line.count("\u2014") + line.count(" -- ") >= 2:
            hits.append((i, "B6", "em-dash glue", f"{line.count(chr(8212))} dashes"))
        if re.search(r"^(\s*[-*]\s*)?[\U0001F300-\U0001FAFF\u2728\u2705]", line):
            hits.append((i, "D5", "emoji bullet", line.strip()[:30]))
        if len(re.findall(r"#\w+", line)) >= 6:
            hits.append((i, "D6", "hashtag soup", "6+ hashtags"))
    frags = [s for s in sentences(text) if 0 < len(s.split()) <= 3]
    if len(frags) >= 3:
        hits.append((0, "B3", "fragment stack", f"{len(frags)} sentences of 3 words or fewer"))
    return hits

def stats(text):
    ss = sentences(text); lens = [len(s.split()) for s in ss] or [0]
    w = len(text.split()) or 1; low = text.lower()
    c = lambda rx: len(re.findall(rx, low))
    return {"words": w, "sentences": len(ss), "avg_sentence_words": round(statistics.mean(lens), 1),
            "sentence_stdev": round(statistics.pstdev(lens), 1),
            "questions_pct": round(100 * sum(s.strip().endswith("?") for s in ss) / max(len(ss), 1), 1),
            "we": c(r"\bwe\b|\bour\b|\bus\b"), "you": c(r"\byou\b|\byour\b"), "i": c(r"\bi\b|\bmy\b"),
            "contractions": c(r"\b\w+'(s|re|ve|ll|d|t|m)\b"), "exclamations": text.count("!"),
            "em_dashes": text.count("\u2014"), "emoji": len(re.findall(r"[\U0001F300-\U0001FAFF]", text))}

def main(a):
    if not a:
        print(__doc__); return 2
    if a[0] == "--stats":
        text = "\n\n".join(read(p) for p in a[1:])
        for k, v in stats(text).items():
            print(f"{k:22} {v}")
        return 0
    text = read(a[0]); words = len(text.split()) or 1; hits = scan(text)
    for ln, code, name, ex in hits:
        print(f"line {ln:>3}  {code}  {name:24} {ex}")
    d = 100 * len(hits) / words
    band = "reads human" if d <= 1 else "light polish" if d <= 3 else "noticeably AI" if d <= 6 else "rewrite from the facts"
    print(f"\n{len(hits)} candidate tells in {words} words = {d:.1f} per 100 words ({band}, before human review)")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
