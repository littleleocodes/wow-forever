"""Tests of page_setting.stale_tiers (2026-12-14, the Delegator: --list-stale counts a stale tier record, fatal before render).

    python _reference/data/raidsim/page_tiers_stale_tests.py

A current row is clean; another pin, no row pin, another build, a changed set, a gone set and a True Pre-BiS from another set than the
page record are each stale. Built on a real tank pick's set files (no page record is read for a tank row) so nothing is simulated."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import page_setting as PS  # noqa: E402

ROOT = HERE.parents[2]
KEY = "warrior|Protection (tank)"
T = "_reference/data/raidsim/gear_sets/forever/tiers/"
SETS = {t: T + f"warrior-protection-{t}.gear.json" for t in ("prebis", "dungeon", "bis")}
PIN = "abcdef123"
TABLE = {KEY: {"pick": {"build": "protection-ml-tank", "entry": "prot-tank"}}}


def row(**kw):
    r = {"build": "protection-ml-tank", "entry": "prot-tank", "tank": True, "pin": PIN,
         "tiers": {t: {"set": f, "content_sha": PS.content_sha(ROOT / f, None), "value": 1.0} for t, f in SETS.items()}}
    r.update(kw)
    return r


def run(r):
    return PS.stale_tiers(("warrior",), rec={"rows": {KEY: r} if r is not None else {}}, table=TABLE, pin=PIN)


def main():
    fails = []

    def expect(name, got, stale, word=None):
        ok = bool(got) == stale and (word is None or any(word in w for _, w in got))
        print(("ok  " if ok else "FAIL") + f" {name}: {got}")
        if not ok:
            fails.append(name)
    expect("current row", run(row()), False)
    expect("no row", run(None), True, "no row")
    expect("another pin", run(row(pin="14ebe8735")), True, "pin 14ebe8735")
    r = row()
    del r["pin"]
    expect("no row pin", run(r), True, "no row pin")
    expect("another build", run(row(build="old-tank")), True, "the pick is")
    r = row()
    r["tiers"]["dungeon"]["content_sha"] = "0000000000000000"
    expect("changed set", run(r), True, "Easy Pre-BiS")
    r = row()
    r["tiers"]["bis"]["set"] = T + "no-such-set.gear.json"
    expect("gone set", run(r), True, "is gone")
    r = row()
    r["tiers"]["bis"] = {"missing": "no True BiS tank list set"}
    expect("a tier the pick has no set for", run(r), False)
    # a damage pick: the True Pre-BiS row must be the set its page record raced (the record on disk)
    dkey = "mage|Fire"
    t = json.load(open(HERE.parent / "deep-runs" / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"][dkey]
    pk = t["pick"]
    pf = PS.paths.raidsim_dir("mage") / f"{pk['entry']}-page.json"
    pr = next(x for x in json.load(open(pf, encoding="utf-8"))["results"] if x["label"] == pk["build"])
    f = pr["gear"]["file"]
    good = {"build": pk["build"], "entry": pk["entry"], "pin": PIN,
            "tiers": {"prebis": {"set": f, "content_sha": PS.content_sha(ROOT / f, None), "dps": 1.0}}}
    got = PS.stale_tiers(("mage",), rec={"rows": {dkey: good}}, table={dkey: t}, pin=PIN)
    expect("damage pick, its page record's set", got, pr["gear"]["content_sha"] != good["tiers"]["prebis"]["content_sha"])
    bad = json.loads(json.dumps(good))
    bad["tiers"]["prebis"]["set"] = SETS["prebis"]
    bad["tiers"]["prebis"]["content_sha"] = PS.content_sha(ROOT / SETS["prebis"], None)
    expect("damage pick, another set than its page record", PS.stale_tiers(("mage",), rec={"rows": {dkey: bad}}, table={dkey: t}, pin=PIN),
           True, "not the set the page record raced")
    print(f"{len(fails)} failures")
    raise SystemExit(1 if fails else 0)


if __name__ == "__main__":
    main()
