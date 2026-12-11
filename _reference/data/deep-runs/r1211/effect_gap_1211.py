"""Which items with a modelled effect are in a list's pool today and not among the spec's 3b screen's rows (raidsim/effect-screen/, made
2026-11-23 on pin 57df2a7a5)? Trinkets apart: every make screens every trinket itself (gear_opt.screen_trinkets). Read only.
    python effect_gap_1211.py -> effect-gap-1211.json"""
import argparse, collections, json, os, sys, pathlib
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
import effects_inventory as EI
GT, G, R = M.GT, M.G, M.GT.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
skipped = EI.skipped_effects(repo)
slot_types = {}
for g, sl in GT.EFFECT_SLOTS.items():
    for s in sl:
        slot_types.setdefault(G.SLOT_TYPE[s], g)
out, tally = [], collections.Counter()
pools = {t: GT.pool_of(t, zones, repo) for t in ("dungeon", "prebis", "bis")}
for s in M.specs([], []):
    sc = GT.effect_screen_of(s["cls"], s["spec"])
    have = {r["id"] for r in (sc or {}).get("rows") or []}
    _, _, greedy = G.class_picker(repo, s["cls"], db, pools["bis"])
    base = GT.norm17(M.set_items(GT.set_path(s["cls"], s["spec"], "prebis")))
    for it in db.values():
        g = slot_types.get(it.get("type"))
        if not g or g == "trinket" or it["id"] in have or it["id"] in skipped or not it.get("itemEffects") or EI.effect_kind(it) == "other":
            continue
        if any(x.get("id") == it["id"] for x in base):
            continue
        tiers = [t for t in pools if pools[t](it)]
        if not tiers or not GT.effect_variants(it, base, db, greedy):
            continue
        out.append({"class": s["cls"], "spec": s["spec"], "id": it["id"], "name": it["name"], "group": g, "kind": EI.effect_kind(it), "lists": tiers})
        tally[(it["name"], g, "/".join(tiers))] += 1
pathlib.Path(__file__).with_name("effect-gap-1211.json").write_text(json.dumps(out, indent=0) + "\n", encoding="utf-8")
print(len(out), "rows"); print(*[f"{n} {k}" for k, n in tally.most_common()], sep="\n")
