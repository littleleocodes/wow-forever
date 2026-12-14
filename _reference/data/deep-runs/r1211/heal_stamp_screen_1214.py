"""E-lite part B (the Delegator's option B, 2026-12-14): the healer lists heal_screen_1214.py found "same" (chosen again on today's pool with
the recorded weights) are stamped instead of made again: the file's and the record's maker_fp become today's (the old one kept as
maker_fp_before), guard_version today's guard, guard_check the reason. Each list must still pass today's list guard and be "same" in
r1211/heal-screen-1214.json (the lane runs the screen first). Limit, said in guard_check: the weights were not measured again; a stage
that re-measures them runs the screen again with them. --write writes; without it prints.
    python _reference/data/deep-runs/r1211/heal_stamp_screen_1214.py [--write]"""
import argparse
import importlib.util
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
HERE = pathlib.Path(__file__).resolve().parent
D = HERE.parents[1]
ROOT = D.parents[1]
s = importlib.util.spec_from_file_location("gear_tiers", D / "raidsim" / "gear_tiers.py")
GT = importlib.util.module_from_spec(s)
s.loader.exec_module(GT)
write = "--write" in sys.argv
screen = json.load(open(HERE / "heal-screen-1214.json", encoding="utf-8"))
same = [(x["spec"], x["tier"]) for x in screen if x["verdict"] == "same"]
EXPECTED = 7   # the Delegator's option B: 7 of 10 healer lists
if len(same) != EXPECTED:
    raise SystemExit(f"STOP: the screen finds {len(same)} lists the same, the approved split had {EXPECTED}; back to the Delegator")
GT.R.set_game("forever")
repo = GT.R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
rp = D / "heallab" / "heal-gear.json"
rec = json.load(open(rp, encoding="utf-8"))
F1 = GT.MF.fingerprint()
why = ("chosen again on today's pool with the recorded weights (deep-runs/r1211/heal_screen_1214.py, 2026-12-14): the default weights of "
       "2026-12-13 and the list's own refresh weights pick this set; today's list guard passes. The weights were not measured again.")
for sk, tier in same:
    st = rec["specs"][sk]["sets"][tier]
    f = ROOT / st["gear"]
    fd = json.load(open(f, encoding="utf-8"))
    bad = GT.list_guard(GT.norm17(fd["items"]), tier, db, zones, repo, cls=sk.split("|")[0])
    if bad:
        raise SystemExit(f"STOP {sk} {tier}: today's list guard refuses: " + "; ".join(bad))
    print(f"{sk} {tier}: maker_fp {fd.get('maker_fp')} -> {F1}, guard {st.get('guard_version')} -> {GT.GUARD_VERSION}")
    if write:
        fd["maker_fp_before"], fd["maker_fp"] = fd.get("maker_fp"), F1
        fd["restamp"] = why
        f.write_text(json.dumps(fd, indent=1) + "\n", encoding="utf-8")
        st["maker_fp_before"], st["maker_fp"] = st.get("maker_fp"), F1
        st["guard_version"], st["guard_check"] = GT.GUARD_VERSION, why
if write:
    rp.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"{len(same)} healer lists {'stamped' if write else 'to stamp (dry run)'}")
