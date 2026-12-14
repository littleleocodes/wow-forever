"""Tests of the freshness gate (raidsim/fresh_gate.py, 2026-12-14): a fault of each kind is caught, a clean case passes. Synthetic records in a
temporary folder; no simulator run, nothing in the repository written.
    python _reference/data/raidsim/fresh_gate_tests.py
"""
import copy
import json
import pathlib
import subprocess
import sys
import tempfile
import types

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "characters")]
import fresh_gate as G  # noqa: E402
import page_setting as PS  # noqa: E402

FAILS = []
PIN = "9774cb963"


def check(name, cond):
    print(f"{'ok  ' if cond else 'FAIL'} {name}")
    if not cond:
        FAILS.append(name)


def world(root):
    """A pick table of one damage pick (a hunter: the bag counts) and one tank pick, with their tier rows, stat values, tank weights and
    consumables records, all consistent."""
    sets = root / "_reference" / "data" / "raidsim" / "gear_sets"
    sets.mkdir(parents=True)
    f_dps, f_easy, f_tank = sets / "h-prebis.gear.json", sets / "h-dungeon.gear.json", sets / "w-prebis.gear.json"
    for f, i in ((f_dps, 1), (f_easy, 2), (f_tank, 3)):
        f.write_text(json.dumps({"items": [{"id": i}, {"id": 10 + i}, {}]}), encoding="utf-8")
    rel = lambda f: f.relative_to(root).as_posix()  # noqa: E731
    bag = "AncientSinewWrappedLamina"
    sha = lambda f, b=None: PS.content_sha(f, b)  # noqa: E731
    table = {"hunter|Survival": {"pick": {"build": "sv", "entry": "sv-raid"}},
             "warrior|Protection (tank)": {"pick": {"build": "pt", "entry": "prot-tank"}}}
    pt = {"pin": PIN, "rows": {
        "hunter|Survival": {"build": "sv", "pin": PIN, "tiers": {
            "prebis": {"set": rel(f_dps), "content_sha": sha(f_dps, bag)}, "dungeon": {"set": rel(f_easy), "content_sha": sha(f_easy, bag)}}},
        "warrior|Protection (tank)": {"build": "pt", "pin": PIN, "tiers": {"prebis": {"set": rel(f_tank), "content_sha": sha(f_tank)}}}}}
    aw = {"rows": {"hunter|Survival": {"build": "sv", "points": {
        "True Pre-BiS": {"set": rel(f_dps), "content_sha": sha(f_dps, bag), "bag": bag, "pin": PIN},
        "Easy Pre-BiS": {"set": rel(f_easy), "content_sha": sha(f_easy, bag), "bag": bag, "pin": PIN}}}}}
    tanks = {("warrior", "True Pre-BiS"): {"build": "pt", "pin": PIN, "gear": str(f_tank), "content_sha": sha(f_tank)}}
    cons = {("hunter", "Survival", False): {"build": "sv", "pin": PIN + "9", "set_content_sha": sha(f_dps, bag), "bag": bag},
            ("warrior", "Protection (tank)", True): {"build": "pt", "pin": PIN + "9", "set_content_sha": sha(f_tank), "bag": None}}
    return dict(root=root, table=table, pt=pt, aw=aw, tanks=tanks, cons=cons, f_dps=f_dps, f_tank=f_tank, bag=bag)


def wp(w):
    return G.weights_problems(w["table"], w["pt"], w["aw"], lambda c, l: w["tanks"].get((c, l)), w["root"])


def cp(w):
    return G.cons_problems(w["table"], w["pt"], lambda c, s, t: w["cons"].get((c, s, t)), PIN, w["root"],
                           bag_of=lambda c, s: w["bag"] if c == "hunter" else None)


def fake(rc, out=""):
    return lambda *a, **k: types.SimpleNamespace(returncode=rc, stdout=out, stderr="")


