"""rp3_efb_1214.py (re-pin step 3; the Delegator, 2026-12-14 15:5x): Elemental Focus Band (20682, an Abyssal lord's drop: a summoned
boss counts as a raid, the user's rule of 2026-12-01) out of the research set shaman-elemental-phase_1.p1opt.gear.json (the standard set
of the entries elemental-dps and stormcaller-dps: research races only; no page, list or guide holds it).

The slot's candidates: rings of the True BiS pool (gear_tiers.pool_of("bis"): no summoned or world boss) that the set can wear (not worn,
no shared unique key), the top 8 by the Elemental record's True BiS weights. Each is raced in the band's slot with the page's Elemental
pick in elemental-dps's raid setting (gear_opt.bench_cfg), 12,000 fights on seeds 1 and 2, with the band and the empty slot as
references; the best by the lower of its two seeds is written. Record r1211/rp3-efb-1214.json.

    python -u _reference/data/deep-runs/r1211/rp3_efb_1214.py [--write]"""
import argparse
import json
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
import paths  # noqa: E402

G, R = GT.G, GT.R
SET = D / "raidsim" / "gear_sets" / "forever" / "shaman-elemental-phase_1.p1opt.gear.json"
BAND, SLOT, TOP, FIGHTS = 20682, 11, 8, 12000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    filed = json.load(open(SET, encoding="utf-8"))
    items = GT.norm17(filed["items"])
    if items[SLOT].get("id") != BAND:
        print(f"slot {SLOT} holds {items[SLOT].get('id')}, not the band: nothing to do")
        return
    table = json.load(open(D / "deep-runs" / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"]
    bid = table["shaman|Elemental"]["pick"]["build"]
    b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", "shaman"), encoding="utf-8"))["builds"]}[bid]
    tal = R.talents_string(R.load_trees(repo, "shaman"), R.alloc_of(b))
    entry = R.SPECS["shaman"]["elemental-dps"]
    w = json.load(open(D / "raidsim" / "ml" / "shaman-elemental.json", encoding="utf-8"))["gear"]["bis"]["weights"]
    pool = GT.pool_of("bis", zones, repo)
    _, _, greedy = G.class_picker(repo, "shaman", db, pool)
    worn = {x.get("id") for i, x in enumerate(items) if x.get("id") and i != SLOT}
    uk = set().union(*[G.unique_keys(db[x["id"]]) for i, x in enumerate(items) if i != SLOT and x.get("id") in db] or [set()])
    cur = db[BAND]
    fits = [it for it in db.values() if it.get("type") == G.SLOT_TYPE[SLOT] and it["id"] not in worn and it["id"] != BAND and pool(it)
            and greedy.fits(it, SLOT, cur) and not (G.unique_keys(it) & uk)]
    fits.sort(key=lambda it: -G.value(it, w, SLOT))
    cands = {f"{it['id']}": it for it in fits[:TOP]}
    sets = {"band": items, "empty": [dict(x) if i != SLOT else {} for i, x in enumerate(items)]}
    for k, it in cands.items():
        v = [dict(x) for x in items]
        v[SLOT] = {"id": it["id"]}
        sets[k] = v
    res = {}
    for s in (1, 2):
        rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": k, "talents": tal, "gear_json": {"items": v}} for k, v in sets.items()],
                                             FIGHTS, s, "raid"), f"rp3-efb-{s}")
        res[s] = {k: (rows.get(k) or {}).get("dps") or 0.0 for k in sets}
    best = max(cands, key=lambda k: min(res[1][k], res[2][k]))
    rec = {"set": SET.relative_to(ROOT).as_posix(), "build": bid, "entry": "elemental-dps", "fights": FIGHTS, "slot": SLOT,
           "dps": {k: {"seed1": round(res[1][k], 2), "seed2": round(res[2][k], 2), "name": (db.get(int(k)) or {}).get("name") if k.isdigit()
                       else k} for k in sets},
           "chosen": {"id": int(best), "name": cands[best]["name"]}, "written": a.write}
    for k in sets:
        print(f"{rec['dps'][k]['name']:<40} {res[1][k]:8.2f} {res[2][k]:8.2f}  {min(res[1][k], res[2][k]) / min(res[1]['band'], res[2]['band']) - 1:+.2%}")
    print("chosen:", cands[best]["name"])
    if a.write:
        filed["items"] = [dict(x) if i != SLOT else {"id": int(best)} for i, x in enumerate(items)]
        filed["swap"] = (f"2026-12-14, re-pin step 3 (the Delegator): Elemental Focus Band (an Abyssal lord's drop) out; {cands[best]['name']} "
                         f"in, the best of the True BiS pool's top {TOP} rings by the Elemental weights on two seeds (r1211/rp3-efb-1214.json)")
        SET.write_text(json.dumps(filed, indent=1) + "\n", encoding="utf-8")
    (H / "rp3-efb-1214.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
