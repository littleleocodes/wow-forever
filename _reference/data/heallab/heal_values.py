"""Healer stat values at 60 for the gear add-on (2026-11-13; user: "I want the add-on to be usable across all classes and specs").

    python -u _reference/data/heallab/heal_values.py [classes] [--jobs 10] [--smoke]

Per healer spec of heallab/heal-gear.json (heal_gear.py: priest Holy and Discipline, paladin Holy, druid and shaman Restoration): the
spec's raid pick (heal_gear.raid_pick) in its phase-1 BiS set with the set's own haste counted (tables.HEALER_GEAR "haste_gear", 10
rating = 1%), every gear stat moved +-delta on common seeds (heal_gear.measure_weights: central differences of the capacity's tail mean,
paired-bootstrap errors): healing power, Intellect, Spirit, mp5, crit and haste; haste once more with the global cooldown hasted too
(tables.HASTE_GCD, open: forever-stats.md row 7). Record heallab/heal-values.json, values in healing-power units (1 healing = 1) and per
rating point. Stamina, armor and resistances read 0 (the lab never damages the healer); spell damage 0 (no healer in the lab heals by
dealing damage). Capacity is the healer lab's model of stated assumptions, not a measurement.
"""
import argparse
import datetime
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import heal_gear as HG  # noqa: E402

RECORD = HERE / "heal-values.json"
HASTE_DELTA = 0.20      # 200 haste rating: the lab moves in 0.1 s steps (tables.DT), so +3% haste changed no cast's end tick and read
                        # exactly 0 on every seed (2026-11-13); +20% is the average value over a big step
RATING = {"crit_gear": 14.0, "haste_gear": 10.0}   # rating per 1% (forever-stats.md: the same at every level)


def lab_stats(path):
    st = HG.gear_stats(path)
    g = HG.lab_gear(st)
    g["haste_gear"] = round(st["ignored"]["haste_rating"] / 10.0 / 100.0, 6)
    return g, st


def clean(w):
    out = {}
    for k, v in w.items():
        name = {"crit_gear": "crit_rating", "haste_gear": "haste_rating"}.get(k, k)
        f = 0.01 / RATING[k] if k in RATING else 1.0     # per rating point for crit and haste
        out[name] = {"healing_eq": round((v["hp_eq"] or 0.0) * f, 4), "healing_eq_se": round((v["hp_eq_se"] or 0.0) * f, 4),
                     "z": round(v["z"], 2) if v.get("z") is not None else None}
    return out


