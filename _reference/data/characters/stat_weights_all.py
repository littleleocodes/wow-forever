"""Every stat of every leveling page pick (2026-11-13, the gear add-on; user: "this is being made for all classes right? And before it's
built I think we should make sure all the stats are scored").

    python _reference/data/characters/stat_weights_all.py [classes...] [--fights 3000] [--jobs 10] [--fresh | --since YYYY-MM-DD]

Runs stat_weights.py --full for each class's leveling page picks (fightlab/signature_audit.page_slots: one build per spec page) into
weights/leveling/<class>-<build id>.json; a pick whose file is there with the current steps is skipped unless --fresh, so the same
command resumes (a file made with other steps is redone). --since: a pick whose file was measured before that date is redone as with
--fresh, so a re-measure after a fight-lab change resumes too (2026-11-15).
"""
import argparse
import json
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
sys.path[:0] = [str(HERE), str(DATA / "fightlab"), str(DATA / "scorer"), str(DATA)]
import level_guides as LG  # noqa: E402
import stat_weights as SW  # noqa: E402

CLASSES = "druid hunter mage paladin priest rogue shaman warlock warrior".split()


def picks(classes):
    SA = LG.fightlab_signature_audit()
    out = []
    for cls in classes:
        for s in SA.page_slots(cls, signature=True):
            if s[1]:
                out.append((cls, s[0], s[1][0]["id"]))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*", default=CLASSES)
    ap.add_argument("--fights", type=int, default=3000)
    ap.add_argument("--jobs", type=int, default=10)
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--since", help="redo the picks whose file is older than this date (YYYY-MM-DD)")
    ap.add_argument("--base", choices=("standard", "best"), default="standard")
    a = ap.parse_args()
    todo = picks(a.classes)
    print(f"{len(todo)} leveling picks", flush=True)
    failed = []
    for i, (cls, spec, bid) in enumerate(todo, 1):
        f = HERE / "weights" / ("leveling" if a.base == "standard" else "leveling-best") / f"{cls}-{bid}.json"
        want = {k: SW.FULL_STEPS[k] for k in SW.CLASS_STATS[cls]}
        extra = []
        stale = bool(a.since) and f.exists() and json.loads(f.read_text(encoding="utf-8")).get("date", "") < a.since
        # (2026-12-10, the Delegator after lessons 4t and 4w) a file measured on another lab (code, table knobs, rules, data, the build) is
        # redone like --fresh: its date alone said nothing after a knob-on commit
        if f.exists() and not stale:
            b, order, _, rot = LG.pick(cls, spec)
            stale = json.loads(f.read_text(encoding="utf-8")).get("lab") != SW.lab_fingerprint(
                cls, rot, {"allocation": b["allocation"], "order": order}, a.base)
            if stale:
                print(f"[{i}/{len(todo)}] {cls} {spec}: measured on another lab, redone", flush=True)
        if f.exists() and not a.fresh and not stale:
            have = json.loads(f.read_text(encoding="utf-8")).get("steps") or {}
            if have == want:
                print(f"[{i}/{len(todo)}] {cls} {spec}: done ({f.name})", flush=True)
                continue
            missing = [k for k in want if k not in have]
            if missing and all(have[k] == want[k] for k in have if k in want):   # a stat added since (spell_penetration, 2026-11-13)
                extra = ["--only"] + missing
        t = time.time()
        r = subprocess.run([sys.executable, "-u", str(HERE / "stat_weights.py"), cls, "--spec", spec, "--full", "--base", a.base, "--fights", str(a.fights),
                            "--jobs", str(a.jobs)] + extra)
        print(f"[{i}/{len(todo)}] {cls} {spec} ({bid}): rc={r.returncode}, {(time.time() - t) / 60:.1f} min", flush=True)
        if r.returncode:
            failed.append(f"{cls} {spec}")
    if failed:   # 2026-12-10: 22 picks failed to start under memory pressure (0xC0000142) and the run still ended with rc 0
        raise SystemExit(f"stat_weights_all: {len(failed)} pick(s) failed: {', '.join(failed)}; the same command redoes only them")


if __name__ == "__main__":
    main()
