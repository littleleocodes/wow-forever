"""Does an arcanum pair (head and legs) race the same one slot at a time as together? (2026-12-12, after the confirm run: its enchant step
races one slot at a time, and Holy/Retribution's Arcanum of Focus pair read +0.066% a slot there against +0.32% together in
holyret_stagea_1212.py.) Full raid, 12,000 fights (the confirm step's), seeds 1 and 2, the pushed set of each spec with the change on the
head alone, the legs alone and both: Retribution True Pre-BiS (Lesser Arcane Amalgamation -> Arcanum of Rapidity, a change that stood in
the confirm run) and Holy/Retribution True Pre-BiS (Arcanum of Rapidity -> Arcanum of Focus, refused). Run in make_lists' environment.
-> r1211/arcanum-pairs-1212.json"""
import json
import pathlib
import sys
import argparse

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M  # noqa: E402

GT, G, R = M.GT, M.G, M.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
# the ids from the sets themselves: Holy/Retribution's pushed head wears Arcanum of Rapidity, stage A's rank file Arcanum of Focus
_hr = lambda f: GT.norm17(json.load(open(H / f, encoding="utf-8"))["items"])  # noqa: E731
RAPIDITY = _hr("before/tiers/paladin-hybrid-holy-retribution-prebis.gear.json")[0]["enchant"]
FOCUS = _hr("stageA-versions/paladin-hybrid-holy-retribution-prebis-rank.gear.json")[0]["enchant"]
CASES = [("Retribution", "paladin-retribution-prebis.gear.json", RAPIDITY),
         ("Hybrid Holy/Retribution", "paladin-hybrid-holy-retribution-prebis.gear.json", FOCUS)]
out = {"fights": M.KEEP_FIGHTS, "enchants": {"rapidity": RAPIDITY, "focus": FOCUS}, "specs": {}}
for spec, f, to in CASES:
    s = next(x for x in M.specs(["paladin"], [spec]) if x["spec"] == spec)
    entry, tal = R.SPECS[s["cls"]][s["entry"]], M.talents_of(s, repo)
    own = [dict(x) for x in GT.norm17(json.load(open(H / "before" / "tiers" / f, encoding="utf-8"))["items"])]
    sets = {"pushed": own}
    for lab, slots in (("head", (0,)), ("legs", (8,)), ("both", (0, 8))):
        v = [dict(x) for x in own]
        for i in slots:
            v[i]["enchant"] = to
        sets[lab] = v
    res = {"own": [own[0].get("enchant"), own[8].get("enchant")], "to": to, "dps": {}, "gains": {}}
    for sd in (1, 2):
        rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in sets.items()],
                                             M.KEEP_FIGHTS, sd, "raid"), f"arcanum-pairs-{sd}")
        res["dps"][sd] = {x: (rows.get(x) or {}).get("dps") for x in sets}
    for x in sets:
        res["gains"][x] = [round(res["dps"][sd][x] / res["dps"][sd]["pushed"] - 1, 5) for sd in (1, 2)]
        print(f"{spec:26s} {x:7s} " + " / ".join(f"{g:+.3%}" for g in res["gains"][x]), flush=True)
    out["specs"][spec] = res
(H / "arcanum-pairs-1212.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
