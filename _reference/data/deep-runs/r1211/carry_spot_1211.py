"""The carried sets' spot test (the Delegator, 2026-12-11): five of the versions carried in stage A made in full, raced against the carried
set (12,000 fights, seeds 1 and 2). A full make 0.5% ahead on both seeds in any of the five: carrying is off (exit 1). Fire's carried sets
come first (one), the rest by random.Random(20261211). The carried file and the spec's record stay as they were. Record carry-spot-1211.json.
    WOW_FOREVER_BEFORE_DIR=... python carry_spot_1211.py"""
import argparse, json, os, random, shutil, sys, time, pathlib
os.environ.setdefault("WOW_FOREVER_BEFORE_DIR", "F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers")
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
GT, R, G = M.GT, M.GT.R, M.G
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
OUT = pathlib.Path(__file__).with_name("carry-spot-1211.json")
pool = []
for s in M.specs([], []):
    for k, g in (json.load(open(s["record"], encoding="utf-8")).get("gear") or {}).items():
        if (g.get("carried") or {}).get("on", "") >= "2026-12-11":
            pool.append((s["cls"], s["spec"], k))
pool.sort()
rng = random.Random(20261211)
fire = [p for p in pool if p[:2] == ("mage", "Fire")]
first = [p for p in fire if p[2].endswith("nopvp")] or fire
take = first[:1]
rest = [p for p in pool if p not in take]
rng.shuffle(rest)
take += rest[:5 - len(take)]
out = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {"pool": [list(p) for p in pool], "rows": []}
have = {tuple(r["key"]) for r in out["rows"]}
print(len(pool), "carried; the five:", take, flush=True)
for c, n, k in take:
    if (c, n, k) in have:
        continue
    s = next(x for x in M.specs([c], [n]))
    tier, suf = k.split("-", 1)
    kw = {"nopvp": suf.startswith("nopvp"), "rank": suf == "rank", "side": next((x for x in ("Alliance", "Horde") if x.lower() in suf), None)}
    p = GT.set_path(c, n, tier, **kw)
    keep_ = p.with_suffix(".carried.bak")
    shutil.copyfile(p, keep_)
    carried = M.set_items(p)
    t0 = time.time()
    try:
        tal = M.talents_of(s, repo)
        before = os.environ.pop("WOW_FOREVER_BEFORE_DIR")
        try:
            r = GT.make(c, n, tier, s["entry"], tal, s["build"], repo, db, zones, GT.args_ns(), **kw,
                        **({"full_set": M.set_items(GT.set_path(c, n, tier))} if kw["rank"] or kw["side"] else {}))
        finally:
            os.environ["WOW_FOREVER_BEFORE_DIR"] = before
        made = r["items"]
    finally:
        shutil.move(keep_, p)
    g = []
    for seed in (1, 2):
        rows = G.run_bench(repo, G.bench_cfg(R.SPECS[c][s["entry"]], repo, [{"label": x, "talents": tal, "gear_json": {"items": GT.norm17(v)}}
                           for x, v in (("carried", carried), ("full", made))], 12000, seed, "raid"), f"spot-{seed}")
        g.append(round(rows["full"]["dps"] / rows["carried"]["dps"] - 1, 5))
    row = {"key": [c, n, k], "gain_full_over_carried": g, "minutes": round((time.time() - t0) / 60, 1), "same": M.same_set(carried, made),
           "diff": [[i, (db.get(x.get("id")) or {}).get("name"), (db.get(y.get("id")) or {}).get("name")] for i, (x, y) in
                    enumerate(zip(GT.norm17(carried), GT.norm17(made))) if x.get("id") != y.get("id")]}
    out["rows"].append(row)
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(row, flush=True)
bad = [r["key"] for r in out["rows"] if min(r["gain_full_over_carried"]) >= 0.005]
print("=== done:", "CARRYING IS OFF: " + str(bad) if bad else "every carried set within 0.5% of its full make", flush=True)
sys.exit(1 if bad else 0)
