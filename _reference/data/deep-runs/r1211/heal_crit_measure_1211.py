"""What the paladin's own heal criticals at 175% (Holy Power's five ranks on the bonus) move in the fight lab and the duel lab, against the
225% both still use (the Delegator, 2026-12-11: "measure after stage A, report the sizes for the paladin leveling numbers and the duels,
change nothing before my answer"). The method is patched in each worker; no file of the labs changes. Read-only; run with the lane idle.
    python heal_crit_measure_1211.py [--fights 8000] [--n 400] [--workers 12]     -> heal-crit-1211.json"""
import argparse, concurrent.futures as CF, json, os, pathlib, statistics, sys

ROOT = pathlib.Path("F:/wow-forever")
DATA = ROOT / "_reference" / "data"
H = DATA / "deep-runs" / "r1211"
TMP = H / "duel-builds"


def init(mode):
    for p in (str(DATA / "scorer"), str(DATA), str(DATA / "duellab"), str(DATA / "fightlab")):
        if p not in sys.path:
            sys.path.insert(0, p)
    os.chdir(ROOT)
    import paladin
    assert pathlib.Path(paladin.__file__).parent.name == "fightlab", paladin.__file__
    cls = next(c for c in vars(paladin).values() if isinstance(c, type) and "_heal_crit" in vars(c))
    if mode == "bonus":
        cls._heal_crit = lambda self: 1 + 0.5 * (1 + self.tv("Holy Power", 0) / 100)


def level_job(a):
    bid, rot, lv, n, seed = a
    import importlib.util   # several folders have a run.py: the fight lab's by its path
    sp = importlib.util.spec_from_file_location("fl_run", DATA / "fightlab" / "run.py")
    FR = sys.modules.get("fl_run")
    if FR is None:
        FR = importlib.util.module_from_spec(sp)
        sys.modules["fl_run"] = FR
        sp.loader.exec_module(FR)
    b = FR.load_build("paladin", bid)
    r = FR.simulate("paladin", FR.allocation_at(b, lv), lv, rot, n, seed, 0)
    return a, r["time_per_kill"], r.get("eat_per_kill"), r.get("drink_per_kill")


def duel_job(a):
    import pvp_field as PF
    me, f, n, seed = a
    return a, PF.margin_matchup(me, f, n, seed)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fights", type=int, default=8000)
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--workers", type=int, default=12)
    a = ap.parse_args()
    init("whole")
    import pvp_field as PF
    import render_pvp_pages as RPP
    TMP.mkdir(exist_ok=True)
    sides = []
    for r in RPP.rows("paladin"):
        f = TMP / f"paladin-{r['slug']}.json"
        f.write_text(json.dumps({"allocation": r["duel"]}, indent=1), encoding="utf-8")
        if "Holy Power" in f.read_text(encoding="utf-8"):
            sides.append((r["name"], ("paladin", str(f))))
        else:
            print("no Holy Power:", r["name"])
    lv = [("holy-leveling", "holy-leveling", L, a.fights, s) for L in range(15, 61, 5) for s in (1, 2)]
    du = [(me, fld, a.n, s) for _, me in sides for fld in PF.FIELD for s in (1, 2)]
    out = {"fights": a.fights, "n": a.n, "leveling": {}, "duels": {}}
    for mode in ("whole", "bonus"):
        with CF.ProcessPoolExecutor(max_workers=a.workers, initializer=init, initargs=(mode,)) as ex:
            lr, dr = list(ex.map(level_job, lv)), list(ex.map(duel_job, du))
        out["leveling"][mode] = {f"{x[2]}|{x[4]}": t for x, *t in lr}
        for name, me in sides:
            v = [r for x, r in dr if x[0] == me]
            out["duels"].setdefault(name, {})[mode] = [statistics.mean(r[0] for r in v), statistics.mean(r[2] for r in v)]
    (H / "heal-crit-1211.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
    for k, w in out["leveling"]["whole"].items():
        b = out["leveling"]["bonus"][k]
        print(f"level|seed {k}: {w[0]:.2f} -> {b[0]:.2f} s a kill ({b[0] / w[0] - 1:+.2%})")
    for name, m in out["duels"].items():
        print(name, "duels", m)


if __name__ == "__main__":
    main()
