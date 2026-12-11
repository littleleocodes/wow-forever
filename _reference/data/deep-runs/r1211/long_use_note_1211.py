"""The note line's number (the Delegator's ruling, 2026-12-11): the Arcanite Dragonling in each trinket slot of every damage spec's final True
Pre-BiS and True BiS set, full raid, 12,000 fights, seeds 1 and 2; the gain of the one fight it is used in. Run after the lists are final
(stage E); the simulator still plays it, only the pool leaves it out. -> long-use-note-1211.json"""
import argparse, json, os, pathlib, sys
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M
GT, G, R = M.GT, M.G, M.GT.R
R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
ITEM, out = 16022, {}
for s in M.specs([], []):
    tal = M.talents_of(s, repo)
    for t in ("prebis", "bis"):
        p = GT.set_path(s["cls"], s["spec"], t)
        if not p.exists(): continue
        base = GT.norm17(M.set_items(p)); sets = {"as listed": base}
        for i in (12, 13):
            v = [dict(x) for x in base]; v[i] = {"id": ITEM}; sets[f"slot {i}"] = v
        g = {}
        for seed in (1, 2):
            rows = G.run_bench(repo, G.bench_cfg(R.SPECS[s["cls"]][s["entry"]], repo, [{"label": k, "talents": tal, "gear_json": {"items": v}} for k, v in sets.items()], 12000, seed, "raid"), f"longuse-{seed}")
            g[seed] = {k: rows[k]["dps"] / rows["as listed"]["dps"] - 1 for k in sets if k != "as listed"}
        best = max(g[1], key=lambda k: min(g[1][k], g[2][k]))
        out[f"{s['cls']}|{s['spec']}|{t}"] = {"slot": int(best.split()[1]), "replaces": db.get(base[int(best.split()[1])].get("id"), {}).get("name"), "gain": [round(g[1][best], 5), round(g[2][best], 5)]}
        print(s["cls"], s["spec"], t, out[f"{s['cls']}|{s['spec']}|{t}"], flush=True)
json.dump({"item": ITEM, "name": "Arcanite Dragonling", "fights": 12000, "rows": out}, open(H / "long-use-note-1211.json", "w"), indent=1)
