"""heal_guard2_1214.py (re-pin step 3, the Delegator's go of 2026-12-14: guard 2's slots, heal_gear's code untouched; druid Easy first).

heal_gear.py chose each healer list with the weights measured at its first set; heal_values.py measures them at the set the list holds.
For every healer spec and list (Easy, True Pre-BiS, True BiS):
1. the current-stat weights from the list's heal-values record (heal_weights_check_1214.cur_weights: healing-power equivalents x capacity
   per healing point at the current set);
2. heal_gear.choose() on the list's own pool with them; the same set (rings and trinkets in either order) -> "same";
3. otherwise the candidate must pass the list's guard (gear_tiers.list_guard); then it races the current file on capacity (the healer
   lab's tail mean, heal_gear.Lab) on two disjoint seed blocks of heal_gear's verify budget (1,000 seeds, 10 steps each), the page's pick;
4. taken only when ahead by 0.5% on both blocks, else "kept". A taken set is written (its file and heal-gear.json's sets entry, with the
   race), and heal_values.py measures that list again afterwards (the lane's next step reads `remeasure`).
Record r1211/heal-guard2-1214.json: per list the named slots, both capacities per block, the verdict.

    python -u _reference/data/deep-runs/r1211/heal_guard2_1214.py [--jobs 6]"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(HERE), str(DATA), str(DATA / "heallab")]
import heal_gear as HG  # noqa: E402
import heal_weights_check_1214 as HW  # noqa: E402

OUT = HERE / "heal-guard2-1214.json"
POINTS = {"dungeon": "heal-values-easy.json", "prebis": "heal-values.json", "bis": "heal-values-bis-1214.json"}
BAR = 0.005
BLOCKS = (HG.VERIFY_SEED0 + 100_000, HG.VERIFY_SEED0 + 200_000)   # disjoint from heal_gear's own verify seeds
SEEDS, STEPS = HG.FULL["verify_seeds"], HG.FULL["verify_steps"]


def same(a, b):
    a, b = HG.GT.norm17(a), HG.GT.norm17(b)
    key = lambda x: json.dumps(x or {}, sort_keys=True)   # noqa: E731
    for pair in ((10, 11), (12, 13)):
        if sorted(key(a[i]) for i in pair) == sorted(key(b[i]) for i in pair):
            b = list(b)
            for i in pair:
                b[i] = a[i]
    return [i for i in range(17) if key(a[i]) != key(b[i])], b


def main():
    import importlib.util
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    import tables  # noqa: F401  the healer lab's modules first, as heal_gear.main loads them
    import heal_worker  # noqa: F401
    s = importlib.util.spec_from_file_location("gear_tiers", DATA / "raidsim" / "gear_tiers.py")
    HG.GT = importlib.util.module_from_spec(s)
    s.loader.exec_module(HG.GT)
    sys.path.insert(0, str(DATA / "raidsim"))
    HW.HG = HG
    gs = HG.GT.load_db(HG.repo())
    db = HG.sim_db()["items"]
    hgr = json.load(open(HG.RECORD, encoding="utf-8"))
    rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {"lists": {}}
    rec.update(bar=BAR, blocks=list(BLOCKS), seeds=SEEDS, steps=STEPS, rule="taken only when ahead by 0.5% on both seed blocks")
    order = sorted(((k, t) for k in hgr["specs"] for t in HG.TIERS), key=lambda kt: (kt != ("druid|Restoration", "dungeon"),
                                                                                    list(hgr["specs"]).index(kt[0]), HG.TIERS.index(kt[1])))
    nm = lambda x: (db.get(x.get("id")) or {}).get("name") if x and x.get("id") else None   # noqa: E731
    for key, tier in order:
        lk = f"{key}|{tier}"
        if (rec["lists"].get(lk) or {}).get("verdict"):
            continue
        h = hgr["specs"][key]
        cls, spec = h["class"], h["spec"]
        hv = (json.load(open(DATA / "heallab" / POINTS[tier], encoding="utf-8"))["specs"]).get(key)
        if not hv or hv.get("healing_per_point") is None or hv.get("gear") != h["sets"][tier]["gear"]:
            raise SystemExit(f"heal_guard2: {lk}: {POINTS[tier]} has no current measurement of {h['sets'][tier]['gear']}")
        wc = HW.cur_weights(hv)
        path = ROOT / h["sets"][tier]["gear"]
        filed = json.load(open(path, encoding="utf-8"))
        now = filed["items"]
        g0, g1 = HG.lab_gear(HG.gear_stats(now)), HG.lab_gear(hv["stats"])
        if any(abs(g0[k] - g1[k]) > 1e-6 for k in HG.LAB_KEYS):
            raise SystemExit(f"heal_guard2: {lk}: the file's stats are not the ones heal_values measured")
        pool = HG.GT.pool_of(tier, gs[1])
        pick, notes = HG.choose(cls, HG.admissible(cls, tier, pool), wc, tier, gs[1])
        diff, pick = same(now, pick)
        out = {"set": h["sets"][tier]["gear"], "weights_now": wc}
        if not diff:
            rec["lists"][lk] = dict(out, verdict="same", slots=[])
            print(f"{lk}: choose() with the current weights picks the file's set", flush=True)
            OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
            continue
        slots = [{"slot": i, "now": nm(HG.GT.norm17(now)[i]), "now_enchant": (HG.GT.norm17(now)[i] or {}).get("enchant"),
                  "pick": nm(pick[i]), "pick_enchant": (pick[i] or {}).get("enchant")} for i in diff]
        bad = HG.GT.list_guard(HG.GT.norm17(pick), tier, gs[0], gs[1], HG.repo(), cls=cls)
        if bad:
            rec["lists"][lk] = dict(out, verdict="refused by the guard", slots=slots, refused=bad[:6])
            print(f"{lk}: the candidate is refused ({bad[0]})", flush=True)
            OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
            continue
        _, alloc, _ = HG.raid_pick(cls, spec)
        lab = HG.Lab(cls, alloc, min(a.jobs, 6))
        try:
            caps = {}
            for b in BLOCKS:
                c = lab.caps({"now": HG.lab_gear(HG.gear_stats(now)), "pick": HG.lab_gear(HG.gear_stats(pick))}, list(range(b, b + SEEDS)), STEPS)
                caps[str(b)] = {k: HG.tail_mean(v) for k, v in c.items()}
        finally:
            lab.close()
        gains = [caps[str(b)]["pick"] / caps[str(b)]["now"] - 1 for b in BLOCKS]
        take = all(g >= BAR for g in gains)
        r = dict(out, slots=slots, capacities=caps, gains=[round(g, 5) for g in gains], verdict="taken" if take else "kept")
        print(f"{lk}: {len(diff)} slots; capacity {gains[0]:+.2%} / {gains[1]:+.2%} -> {r['verdict']}", flush=True)
        if take:
            path.write_text(json.dumps(dict(filed, items=pick, maker_fp=HG.GT.MF.fingerprint(),
                                            guard2="heal_guard2_1214.py: choose() with the weights at the current set, 0.5% on two seed blocks"),
                                       indent=1) + "\n", encoding="utf-8")
            names, ilvl, rows = HG.describe(pick)
            ctx = HG.GT.rules_ctx(gs[1], HG.repo())
            hgr = json.load(open(HG.RECORD, encoding="utf-8"))
            e = hgr["specs"][key]["sets"][tier]
            e.update(items=pick, names=names, ilvl=ilvl, rows=rows, stats=HG.gear_stats(pick), notes=notes, maker_fp=HG.GT.MF.fingerprint(),
                     guard2={k: r[k] for k in ("slots", "capacities", "gains")},
                     kinds={str(i): [k for k, _ in HG.GT.GL.item_kinds(gs[0][x["id"]], ctx)] for i, x in enumerate(pick)
                            if x and x.get("id") in gs[0]})
            HG.RECORD.write_text(json.dumps(hgr, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            rec.setdefault("remeasure", [])
            if [cls, tier] not in rec["remeasure"]:
                rec["remeasure"].append([cls, tier])
        rec["lists"][lk] = r
        OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    import paths
    for cls in sorted({c for c, _ in rec.get("remeasure") or []}):   # heal_gear's per-class gear page from the record as it stands
        (paths.heallab_dir(cls) / "gear.md").write_text(HG.render(cls, json.load(open(HG.RECORD, encoding="utf-8"))), encoding="utf-8")
    n = {v: sum(1 for x in rec["lists"].values() if x["verdict"] == v) for v in ("same", "kept", "taken", "refused by the guard")}
    print(f"heal_guard2: {n}; remeasure {rec.get('remeasure') or []}")


if __name__ == "__main__":
    main()
