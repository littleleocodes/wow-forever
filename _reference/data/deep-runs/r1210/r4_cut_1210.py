"""R4 step 1 (2026-12-10, the Delegator's design): the fight lab's PET_SCALING_CUT knob on the leveling page picks. Every pick of the given
classes (fightlab/signature_audit.page_slots, signature=True, as fl_knobs.py) at levels 20/30/40/50/60, time per kill, level-weighted
(level / 10), under the lab's defaults with tables.PET_SCALING_CUT set to <cut>. Run it at 0 in the main tree and in a worktree of the commit
before the knob for the bit-identity check, then at 0.17 for the sizing; seeds 1 and 2. Read-only: writes only <out>.
    python _reference/data/deep-runs/r1210/r4_cut_1210.py <cut> <out.json> [--classes hunter,warlock] [--fights 8000] [--seed 1] [--jobs 12]"""
import argparse, json, multiprocessing, pathlib, sys, os
ROOT = pathlib.Path(os.getcwd())                       # run from the tree to measure (main tree or a worktree)
DATA = ROOT / "_reference" / "data"
LEVELS = (20, 30, 40, 50, 60)


def init(cut):
    os.chdir(ROOT)
    sys.path[:0] = [str(DATA / "fightlab"), str(DATA)]
    import tables
    if hasattr(tables, "PET_SCALING_CUT"):
        tables.PET_SCALING_CUT = cut
    elif cut:
        raise SystemExit("this tree has no PET_SCALING_CUT knob")


def job(j):
    import run as FR
    cls, rot, alloc, L, fights, seed = j
    return FR.simulate(cls, alloc, L, rot, fights, seed, 0)["time_per_kill"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cut", type=float)
    ap.add_argument("out")
    ap.add_argument("--classes", default="hunter,warlock")
    ap.add_argument("--fights", type=int, default=8000)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--jobs", type=int, default=12)
    a = ap.parse_args()
    init(a.cut)
    import run as FR
    import importlib.util
    spec = importlib.util.spec_from_file_location("sa", str(DATA / "fightlab" / "signature_audit.py"))
    SA = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(SA)
    picks = []
    for cls in a.classes.split(","):
        for s, ranked, rots, gone, level_as in SA.page_slots(cls, signature=True):
            b = (ranked or gone or [None])[0]
            if b:
                picks.append((cls, s, b["id"], rots.get(b["id"]), b))
    jobs = [(cls, rot, FR.allocation_at(b, L), L, a.fights, a.seed) for cls, s, bid, rot, b in picks for L in LEVELS]
    with multiprocessing.Pool(a.jobs, initializer=init, initargs=(a.cut,)) as pool:
        res = pool.map(job, jobs, chunksize=1)
    out = {}
    for i, (cls, s, bid, rot, b) in enumerate(picks):
        per = {L: res[i * len(LEVELS) + k] for k, L in enumerate(LEVELS)}
        w = sum(per[L] * L / 10 for L in LEVELS) / sum(L / 10 for L in LEVELS)
        out[f"{cls}/{s}"] = {"build": bid, "rotation": rot, "weighted": w, "levels": {str(L): v for L, v in per.items()}}
    pathlib.Path(a.out).write_text(json.dumps({"cut": a.cut, "fights": a.fights, "seed": a.seed, "tree": str(ROOT), "picks": out}, indent=1),
                                   encoding="utf-8")
    print(a.cut, a.seed, len(out), "picks")


if __name__ == "__main__":
    main()
