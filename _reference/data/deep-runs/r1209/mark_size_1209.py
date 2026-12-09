"""Size of the Hunter's Mark bias (2026-12-09, the Delegator's R35 condition (a)): each hunter raid pick in the page setting and its
page record's True Pre-BiS set, as raced and with +30 ranged attack power (rank 4's +90 against the patched +60), same fights, seed 1,
10,000 fights. Reads only; the bench config goes to the simulator checkout's bench/ folder; nothing in the repository is written."""
import argparse
import json
import sys

DATA = "F:/wow-forever/_reference/data"
sys.path[:0] = [DATA + "/raidsim", DATA]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402
import paths  # noqa: E402
import page_tiers as PT  # noqa: E402

R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
table = json.load(open(DATA + "/deep-runs/m1125/pick-table-1201.json", encoding="utf-8"))["table"]
trees = R.load_trees(repo, "hunter")
builds = {x["id"]: x for x in json.load(open(paths.builds_json("forever", "hunter"), encoding="utf-8"))["builds"]}
out = {}
for key, row in sorted(table.items()):
    if not key.startswith("hunter|"):
        continue
    pk = row["pick"]
    spec = key.split("|")[1]
    entry = R.SPECS["hunter"][pk["entry"]]
    page = json.load(open(paths.raidsim_dir("hunter") / f"{pk['entry']}-page.json", encoding="utf-8"))
    pr = next(x for x in page["results"] if x["label"] == pk["build"])
    items = json.load(open("F:/wow-forever/" + pr["gear"]["file"], encoding="utf-8"))["items"]
    bag = PS.list_bag("hunter", spec, "prebis")
    tt = PS.target_type("hunter", {pk["build"]: items})
    tal = R.talents_string(trees, R.alloc_of(builds[pk["build"]]))
    cfg = PS.page_config("hunter", pk["entry"], entry, repo, 10000, tt, bag)
    cfg.update(seed=R.sim_seed(1), builds=[
        {"label": "as", "talents": tal, "gear_json": {"items": items}},
        {"label": "rank4", "talents": tal, "gear_json": {"items": items}, "bonus_stats": {"StatRangedAttackPower": 30.0}}])
    r = PT.bench(repo, cfg, f"marksize-{pk['build']}")
    a, b = r["as"]["dps"], r["rank4"]["dps"]
    out[key] = {"build": pk["build"], "entry": pk["entry"], "page": pr["dps"]["page"], "seed1_as": a, "seed1_rank4": b, "gain": b / a - 1}
    print(f"{key}: {pk['build']} {a:.1f} -> {b:.1f} ({b / a - 1:+.2%}); page {pr['dps']['page']}", flush=True)
json.dump(out, open("C:/Users/leohu/AppData/Local/Temp/claude/s/536260061035/scratchpad/mark_size.json", "w"), indent=1)
