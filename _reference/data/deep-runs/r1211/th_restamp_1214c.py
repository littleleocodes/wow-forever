"""(2026-12-14, third copy, re-pin step 3: the enchant rule for the live raids, gear_lists ENCHANT_KINDS new_raid, moved maker_fp
5c270dda37ad -> today's; the earlier copy's text follows.) After the 17 Wowhead reads were admitted (2026-12-14: item-sources.json moved maker_fp a8d48fff2282 -> today's), the tank and healer
list files made under a8d48fff2282 that pass today's list guard are re-stamped with today's fingerprint, the way heal_stamp_screen_1214
stamps (file: maker_fp_before, maker_fp, restamp; record: maker_fp_before, maker_fp, guard_version, guard_check). A refusal stops: that
list is made again, never stamped. restamp_1214.py does the damage records. --write; without it only the report.
    python _reference/data/deep-runs/r1211/th_restamp_1214.py [--write]"""
import argparse
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
HERE = pathlib.Path(__file__).resolve().parent
D = HERE.parents[1]
ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
import maker_fp as MF  # noqa: E402

F0 = "5c270dda37ad"
write = "--write" in sys.argv
GT.R.set_game("forever")
repo = GT.R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
F1 = MF.fingerprint()
assert F1 != F0, "the fingerprint has not moved"
why = (f"re-stamped 2026-12-14 (deep-runs/r1211/th_restamp_1214c.py): only the enchant rule moved (Enchant Weapon - Spell Power, a "
       f"drop in the live raids, True BiS only; maker_fp {F0} -> {F1}); today's list guard passes; the set was not made again")
tp, hp = D / "raidsim" / "tank-gear.json", D / "heallab" / "heal-gear.json"
tank, heal = json.load(open(tp, encoding="utf-8")), json.load(open(hp, encoding="utf-8"))
todo = [(cls, cls, tier, g) for cls, t in tank.items() if isinstance(t, dict) for tier, g in t.items() if isinstance(g, dict) and g.get("gear")]
todo += [(sk.split("|")[0], sk, tier, g) for sk, sp in heal.get("specs", {}).items() for tier, g in (sp.get("sets") or {}).items() if g.get("gear")]
n = 0
for cls, key, tier, st in todo:
    f = ROOT / st["gear"]
    if tier not in ("dungeon", "prebis", "bis") or not f.exists():
        continue
    fd = json.load(open(f, encoding="utf-8"))
    if fd.get("maker_fp") != F0:
        continue
    bad = GT.list_guard(GT.norm17(fd["items"]), tier, db, zones, repo, cls=cls)
    if bad:
        raise SystemExit(f"STOP {key} {tier}: today's list guard refuses: " + "; ".join(bad))
    n += 1
    print(f"{key} {tier}: maker_fp {F0} -> {F1}")
    if write:
        fd["maker_fp_before"], fd["maker_fp"], fd["restamp"] = F0, F1, why
        f.write_text(json.dumps(fd, indent=1) + "\n", encoding="utf-8")
        st["maker_fp_before"], st["maker_fp"] = st.get("maker_fp") or F0, F1
        st["guard_version"], st["guard_check"] = GT.GUARD_VERSION, why
if write:
    tp.write_text(json.dumps(tank, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    hp.write_text(json.dumps(heal, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"{n} tank and healer lists {'stamped' if write else 'to stamp (dry run)'}")
