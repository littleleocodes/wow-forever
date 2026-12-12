"""Gates for the layout commit (2026-12-12): each raid page against the checkout's HEAD~ text (abd263f2, the pushed consumables pages).
- outside "**Gear: the three lists**" .. the next "## ", every line is the old one with its money figure struck (page_layout.strip_prices),
  blank-line runs aside: the layout touches nothing else;
- every consumables section line (raidsim/consumables-section.json) is on the page, in order;
- every link on the old page is on the new one, as often (no item, enchant or simulator link lost or doubled);
- every word of the gear section survives: the old section's text with table pipes, <br>, list marks and emphasis stripped, as a multiset
  of words (the old labels Best, Enchant and needs aside), is contained in the new section's (the new one adds only headings and labels).
    python _reference/data/deep-runs/r1211/layout_gates_1212.py [<checkout>] [--base <rev>] [--content-only]
--content-only (2026-12-12, the Delegator): skips the diff-shape checks written for the layout commit itself (unchanged against the base,
lines outside the gear section changed) and keeps the content checks (consumables lines in order, links, the gear section's words)."""
import argparse
import collections
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]
import page_layout as PL  # noqa: E402

LABELS = ("Best", "Enchant", "needs")   # the header "Best" (now "Item"), "Enchant:" (a column), "(needs ...)" (the materials column)
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")


def split(text):
    """(lines outside every gear section, lines inside them): a gear section runs from "**Gear: the three lists**" to the next "## "
    (Feral Combat has two: the cat's and, under "## Tanking", the bear's)."""
    out, gear, inside = [], [], False
    for l in text.split("\n"):
        if l.startswith("**Gear: the three lists**"):
            inside = True
        elif inside and l.startswith("## "):
            inside = False
        (gear if inside else out).append(l)
    return out, gear


def words(lines):
    t = " ".join(lines)
    t = re.sub(r"\]\([^)]*\)", "]", t)
    t = re.sub(r"<[^>]+>|[|*>\[\]`]|\[!NOTE\]|^-+$", " ", t)
    return collections.Counter(w.strip(".,;:()") for w in t.split() if w.strip(".,;:()-") and not set(w) <= set("-|"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("checkout", nargs="?", default=str(DATA.parents[1]))
    ap.add_argument("--base", default="HEAD")
    ap.add_argument("--content-only", action="store_true")
    a = ap.parse_args()
    co = pathlib.Path(a.checkout)
    d = json.loads((DATA / "raidsim" / "consumables-section.json").read_text(encoding="utf-8"))
    files = {}
    for k, v in d["pages"].items():
        files.setdefault(v["file"], []).append(k)
    fails = []
    for rel, ks in sorted(files.items()):
        old = subprocess.run(["git", "-C", str(co), "show", f"{a.base}:{rel}"], capture_output=True, text=True, encoding="utf-8",
                             check=True).stdout
        new = (co / rel).read_text(encoding="utf-8")
        if old == new and not a.content_only:
            fails.append(f"{rel}: unchanged against {a.base}")
            continue
        o1, og = split(PL.strip_prices(old))
        n1, ng = split(new)
        nb = lambda x: [l for l in x if l != ""]  # noqa: E731
        if nb(o1) != nb(n1) and not a.content_only:
            fails.append(f"{rel}: lines outside the gear section changed")
        pos = 0
        nl = new.split("\n")
        for k in ks:
            for l in d["pages"][k]["lines"]:
                if l == "" or (a.content_only and PL.ALERT.match(l)):   # inside a fold the marker is a plain quote (unalert)
                    continue
                try:
                    pos = nl.index(l, pos) + 1
                except ValueError:
                    fails.append(f"{rel}: consumables line missing or out of order: {l[:80]}")
                    break
        lo, ln = collections.Counter(LINK.findall(old)), collections.Counter(LINK.findall(new))
        if lo != ln:
            fails.append(f"{rel}: links differ: lost {list((lo - ln).elements())[:3]}, added {list((ln - lo).elements())[:3]}")
        lost = words(og) - words(ng)
        for w in LABELS:   # the old table's labels the layout replaces with columns
            lost.pop(w, None)
        if lost:
            fails.append(f"{rel}: gear-section words lost: {dict(list(lost.items())[:8])}")
    print(f"{len(files)} pages against {a.base}")
    print("FAILS:" if fails else "no fails")
    for f in fails:
        print("  " + f)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
