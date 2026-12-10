"""forever-base.json against the 2026-11-23 file (2026-12-10, the Delegator: "tell me what moved in it ... per class, the levels where an
item or a stat total changed by more than 5%").

For every leveling pick in both files and each level: the typical set ("set": the median of the better half) and the best set ("best"),
the items that changed by slot, and the stat totals that moved more than 5% (or appeared / went). The second gear point is measured on
"best" (its bonus); "set" is the typical set the add-on's first gear point compares with.

    python _reference/data/deep-runs/r1210/base_diff_1210.py [--ref HEAD] > deep-runs/r1210/forever-base-diff-1210.txt
"""
import argparse
import json
import pathlib
import subprocess

DATA = pathlib.Path(__file__).resolve().parents[2]
ROOT = DATA.parents[1]
REL = "_reference/data/characters/weights/forever-base.json"


def totals_moves(a, b, cut=0.05):
    out = []
    for k in sorted(set(a) | set(b)):
        x, y = a.get(k, 0) or 0, b.get(k, 0) or 0
        if x == y:
            continue
        if x == 0 or y == 0:
            out.append(f"{k} {x}->{y}")
        elif abs(y - x) / abs(x) > cut:
            out.append(f"{k} {x}->{y} ({(y - x) / abs(x):+.0%})")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="HEAD")
    a = ap.parse_args()
    old = json.loads(subprocess.run(["git", "show", f"{a.ref}:{REL}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout)
    new = json.loads((ROOT / REL).read_text(encoding="utf-8"))
    print(f"forever-base.json: {old.get('date')} ({a.ref}) against {new.get('date')} (working tree)\n")
    keys = sorted(set(old["builds"]) | set(new["builds"]))
    by_cls = {}
    for k in keys:
        by_cls.setdefault(k.split("-")[0], []).append(k)
    for cls, ks in by_cls.items():
        print(f"== {cls}")
        for k in ks:
            if k not in new["builds"]:
                print(f"  {k}: only in the old file (no longer a page pick)")
                continue
            if k not in old["builds"]:
                print(f"  {k}: new (no 2026-11-23 row)")
                continue
            lines = []
            for L in sorted(new["builds"][k], key=int):
                o, n = old["builds"][k].get(L), new["builds"][k][L]
                if o is None:
                    lines.append(f"    L{L}: new level")
                    continue
                for part in ("set", "best"):
                    os_, ns = (o.get(part) or {}), (n.get(part) or {})
                    oset, nset = (os_.get("set") if part == "best" else os_) or {}, (ns.get("set") if part == "best" else ns) or {}
                    items = [f"{s}: {oset.get(s)} -> {nset.get(s)}" for s in sorted(set(oset) | set(nset)) if oset.get(s) != nset.get(s)]
                    ot = (os_.get("totals") if part == "best" else o.get("totals")) or {}
                    nt = (ns.get("totals") if part == "best" else n.get("totals")) or {}
                    tm = totals_moves(ot, nt)
                    if items or tm:
                        lines.append(f"    L{L} {'typical' if part == 'set' else 'best'}: {len(items)} item(s) changed"
                                     + (f"; totals: {', '.join(tm)}" if tm else ""))
                        for it in items:
                            lines.append(f"        {it}")
            print(f"  {k}: " + ("unchanged" if not lines else f"{sum(1 for x in lines if x.startswith('    L'))} level-sets moved"))
            for x in lines:
                print(x)


if __name__ == "__main__":
    main()