def haste_only(a, B, rec):
    out = json.loads(RECORD.read_text(encoding="utf-8"))
    seeds = list(range(HG.WEIGHT_SEED0, HG.WEIGHT_SEED0 + B["weight_seeds"]))
    for key, r in rec["specs"].items():
        if a.classes and r["class"] not in a.classes:
            continue
        bid, alloc, _ = HG.raid_pick(r["class"], r["spec"])
        gear, _ = lab_stats(r["sets"]["bis"]["gear"])
        row = out["specs"][key]
        keep = dict(HG.DELTA)
        for gcd in (False, True):
            os.environ["WOW_HL_HASTE_GCD"] = "1" if gcd else "0"
            lab = HG.Lab(r["class"], alloc, a.jobs)
            HG.DELTA.clear()
            HG.DELTA.update(healing=keep["healing"], haste_gear=HASTE_DELTA)
            try:
                w, _, _ = HG.measure_weights(lab, gear, seeds, B["weight_steps"], B["boot"])
            finally:
                HG.DELTA.clear()
                HG.DELTA.update(keep)
                lab.close()
            hr = clean(w)["haste_rating"]
            if gcd:
                row["haste_if_gcd_hasted"] = hr
            else:
                row["values"]["haste_rating"] = hr
        os.environ.pop("WOW_HL_HASTE_GCD", None)
        print(f"{r['class']:8s} {r['spec']:12s}: haste {row['values']['haste_rating']['healing_eq']:.3f}±{row['values']['haste_rating']['healing_eq_se']:.3f}, "
              f"with a hasted GCD {row['haste_if_gcd_hasted']['healing_eq']:.3f}", flush=True)
    out["deltas"]["haste_gear"] = HASTE_DELTA
    out["haste_date"] = datetime.date.today().isoformat()
    if not a.smoke:
        RECORD.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--jobs", type=int, default=10)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--haste-only", action="store_true", help="measure haste alone (both global-cooldown readings) into the record's specs")
    ap.add_argument("--tier", default="bis", choices=["bis", "prebis", "dungeon"],
                    help="(2026-12-01, the add-on order: two gear points) which of the spec's list sets the values are measured in")
    ap.add_argument("--record", default=None, help="the record to write (default heal-values.json; a gear point's own record)")
    a = ap.parse_args()
    global RECORD
    if a.record:
        RECORD = HERE / a.record
    B = dict(weight_seeds=40, weight_steps=4, boot=50) if a.smoke else dict(weight_seeds=800, weight_steps=12, boot=400)
    rec = json.loads(HG.RECORD.read_text(encoding="utf-8"))
    if a.haste_only:
        return haste_only(a, B, rec)
    today = datetime.date.today().isoformat()
    out = {"date": today, "budgets": B, "deltas": dict(HG.DELTA, haste_gear=HASTE_DELTA),
           "unit": "healing power per point (crit and haste: per rating point)", "specs": {}}
    # A run for some classes keeps the other specs' rows as they were measured, each with its own date (2026-11-16: `heal_values.py
    # druid` had written the druid's row alone, and addon_values.py then wrote the add-on file without the other four healers).
    prev = json.loads(RECORD.read_text(encoding="utf-8")) if a.classes and RECORD.exists() else {}
    kept = {k: dict(v, date=v.get("date") or prev.get("date")) for k, v in (prev.get("specs") or {}).items() if v.get("class") not in a.classes}
    if prev.get("haste_date"):
        out["haste_date"] = prev["haste_date"]
    seeds = list(range(HG.WEIGHT_SEED0, HG.WEIGHT_SEED0 + B["weight_seeds"]))
    HG.DELTA["haste_gear"] = HASTE_DELTA
    for key, r in rec["specs"].items():
        cls, spec = r["class"], r["spec"]
        if a.classes and cls not in a.classes:
            if key in kept:
                out["specs"][key] = kept.pop(key)
            continue
        bid, alloc, _ = HG.raid_pick(cls, spec)
        gear, st = lab_stats(r["sets"][a.tier]["gear"])
        row = {"class": cls, "spec": spec, "build": bid, "date": today, "gear": r["sets"][a.tier]["gear"], "tier": a.tier, "stats": gear,
               "fight": "the healer lab's fixed 300 s fight (its audit is an after-push item)"}
        for gcd in (False, True):
            os.environ["WOW_HL_HASTE_GCD"] = "1" if gcd else "0"
            lab = HG.Lab(cls, alloc, a.jobs)
            try:
                if not gcd:
                    w, c, cse = HG.measure_weights(lab, gear, seeds, B["weight_steps"], B["boot"])
                    row.update(capacity=round(c, 4), capacity_se=round(cse, 4), values=clean(w))
                    # (2026-12-14, the Delegator: every heal point carries output, output_per_point and pct_per_point) the raw capacity
                    # per healing point in this set, which addon_values reads when heal-gear.json's weights were measured at other stats
                    row.update(capacity_exact=c, healing_per_point=w["healing"]["w"], healing_per_point_se=w["healing"].get("se"))
                else:
                    keep = dict(HG.DELTA)
                    HG.DELTA.clear(); HG.DELTA.update(healing=keep["healing"], haste_gear=HASTE_DELTA)
                    try:
                        w, c, _ = HG.measure_weights(lab, gear, seeds, B["weight_steps"], B["boot"])
                    finally:
                        HG.DELTA.clear(); HG.DELTA.update(keep)
                    row["haste_if_gcd_hasted"] = clean(w)["haste_rating"]
            finally:
                lab.close()
        os.environ.pop("WOW_HL_HASTE_GCD", None)
        out["specs"][key] = row
        v = row["values"]
        print(f"{cls:8s} {spec:12s} {bid}: capacity {row['capacity']:.4f}; " + ", ".join(f"{k} {x['healing_eq']:.3f}±{x['healing_eq_se']:.3f}" for k, x in v.items())
              + f"; haste with a hasted GCD {row['haste_if_gcd_hasted']['healing_eq']:.3f}", flush=True)
    out["specs"].update(kept)   # rows of specs heal-gear.json no longer lists stay at the end
    if not a.smoke:
        RECORD.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
        n_kept = sum(1 for v in out["specs"].values() if a.classes and v.get("class") not in a.classes)
        print(f"wrote {RECORD.relative_to(HG.ROOT).as_posix()}" + (f" (kept the rows of {n_kept} other specs)" if n_kept else ""))


if __name__ == "__main__":
    main()
