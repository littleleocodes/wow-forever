"""What moved in the leveling stat weights files against a git ref (2026-12-10, the Delegator: "per class, how many values that matter moved
more than 5% and the largest").

Compares weights/leveling/ (or --dir leveling-best) at --ref with the working tree, pick by pick: per level, a stat "matters" when its
weight is at least a tenth of the level's largest weight in either version (smaller ones move by noise and matter little); it moved when
the two differ by more than 5% of the larger magnitude's base. These are the lab's raw seconds per kill saved per point, before
addon_values.py turns them into GearCheck's units (a ratio to the unit stat); the hunter and warlock report of 2026-12-10 compared the
GearCheck values themselves.

    python _reference/data/deep-runs/r1210/weights_moves_1210.py [classes] [--ref HEAD] [--dir leveling] [--top 4]
"""
import argparse
import json
import pathlib
import subprocess

DATA = pathlib.Path(__file__).resolve().parents[2]
ROOT = DATA.parents[1]
CLASSES = "druid hunter mage paladin priest rogue shaman warlock warrior".split()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("classes", nargs="*", default=CLASSES)
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--dir", default="leveling")
    ap.add_argument("--top", type=int, default=4)
    a = ap.parse_args()
    wdir = DATA / "characters" / "weights" / a.dir
    print(f"Leveling stat weights ({a.dir}), {a.ref} against the working tree; moves over 5% on stats worth at least a tenth of the "
          f"level's largest weight\n")
    for cls in a.classes:
        tot_n = tot_m = 0
        lines = []
        for f in sorted(wdir.glob(f"{cls}-*.json")):
            new = json.loads(f.read_text(encoding="utf-8"))
            rel = f.relative_to(ROOT).as_posix()
            r = subprocess.run(["git", "show", f"{a.ref}:{rel}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
            if r.returncode:
                lines.append(f"  {f.stem}: new file")
                continue
            old = json.loads(r.stdout)
            if old.get("date") == new.get("date") and old.get("lab") == new.get("lab"):
                continue
            n = m = 0
            moves = []
            for L, row in new["levels"].items():
                o = (old["levels"].get(L) or {}).get("weights") or {}
                w = row.get("weights") or {}
                top = max([abs(x) for x in list(w.values()) + list(o.values())] or [0])
                for k in sorted(set(w) & set(o)):
                    x, y = o[k], w[k]
                    if max(abs(x), abs(y)) < 0.1 * top or top == 0:
                        continue
                    n += 1
                    base = abs(x) if x else abs(y)
                    if abs(y - x) > 0.05 * base:
                        m += 1
                        moves.append((abs(y - x) / base, f"L{L} {k} {x:.5f} -> {y:.5f} ({(y - x) / base:+.1%})"))
            tot_n += n
            tot_m += m
            moves.sort(reverse=True)
            lines.append(f"  {new.get('spec')} ({new.get('build')}): {m} of {n} values moved >5% ({old.get('date')} -> {new.get('date')})")
            lines += [f"     {s}" for _, s in moves[:a.top]]
        if lines:
            print(f"{cls}: {tot_m} of {tot_n} values that matter moved >5%")
            print("\n".join(lines))


if __name__ == "__main__":
    main()
