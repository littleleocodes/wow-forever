"""Re-pin condition 2, full check (2026-12-14): after rp_reagent_diff_1214.py's extract on the new pin, every effect's rows in the
committed extract (old pin) against the new extract's rows for the same effect: the same spell and reagents, by effect. Prints the
effects whose rows differ or vanished.

    python _reference/data/deep-runs/r1211/rp_reagent_full_1214.py <scratch dir>
"""
import collections
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
REL = "_reference/data/raw/2026-11-23-wago-1.60.1.71037/SpellReagents-enchants.csv"


def by_effect(p):
    d = collections.defaultdict(set)
    for r in csv.DictReader(open(p, encoding="utf-8")):
        d[int(r["effect"])].add((int(r["spell"]), r["reagents"]))
    return d


old, new = by_effect(ROOT / REL), by_effect(pathlib.Path(sys.argv[1]) / "root" / REL)
bad = 0
for e in sorted(set(old) | set(new)):
    if old.get(e) != new.get(e):
        bad += 1
        print(f"effect {e}: old {sorted(old.get(e, []))} new {sorted(new.get(e, []))}")
print(f"{len(old)} effects before, {len(new)} now; {bad} differ")
