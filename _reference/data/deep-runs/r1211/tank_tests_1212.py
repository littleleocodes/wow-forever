"""Tests of the tank stage's keep-on-tie on tank value (2026-12-12, the Delegator's decision of 03:45), before the tank run. Nothing in the
repository is written: the sets go to the scratch folder of argument 1 (a git-ignored folder under the repository), a fake bench gives
the tank values. Cases: the base kept on a tie (with the swaps raced), the made set replacing it, the base refused by the guard, the made
set equal to the base, and a second keep of the same make giving the same file bytes. The confirm step itself is the damage code's
(confirm_tests_1212.py); tank_gear passes it the base and its tank-value race. Then (unless --no-smoke) tank_gear.py --smoke on the
warrior's Easy list with the bases (a real run at tiny budgets into raidsim/deep-smoke/, git-ignored): the confirm ran against the base and
keep-on-tie decided. Exit 1 on any failure.
  python -u _reference/data/deep-runs/r1211/tank_tests_1212.py <scratch dir> [--no-smoke]"""
import argparse, json, os, pathlib, subprocess, sys
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]; ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
import tank_gear as TG  # noqa: E402
TG.GT, TG.G, TG.R = GT, GT.G, GT.R
TMP = pathlib.Path(sys.argv[1]).resolve(); TMP.mkdir(parents=True, exist_ok=True)
R = GT.R; R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
fails, out = [], {}


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f": {detail}" if detail else ""), flush=True)
    out[name] = {"ok": bool(ok), "detail": str(detail)[:400]}
    if not ok:
        fails.append(name)


base_f = H / "before-tank" / "tiers" / "warrior-protection-dungeon.gear.json"
pushed = json.load(open(H / "before" / "tiers" / "warrior-protection-dungeon.gear.json", encoding="utf-8"))["items"]
base = json.load(open(base_f, encoding="utf-8"))["items"]
made = [dict(x) if x else {} for x in GT.norm17(base)]
made[11] = dict(GT.norm17(pushed)[11]) if False else {"id": 13098}   # a made set with another ring (Painweaver Band)
VAL = {}


def fake_rows(entry, repo_, talents, ref, sets, seed, tag):
    return {k: {"value": VAL.get(k, VAL.get("swap", 1.0)) * (1.0 if seed == 1 else 1.0), "threat": 100.0, "dtps": 50.0} for k in sets}


TG.tank_rows = fake_rows


def case(name, items, own_items, vals):
    p = TMP / name / "warrior-protection-dungeon.gear.json"; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"items": items}, indent=1) + "\n", encoding="utf-8")
    VAL.clear(); VAL.update(vals)
    got, rec = TG.keep_on_tie("warrior", "dungeon", None, repo, "", None, items, (own_items, "warrior-protection-dungeon.gear.json"),
                              p, db, zones, None, f"t-{name}")
    return got, rec, p


got, rec, p = case("kept", made, base, {"new": 1.0005, "base": 1.0, "swap": 0.999})
check("tank keep-on-tie: +0.05% keeps the base, its file holds the base", rec["result"] == "the base is kept"
      and [x.get("id") for x in GT.norm17(json.load(open(p, encoding="utf-8"))["items"])] == [x.get("id") for x in GT.norm17(base)],
      {k: rec.get(k) for k in ("gains", "swaps")})
b1 = p.read_bytes()
got, rec, p = case("kept", made, base, {"new": 1.0005, "base": 1.0, "swap": 0.999})
check("tank keep-on-tie: a second keep of the same make gives the same file bytes", p.read_bytes() == b1)
got, rec, p = case("replaced", made, base, {"new": 1.005, "base": 1.0})
check("tank keep-on-tie: +0.5% on both seeds replaces the base", rec["result"] == "the made set replaces the base" and got is made)
got, rec, p = case("refused", made, pushed, {"new": 0.99, "base": 1.0})
check("tank keep-on-tie: a base the rules refuse is not kept", rec["result"].startswith("the base is refused"), rec.get("refused"))
got, rec, p = case("same", [dict(x) for x in GT.norm17(base)], base, {})
check("tank keep-on-tie: a made set equal to the base", rec["result"] == "the made set is the base")

if "--no-smoke" not in sys.argv:
    env = dict(os.environ, WOW_FOREVER_BEFORE_DIR=str(H / "before-tank" / "tiers"), WOW_FOREVER_PUSHED_DIR=str(H / "before" / "tiers"))
    r = subprocess.run([sys.executable, "-u", str(D / "raidsim" / "tank_gear.py"), "warrior", "--tiers", "dungeon", "--smoke"], env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    (H / "tank-tests-smoke-1212.log").write_text(r.stdout + r.stderr, encoding="utf-8")
    sr = json.load(open(D / "raidsim" / "deep-smoke" / "tank-gear" / "tank-gear.json", encoding="utf-8")) if r.returncode == 0 else {}
    g = (sr.get("warrior") or {}).get("dungeon") or {}
    cf = (g.get("enchants") or {}).get("confirm") or {}
    check("tank smoke: tank_gear ran", r.returncode == 0, (r.stderr or r.stdout)[-300:])
    check("tank smoke: the confirm ran against the base", cf.get("against") == "warrior-protection-dungeon.gear.json", cf.get("slots"))
    check("tank smoke: keep-on-tie decided", bool((g.get("keep_on_tie") or {}).get("result")), g.get("keep_on_tie", {}).get("result"))
    check("tank smoke: the base was measured against the pushed set", bool((g.get("base") or {}).get("base_vs_pushed")), g.get("base"))
(H / "tank-tests-1212.json").write_text(json.dumps({"fails": fails, "tests": out}, indent=1, default=str) + "\n", encoding="utf-8")
print("FAILED: " + ", ".join(fails) if fails else "all tests passed", flush=True)
sys.exit(1 if fails else 0)
