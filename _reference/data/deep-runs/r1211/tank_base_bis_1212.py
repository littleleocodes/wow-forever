"""Stage B's tank bases (2026-12-12, stage-b-design-1212.md section 2, approved by the Delegator at 11:44): the warrior's and the bear's pushed
True BiS sets with each item today's rules refuse swapped for the page's own Alliance alternative (tank_base_1212.py's way, for True BiS):
the Horde-only items as in their True Pre-BiS bases, and the warrior's Shoulders of Glory (a Tier 1 Malleable Essence craft whose pattern
the raid-material rule does not admit today) for Highlander's Plate Spaulders unless the refreshed rule admits it, in which case it stays.
Guard- and wear-checked (fatal), written under the pushed names to r1211/before-tank/tiers (tank_gear.py's WOW_FOREVER_BEFORE_DIR in stage T).
No simulation. --check prints only.
  python -u _reference/data/deep-runs/r1211/tank_base_bis_1212.py [--check]  -> r1211/tank-base-bis-1212.json"""
import argparse
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402

PUSHED, OUT = H / "before" / "tiers", H / "before-tank" / "tiers"
SWAPS = {
    ("warrior", "warrior-protection"): {"Outrider's Chain Leggings": ["Sentinel's Chain Leggings", "Legguards of Heroism"],
                                        "Shoulders of Glory": ["Highlander's Plate Spaulders"]},
    ("druid", "druid-feral-combat-tank"): {"Thrall's Resolve": ["Protector's Band", "Engraved Band", "Magni's Will"],
                                           "Rune of the Guard Captain": ["Cleansed Vilebranch Medallion", "Hand of Justice"]},
}
PAGE_IDS = {"Protector's Band": 19514, "Engraved Band": 260219, "Cleansed Vilebranch Medallion": 270275, "Sentinel's Chain Leggings": 22748}
R = GT.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
by_name = {}
for it in db.values():
    by_name.setdefault(it.get("name"), []).append(it["id"])
out, check = {}, "--check" in sys.argv
for (cls, stem), sw in SWAPS.items():
    name = f"{stem}-bis.gear.json"
    pushed = json.load(open(PUSHED / name, encoding="utf-8"))
    its = [dict(x) if x else {} for x in GT.norm17(pushed["items"])]
    refused0 = GT.list_guard(its, "bis", db, zones, repo, cls=cls)
    rows, kept = [], []
    for old, alts in sw.items():
        slot = next((i for i in range(17) if (db.get(its[i].get("id")) or {}).get("name") == old), None)
        if slot is None:
            raise SystemExit(f"STOP {name}: {old} is not in the pushed set")
        if not any(old in b for b in refused0):
            kept.append({"slot": slot, "item": old, "why": "today's rules admit it"})
            continue
        tried = []
        for alt in alts:
            ids = [PAGE_IDS[alt]] if alt in PAGE_IDS else by_name.get(alt) or []
            if len(ids) != 1:
                tried.append(f"{alt}: {len(ids)} items of that name")
                continue
            v = [dict(x) for x in its]
            v[slot] = {"id": ids[0]}
            e = its[slot].get("enchant")
            if e and GT.enchant_allowed(e, db[ids[0]].get("type"), "bis", zones):
                v[slot]["enchant"] = e
            bad = [b for b in GT.list_guard(v, "bis", db, zones, repo, cls=cls) + GT.wear_check(cls, v, db)
                   if not any(o in b for o in sw if o != old)]
            if bad:
                tried.append(f"{alt}: {bad[0]}")
                continue
            its = v
            rows.append({"slot": slot, "from": old, "to": alt, "id": ids[0], "enchant": v[slot].get("enchant"),
                         "why": next(b for b in refused0 if old in b), **({"passed_over": tried} if tried else {})})
            break
        else:
            raise SystemExit(f"STOP {name}: no Alliance alternative for {old} passes the guard: {tried}")
    bad = GT.list_guard(its, "bis", db, zones, repo, cls=cls) + GT.wear_check(cls, its, db)
    if bad:
        raise SystemExit(f"STOP {name}: the base breaks the rules: {bad}")
    out[name] = {"class": cls, "list": "bis", "swaps": rows, "kept": kept, "refused_in_pushed": refused0}
    print(name, "; ".join(f"slot {r['slot']} {r['from']} -> {r['to']} ({r['why']})" for r in rows)
          + ("; kept " + ", ".join(k["item"] for k in kept) if kept else ""), flush=True)
    if not check:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(json.dumps(dict(pushed, items=its, base="the pushed set, refused items swapped (tank_base_bis_1212.py)"),
                                           indent=1) + "\n", encoding="utf-8", newline="\n")
if not check:
    (H / "tank-base-bis-1212.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
print("bases:", len(out), "(check only)" if check else "written to " + str(OUT), flush=True)
