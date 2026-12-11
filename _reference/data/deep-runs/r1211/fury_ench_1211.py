"""Fury's True Pre-BiS after stage A's gains check stop (2026-12-11 13:01): the make kept the pushed items and changed three enchants
(helm, legs, boots), 0.18% below the pushed set on both seeds. Every mix of the three, 12,000 fights, seeds 1 and 2.  -> fury-ench-1211.json"""
import argparse, itertools, json, os, sys, pathlib
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
GT, G, R = M.GT, M.G, M.GT.R
R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
s = next(x for x in M.specs(["warrior"], ["Fury"]))
tal = M.talents_of(s, repo)
old = GT.norm17(M.set_items(pathlib.Path("before/tiers/warrior-fury-prebis.gear.json"))); new = GT.norm17(M.set_items(GT.set_path("warrior", "Fury", "prebis")))
d = [i for i in range(17) if old[i] != new[i]]; print(d)
sets = {}
for m in itertools.product("on", repeat=len(d)):
    v = [dict(x) for x in old]
    for i, c in zip(d, m):
        if c == "n": v[i] = dict(new[i])
    sets["".join(m)] = v
bad = {k: GT.list_guard(v, "prebis", db, zones, repo, cls="warrior") + GT.wear_check("warrior", v, db) for k, v in sets.items()}
out = {}
for seed in (1, 2):
    rows = G.run_bench(repo, G.bench_cfg(R.SPECS["warrior"][s["entry"]], repo, [{"label": k, "talents": tal, "gear_json": {"items": v}} for k, v in sets.items()], 12000, seed, "raid"), f"furyench-{seed}")
    out[seed] = {k: round(rows[k]["dps"], 2) for k in sets}
for k in sorted(sets, key=lambda k: -out[1][k] - out[2][k]): print(k, out[1][k], out[2][k], bad[k] or "legal")
json.dump({"slots": d, "dps": out, "bad": bad}, open("fury-ench-1211.json", "w"), indent=1)
g = json.load(open(s["record"], encoding="utf-8"))["gear"]["prebis"]
print(json.dumps(g.get("enchants"))[:2500]); print(json.dumps(g.get("enchant_consistency"))[:1500])
