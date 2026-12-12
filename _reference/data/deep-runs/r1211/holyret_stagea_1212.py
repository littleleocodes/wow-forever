"""Why Holy/Retribution True Pre-BiS went from "replaced" at stage A (+0.40% / +0.36% against the pushed main) to "kept on a tie" in the
confirm run (2026-12-12, the Delegator's question of 07:15). Stage A's main was not kept as a file; its rank version (copied to
r1211/stageA-versions/ at 07:15, before the confirm run's versions overwrote it) holds the pushed set plus Weakness Analyzer (slot 13) and
Arcanum of Focus on head and legs, and is taken as stage A's main. Races, full raid, 12,000 fights, seeds 1 and 2, on the lane's own bench
config (make_lists.keep_on_tie's): the pushed set; the pushed set + Weakness Analyzer (the confirm run's new main); + Arcanum of Focus only;
+ both (stage A's set as reconstructed); stage A's rank file as it is. Run after the lane (make_lists' environment).
-> r1211/holyret-stagea-1212.json"""
import argparse, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M  # noqa: E402
GT, G, R = M.GT, M.G, M.R
R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None))
s = next(x for x in M.specs(["paladin"], ["Hybrid Holy/Retribution"]) if x["spec"] == "Hybrid Holy/Retribution")
entry, tal = R.SPECS[s["cls"]][s["entry"]], M.talents_of(s, repo)
pushed = [dict(x) for x in GT.norm17(json.load(open(H / "before" / "tiers" / "paladin-hybrid-holy-retribution-prebis.gear.json",
                                                     encoding="utf-8"))["items"])]
rank = [dict(x) for x in GT.norm17(json.load(open(H / "stageA-versions" / "paladin-hybrid-holy-retribution-prebis-rank.gear.json",
                                                   encoding="utf-8"))["items"])]
wa = [dict(x) for x in pushed]; wa[13] = dict(rank[13])
focus = [dict(x) for x in pushed]
for i in (0, 8):
    focus[i] = dict(focus[i], enchant=rank[i]["enchant"])
both = [dict(x) for x in focus]; both[13] = dict(rank[13])
sets = {"pushed": pushed, "+ Weakness Analyzer": wa, "+ Arcanum of Focus x2": focus, "+ both (stage A, reconstructed)": both,
        "stage A rank file": rank}
out = {"entry": s["entry"], "fights": M.KEEP_FIGHTS, "dps": {}, "gains": {}}
for sd in (1, 2):
    rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in sets.items()],
                                         M.KEEP_FIGHTS, sd, "raid"), f"holyret-stagea-{sd}")
    out["dps"][sd] = {x: (rows.get(x) or {}).get("dps") for x in sets}
for x in sets:
    out["gains"][x] = [round(out["dps"][sd][x] / out["dps"][sd]["pushed"] - 1, 5) for sd in (1, 2)]
    print(f"{x:34s} " + " / ".join(f"{g:+.3%}" for g in out["gains"][x]), flush=True)
(H / "holyret-stagea-1212.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
