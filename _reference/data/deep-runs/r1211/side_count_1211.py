import argparse, collections, json, os, sys, pathlib
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
GT, G, R, GL = M.GT, M.G, M.GT.R, M.GL
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo); ctx = GT.rules_ctx(zones, repo)
fp = M.MF.fingerprint()
tot = collections.Counter(); horde = []; mins = collections.defaultdict(list); have = collections.Counter()
for s in M.specs([], []):
    rec = json.load(open(s["record"], encoding="utf-8"))
    for tier in ("dungeon", "prebis", "bis"):
        g = (rec.get("gear") or {}).get(tier)
        its = M.set_items(GT.set_path(s["cls"], s["spec"], tier))
        if not g or not its: continue
        new = g.get("maker_fp") == fp
        of = M.one_faction(its, db, ctx)
        hs = [n for _, n, f in of if f == "Horde"]; al = [n for _, n, f in of if f == "Alliance"]
        tot[(tier, "new" if new else "old")] += 1
        tot[(tier, "new" if new else "old", "horde" if hs else "alliance only" if al else "none")] += 1
        if hs and new: horde.append((s["cls"], s["spec"], tier, hs))
        for k in (f"{tier}-alliance", f"{tier}-horde", f"{tier}-nopvp", f"{tier}-rank", f"{tier}-nopvp-alliance", f"{tier}-nopvp-horde"):
            v = (rec.get("gear") or {}).get(k)
            if v and GT.SETS.joinpath(pathlib.Path(v.get("gear","x")).name).exists():
                have[k] += 1; mins[k].append(v.get("minutes") or 0)
for k in sorted(tot, key=str): print(k, tot[k])
for h in horde: print("H", h)
for k in sorted(have): print(k, have[k], "recorded minutes", round(sum(mins[k]), 0))
