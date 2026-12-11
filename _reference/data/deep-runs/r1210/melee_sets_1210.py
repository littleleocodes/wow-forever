"""The Delegator's check of 2026-12-10, before GearCheck's files are made: the best set forever_base.py picked (A, caster-looking for
Enhancement, Restoration shaman, Holy paladin and the Shockadin) against the best set the same picker makes from the class's melee
suffixes only (B: no item carrying Intellect, Spirit, spell power, healing or mp5), raced whole in the fight lab on each pick's own
rotation and rules. Levels 40 and 60, seeds 3 and 4, 3,000 fights. A is the stored forever-base.json bonus (what the second point is
measured on); its recomputation here must match it. Hit and expertise are left out of both bonuses, as in forever_base.py.
Read-only: writes deep-runs/r1210/melee-sets-1210.json and prints the table.

    python -u _reference/data/deep-runs/r1210/melee_sets_1210.py [--jobs 8]
"""
import argparse
import json
import multiprocessing
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(DATA / "characters"), str(DATA / "fightlab"), str(DATA / "scorer"), str(DATA)]
import fl_talent_opt as FT  # noqa: E402
import run as FR  # noqa: E402
import tables as TB  # noqa: E402

PICKS = [("shaman", "Enhancement"), ("shaman", "Restoration"), ("paladin", "Holy"), ("paladin", "Hybrid Holy/Retribution")]
LEVELS = (40, 60)
CASTER_KEYS = {"intellect", "spirit", "spell_power", "healing", "mp5"}
OUT = Path(__file__).resolve().parent / "melee-sets-1210.json"


def sets(cls, spec):
    import addon_values as AV
    import level_guides as LG
    import pawn_compare as PC
    b, order, _, rot = LG.pick(cls, spec)
    fb = json.loads((DATA / "characters" / "weights" / "forever-base.json").read_text(encoding="utf-8"))["builds"][f"{cls}-{b['id']}"]
    out = []
    for L in LEVELS:
        alloc = FR.allocation_at({"allocation": b["allocation"], "order": order}, L)
        share = AV.school_shares(cls, alloc, L, rot) or {}
        setup = PC.setup_of(cls, alloc, L, rot)
        vals = PC.our_values(cls, b["id"], L)
        score = lambda it: PC.our_item_value(vals, it, setup) + vals.get("hit_rating", 0) * it["lab"].get("hit", 0) * 0.5   # noqa: E731
        typ = PC.typical_gear(cls, alloc, L, rot)
        pool = PC.item_pool(cls, L, share)
        res = {}
        for tag, lst in (("A", pool), ("B", [x for x in pool if not (CASTER_KEYS & set(x["lab"]))])):
            s = PC.choose(PC.candidates(lst, setup, cls), score, PC.our_set_score(vals, setup), setup)
            bonus = {k: round(v, 1) for k, v in PC.bonus_of(s, typ, L, setup).items() if k not in ("hit_rating", "expertise_rating")}
            res[tag] = {"set": {k: x["name"] for k, x in sorted(s.items())}, "totals": {k: round(v, 1) for k, v in PC.totals(s).items()},
                        "bonus": bonus, "score": round(PC.our_set_score(vals, setup)(s), 4)}
        stored = fb[str(L)]["best"]
        res["A_matches_stored"] = res["A"]["set"] == stored["set"] and res["A"]["bonus"] == stored["bonus"]
        res["A"]["bonus"] = dict(stored["bonus"])   # race exactly what the second point is measured on
        out.append((cls, spec, b["id"], rot, L, alloc, res))
    return out


def job(a):
    cls, alloc, level, rot, fights, seed, bonus = a
    TB.GEAR_BONUS.clear()
    TB.GEAR_BONUS.update(bonus)
    try:
        o = FR.simulate(cls, alloc, level, rot, fights, seed, 0)
    finally:
        TB.GEAR_BONUS.clear()
    return {k: round(o[k], 4) for k in ("time_per_kill", "fight_mean", "downtime_per_kill", "death_time_per_kill")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--fights", type=int, default=3000)
    a = ap.parse_args()
    rows = [r for cls, spec in PICKS for r in sets(cls, spec)]
    jobs, keys = [], []
    for i, (cls, spec, bid, rot, L, alloc, res) in enumerate(rows):
        for tag in ("A", "B"):
            for seed in (3, 4):
                jobs.append((cls, alloc, L, rot, a.fights, seed, res[tag]["bonus"]))
                keys.append((i, tag, seed))
    with multiprocessing.Pool(a.jobs, initializer=FT._init, initargs=("greens",)) as pool:
        got = pool.map(job, jobs, chunksize=1)
    rec = []
    print("pick, level: A (as picked) against B (melee suffixes only), seconds a kill [fight + downtime]; seeds 3 / 4")
    for i, (cls, spec, bid, rot, L, alloc, res) in enumerate(rows):
        r = {k: v for k, v in zip(keys, got) if k[0] == i}
        d = {s: (r[(i, "B", s)]["time_per_kill"] - r[(i, "A", s)]["time_per_kill"]) / r[(i, "A", s)]["time_per_kill"] * 100 for s in (3, 4)}
        line = "; ".join(f"seed {s}: A {r[(i, 'A', s)]['time_per_kill']:.3f} [{r[(i, 'A', s)]['fight_mean']:.2f} + "
                         f"{r[(i, 'A', s)]['downtime_per_kill']:.2f}], B {r[(i, 'B', s)]['time_per_kill']:.3f} "
                         f"[{r[(i, 'B', s)]['fight_mean']:.2f} + {r[(i, 'B', s)]['downtime_per_kill']:.2f}], B {d[s]:+.2f}%" for s in (3, 4))
        verdict = "B faster >1% on both seeds" if d[3] < -1 and d[4] < -1 else "A faster or level"
        print(f"{cls} {spec} L{L} (A recomputed = stored: {res['A_matches_stored']}): {line} -> {verdict}")
        rec.append({"class": cls, "spec": spec, "build": bid, "rotation": rot, "level": L, "sets": res,
                    "runs": {f"{t}{s}": r[(i, t, s)] for t in "AB" for s in (3, 4)}, "B_vs_A_pct": d, "verdict": verdict})
    OUT.write_text(json.dumps({"date": "2026-12-10", "fights": a.fights, "rows": rec}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
