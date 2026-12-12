"""The tank group screen (2026-12-12, the Delegator's yes of 11:44): stage T's four tank lists (warrior and bear, Easy and True Pre-BiS)
were made before the grouped confirm. For each refused change in their confirm record that puts one enchant on two or more slots: the
written set against the same set with the group's change, tank value, 12,000 fights on seeds 1 and 2 (stage T's keep-on-tie race); and the
joint check, every refused change together (on a slot with two, the better per-slot mean). Bar: ahead on both seeds, 0.2% on the mean.
Read only. -> r1211/tank-group-screen-1212.json and .md
    python _reference/data/deep-runs/r1211/tank_group_screen_1212.py"""
import argparse
import collections
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import tank_gear as TG  # noqa: E402

TG.GT = TG._load("gear_tiers_tank", D / "raidsim" / "gear_tiers.py")   # tank_gear's own copy, bound as its main() binds it
TG.G, TG.R = TG.GT.G, TG.GT.R
GT, R = TG.GT, TG.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
BAR = GT.CONFIRM_BAR
rep = json.load(open(H / "tank-report-1212.json", encoding="utf-8"))
rec = json.load(open(D / "raidsim" / "tank-gear.json", encoding="utf-8"))
TIER = {"Easy": "dungeon", "True Pre-BiS": "prebis"}
out, md = {"bar": BAR, "fights": TG.KEEP_FIGHTS, "lists": []}, []
for row in rep["rows"]:
    cls, lst = row["class"], row["list"]
    refused = [dict(c, slot=int(s), item=v["item"]) for s, v in (row.get("enchant_confirm") or {}).items() for c in v.get("changes") or []
               if not c.get("stands") and c.get("to_id")]
    best = {}
    for c in refused:
        if c["slot"] not in best or c["mean"] > best[c["slot"]]["mean"]:
            best[c["slot"]] = c
    groups = collections.defaultdict(list)
    for c in best.values():
        groups[c["to_id"]].append(c)
    groups = {k: v for k, v in groups.items() if len(v) >= 2}
    entry_name = TG.TANK_ENTRY[cls]
    e = R.SPECS[cls][entry_name]
    builds = {b["id"]: b for b in json.load(open(TG.paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}
    talents = R.talents_string(R.load_trees(repo, cls), R.alloc_of(builds[TG.page_pick(cls, entry_name, builds)]))
    ref = rec[cls]["reference"]
    held = [dict(x) for x in GT.norm17(json.load(open(D / "raidsim" / "gear_sets" / "forever" / "tiers" / row["file"], encoding="utf-8"))["items"])]

    def change(cs):
        v, used, miss = [dict(x) for x in held], [], []
        for c in cs:
            i = c["slot"]
            if v[i].get("id") and (db.get(v[i]["id"]) or {}).get("name") == c["item"]:
                v[i]["enchant"] = c["to_id"]
                used.append(i)
            else:
                miss.append(i)
        return v, used, miss

    sets, info = {"held": held}, {}
    for k, cs in groups.items():
        lab = f"{cs[0]['to']} on slots {'+'.join(str(c['slot']) for c in sorted(cs, key=lambda c: c['slot']))}"
        sets[lab], u, m = change(cs)
        info[lab] = {"per_slot_mean": [c["mean"] for c in cs], "slots_changed": u, "slots_not_worn": m}
    if best:
        sets["joint: every refused change"], u, m = change(list(best.values()))
        info["joint: every refused change"] = {"changes": len(best), "slots_changed": u, "slots_not_worn": m}
    res = {"class": cls, "list": lst, "file": row["file"], "results": {}}
    if len(sets) > 1:
        r = {sd: TG.tank_rows(e, repo, talents, ref, sets, sd, f"tank-group-screen-{cls}-{TIER[lst]}-{sd}") for sd in (1, 2)}
        for lab in sets:
            if lab == "held":
                continue
            g = [round(r[sd][lab]["value"] / r[sd]["held"]["value"] - 1, 5) for sd in (1, 2)]
            ok = g[0] > 0 and g[1] > 0 and (g[0] + g[1]) / 2 >= BAR
            res["results"][lab] = dict(info[lab], gains=g, mean=round(sum(g) / 2, 5), clears=ok)
            print(f"{cls} {lst}: {lab}: {g[0]:+.3%} / {g[1]:+.3%} {'CLEARS' if ok else '-'}", flush=True)
    else:
        print(f"{cls} {lst}: no refused change", flush=True)
    out["lists"].append(res)
(H / "tank-group-screen-1212.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
md = ["# The tank group screen (2026-12-12)", "",
      f"Stage T's written sets against the same set with a refused same-enchant group (and the joint check). Tank value, "
      f"{TG.KEEP_FIGHTS:,} fights, seeds 1 and 2; the bar: ahead on both and {BAR:.1%} on the mean.", "",
      "| Tank | List | Change | Per-slot mean | Seed 1 | Seed 2 | Mean | Clears |", "|---|---|---|---|---|---|---|---|"]
for x in out["lists"]:
    for lab, v in x["results"].items():
        ps = ", ".join(f"{m:+.3%}" for m in v.get("per_slot_mean", [])) or "-"
        md.append(f"| {x['class']} | {x['list']} | {lab} | {ps} | {v['gains'][0]:+.3%} | {v['gains'][1]:+.3%} | {v['mean']:+.3%} | "
                  f"{'yes' if v['clears'] else 'no'} |")
(H / "tank-group-screen-1212.md").write_text("\n".join(md) + "\n", encoding="utf-8")
