#!/usr/bin/env python3
"""G1 for the vocabulary pilot: every green check must go red when the thing it checks is sabotaged.

mapsync.py's own `g1` is written for its alice/bob example, so this file runs the same kind of rows against
these maps, plus three checks of our own:
  links      every vendor word and its meter point at each other (mapsync LINKED, not just CLAIMED)
  ambiguity  the list of words linked to more than one meter is exactly what parse-report.json says
  rebuild    build_maps.py re-run from meters-glossary.md gives byte-identical maps (nothing hand-edited)
Run from vocab/:  python3 g1_vocab.py   (exit 0 = every row as expected)
"""
import collections, filecmp, json, os, shutil, subprocess, sys, tempfile
import mapsync as ms

HERE = os.path.dirname(os.path.abspath(__file__))

def load_all(d):
    return {o: ms.load(d, o) for o in ms.owners(d)}

def links_ok(d):
    m = load_all(d); nodes = {f"{o}:{n['id']}": n for o, mp in m.items() for n in mp["nodes"]}
    for key, n in nodes.items():
        for t in n.get("same_as", []):
            if t not in nodes or key not in nodes[t].get("same_as", []):
                return False
    return True

def ambiguity(d):
    by = collections.defaultdict(set)
    for o, mp in load_all(d).items():
        if o == "ai-stack": continue
        for n in mp["nodes"]:
            by[n["label"].lower()].add(n["same_as"][0].split(":")[1])
    return {w: sorted(v) for w, v in by.items() if len(v) > 1}

def ambiguity_ok(d):
    want = json.load(open(os.path.join(HERE, "parse-report.json")))["ambiguous_words"]
    return ambiguity(d) == want

def all_green(d):
    return ms.verify(d, quiet=True) and links_ok(d) and ambiguity_ok(d)

def edit(owner, fn):
    def go(d):
        p = os.path.join(d, "maps", owner, "map.json")
        m = json.load(open(p, encoding="utf-8")); fn(m)
        json.dump(m, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return go

def first_word(m): return m["nodes"][0]
VENDOR = "anthropic"

def drop_backlink(m):
    n = m["nodes"][0]; n["same_as"] = n["same_as"][1:]

def plant_ambiguous(m):
    a = m["nodes"][0]
    b = next(n for n in m["nodes"] if n["same_as"][0] != a["same_as"][0])   # a word on a DIFFERENT meter
    a["label"] = b["label"] = "Zzz planted word"

rows = [
    ("baseline (no sabotage) stays green", lambda d: None, True),
    ("change a vendor word's label", edit(VENDOR, lambda m: first_word(m).update(label="Changed")), False),
    ("change a meter definition", edit("ai-stack", lambda m: first_word(m).update(content="changed")), False),
    ("retag a word with a SUMO term not pinned", edit(VENDOR, lambda m: first_word(m).update(sumo="Unicorn")), False),
    ("add an unknown field to a word", edit(VENDOR, lambda m: first_word(m).update(note="x")), False),
    ("drop one word from a vendor map", edit(VENDOR, lambda m: m["nodes"].pop()), False),
    ("edit the pinned SUMO term list", lambda d: open(os.path.join(d, ms.TERMS), "a").write("Unicorn\n"), False),
    ("one-sided link (meter forgets a word) [links check]", edit("ai-stack", drop_backlink), False, links_ok),
    ("plant one word on two meters [ambiguity check]", edit(VENDOR, plant_ambiguous), False, ambiguity_ok),
    ("baseline, links check alone", lambda d: None, True, links_ok),
    ("baseline, ambiguity check alone", lambda d: None, True, ambiguity_ok),
    ("rewrite index.json top_root", lambda d: (lambda p, j: json.dump({**j, "top_root": "0" * 64}, open(p, "w")))(
        os.path.join(d, "index.json"), json.load(open(os.path.join(d, "index.json")))), False),
]

def sandbox():
    d = tempfile.mkdtemp()
    for x in ("maps", "sumo"):
        shutil.copytree(os.path.join(HERE, x), os.path.join(d, x))
    for x in ("index.json", "allowed_signers"):
        shutil.copy(os.path.join(HERE, x), d)
    return d

ok_all = True
for row in rows:
    name, sab, want = row[:3]; check = row[3] if len(row) > 3 else all_green
    d = sandbox()
    try:
        sab(d); got = check(d)
    finally:
        shutil.rmtree(d)
    good = got == want; ok_all &= good
    print(f"{'ok ' if good else 'BAD'}  {name:54} -> {'green' if got else 'red'} (expected {'green' if want else 'red'})")

# rebuild: re-running the builder must not change a byte; control: a changed glossary row must change a map
def rebuild_same(gloss_edit=None):
    d = tempfile.mkdtemp()
    try:
        repo = os.path.join(d, "repo"); os.makedirs(repo)
        shutil.copytree(os.path.join(HERE, "..", "products"), os.path.join(repo, "products"))
        shutil.copy(os.path.join(HERE, "..", "meters-glossary.md"), repo)
        v = os.path.join(repo, "vocab"); os.makedirs(v)
        shutil.copy(os.path.join(HERE, "build_maps.py"), v)
        shutil.copytree(os.path.join(HERE, "maps"), os.path.join(v, "maps"))
        if gloss_edit:
            p = os.path.join(repo, "meters-glossary.md"); open(p, "w").write(gloss_edit(open(p).read()))
        subprocess.run([sys.executable, os.path.join(v, "build_maps.py")], capture_output=True, check=True)
        cmp = filecmp.dircmp(os.path.join(HERE, "maps"), os.path.join(v, "maps"))
        def same(c):
            return not (c.left_only or c.right_only or
                        any(not filecmp.cmp(os.path.join(c.left, f), os.path.join(c.right, f), shallow=False)
                            for f in c.common_files)) and all(same(s) for s in c.subdirs.values())
        return same(cmp)
    finally:
        shutil.rmtree(d)

for name, ed, want in [("rebuild from the glossary is byte-identical", None, True),
                       ("rebuild after editing a glossary row differs", lambda t: t.replace("| Input token |", "| Input tokenX |", 1), False)]:
    got = rebuild_same(ed); good = got == want; ok_all &= good
    print(f"{'ok ' if good else 'BAD'}  {name:54} -> {'same' if got else 'differs'} (expected {'same' if want else 'differs'})")

print("every row as expected" if ok_all else "SOME ROWS UNEXPECTED")
sys.exit(0 if ok_all else 1)
