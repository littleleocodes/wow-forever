"""Tests of GearCheck's set guards (2026-12-14, the Delegator): a raid point's stat values and a tank point's values must be of the page
record's set as it stands on disk (addon_values.raid_point_set_problem, tank_point_set_problem).

    python _reference/data/characters/addon_set_guard_tests.py

Built on real set files; nothing is simulated. Each case changes one thing from a matching pair."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import addon_values as AV  # noqa: E402

ROOT = HERE.parents[2]
T = "_reference/data/raidsim/gear_sets/forever/tiers/"
TANK = T + "warrior-protection-prebis.gear.json"
OTHER = T + "warrior-protection-dungeon.gear.json"
RAID = T + "mage-fire-prebis.gear.json"


def main():
    fails = []

    def expect(name, got, bad, word=None):
        ok = (got is not None) == bad and (word is None or word in (got or ""))
        print(("ok  " if ok else "FAIL") + f" {name}: {got}")
        if not ok:
            fails.append(name)

    # raid points
    sha = AV._set_sha(ROOT / RAID)
    p = {"set": RAID, "content_sha": sha}
    t = {"set": RAID, "content_sha": sha}
    expect("raid: one set, as it stands", AV.raid_point_set_problem(p, t), False)
    expect("raid: weights on an older content of the set", AV.raid_point_set_problem(dict(p, content_sha="0" * 16), t), True, "not of one set")
    expect("raid: weights in another set", AV.raid_point_set_problem(dict(p, set=OTHER), t), True, "not of one set")
    expect("raid: the set changed after both", AV.raid_point_set_problem(dict(p, content_sha="1" * 16), dict(t, content_sha="1" * 16)),
           True, "has changed")
    # tank points
    tsha = AV._set_sha(ROOT / TANK)
    pw = {"gear": str(ROOT / TANK).replace("/", "\\"), "content_sha": tsha}
    tt = {"set": TANK, "content_sha": tsha}
    expect("tank: one set, as it stands", AV.tank_point_set_problem(pw, tt, TANK), False)
    expect("tank: no content_sha (before 2026-12-14)", AV.tank_point_set_problem({"gear": pw["gear"]}, tt, TANK), True, "no content_sha")
    expect("tank: weights on an older content of the same path", AV.tank_point_set_problem(dict(pw, content_sha="0" * 16), tt, TANK), True,
           "measured on")
    expect("tank: weights in another set", AV.tank_point_set_problem(dict(pw, gear=str(ROOT / OTHER)), tt, TANK), True, "is not the page record's")
    expect("tank: the entry names another set", AV.tank_point_set_problem(pw, tt, OTHER), True, "is not the page record's")
    expect("tank: the set changed after both", AV.tank_point_set_problem(dict(pw, content_sha="1" * 16), dict(tt, content_sha="1" * 16), TANK),
           True, "has changed")
    print(f"{len(fails)} failures")
    raise SystemExit(1 if fails else 0)


if __name__ == "__main__":
    main()
