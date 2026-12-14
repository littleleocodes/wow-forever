"""Tests that a consumables measurement runs with the page's own bag (2026-12-14, the freshness gate's finding: the five hunter picks had been
measured with quiverBonus null while their pages race with the list's quiver). Builds the bench config cons_measure_1211.py would send,
from the real entries and sets; no simulator run, nothing written.
    python _reference/data/deep-runs/r1211/cons_bag_tests.py
"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cons_measure_1211 as CM  # noqa: E402

R, PS = CM.R, CM.PS
FAILS = []


def check(name, cond):
    print(f"{'ok  ' if cond else 'FAIL'} {name}")
    if not cond:
        FAILS.append(name)


def config(cls, spec, tank=False):
    rp = R.repo_path(argparse.Namespace(repo=None))
    if tank:
        build, ename, set_rel = CM.tank_pick(cls, spec)
        items = json.loads((CM.ROOT / set_rel).read_text(encoding="utf-8"))["items"]
    else:
        build, ename = CM.pick(cls, spec)
        items = json.loads(PS.set_file(cls, spec).read_text(encoding="utf-8"))["items"]
    entry = R.SPECS[cls][ename]
    vs = CM.variants(entry.get("consumables") or {}, [], items, rp)
    return CM.base_config(cls, spec, tank, ename, entry, rp, 100, vs)


def main():
    R.set_game("forever")
    for spec in ("Beast Mastery", "Hybrid Beast Mastery/Marksmanship", "Hybrid Beast Mastery/Survival", "Marksmanship", "Survival"):
        bag = PS.list_bag("hunter", spec)
        got = CM.cfg_bag(config("hunter", spec))
        check(f"hunter {spec}: the config carries the list's bag ({bag})", bag is not None and got == bag)
    check("a non-hunter page carries no bag", CM.page_bag("mage", "Frost", False) is None and CM.cfg_bag(config("mage", "Frost")) is None)
    check("a tank page carries no bag", CM.page_bag("warrior", "Protection", True) is None)
    print(f"{len(FAILS)} failures")
    raise SystemExit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
