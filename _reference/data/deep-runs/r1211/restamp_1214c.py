"""(2026-12-14, third copy: writes restamp-1214c.json; re-pin step 3: the enchant rule for the live raids (gear_lists ENCHANT_KINDS new_raid) moved maker_fp 5c270dda37ad -> the current one.)
After a pool rule changes (maker_fp moves): every list set made under the fingerprint before it (argument 1) that passes today's guard is
re-stamped with today's, in its record and in make_lists' state; a set that breaks the new rule keeps the old one, so make_lists --phases
lists makes it again (and that spec's later steps after it). --write; without it only the report. -> restamp-1211.json
--differ (2026-12-12, the Delegator's confirm step and keep-on-tie rule, option (i)): a main list (Easy, True Pre-BiS) whose file differs
from its pushed counterpart (gear_tiers.counterpart: the pushed Alliance set when one was pushed, else the pushed main; items and
enchants) is not re-stamped either, nor its spec's versions (-nopvp, -rank), so the lists phase makes it again with today's code;
-> restamp-1212.json"""
import argparse, json, os, pathlib, sys
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]; ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT, gear_lists as GL, maker_fp as MF, make_lists as M
F0, write, differ = sys.argv[1], "--write" in sys.argv, "--differ" in sys.argv
R = GT.R; R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
F1 = MF.fingerprint(); assert F0 != F1, "the fingerprint has not moved"
bad_steps, kept, again = {}, 0, []
for f in sorted((D / "raidsim/ml").glob("*.json")):
    rec = json.load(open(f, encoding="utf-8")); ch = False
    if not rec.get("class"): continue
    remade = set()   # (--differ) this spec's main lists that differ from their pushed counterpart
    for k in ("dungeon", "prebis"):
        g = (rec.get("gear") or {}).get(k)
        if differ and isinstance(g, dict) and g.get("maker_fp") == F0 and g.get("gear"):
            cp = GT.counterpart(ROOT / g["gear"])[0]
            if cp is None or not M.same_set(json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"], cp):
                remade.add(k)
    for k, g in (rec.get("gear") or {}).items():
        if not isinstance(g, dict) or g.get("maker_fp") != F0 or not g.get("gear"): continue
        p = k.split("-"); t = p[0]; side = next((x.capitalize() for x in ("alliance", "horde") if x in p), None)
        its = json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"]
        bad = GT.list_guard(its, t, db, zones, repo, nopvp="nopvp" in p, side=side, cls=rec["class"], rank="rank" in p)
        # (2026-12-11, the Delegator after stage A's second stop) a set is re-stamped only when its record equals its file, slot by slot by name
        if g.get("names") is not None:
            nm = list(g["names"]) + [None] * (17 - len(g["names"]))
            onf = [(db.get(x.get("id")) or {}).get("name", str(x.get("id"))) if x.get("id") else None for x in GT.norm17(its)]
            bad += [f"slot {i}: the record names {nm[i]}, the file holds {onf[i]}" for i in range(17) if (nm[i] or None) != onf[i]]
        if remade and (k in remade or k.endswith(("-nopvp", "-rank"))):
            bad = bad + [f"differs from its pushed counterpart: made again (option (i))" if k in remade
                         else "a version of a spec made again (option (i))"]
            if k in remade or k == "prebis":
                bad_steps.setdefault((rec["class"], rec["spec"]), set()).update({"true", "true@prebis"} | ({"easy"} if k == "dungeon" else set()))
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
json.dump({"from": F0, "to": F1, "kept": kept, "again": again, "steps_restamped": n, "written": write, "differ": differ},
          open(H / ("restamp-1214c-differ.json" if differ else "restamp-1214c.json"), "w"), indent=1)
print(F0, "->", F1, "sets kept", kept, "steps kept", n, "to make again", len(again))
for x in again: print("  ", x[0], x[1], x[2], x[3][:2])
