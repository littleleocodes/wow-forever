"""GearCheck's leveling data files: what a rebuild changes besides the check vectors (2026-12-10, the Delegator: "If making them again
changes what a level's guide or item list says, list it for me as at R4").

Compares characters/addon/forever-gear-leveling-<class>.json at --ref (or a file given with --old) with the working tree (or --new):
items, quests, npcs and dungeons added, removed or changed (by id, with the changed fields), the header fields, and each check vector's
numbers.

    python _reference/data/deep-runs/r1210/levels_diff_1210.py [classes] [--ref HEAD] [--old F --new F]
"""
import argparse
import json
import pathlib
import subprocess

DATA = pathlib.Path(__file__).resolve().parents[2]
ROOT = DATA.parents[1]
CLASSES = "druid hunter mage paladin priest rogue shaman warlock warrior".split()


def keyed(lst):
    if isinstance(lst, dict):
        return lst
    out = {}
    for i, x in enumerate(lst or []):
        k = x.get("id") if isinstance(x, dict) else None
        out[str(k if k is not None else (x.get("name") if isinstance(x, dict) else i))] = x
    return out


def name_of(x):
    return x.get("name") or x.get("title") or "" if isinstance(x, dict) else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("classes", nargs="*", default=CLASSES)
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--old")
    ap.add_argument("--new")
    ap.add_argument("--max", type=int, default=12, help="changed rows printed per part")
    a = ap.parse_args()
    for cls in a.classes:
        rel = f"_reference/data/characters/addon/forever-gear-leveling-{cls}.json"
        old = json.loads(open(a.old, encoding="utf-8").read() if a.old else
                         subprocess.run(["git", "show", f"{a.ref}:{rel}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout)
        new = json.loads(open(a.new or ROOT / rel, encoding="utf-8").read())
        print(f"== {cls}: {old.get('made')} -> {new.get('made')}")
        for k in sorted(set(old) | set(new)):
            if k in ("items", "quests", "npcs", "dungeons", "vectors", "note", "made"):
                continue
            if old.get(k) != new.get(k):
                print(f"  {k}: {old.get(k)} -> {new.get(k)}")
        for part in ("items", "quests", "npcs", "dungeons"):
            o, n = keyed(old.get(part)), keyed(new.get(part))
            add = [k for k in n if k not in o]
            gone = [k for k in o if k not in n]
            ch = [k for k in n if k in o and o[k] != n[k]]
            if not (add or gone or ch):
                continue
            print(f"  {part}: +{len(add)} -{len(gone)} changed {len(ch)}")
            for k in add[:a.max]:
                print(f"    + {k} {name_of(n[k])}")
            for k in gone[:a.max]:
                print(f"    - {k} {name_of(o[k])}")
            for k in ch[:a.max]:
                x, y = o[k], n[k]
                fields = sorted(f for f in set(x) | set(y) if x.get(f) != y.get(f)) if isinstance(x, dict) else ["value"]
                det = "; ".join(f"{f}: {json.dumps(x.get(f))[:70]} -> {json.dumps(y.get(f))[:70]}" for f in fields[:4])
                print(f"    ~ {k} {name_of(y)}: {det}")
        # (the Delegator) items whose stats moved from Classic's to the client's (or between sources) by more than a cosmetic amount: a stat
        # added or gone, or one moved by more than 10% and more than 1 point; these change what GearCheck's Leveling tab recommends
        oi, ni = keyed(old.get("items")), keyed(new.get("items"))
        rest = []
        for k in ni:
            if k not in oi:
                continue
            so, sn = oi[k].get("stats") or {}, ni[k].get("stats") or {}
            if so == sn:
                continue
            moved = [f"{s} {so.get(s, 0)} -> {sn.get(s, 0)}" for s in sorted(set(so) | set(sn))
                     if (s in so) != (s in sn) or (abs(sn[s] - so[s]) > 1 and abs(sn[s] - so[s]) > 0.1 * max(abs(so[s]), 1))]
            if moved:
                src = ("Classic -> client" if oi[k].get("classic_stats") and not ni[k].get("classic_stats") else
                       "client -> Classic" if ni[k].get("classic_stats") and not oi[k].get("classic_stats") else "source unchanged")
                rest.append(f"    {k} {name_of(ni[k])} (level field {ni[k].get("level")}; {src}): " + ", ".join(moved))
        if rest:
            print(f"  re-statted beyond cosmetic: {len(rest)}")
            for line in rest:
                print(line)
        ov, nv = old.get("vectors") or [], new.get("vectors") or []
        print(f"  vectors: {len(ov)} -> {len(nv)}")
        for x, y in zip(ov, nv):
            if x != y:
                flat = lambda v: {**{f: w for f, w in v.items() if not isinstance(w, (dict, list))}, **{f"exp.{f}": w for f, w in (v.get("expected") or {}).items()}}
                fx, fy = flat(x), flat(y)
                diff = {f: (fx.get(f), fy.get(f)) for f in set(fx) | set(fy) if fx.get(f) != fy.get(f)}
                print(f"    {y.get('name') or y.get('label') or ''}: " + "; ".join(f"{f} {p} -> {q}" for f, (p, q) in sorted(diff.items()))[:300])


if __name__ == "__main__":
    main()
