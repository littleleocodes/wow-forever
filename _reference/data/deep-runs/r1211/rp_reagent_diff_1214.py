"""Re-pin condition 2 (2026-12-14, the Delegator): the enchant-reagent extract (bind_types.extract_enchant_reagents) made against the new
pin's database (WOW_FOREVER_SIM = the worktree at 3e9640d89) with the client tables of 1.60.1.71037, into a copy of
raw/2026-11-23-wago-1.60.1.71037 under the scratch folder given (the committed extract is not touched). Then, for every enchant whose
item id moved between the pins (the 11: formulas 7659-7665 and 7667, 2563, 8737), the old row (old id) against the new row (new id):
the same spell and the same reagents, or a difference named. Writes r1211/rp-2-reagent-diff.json.

    WOW_FOREVER_SIM=<worktree> python _reference/data/deep-runs/r1211/rp_reagent_diff_1214.py <scratch dir>
"""
import csv
import json
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parent.parent
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
import bind_types as BT  # noqa: E402

BUILD = "1.60.1.71037"
REL = f"_reference/data/raw/2026-11-23-wago-{BUILD}"


def rows(d):
    return {(int(r["effect"]), int(r["item"])): (int(r["spell"]), r["reagents"])
            for r in csv.DictReader(open(d / "SpellReagents-enchants.csv", encoding="utf-8"))}


def db(commit):
    raw = subprocess.run(["git", "-C", str(pathlib.Path.home() / ".wow-forever-tools" / "wowsims-forever"), "show",
                          f"{commit}:assets/database/db.json"], capture_output=True).stdout
    return {(e["effectId"], e.get("type")): e for e in json.loads(raw)["enchants"]}


def main():
    scratch = pathlib.Path(sys.argv[1])
    tmp = scratch / "root"
    if tmp.exists():
        shutil.rmtree(tmp)
    (tmp / REL).parent.mkdir(parents=True)
    shutil.copytree(ROOT / REL, tmp / REL)
    BT.ROOT = tmp   # extract_enchant_reagents writes and reads under ROOT/REL
    BT.extract_enchant_reagents(pathlib.Path.home() / ".wow-forever-tools" / "wago", BUILD)
    old, new = rows(ROOT / REL), rows(tmp / REL)
    eo, en = db("9774cb963"), db("3e9640d89")
    moved = [(k, int(eo[k].get("itemId") or 0), int(en[k].get("itemId") or 0), en[k]["name"]) for k in eo
             if k in en and en[k].get("itemId") and eo[k].get("itemId") != en[k].get("itemId")]
    out, bad = [], 0
    for (eff, typ), oi, ni, name in moved:
        a, b = old.get((eff, oi)), new.get((eff, ni))
        same = a is not None and b is not None and a == b
        bad += not same
        out.append({"effect": eff, "type": typ, "name": name, "old_item": oi, "new_item": ni, "old_row": a, "new_row": b, "same": same})
        print(f"{'same     ' if same else 'DIFFERENT'} {eff} {name}: {oi} -> {ni}  old {a}  new {b}")
    lost = sorted(set(k[0] for k in old) - set(k[0] for k in new))
    print(f"{len(moved)} enchants with a new item id, {bad} different; effects with a row before and none now: {lost}")
    (HERE / "rp-2-reagent-diff.json").write_text(json.dumps({"moved": out, "effects_without_row_now": lost}, indent=1) + "\n",
                                                 encoding="utf-8")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
