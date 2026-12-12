"""The tank stage's bases (2026-12-12, the Delegator's decision of 03:45): each pushed tank set of Easy and True Pre-BiS with its Horde-only
items swapped for the page's own Alliance alternative (the fold's "Alliance:" entry; where a swap breaks the guard, the fold's next
alternative, said in the record), guard- and wear-checked (fatal), written under the pushed names to r1211/before-tank/tiers, where
tank_gear.py reads them (WOW_FOREVER_BEFORE_DIR) as the set before the lane, the confirm step's counterpart and keep-on-tie's base.
No simulation: tank_gear.py measures each base against its pushed set (WOW_FOREVER_PUSHED_DIR). --check prints only.
  python -u _reference/data/deep-runs/r1211/tank_base_1212.py [--check]  -> r1211/tank-base-1212.json"""
import argparse, json, os, pathlib, sys
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
PUSHED, OUT = H / "before" / "tiers", H / "before-tank" / "tiers"
# the Delegator's approved swaps: the Horde-only item -> the fold's Alliance alternatives in the page's order
SWAPS = {
    ("warrior", "warrior-protection", "dungeon"): {"Legionnaire's Band": ["Protector's Band", "Ezra's Seal of Authenticity"]},
    ("warrior", "warrior-protection", "prebis"): {"Outrider's Chain Leggings": ["Sentinel's Chain Leggings", "Legguards of Heroism"]},
    ("druid", "druid-feral-combat-tank", "dungeon"): {"Thrall's Resolve": ["Protector's Band", "Engraved Band"],
                                                       "Legionnaire's Band": ["Protector's Band", "Engraved Band"],
                                                       "Rune of the Guard Captain": ["Smolderweb's Eye", "Hand of Justice"]},
    ("druid", "druid-feral-combat-tank", "prebis"): {"Thrall's Resolve": ["Protector's Band", "Engraved Band", "Magni's Will"],
                                                      "Rune of the Guard Captain": ["Cleansed Vilebranch Medallion", "Hand of Justice"]},
}
# the item ids the pages link (several items share a name: five "Protector's Band")
PAGE_IDS = {"Protector's Band": 19514, "Engraved Band": 260219, "Smolderweb's Eye": 13213, "Cleansed Vilebranch Medallion": 270275,
            "Sentinel's Chain Leggings": 22748, "Ezra's Seal of Authenticity": 276396}
R = GT.R; R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
by_name = {}
for it in db.values():
    by_name.setdefault(it.get("name"), []).append(it["id"])
out, check = {}, "--check" in sys.argv
for (cls, stem, tier), sw in SWAPS.items():
    name = f"{stem}-{tier}.gear.json"
    pushed = json.load(open(PUSHED / name, encoding="utf-8"))
    its = [dict(x) if x else {} for x in GT.norm17(pushed["items"])]
    rows = []
    for old, alts in sw.items():
        slot = next((i for i in range(17) if (db.get(its[i].get("id")) or {}).get("name") == old), None)
        if slot is None:
            raise SystemExit(f"STOP {name}: {old} is not in the pushed set")
        tried = []
        for alt in alts:
            ids = [PAGE_IDS[alt]] if alt in PAGE_IDS else by_name.get(alt) or []
            if len(ids) != 1:
                tried.append(f"{alt}: {len(ids)} items of that name")
                continue
            v = [dict(x) for x in its]
            v[slot] = {"id": ids[0]}
            e = its[slot].get("enchant")
            if e and GT.enchant_allowed(e, db[ids[0]].get("type"), tier, zones):
                v[slot]["enchant"] = e
            bad = [b for b in GT.list_guard(v, tier, db, zones, repo, cls=cls) + GT.wear_check(cls, v, db)
                   if not any(o in b for o in sw if o != old)]   # the other Horde items still waiting for their swap are not this swap's fault
            if bad:
                tried.append(f"{alt}: {bad[0]}")
                continue
            its = v
            rows.append({"slot": slot, "from": old, "to": alt, "id": ids[0], "enchant": v[slot].get("enchant"),
                         **({"passed_over": tried} if tried else {})})
            break
        else:
            raise SystemExit(f"STOP {name}: no Alliance alternative for {old} passes the guard: {tried}")
    bad = GT.list_guard(its, tier, db, zones, repo, cls=cls) + GT.wear_check(cls, its, db)
    if bad:
        raise SystemExit(f"STOP {name}: the base breaks the rules: {bad}")
    out[name] = {"class": cls, "list": tier, "swaps": rows}
    print(name, "; ".join(f"slot {r['slot']} {r['from']} -> {r['to']}" + (f" (passed over {r['passed_over']})" if r.get("passed_over") else "")
                          for r in rows), flush=True)
    if not check:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(json.dumps(dict(pushed, items=its, base="the pushed set, Horde-only items swapped (tank_base_1212.py)"),
                                           indent=1) + "\n", encoding="utf-8")
if not check:
    (H / "tank-base-1212.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("bases:", len(out), "(check only)" if check else "written to " + str(OUT), flush=True)
