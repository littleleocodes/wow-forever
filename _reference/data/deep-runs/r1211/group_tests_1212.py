"""Tests of the grouped confirm and the joint check (the Delegator, 2026-12-12 10:55/10:58), on gear_tiers.confirm_enchants with a fake
race; nothing written. The pushed Retribution True Pre-BiS set (head and legs both take an arcanum, the main hand a weapon enchant):
  1. a pair that stands together while each slot alone does not: the hold takes it on both slots, the group row stands;
  2. a pair refused together (each slot alone refused too): no hold, the group row refused;
  3. a mix: one slot's own change stands alone and the pair stands too: the group is the form recorded (its row stands), the slot
     rows say "covered_by_group", the hold has the change once per slot (no double counting);
  4. the joint check: refused changes that clear the bar together are recorded ("refused changes clear the bar together"), not adopted;
     none when nothing is refused;
  5. a slot left alone by the maps holds its own enchant; the existing per-slot tests (confirm_tests_1212.py, unit part) still pass.
The "same bytes on a second make" test runs on a real make in the remake lane (make twice, compare the file).
  python -u _reference/data/deep-runs/r1211/group_tests_1212.py      -> deep-runs/r1211/group-tests-1212.json; exit 1 on a failure"""
import argparse
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M  # noqa: E402

GT, G, R = M.GT, M.G, M.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
fails, out = [], {}


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f": {detail}" if detail else ""), flush=True)
    out[name] = {"ok": bool(ok), "detail": str(detail)[:400]}
    if not ok:
        fails.append(name)


own = GT.norm17(json.load(open(H / "before" / "tiers" / "paladin-retribution-prebis.gear.json", encoding="utf-8"))["items"])
HEAD, LEGS = 0, 8
pool = {i: [e["effectId"] for e in GT.slot_enchants("paladin", db[own[i]["id"]], i, "prebis", zones)[0]] for i in (HEAD, LEGS, 14)}
common = [e for e in pool[HEAD] if e in pool[LEGS] and e != (own[HEAD].get("enchant") or 0) and e != (own[LEGS].get("enchant") or 0)]
assert common, "head and legs share no other enchant"
X = common[0]
W = next(e for e in pool[14] if e != (own[14].get("enchant") or 0))


def run(gains, joint_gain=(0.0, 0.0), maps=None):
    """gains: {variant key: (seed 1, seed 2)}; the joint race returns joint_gain."""
    def race(sets, its, seed):
        assert its == GT.CONFIRM_FIGHTS and next(iter(sets)) == "own"
        if "joint" in sets:
            return {"own": 1.0, "joint": 1.0 + joint_gain[seed - 1]}
        return {k: 1.0 if k == "own" else 1.0 + gains.get(k, (0.0, 0.0))[seed - 1] for k in sets}
    return GT.confirm_enchants("paladin", own, maps or {"raced": {HEAD: X, LEGS: X}, "stat": {}}, "prebis", zones, race, db)


gk = f"g:{X}:{HEAD}+{LEGS}"
h_, l_ = f"{HEAD}:{X}", f"{LEGS}:{X}"
held_own = lambda hold, i: hold["raced"][i] == (own[i]["id"], own[i].get("enchant") or 0)  # noqa: E731
# 1
hold, rows = run({h_: (0.0007, 0.0006), l_: (0.0007, 0.0006), gk: (0.0034, 0.0030)})
gr = (rows.get("_groups") or [{}])[0]
check("1: a pair that stands together while each slot alone does not is adopted on both slots",
      hold["raced"][HEAD] == (own[HEAD]["id"], X) and hold["raced"][LEGS] == (own[LEGS]["id"], X) and gr.get("stands") is True
      and gr.get("slots") == [HEAD, LEGS], gr)
check("1: the slot rows say they are covered by the group",
      all("covered_by_group" in rows[str(i)]["changes"][0] for i in (HEAD, LEGS)), [rows[str(i)]["changes"][0] for i in (HEAD, LEGS)])
check("1: nothing refused, so no joint check", "_joint" not in rows, rows.get("_joint"))
# 2
hold, rows = run({h_: (-0.001, -0.001), l_: (-0.001, -0.001), gk: (-0.003, -0.0025)})
gr = (rows.get("_groups") or [{}])[0]
check("2: a pair refused together is not adopted", held_own(hold, HEAD) and held_own(hold, LEGS) and gr.get("stands") is False, gr)
check("2: a refused pair is joint-checked (and not adopted)", (rows.get("_joint") or {}).get("adopted") is False, rows.get("_joint"))
# 3
hold, rows = run({h_: (0.0025, 0.0022), l_: (0.0007, 0.0006), gk: (0.0034, 0.0030)})
gr = (rows.get("_groups") or [{}])[0]
check("3: one slot stands alone and the pair stands: the group is the recorded form, each slot held once",
      gr.get("stands") is True and hold["raced"][HEAD] == (own[HEAD]["id"], X) and hold["raced"][LEGS] == (own[LEGS]["id"], X)
      and rows[str(HEAD)]["changes"][0]["stands"] is True and "covered_by_group" in rows[str(HEAD)]["changes"][0]
      and len(rows[str(HEAD)]["changes"]) == 1, [rows[str(i)]["changes"] for i in (HEAD, LEGS)])
# 4
hold, rows = run({h_: (-0.001, -0.001), l_: (-0.001, -0.001), gk: (-0.003, -0.003), f"14:{W}": (0.001, 0.001)}, joint_gain=(0.003, 0.0025),
                 maps={"raced": {HEAD: X, LEGS: X, 14: W}, "stat": {}})
j = rows.get("_joint") or {}
check("4: refused changes that clear the bar together are recorded, not adopted",
      j.get("clears") is True and j.get("adopted") is False and j.get("note") == "refused changes clear the bar together"
      and held_own(hold, HEAD) and held_own(hold, LEGS) and held_own(hold, 14) and {c["slot"] for c in j["changes"]} == {HEAD, LEGS, 14}, j)
hold, rows = run({h_: (-0.001, -0.001), l_: (-0.001, -0.001), gk: (-0.003, -0.003), f"14:{W}": (0.001, 0.001)}, joint_gain=(0.001, -0.001),
                 maps={"raced": {HEAD: X, LEGS: X, 14: W}, "stat": {}})
check("4: a joint gain under the bar is recorded as not clearing", (rows.get("_joint") or {}).get("clears") is False, rows.get("_joint"))
# 5
hold, rows = run({h_: (0.003, 0.003), l_: (0.003, 0.003), gk: (0.006, 0.006)})
check("5: a slot the maps leave alone holds its own enchant", held_own(hold, 14))
(H / "group-tests-1212.json").write_text(json.dumps({"fails": fails, "tests": out}, indent=1) + "\n", encoding="utf-8")
print(f"{len(out) - len(fails)}/{len(out)} pass")
sys.exit(1 if fails else 0)
