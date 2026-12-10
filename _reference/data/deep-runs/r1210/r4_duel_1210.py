"""R4 step 1, the duel lab's part (2026-12-10, the Delegator's design: "what the duel lab moves"): the pet cut (tables.PET_SCALING_CUT)
in duels. The hunter and warlock PvP pages' duel builds (render_pvp_pages.rows: the blind-spot check's improved build when adopted, else
the search's winner) and the field's own hunter and warlock (pvp_field.FIELD) each against the whole field, at <cut>, with common random
numbers (duel i has the same seed at every cut). Every pet in a duel swings through engine.pet_swing, so the knob reaches it. Read-only:
writes only <out>.
    python _reference/data/deep-runs/r1210/r4_duel_1210.py <cut> <out.json> [--n 400] [--seed 1] [--workers 12]"""
import argparse, concurrent.futures as CF, json, os, pathlib, statistics, sys

ROOT = pathlib.Path("F:/wow-forever")
DATA = ROOT / "_reference" / "data"
TMP = DATA / "deep-runs" / "r1210" / "r4" / "duel-builds"


def init(cut):
    for p in (str(DATA / "scorer"), str(DATA), str(DATA / "fightlab"), str(DATA / "duellab")):
        if p not in sys.path:
            sys.path.insert(0, p)
    os.chdir(ROOT)
    import tables
    tables.PET_SCALING_CUT = cut


def job(args):
    import pvp_field as PF
    a, f, n, seed = args
    return args, PF.margin_matchup(a, f, n, seed)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cut", type=float)
    ap.add_argument("out")
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--workers", type=int, default=12)
    a = ap.parse_args()
    init(a.cut)
    import pvp_field as PF
    import render_pvp_pages as RPP
    TMP.mkdir(parents=True, exist_ok=True)
    sides = []
    for cls in ("hunter", "warlock"):
        for r in RPP.rows(cls):
            f = TMP / f"{cls}-{r['slug']}.json"
            f.write_text(json.dumps({"allocation": r["duel"]}, indent=1), encoding="utf-8")
            sides.append((cls, str(f), f"page {r['name']}"))
    sides += [(c, ref, f"field {c}") for c, ref in PF.FIELD if c in ("hunter", "warlock")]
    jobs = [((c, ref), fld, a.n, a.seed) for c, ref, _ in sides for fld in PF.FIELD]
    res = {}
    with CF.ProcessPoolExecutor(max_workers=a.workers, initializer=init, initargs=(a.cut,)) as ex:
        for args, r in ex.map(job, jobs):
            res[(args[0], args[1])] = r
    out = {}
    for c, ref, label in sides:
        by = {fc: res[((c, ref), (fc, fr))] for fc, fr in PF.FIELD}
        out[label] = {"class": c, "ref": ref, "win": statistics.mean(v[0] for v in by.values()),
                      "margin": statistics.mean(v[2] for v in by.values()), "by": {k: list(v) for k, v in by.items()}}
        out[label]["J"] = out[label]["win"] + 0.25 * out[label]["margin"]
    pathlib.Path(a.out).write_text(json.dumps({"cut": a.cut, "n": a.n, "seed": a.seed, "sides": out}, indent=1), encoding="utf-8")
    print(a.cut, a.seed, len(out), "sides")


if __name__ == "__main__":
    main()
