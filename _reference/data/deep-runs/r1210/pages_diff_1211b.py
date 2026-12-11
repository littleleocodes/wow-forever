"""The raid pages' gear tables in the working tree (or a commit) against a commit, cell by cell, by rule.

    python _reference/data/deep-runs/r1210/pages_diff_1211b.py <old commit> [<new commit>]      writes deep-runs/r1210/pages-diff-1211b.md
"""
import collections
import difflib
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path.insert(0, str(DATA))
import gear_tables as G  # noqa: E402

old, new = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None
pages = [f for f in subprocess.check_output(["git", "ls-tree", "-r", "--name-only", old], text=True, cwd=ROOT).split()
         if re.match(r"^[a-z]+/raid/[a-z-]+\.md$", f)]


def text(f, c):
    return (subprocess.check_output(["git", "show", f"{c}:{f}"], cwd=ROOT).decode("utf-8") if c else (ROOT / f).read_text(encoding="utf-8")).split("\n")


def cells(ln):
    return [c.strip() for c in ln.strip()[1:].rstrip("|").split("|")]


def rows(lines):
    """{line number: cells} of the gear tables' rows."""
    out, on = {}, False
    for n, ln in enumerate(lines):
        if ln.startswith("| Slot |") and "2nd best" in ln:
            on = True
        elif on and ln.startswith("|---"):
            pass
        elif on and ln.startswith("|"):
            out[n] = cells(ln)
        else:
            on = False
    return out


ids = lambda c: [int(x) for x in re.findall(r"item=(\d+)", c)]   # noqa: E731
strip = lambda c: re.sub(r" \*\(you need [A-Za-z]+\)\*| \((?:Alliance|Horde) only\)", "", c)   # noqa: E731
C, B, oth, lines_, P = collections.Counter(), collections.Counter(), [], [], set()
tot = collections.Counter()
for f in pages:
    a, b = text(f, old), text(f, new)
    ra, rb = rows(a), rows(b)
    if len(a) != len(b):
        oth.append(f"{f}: {len(a)} -> {len(b)} lines")
    for n in range(min(len(a), len(b))):
        if n in rb:
            tot["rows"] += 1
            c = rb[n]
            for lab, x in (("2nd", c[2]), ("3rd", c[3])):
                tot[f"{lab} " + ("not raced" if x == "not raced" or x.endswith(", not raced") or ", not raced<br>" in x else "filled")] += 1
                tot[f"{lab} per faction"] += x.count("**Horde:**")
                tot[f"{lab} cells with 'you need'"] += "*(you need" in x
        if a[n] == b[n]:
            continue
        P.add(f)
        if n not in ra or n not in rb:
            oth.append(f"{f}:{n + 1}: {re.sub('Generated.*', 'footer', a[n])[:60]}")
            continue
        x, y = ra[n], rb[n]
        if x[1] != y[1]:
            B["not obtainable yet" if "not obtainable yet" in y[1] else "you need" if "you need" in y[1] and "you need" not in x[1] else "other"] += 1
            if "not obtainable yet" in y[1]:
                B["  of them 'use the 2nd best'"] += "use the 2nd best" in y[1]
            if ids(x[1]) != ids(y[1]):
                oth.append(f"{f}:{n + 1}: BEST ITEM CHANGED {x[1]} -> {y[1]}")
        for lab, k in (("2nd", 2), ("3rd", 3)):
            if x[k] == y[k]:
                continue
            p, q = ids(x[k]), ids(y[k])
            lord = any(G.unavailable(i) for j in (2, 3) for i in ids(x[j]))
            if "**Alliance:**" in y[k] and "**Horde:**" in y[k]:
                w = "each faction's own item"
            elif lord:
                w = "a lord's item out (or moved up behind it)"
            elif "not obtainable yet" in y[1] and strip(re.sub(r"^\*[^*]*:\* ", "", x[k])) == strip(y[k]):
                w = "a lord row: the reason left the 2nd's cell"
            elif p == q and strip(x[k]) == strip(y[k]):
                w = "you need <profession> added" if "you need" in y[k] else "the faction tag"
            elif p == q and strip(x[k]).split("<br>")[0] == strip(y[k]).split("<br>")[0]:
                w = "source words: a faction's own quest" if "quest:" in y[k] else "source words: the auction house (Maiden's Circle)" if p == [13001] else "source words"
            elif p == q and p == [13001]:
                w = "source words: the auction house (Maiden's Circle)"
            elif set(p) != set(q) and any(i in (20134, 279910) for j in (2, 3) for i in ids(y[j])):
                w = "both sides' item (S69; or moved down behind it)"
            elif any(G.bop_craft(i) for i in p) and p != q:
                w = "the row's own profession's craft out (or moved up behind it)"
            elif any(G.item_side(i) for j in (2, 3) for i in ids(x[j]) if i):
                w = "the same item for both factions, moved up behind one faction's"
            else:
                w = "other"
            C[(lab, w)] += 1
            if "other" in w or "S69" in w or "own prof" in w or "lord's" in w:
                lines_.append(f"- {f}:{n + 1} {x[0]} {lab} ({w}): {x[k]} -> {y[k]}")
o = ["# The raid pages' gear tables, 2026-12-11 (second render), against " + old, "",
     f"- pages that differ: {len(P)} of {len(pages)}", f"- now: {dict(sorted(tot.items()))}", "", "## Best cells", ""]
o += [f"- {k}: {v}" for k, v in B.items()] + ["", "## 2nd and 3rd cells by rule", "", "| cell | rule | count |", "|---|---|---|"]
o += [f"| {a} | {b} | {n} |" for (a, b), n in sorted(C.items())] + ["", "## Other lines", ""]
o += [f"- {n} x {k}" for k, n in collections.Counter(re.sub(r"^[^:]+:\d+: ", "", x) if "BEST" not in x and "->" not in x else x for x in oth).most_common()]
o += ["", "## The changes spelled out", ""] + lines_
(HERE / "pages-diff-1211b.md").write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n")
print("\n".join(o)[:7000])
