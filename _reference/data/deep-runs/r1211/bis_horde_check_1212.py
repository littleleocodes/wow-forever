"""Stage B's named check (stage-b-design-1212.md section 3, the Delegator's approval of 2026-12-12 11:44): the True BiS sets pushed with a
Horde-only item.
  --start: lists them by file with their Horde items, from the lane's snapshot (r1211/before/tiers; mains, -nopvp and -rank; the pushed
           -alliance and -horde sets are not lists any more) -> bis-horde-1212.json "start". Exit 1 when none is found (the list is wrong).
  --end:   every True BiS main and version file now (gear_sets/forever/tiers, the tanks' and healers' included) holds no Horde-only item
           (fatal, exit 1), and for each listed set the row: its counterpart, what the make did (keep-on-tie: kept, replaced or refused,
           with both seeds; a version: carried or made in full) -> bis-horde-1212.json "end"."""
import argparse
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402

CLS = ("druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior")
R = GT.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
ctx = GT.rules_ctx(zones, repo)
OUT = H / "bis-horde-1212.json"


def horde_items(path):
    its = GT.norm17(json.load(open(path, encoding="utf-8"))["items"])
    return [f"slot {i} {db[x['id']]['name']}" for i, x in enumerate(its)
            if x and x.get("id") in db and GT.GL.faction_of(db[x["id"]], ctx) == "Horde"]


def bis_files(d):
    for f in sorted(d.glob("*-bis*.gear.json")):
        parts = f.name[:-len(".gear.json")].split("-")
        if parts[0] in CLS and "alliance" not in parts and "horde" not in parts and "classic" not in parts:
            yield f


rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
if "--start" in sys.argv:
    start = {f.name: h for f in bis_files(H / "before" / "tiers") if (h := horde_items(f))}
    rec["start"] = start
    OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"pushed True BiS sets with a Horde-only item: {len(start)}")
    for n, h in start.items():
        print(f"  {n}: {'; '.join(h)}")
    sys.exit(0 if start else 1)
if "--end" in sys.argv:
    start = rec.get("start") or {}
    if not start:
        raise SystemExit("bis_horde_check --end: no start list (run --start first)")
    now = {f.name: h for f in bis_files(D / "raidsim" / "gear_sets" / "forever" / "tiers") if (h := horde_items(f))}
    ml = {}
    for f in (D / "raidsim" / "ml").glob("*.json"):
        r = json.load(open(f, encoding="utf-8"))
        for k, g in (r.get("gear") or {}).items():
            if isinstance(g, dict) and g.get("gear"):
                ml[pathlib.Path(g["gear"]).name] = (k, g)
    tank = json.load(open(D / "raidsim" / "tank-gear.json", encoding="utf-8"))
    rows = []
    for n in start:
        k, g = ml.get(n, (None, {}))
        row = {"file": n, "horde_pushed": start[n], "horde_now": now.get(n, [])}
        if g:
            kt = g.get("keep_on_tie")
            row.update(made=g.get("date"), maker_fp=g.get("maker_fp"), carried=bool(g.get("carried")),
                       counterpart=(kt or {}).get("pushed"), keep_on_tie=(kt or {}).get("result"),
                       gains=(kt or {}).get("gain") or (kt or {}).get("gains"))
        else:
            row["note"] = "not in an ML record (a tank or healer set): see the tank and healer reports"
            for cls, t in tank.items():
                if isinstance(t, dict):
                    for key, v in t.items():
                        if isinstance(v, dict) and pathlib.Path(str(v.get("gear", ""))).name == n:
                            row.update(tank_record=key, keep_on_tie=(v.get("keep_on_tie") or {}).get("result"))
        rows.append(row)
    rec["end"] = {"rows": rows, "horde_now": now}
    OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"True BiS files holding a Horde-only item now: {len(now)}")
    for n, h in now.items():
        print(f"  HORDE {n}: {'; '.join(h)}")
    for r in rows:
        print(f"  {r['file']}: pushed {'; '.join(r['horde_pushed'])} -> now {r['horde_now'] or 'none'}; {r.get('keep_on_tie') or r.get('note')}"
              + (f" ({r['gains']})" if r.get("gains") else "") + (" carried" if r.get("carried") else ""))
    sys.exit(1 if now else 0)
raise SystemExit("bis_horde_check: --start or --end")
