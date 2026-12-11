"""Every item of the simulator's database in Easy Pre-BiS and True Pre-BiS (all, without PvP, per faction) by the rules of the given data folder.
    python pool_dump_1211.py <_reference/data folder> <out.json>      (WOW_FOREVER_SIM names the simulator)"""
import argparse, json, pathlib, sys
DATA = pathlib.Path(sys.argv[1]).resolve()
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
import gear_tiers as GT  # noqa: E402
import gear_lists as GL  # noqa: E402
R = GT.R
R.set_game("forever")
import os
repo = pathlib.Path(os.environ["WOW_FOREVER_SIM"])
R.repo_path = lambda a=None: repo   # the item database only, no bench run
db, zones = GT.load_db(repo)
ctx = GT.rules_ctx(zones, repo)
out = {"repo": str(repo), "items": {}}
for iid, it in db.items():
    l = [x for x in ("dungeon", "prebis") if GL.in_list(it, x, ctx)]
    out["items"][iid] = {"name": it.get("name"), "lists": l, "pvp": [x for x in l if GL.pvp_only(it, x, ctx)], "side": GL.faction_of(it, ctx),
                         "kinds": [list(k) for k in GL.item_kinds(it, ctx)], "type": it.get("type"), "armor": it.get("armorType"), "wt": it.get("weaponType"),
                         "ht": it.get("handType"), "rt": it.get("rangedWeaponType"), "ilvl": GL.ilvl(it), "q": it.get("quality"), "cls": it.get("classAllowlist"),
                         "stats": json.dumps([it.get("scalingOptions"), it.get("itemEffects"), it.get("weaponSpeed"), it.get("setName")], sort_keys=True)}
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"))
print(len(out["items"]), {x: sum(x in v["lists"] for v in out["items"].values()) for x in ("dungeon", "prebis")})
