"""The group screen (2026-12-12, the Delegator's decision of 10:58): before the confirm step learns to race same-enchant groups, race each
refused group on the set the confirm run wrote, to see which lists a grouped confirm could change. Read only (the tier files and the
confirm record); bench configs under their own tags.
For each list of the confirm record with a refused change that puts one enchant on two or more slots: the written set (the list's tier
file as the confirm run left it) against the same set with the group's change on every slot of the group whose item the set still
wears; and the joint check, every refused change of the list applied together. Full raid, 12,000 fights (the confirm step's), seeds 1
and 2. The bar is the confirm step's: ahead on both seeds and 0.2% or more on the mean.
    python _reference/data/deep-runs/r1211/group_screen_1212.py      (make_lists' environment)
-> r1211/group-screen-1212.json and .md"""
import argparse
import collections
import json
import pathlib
import sys

BASE = "counterpart" if "--counterpart" in sys.argv else "held"   # --counterpart: the confirm's own base, for the replaced lists
SUF = "" if BASE == "held" else "-counterpart"
ONLY = [x for x in sys.argv[1:] if not x.startswith("--")]

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M  # noqa: E402

GT, G, R = M.GT, M.G, M.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
TIER = {"Easy": "dungeon", "True Pre-BiS": "prebis"}
BAR = GT.CONFIRM_BAR
rec = json.load(open(H / "confirm-report-1212.json", encoding="utf-8"))
by_list = collections.defaultdict(list)
for r in rec["enchant_changes"]:
    by_list[(r["class"], r["spec"], r["list"])].append(r)
work = []
for key, rows in sorted(by_list.items()):
    groups = collections.defaultdict(list)
    for r in rows:
        groups[r["to_id"]].append(r)
    gs = [g for g in groups.values() if len(g) >= 2 and not all(x["stands"] for x in g)]
    if gs and (not ONLY or f"{key[0]}|{key[1]}|{key[2]}" in ONLY):
        work.append((key, rows, gs))


def stands(g):
    return g[0] > 0 and g[1] > 0 and (g[0] + g[1]) / 2 >= BAR


DB, _zones = GT.load_db(repo)
out, md = {"bar": BAR, "fights": M.KEEP_FIGHTS, "lists": []}, []
for (cls, spec, lst), rows, gs in work:
    s = next(x for x in M.specs([cls], [spec]) if x["spec"] == spec)
    entry, tal = R.SPECS[s["cls"]][s["entry"]], M.talents_of(s, repo)
    p = GT.set_path(cls, spec, TIER[lst])
    held = [dict(x) for x in GT.norm17(json.load(open(p, encoding="utf-8"))["items"] if BASE == "held" else GT.counterpart(p)[0])]

    def change(rs):
        v, used, missed = [dict(x) for x in held], [], []
        for r in rs:
            i = r["slot"]
            if v[i].get("id") and G.item_name(DB, v[i]["id"]) == r["item"]:
                v[i]["enchant"] = r["to_id"]
                used.append(i)
            else:
                missed.append(i)
        return v, used, missed

    sets, info = {"held": held}, {}
    for g in gs:
        lab = f"{g[0]['to']} on slots {'+'.join(str(x['slot']) for x in g)}"
        v, used, missed = change(g)
        sets[lab] = v
        info[lab] = {"per_slot_mean": [x["mean"] for x in g], "slots_changed": used, "slots_not_worn": missed}
    refused = [r for r in rows if not r["stands"]]
    v, used, missed = change(refused)
    sets["joint: every refused change"] = v
    info["joint: every refused change"] = {"changes": len(refused), "slots_changed": used, "slots_not_worn": missed}
    dps = {}
    for sd in (1, 2):
        tag = f"group-screen{SUF}-{cls}-{GT.SM.slug(spec)}-{TIER[lst]}-{sd}"
        b = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": w}} for x, w in sets.items()],
                                          M.KEEP_FIGHTS, sd, "raid"), tag)
        dps[sd] = {x: (b.get(x) or {}).get("dps") for x in sets}
    row = {"class": cls, "spec": spec, "list": lst, "file": p.name, "results": {}}
    for x in sets:
        if x == "held":
            continue
        g = [round(dps[sd][x] / dps[sd]["held"] - 1, 5) for sd in (1, 2)]
        row["results"][x] = dict(info[x], gains=g, mean=round(sum(g) / 2, 5), clears=stands(g))
        print(f"{cls} {spec} {lst}: {x}: {g[0]:+.3%} / {g[1]:+.3%} {'CLEARS' if stands(g) else '-'}", flush=True)
    out["lists"].append(row)
(H / f"group-screen-1212{SUF}.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
TITLE_SUF = ", on the confirm step's base (the pushed counterpart)" if SUF else ""
md = [f"# The group screen (2026-12-12){TITLE_SUF}", "",
      f"The set the confirm run wrote against the same set with one refused same-enchant group applied (and the joint check: every "
      f"refused change of the list together). Full raid, {M.KEEP_FIGHTS:,} fights, seeds 1 and 2; the bar: ahead on both seeds and "
      f"{BAR:.1%} on the mean.", "",
      "| Class | Spec | List | Change | Per-slot mean | Seed 1 | Seed 2 | Mean | Clears |", "|---|---|---|---|---|---|---|---|---|"]
for row in out["lists"]:
    for x, r in row["results"].items():
        ps = ", ".join(f"{m:+.3%}" for m in r.get("per_slot_mean", [])) or "-"
        nw = f" (slot {r['slots_not_worn']} not worn)" if r.get("slots_not_worn") else ""
        md.append(f"| {row['class']} | {row['spec']} | {row['list']} | {x}{nw} | {ps} | {r['gains'][0]:+.3%} | {r['gains'][1]:+.3%} | "
                  f"{r['mean']:+.3%} | {'yes' if r['clears'] else 'no'} |")
(H / f"group-screen-1212{SUF}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"{len(out['lists'])} lists screened")
