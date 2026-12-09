#!/usr/bin/env python3
"""One-off: turn wiki/ai-stack (Obsidian-style [[wikilinks]]) into a plain markdown series at the repo root
that renders on GitHub: [[ai-stack/products/vllm|vLLM]] -> [vLLM](../products/vllm.md)."""
import os, re, shutil, glob
R = os.path.dirname(os.path.abspath(__file__)) + "/.."
SRC = f"{R}/wiki/ai-stack"
pages = {os.path.relpath(p, SRC)[:-3]: p for p in glob.glob(f"{SRC}/**/*.md", recursive=True)}
names = {os.path.basename(k): k for k in pages}
missing = []
for rel, p in pages.items():
    text = open(p).read()
    def wl(m):
        tgt, _, label = m.group(1).replace("\\|", "|").partition("|")
        t = tgt.strip().removesuffix(".md").removeprefix("ai-stack/")
        t = t.split("#")[0]
        r = t if t in pages else names.get(os.path.basename(t))
        label = label or os.path.basename(t)
        if not r:
            missing.append((rel, tgt)); return label
        href = os.path.relpath(r + ".md", os.path.dirname(rel) or ".")
        if r == "index": href = os.path.relpath("README.md", os.path.dirname(rel) or ".")
        return f"[{label}]({href})"
    text = re.sub(r"\[\[([^\]]+)\]\]", wl, text)
    out = f"{R}/{'README' if rel == 'index' else rel}.md"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(text)
print(len(pages), "pages converted;", len(missing), "unresolved")
for m in missing[:10]: print("  ", m)
