"""E-lite part B, stop 3 item 1 (the Delegator, 2026-12-14): guard_pass_1124.py's test for the list versions (-nopvp, -rank), which it
does not walk. Stage A's and B's version makes wrote no guard_version (origin/main had all 186 version blocks stamped; HEAD 99 without).
A version block made under the lists with no current guard stamp is checked: today's list guard with its own flags (gear_tiers.list_guard,
nopvp / rank) and no empty slot fill_empty would fill from its pool (pool_of with the same flags). A block that passes is stamped with
--stamp; any other is listed to make again, never stamped. Read-only without --stamp. Faction blocks (-alliance, -horde) are left out:
their files go in the final commit (Alliance only).
    python _reference/data/deep-runs/r1211/guard_pass_versions_1214.py [--stamp]      -> r1211/guard-versions-1214.json"""
import argparse
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
HERE = pathlib.Path(__file__).resolve().parent
D = HERE.parents[1]
RS = D / "raidsim"
ROOT = D.parents[1]
sys.path[:0] = [str(RS), str(D)]
import gear_tiers as GT  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--stamp", action="store_true")
a = ap.parse_args()
R = GT.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
rows, stamped = [], 0
for f in sorted((RS / "ml").glob("*.json")):
    rec = json.load(open(f, encoding="utf-8"))
    if not rec.get("class"):
        continue
    changed = False
    for k, g in (rec.get("gear") or {}).items():
        p = k.split("-")
        if len(p) != 2 or p[1] not in ("nopvp", "rank") or not isinstance(g, dict) or not g.get("gear") or not g.get("rules"):
            continue
        if g.get("guard_version") == GT.GUARD_VERSION:
            continue
        tier, nopvp, rank = p[0], p[1] == "nopvp", p[1] == "rank"
        items = json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"]
        bad = GT.list_guard(items, tier, db, zones, repo, nopvp=nopvp, cls=rec["class"], rank=rank)
        filled, _ = GT.fill_empty(rec["class"], items, g.get("weights") or {}, GT.pool_of(tier, zones, repo, nopvp=nopvp, rank=rank), db)
        bad += [f"fill slot {x['slot']} {x['name']}" for x in filled]
        if (g.get("refused") or {}).get("empty_slots"):
            bad.append(f"refused {g['refused']['empty_slots']}")
        rows.append({"record": f.name, "block": k, "verdict": "remake" if bad else "pass", "why": bad})
        if not bad and a.stamp:
            g["guard_version"] = GT.GUARD_VERSION
            g["guard_check"] = ("checked 2026-12-14: today's list guard with the version's flags, no empty slot to fill, no refusal "
                                "(deep-runs/r1211/guard_pass_versions_1214.py; stage A's and B's version makes had written no stamp)")
            changed = True
            stamped += 1
    if changed:
        f.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
(HERE / "guard-versions-1214.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
n_bad = [r for r in rows if r["verdict"] == "remake"]
print(f"version blocks without the current guard: {len(rows)}; pass {len(rows) - len(n_bad)} "
      f"({'stamped ' + str(stamped) if a.stamp else 'not stamped: read-only'}); to make again {len(n_bad)}")
for r in n_bad:
    print(f"  {r['record']} {r['block']}: " + "; ".join(r["why"]))
sys.exit(1 if n_bad else 0)
