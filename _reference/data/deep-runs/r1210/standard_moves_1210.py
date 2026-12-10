"""GearCheck's standard leveling point, as addon_values.py would ship it now, against the file at a git ref (2026-12-10, the Delegator:
"per class, how many values that matter moved more than 5% and the largest, as for hunter and warlock").

addon_values.leveling(cls) with SKIP_BEST (the best-set point is being re-measured: its files are refused until then), the "standard"
gear point of every level of every pick, against the same point in the ref's characters/addon/forever-gear-values.json. A value matters
when it is at least a tenth of the point's largest value (the rule of the hunter and warlock report); it moved when it changed by more
than 5%. Read-only: writes nothing but its own output.

    python _reference/data/deep-runs/r1210/standard_moves_1210.py [classes] [--ref HEAD] [--top 4]
"""
import argparse
import json
import pathlib
import subprocess
import sys

DATA = pathlib.Path(__file__).resolve().parents[2]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "characters"), str(DATA / "fightlab"), str(DATA / "scorer"), str(DATA)]
import addon_values as AV  # noqa: E402

CLASSES = "druid mage paladin priest rogue shaman warrior".split()


def std(entry):
    out = {}
    for L, row in (entry.get("levels") or {}).items():
        for g in row.get("gear") or []:
            if g.get("label") == "standard":
                out[L] = g.get("values") or {}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("classes", nargs="*", default=CLASSES)
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--top", type=int, default=4)
    a = ap.parse_args()
    AV.SKIP_BEST = True
    old = json.loads(subprocess.run(["git", "show", f"{a.ref}:_reference/data/characters/addon/forever-gear-values.json"], cwd=ROOT,
                                    capture_output=True, text=True, encoding="utf-8").stdout)
    print(f"GearCheck leveling values, standard gear point: {a.ref} ({old.get('made')}) against now; moves over 5% on values worth at "
          f"least a tenth of the point's largest value\n")
    for cls in a.classes:
        olds = {e["build"]: e for e in old["classes"][cls]["leveling"] if e.get("build")}
        tm = tn = 0
        lines = []
        for e in AV.leveling(cls):
            if not e.get("levels"):
                lines.append(f"  {e.get('spec')} ({e.get('build')}): {e.get('missing') and 'missing ' + e['missing'] or 'no levels'}")
                continue
            o = olds.get(e["build"])
            if o is None:
                lines.append(f"  {e['spec']} ({e['build']}): not in {a.ref}'s file")
                continue
            so, sn = std(o), std(e)
            n = m = 0
            moves = []
            for L in sorted(sn, key=int):
                vo, vn = so.get(L) or {}, sn[L]
                top = max([abs(x) for x in vn.values()] + [0])
                for k in sorted(set(vo) & set(vn)):
                    x, y = vo[k], vn[k]
                    if top == 0 or max(abs(x), abs(y)) < 0.1 * top:
                        continue
                    n += 1
                    base = abs(x) if x else abs(y)
                    if abs(y - x) > 0.05 * base:
                        m += 1
                        moves.append((abs(y - x) / base, f"L{L} {k} {x:.5f} -> {y:.5f} ({(y - x) / base:+.1%})"))
            tm += m
            tn += n
            moves.sort(reverse=True)
            lines.append(f"  {e['spec']} ({e['build']}): {m} of {n} values moved >5%")
            lines += [f"     {s}" for _, s in moves[:a.top]]
        print(f"{cls}: {tm} of {tn} values that matter moved >5%")
        print("\n".join(lines), flush=True)


if __name__ == "__main__":
    main()
