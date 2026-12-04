"""The step-2 pause, item e's evidence (the carry): every item of the simulator's database, its list kinds and its eligibility in every list
kind (gear_tiers.pool_of: Easy, True Pre-BiS, True BiS; each no-PvP, faction and rank variant), computed by the pool's own functions, under
the pause's code and data (default) or, with --old, under the rule and tables before the pause: gear_lists.rep_capped's old form (a faction
with no row reachable unless Forever's own, id 2000+) and the backed-up rep-attainable.json and recipe-rep.json (deep-runs/m1125/
*.before-pause-1130.json). The pause's other changes (the type-conditioned mark, gear_opt.WEAPON_FAMILY off by default) do not reach
eligibility. Writes --out."""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "raidsim"), str(HERE.parent)]
import gear_lists as GL  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True)
ap.add_argument("--old", action="store_true")
a = ap.parse_args()
if a.old:
    GL._REP_CAPS["t"] = {int(r["id"]): r for r in json.load(open(HERE / "m1125" / "rep-attainable.before-pause-1130.json", encoding="utf-8"))["factions"]}
    GL._RECIPES["t"] = json.load(open(HERE / "m1125" / "recipe-rep.before-pause-1130.json", encoding="utf-8"))["spells"]
    _ranks = GL.RANKS

    def old_rep_capped(fid, rank):
        r = GL._REP_CAPS["t"].get(int(fid)) if fid is not None else None
        if fid is not None and int(fid) >= 2000 and (not r or r.get("max_standing") is None) and rank is not None:
            return f"needs {(r or {}).get('name') or 'faction ' + str(fid)} {_ranks.get(rank, rank)}: a Forever faction with no known route yet"
        if not r or rank is None or r.get("max_standing") is None or rank <= r["max_standing"]:
            return None
        return f"needs {r['name']} {_ranks.get(rank, rank)}: not obtainable yet ({r.get('expected_change') or 'no date known'})"
    GL.rep_capped = old_rep_capped
import gear_tiers as GT  # noqa: E402
import run as R  # noqa: E402

R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
ctx = GT.rules_ctx(zones, repo)
kinds = {}
for t in ("dungeon", "prebis", "bis"):
    kinds[t] = GT.pool_of(t, zones, repo)
    for side in ("Alliance", "Horde"):
        kinds[f"{t}-{side.lower()}"] = GT.pool_of(t, zones, repo, side=side)
    if t != "dungeon":
        kinds[f"{t}-nopvp"] = GT.pool_of(t, zones, repo, nopvp=True)
        kinds[f"{t}-rank"] = GT.pool_of(t, zones, repo, rank=True)
rows = {}
for i, it in db.items():
    rows[str(i)] = {"name": it.get("name"), "kinds": [list(x) for x in GL.item_kinds(it, ctx)], "lists_of": sorted(GL.lists_of(it, ctx)),
                    "eligible": sorted(k for k, p in kinds.items() if p(it))}
pathlib.Path(a.out).write_text(json.dumps({"old": a.old, "rows": rows}, indent=1) + "\n", encoding="utf-8")
print(len(rows), "items written to", a.out)
