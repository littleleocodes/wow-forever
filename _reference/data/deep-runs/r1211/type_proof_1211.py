"""type_conditioned proven on the new items (2026-12-11, the Delegator's condition before the first make): each Elemental-conditioned new item
(and the Buzzer Blade, an old one) swapped into a pick's True Pre-BiS set, raced on the bench's old default target (Elemental) and on the
target the makers now choose (gear_opt.neutral_target); the item's plain stats alone are the same on both."""
import argparse, json, os, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
RS = HERE.parents[1] / "raidsim"
sys.path[:0] = [str(RS), str(RS.parent)]
import gear_opt as G  # noqa: E402
import gear_lists as GL  # noqa: E402
R = G.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db = R.db_items(repo)
ROOT = RS.parents[2]
out = []
for cls, stem, bid, entry, slot, iid in (
        ("mage", "mage-fire", None, "fire-raid", 12, 278419), ("warrior", "warrior-arms", None, None, 9, 278214),
        ("rogue", "rogue-combat", None, None, 16, 18323), ("hunter", "hunter-survival", None, None, 4, 278251)):
    import subprocess
    picks = json.loads(subprocess.run([sys.executable, str(RS / "page_stat_weights.py"), "--list", cls], capture_output=True, text=True, cwd=str(ROOT)).stdout)[cls]
    spec, b0, en = next(x for x in picks if f"{cls}-{x[0].lower().replace(' ', '-')}" == stem)
    trees = R.load_trees(repo, cls)
    items = json.load(open(RS / f"gear_sets/forever/tiers/{stem}-prebis.gear.json", encoding="utf-8"))["items"]
    items = [dict(x) if x else {} for x in items] + [{}] * (17 - len(items))
    sw = [dict(x) for x in items]; sw[slot] = {"id": iid, **({"enchant": items[slot]["enchant"]} if items[slot].get("enchant") else {})}
    e, t = R.SPECS[cls][en], R.talents_string(trees, R.alloc_of(b0))
    b = [{"label": "set", "talents": t, "gear_json": {"items": items}}, {"label": "swap", "talents": t, "gear_json": {"items": sw}}]
    res = {}
    for where in ("Elemental", None):
        if where: os.environ["WOW_FOREVER_MAKER_TARGET"] = where
        else: os.environ.pop("WOW_FOREVER_MAKER_TARGET", None)
        c = G.bench_cfg(e, repo, b, 6000, 1, "raid")
        rows = G.run_bench(repo, c, "type-proof")
        res[c["mobType"] + ("" if where else " (the maker's)")] = {k: round(rows[k]["dps"], 2) for k in rows}
    out.append({"spec": f"{cls} {spec}", "item": db[iid]["name"], "mark": GL.type_conditioned(db[iid]), "dps": res})
    print(json.dumps(out[-1]), flush=True)
(HERE / "type-proof-1211.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
