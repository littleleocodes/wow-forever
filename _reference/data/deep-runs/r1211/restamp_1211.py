"""After a pool rule changes (maker_fp moves): every list set made under the fingerprint before it (argument 1) that passes today's guard is
re-stamped with today's, in its record and in make_lists' state; a set that breaks the new rule keeps the old one, so make_lists --phases
lists makes it again (and that spec's later steps after it). --write; without it only the report. -> restamp-1211.json"""
import argparse, json, os, pathlib, sys
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]; ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT, gear_lists as GL, maker_fp as MF, make_lists as M
F0, write = sys.argv[1], "--write" in sys.argv
R = GT.R; R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
F1 = MF.fingerprint(); assert F0 != F1, "the fingerprint has not moved"
bad_steps, kept, again = {}, 0, []
for f in sorted((D / "raidsim/ml").glob("*.json")):
    rec = json.load(open(f, encoding="utf-8")); ch = False
    if not rec.get("class"): continue
    for k, g in (rec.get("gear") or {}).items():
        if not isinstance(g, dict) or g.get("maker_fp") != F0 or not g.get("gear"): continue
        p = k.split("-"); t = p[0]; side = next((x.capitalize() for x in ("alliance", "horde") if x in p), None)
        bad = GT.list_guard(json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"], t, db, zones, repo, nopvp="nopvp" in p, side=side, cls=rec["class"], rank="rank" in p)
        if bad:
            step = "nopvp@prebis" if "nopvp" in p else "rank@prebis" if "rank" in p else "sides@prebis" if side else "easy" if t == "dungeon" else "true@prebis"
            bad_steps.setdefault((rec["class"], rec["spec"]), set()).add(step); again.append([rec["class"], rec["spec"], k, bad])
        else:
            kept += 1; g["maker_fp"] = F1; ch = True
    if ch and write: f.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
st = M.load_state(); n = 0
for k, v in st.items():
    if k.count("|") != 2: print("state key", k, v.get("fp")); continue
    c, s, step = k.split("|")
    if v.get("fp") == F0 and step not in bad_steps.get((c, s), set()):
        v["fp"] = F1; n += 1
if write: M.save_state(st)
json.dump({"from": F0, "to": F1, "kept": kept, "again": again, "steps_restamped": n, "written": write}, open(H / "restamp-1211.json", "w"), indent=1)
print(F0, "->", F1, "sets kept", kept, "steps kept", n, "to make again", len(again))
for x in again: print("  ", x[0], x[1], x[2], x[3][:2])
