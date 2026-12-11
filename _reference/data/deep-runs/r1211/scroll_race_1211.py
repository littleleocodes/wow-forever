"""Which staff scroll each mage entry wears (2026-12-11; the combined gear run): the page's pick in its True Pre-BiS set with the weapon slots
changed to Elemental Mage Staff (the staff the Frost lists wear), no scroll against the three Scrolls of Imbue, in a full raid on the
target the makers use, seeds 1 and 2, 10,000 fights; and the same set with its own weapons for scale."""
import argparse, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
RS = HERE.parents[1] / "raidsim"
sys.path[:0] = [str(RS), str(RS.parent)]
import gear_opt as G  # noqa: E402
R = G.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db = R.db_items(repo)
ROOT = RS.parents[2]
staff = next(i for i, x in db.items() if x["name"] == "Elemental Mage Staff")
print("staff", staff, db[staff].get("weaponType"), flush=True)
picks = json.loads(subprocess.run([sys.executable, str(RS / "page_stat_weights.py"), "--list", "mage"], capture_output=True, text=True, cwd=str(ROOT)).stdout)["mage"]
import spec_modes as SM  # noqa: E402
out = []
for spec, b0, en in picks:
    f = RS / f"gear_sets/forever/tiers/mage-{SM.slug(spec)}-prebis.gear.json"
    items = [dict(x) if x else {} for x in json.load(open(f, encoding="utf-8"))["items"]]
    items += [{}] * (17 - len(items))
    st = [dict(x) for x in items]
    st[14] = {"id": staff, **({"enchant": items[14]["enchant"]} if items[14].get("enchant") else {})}
    st[15] = {}
    e, t = R.SPECS["mage"][en], R.talents_string(R.load_trees(repo, "mage"), R.alloc_of(b0))
    row = {"spec": spec, "build": b0["id"], "entry": en, "own_mh": db[items[14]["id"]]["name"], "dps": {}}
    for lab, its, sc in (("own", items, None), ("staff", st, None), ("flame 277500", st, 277500), ("frost 277501", st, 277501), ("precision 277502", st, 277502)):
        b = [{"label": lab, "talents": t, "gear_json": {"items": its}}]
        if sc:
            b[0]["consumables"] = dict(e.get("consumables", {}), extraMhImbueId=sc)
        row["dps"][lab] = [round(G.run_bench(repo, G.bench_cfg(e, repo, b, 10000, s, "raid"), "scroll")[lab]["dps"], 2) for s in (1, 2)]
    out.append(row)
    print(json.dumps(row), flush=True)
(HERE / "scroll-race-1211.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
