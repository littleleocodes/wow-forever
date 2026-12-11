"""Read only (the Delegator's question of 2026-12-11 13:40): the lists' items whose worth is an effect (a proc or a use), per slot kind, and
how many of them the simulator plays; the swaps a measured pass over every spec and list would race. -> effect-count-1211.json"""
import argparse, collections, json, os, pathlib, sys
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M, effects_inventory as EI
GT, G, R, GL = M.GT, M.G, M.GT.R, M.GL
R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo); ctx = GT.rules_ctx(zones, repo)
skip = EI.skipped_effects(repo)
TY = {1: "armour", 2: "neck", 3: "armour", 4: "back", 5: "armour", 6: "armour", 7: "armour", 8: "armour", 9: "armour", 10: "armour", 11: "ring", 12: "trinket", 13: "weapon or off hand", 14: "ranged or relic"}
tot = {l: collections.defaultdict(lambda: [0, 0]) for l in M.LISTS} if hasattr(M, "LISTS") else {l: collections.defaultdict(lambda: [0, 0]) for l in ("dungeon", "prebis", "bis")}
names = collections.defaultdict(list)
for it in db.values():
    if not it.get("itemEffects"): continue
    k = EI.effect_kind(it)
    if k == "other" and it["id"] not in skip: continue
    for l in tot:
        if GL.in_list(it, l, ctx):
            t = TY.get(it.get("type"), "other"); tot[l][t][0] += 1
            if it["id"] in skip: tot[l][t][1] += 1
            if l == "bis" and it["id"] in skip: names[t].append(it["name"])
for l, v in tot.items(): print(l, {t: tuple(x) for t, x in v.items()}, "total", sum(x[0] for x in v.values()), "not simulated", sum(x[1] for x in v.values()))
print({t: len(v) for t, v in names.items()}); print(json.dumps(names)[:1500])
swaps, items = collections.Counter(), collections.Counter(); per = {}
for s in M.specs([], []):
    for l in ("dungeon", "prebis", "bis"):
        p = GT.set_path(s["cls"], s["spec"], l)
        if not p.exists(): continue
        base = GT.norm17(M.set_items(p)); pool = GT.pool_of(l, zones, repo); _, _, greedy = G.class_picker(repo, s["cls"], db, pool)
        n = m = 0
        for it in db.values():
            if it["id"] in skip or not it.get("itemEffects") or EI.effect_kind(it) == "other" or not pool(it): continue
            v = GT.effect_variants(it, base, db, greedy)
            if v: m += 1; n += len(v)
        swaps[l] += n; items[l] += m; per[f"{s['cls']}|{s['spec']}|{l}"] = [m, n]
print("items", dict(items), "swaps", dict(swaps)); print(sorted(per.items(), key=lambda x: -x[1][1])[:4], sorted(per.items(), key=lambda x: x[1][1])[:3])
json.dump({"pool": {l: {t: x for t, x in v.items()} for l, v in tot.items()}, "not_simulated": names, "swaps": per}, open(H / "effect-count-1211.json", "w"), indent=1)