def main():
    with tempfile.TemporaryDirectory() as td:
        base = world(pathlib.Path(td))
        check("clean: weights pass", wp(base) == [])
        check("clean: consumables pass", cp(base) == [])

        w = copy.deepcopy(base); w["aw"]["rows"]["hunter|Survival"]["points"]["True Pre-BiS"]["content_sha"] = "0" * 16
        check("weights: a raid point measured on another set content", any("not of one set" in p for p in wp(w)))
        w = copy.deepcopy(base); w["aw"]["rows"]["hunter|Survival"]["points"]["Easy Pre-BiS"]["pin"] = "14ebe8735"
        check("weights: a raid point on another simulator pin", any("14ebe8735" in p for p in wp(w)))
        w = copy.deepcopy(base); w["aw"]["rows"]["hunter|Survival"]["build"] = "old"
        check("weights: the stat-value record holds another build", any("does not hold" in p for p in wp(w)))
        w = copy.deepcopy(base); del w["tanks"][("warrior", "True Pre-BiS")]["content_sha"]
        check("weights: a tank file without content_sha", any("no content_sha" in p for p in wp(w)))
        w = copy.deepcopy(base); w["tanks"].clear()
        check("weights: a tank weight file missing", any("no tank weight file" in p for p in wp(w)))
        w = copy.deepcopy(base); w["tanks"][("warrior", "True Pre-BiS")]["pin"] = "14ebe8735"
        check("weights: a tank file on another pin", any("on 14ebe8735" in p for p in wp(w)))

        w = copy.deepcopy(base); del w["cons"][("hunter", "Survival", False)]
        check("cons: no record", any("no consumables record" in p for p in cp(w)))
        w = copy.deepcopy(base); w["cons"][("hunter", "Survival", False)]["build"] = "old"
        check("cons: another build", any("measured on old" in p for p in cp(w)))
        w = copy.deepcopy(base); w["cons"][("warrior", "Protection (tank)", True)]["pin"] = "14ebe8735a"
        check("cons: another pin", any("simulator 14ebe8735a" in p for p in cp(w)))
        w = copy.deepcopy(base); del w["cons"][("hunter", "Survival", False)]["set_content_sha"]
        check("cons: no set_content_sha", any("no set_content_sha" in p for p in cp(w)))
        w = copy.deepcopy(base); w["cons"][("hunter", "Survival", False)].update(set_content_sha=PS.content_sha(w["f_dps"], None), bag=None)
        check("cons: measured without the hunter's bag", any("measured with bag None" in p for p in cp(w)))
        w = copy.deepcopy(base)
        w["f_tank"].write_text(json.dumps({"items": [{"id": 3, "enchant": 925}, {"id": 13}]}), encoding="utf-8")
        check("cons: the set changed on disk since", any("another content" in p for p in cp(w)))
        world_again = world(pathlib.Path(td) / "again")   # the tank file above is rewritten; a fresh copy for the cases after
        check("clean again after the rewrite", cp(world_again) == [] and wp(world_again) == [])

        pf = pathlib.Path(td) / "pushed"
        pf.mkdir()
        check("pushed: no table for origin/main's head", G.pushed_problem("abcd1234", pf) != [])
        (pf / "pick-table-abcd1234.json").write_text("{}", encoding="utf-8")
        check("pushed: the table is there", G.pushed_problem("abcd1234", pf) == [])

    check("a check that exits 1 fails (upstream, lists)", G.run_rc(["x"], "upstream rotations differ", fake(1, "DIFFERS 1")) != [])
    check("a check that exits 0 passes", G.run_rc(["x"], "lists", fake(0)) == [])
    check("tree: the checked files differ from the commit", G.tree_problem("abc", fake(0, "_reference/data/raidsim/page-tiers.json\n")) != [])
    check("tree: no difference", G.tree_problem("abc", fake(0, "")) == [])

    # the page and tier checks reach the gate's result (their own rules are tested in page_stale_tests.py / page_tiers_stale_tests.py)
    keep = (PS.stale_entries, PS.stale_tiers)
    try:
        PS.stale_entries = lambda *a, **k: {"mage": {"frost-raid": ["frost-ml-raid"]}}
        PS.stale_tiers = lambda *a, **k: [("mage|Frost", "row on pin none (no row pin), now 9774cb963")]
        res = G.gate(skip=("weights", "cons", "upstream", "pushed", "lists"))
        check("pages: a stale page record reaches the gate", len(res["pages"]) == 1)
        check("tiers: a stale tier row reaches the gate", len(res["tiers"]) == 1)
    finally:
        PS.stale_entries, PS.stale_tiers = keep
    print(f"{len(FAILS)} failures")
    raise SystemExit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
