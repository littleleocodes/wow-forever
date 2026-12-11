"""Holy paladin after the Holy Power fix (2026-12-11, upstream's EV-0290: a 5/5 heal crit is 175%, not 225%): read only, nothing adopted.
    python -u _reference/data/deep-runs/r1211/holy_check_1211.py [--jobs 10]
1. the three raid healer builds under both readings, 400 seeds on two blocks; 2. every talent of the page pick by removal, both readings;
3. the two-move check of the page pick under the new reading (deep_heal's: 24-seed screen, 120 and 400 to confirm). -> holy-check-1211.json"""
import argparse, importlib.util, json, math, multiprocessing, pathlib, sys, time
HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path[:0] = [str(DATA / "heallab"), str(DATA)]
import heal_worker as W  # noqa: E402
OUT = HERE / "holy-check-1211.json"
PICK = "holy-ml-heal"


def flat(al):
    return {n: r for v in al.values() for n, r in v if r}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=10); a = ap.parse_args()
    import paths
    import deep_heal as DH
    data = {b["id"]: b for b in json.load(open(paths.builds_json("forever", "paladin"), encoding="utf-8"))["builds"]}
    rec = {"date": "2026-12-11", "pick": PICK, "ab": {}, "values": {}}
    save = lambda: OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    with multiprocessing.Pool(a.jobs, initializer=W.init, initargs=("paladin",)) as pool:
        rows = [(b, w, s) for b in (PICK, "holy-raid-healer", "opt-holy-heal-raid-heal") for w in (True, False) for s in (71, 72)]
        seeds = lambda s, n: list(range(s * 100000, s * 100000 + n))
        res = pool.map(W.capacity_with, [("paladin", flat(data[b]["allocation"]), seeds(s, 400), 8, {"HOLY_POWER_WHOLE_CRIT": w}) for b, w, s in rows], chunksize=1)
        for (b, w, s), (c, sd) in zip(rows, res):
            rec["ab"][f"{b}|{'225' if w else '175'}|{s}"] = [round(c, 4), round(sd / 20, 4)]
        print(rec["ab"], flush=True); save()
        al = flat(data[PICK]["allocation"])
        vr = [(t, w) for t in ["-"] + sorted(al) for w in (True, False)]
        res = pool.map(W.capacity_with, [("paladin", {n: r for n, r in al.items() if n != t}, seeds(73, 400), 8, {"HOLY_POWER_WHOLE_CRIT": w}) for t, w in vr], chunksize=1)
        v = {(t, w): c for (t, w), (c, _) in zip(vr, res)}
        for t in sorted(al):
            rec["values"][t] = {"ranks": al[t], "225": round(1 - v[t, True] / v["-", True], 4), "175": round(1 - v[t, False] / v["-", False], 4)}
        print(rec["values"], flush=True); save()
        s = importlib.util.spec_from_file_location("ml_talents_heal", DATA / "raidsim/ml_talents.py")
        MLT = importlib.util.module_from_spec(s); s.loader.exec_module(MLT)
        space = MLT.Space("paladin", "Holy")
        sim = DH.HealSim("paladin", pool, a.jobs)
        print("pick legal", space.valid(al), flush=True)
        t0 = time.time()
        new, steps = MLT.two_move_certificate(space, sim, al, lambda m: print(m, flush=True), screen=24, seed=61, conf=(120, 400), top=30, expand_top=25)
        rec["two_move"] = {"steps": steps, "moved": new != al, "winner": new, "minutes": round((time.time() - t0) / 60, 1)}
        save()
        if new != al:
            r = sim.run([al, new], 400, 81) + sim.run([al, new], 400, 82)
            rec["two_move"]["fresh"] = [round(x[0], 4) for x in r]
            save()
    print("=== done", flush=True)


if __name__ == "__main__":
    main()
