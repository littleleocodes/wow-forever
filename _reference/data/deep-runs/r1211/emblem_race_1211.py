"""Every trinket of the list's pool beside Eye of the Beast in Fire's Easy Pre-BiS faction sets as pushed (the user, 2026-12-11: the
Draconic Infused Emblem is "left off all list on GitHub"): 3,000 fights, then the best 14 at 12,000 on seeds 1 and 2, a full raid, pin
9774cb963, against the set as pushed (Smolderweb's Eye). Read only -> emblem-race-1211.json"""
import argparse, json, os, sys, pathlib
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
GT, G, R = M.GT, M.G, M.GT.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
s = next(x for x in M.specs(["mage"], ["Fire"]))
entry, tal = R.SPECS["mage"][s["entry"]], M.talents_of(s, repo)
B = pathlib.Path("F:/wow-forever/_reference/data/deep-runs/r1211/before")
out = {}
for side in ("alliance", "horde"):
    shown = GT.norm17(M.set_items(B / f"tiers-made-in-full/mage-fire-dungeon-{side}.gear.json"))
    pool = GT.pool_of("dungeon", zones, repo, side=side.capitalize())
    _, _, greedy = G.class_picker(repo, "mage", db, pool)
    worn = {x.get("id") for x in shown}
    its = [it for it in db.values() if it.get("type") == G.SLOT_TYPE[13] and it["id"] not in worn and greedy.fits(it, 13, {})]
    sets = {"shown": shown}
    for it in its:
        v = [dict(x) for x in shown]; v[13] = {"id": it["id"]}; sets[str(it["id"])] = v
    def race(labs, n, seed):
        r = {}
        for k in range(0, len(labs), 60):
            rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": sets[x]}} for x in ["shown"] + labs[k:k+60]], n, seed, "raid"), f"emblem-{side}-{seed}-{n}")
            r.update({x: (rows[x]["dps"], rows[x]["dps"] / rows["shown"]["dps"] - 1) for x in labs[k:k+60]}); r["shown"] = (rows["shown"]["dps"], 0)
        return r
    a = race([x for x in sets if x != "shown"], 3000, 1)
    top = sorted((x for x in a if x != "shown"), key=lambda x: -a[x][1])[:14]
    r1, r2 = race(top, 12000, 1), race(top, 12000, 2)
    out[side] = {"n": len(its), "shown": [round(r1["shown"][0], 2), round(r2["shown"][0], 2)],
                 "rows": sorted([[db[int(x)]["name"], round(r1[x][1], 5), round(r2[x][1], 5)] for x in top], key=lambda q: -q[1] - q[2])}
    print(side, len(its), "trinkets; shown", out[side]["shown"])
    for q in out[side]["rows"]: print("  ", q[0], f"{q[1]:+.2%} {q[2]:+.2%}")
pathlib.Path(__file__).with_name("emblem-race-1211.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
