"""The Delegator's screen of 2026-12-11 (the user: the Draconic Infused Emblem "is left off all list on GitHub"): every item a list's main
set wears that is in NEITHER of its faction versions while no side owns it. Pushed sets (r1211/before/tiers) and, where the lane made the
main again, whether the main kept its pushed set. Read only. Writes main-item-screen-1211.json.
    python main_item_screen_1211.py"""
import argparse, json, os, sys, pathlib
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
GT, R, GL = M.GT, M.GT.R, M.GL
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
ctx = GT.rules_ctx(zones, repo)
B = pathlib.Path("F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers")
T = pathlib.Path("F:/wow-forever/_reference/data/raidsim/gear_sets/forever/tiers")
out = []
n = 0
for s in M.specs([], []):
    for tier in ("dungeon", "prebis", "bis"):
        mp = GT.set_path(s["cls"], s["spec"], tier)
        sp = [GT.set_path(s["cls"], s["spec"], tier, side=x) for x in ("Alliance", "Horde")]
        main, A, H = (M.set_items(B / p.name) if (B / p.name).exists() else None for p in (mp, *sp))
        if not (main and A and H):
            continue
        n += 1
        ids = lambda v: {x["id"] for x in v if x.get("id")}
        for i, x in enumerate(GT.norm17(main)):
            iid = x.get("id")
            if iid and iid not in ids(A) and iid not in ids(H) and GL.faction_of(db[iid], ctx) is None if iid in db else False:
                nm = lambda v: (db.get(GT.norm17(v)[i].get("id")) or {}).get("name")
                out.append({"class": s["cls"], "spec": s["spec"], "list": tier, "slot": i, "item": iid, "name": db[iid]["name"],
                            "alliance": nm(A), "horde": nm(H), "main_kept": M.same_set(main, M.set_items(T / mp.name))})
p = pathlib.Path(__file__).with_name("main-item-screen-1211.json")
p.write_text(json.dumps({"pairs": n, "hits": out}, indent=1) + "\n", encoding="utf-8")
print(n, "main sets with faction versions;", len(out), "items;", len({(o["class"], o["spec"], o["list"]) for o in out}), "lists")
for o in out:
    print(o["class"], o["spec"], o["list"], o["slot"], o["name"], "->", o["alliance"], "/", o["horde"], "" if o["main_kept"] else "(main remade)")
