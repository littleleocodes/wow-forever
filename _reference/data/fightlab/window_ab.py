"""A/B of a forced line's window against the installed rules (2026-12-15, E-list item 7). forced_leads.py tests a kept window only
switched off; the forced runs found two kept lines faster pressed more widely: Holy's Shadow Word: Death (rules: levels 20-49, below 20%
of the mob's health; forced at the top: 40 -3.6%, 50 -6.1%, 60 -2.5%) and Enhancement's Flame Shock (rules: 30-49; forced: 20 -1.1%,
60 -0.6%). Here each variant (a window, a veto lifted) races the installed rules on the guide's page pick at 20-60 (weights level/10,
the 20-60 race's), common random numbers, seeds 1 and 2. A variant faster by BAR on both seeds is a miss of the tune's screening (the
Rockbiter case): --install writes it into the rules by hand with a note; else the record says the rules stand.
    python fightlab/window_ab.py <class> <guide> <spell> [--fights 3000] [--jobs 12] [--install] [--write]
Record fightlab/window-ab.json {class: {rotation: {spell: {..., "winner"}}}}; play_check.py's Lg reads it: a LEAD on a pressed spell
whose A/B found no winner (on the installed rules: the record's rules fingerprint) is a note, not a fail."""
import argparse
import copy
import datetime
import json
import multiprocessing
import pathlib
import sys

D = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(D), str(D / "fightlab")]
OUT = pathlib.Path(__file__).with_name("window-ab.json")
LEVELS = (20, 25, 30, 35, 40, 45, 50, 55, 60)
BAR = 0.005
WINDOWS = ([20, 61], [30, 61], [40, 61], [20, 50], [30, 50], [30, 40])


def slug(n):
    import engine
    return engine.force_slug(n)


def rules_sha(path):
    """The rules file's content hash: a verdict holds only for the rules it was made on."""
    import hashlib
    return hashlib.sha1(pathlib.Path(path).read_bytes()).hexdigest()[:12]


def _job(a):
    import run as FR
    from engine import Session
    cls, rot, alloc, lv, fights, seed, knobs, veto_drop = a
    mod = FR.make_module(cls, alloc, lv, rot)
    for k, v in knobs.items():
        setattr(mod, k, v)
    if veto_drop:
        mod.veto = {k: v for k, v in (mod.veto or {}).items() if k != veto_drop}
    mod.__dict__.pop("_force_lines", None)
    out = Session(mod, level=lv, fights=fights, seed=seed, mob_level_offset=0).run()
    return out["time_per_kill"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cls")
    ap.add_argument("guide")
    ap.add_argument("spell")
    ap.add_argument("--fights", type=int, default=3000)
    ap.add_argument("--jobs", type=int, default=12)
    ap.add_argument("--install", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    import level_guides as LG
    import run as FR
    b, order, prov, rot = LG.pick(a.cls, a.guide)
    rf = FR.rotation_file(a.cls, rot)
    rules = json.load(open(rf, encoding="utf-8"))
    key = f"FORCE_{slug(a.spell)}_LEVELS"
    cur = (rules.get("knobs") or {}).get(key)
    has_veto = a.spell in (rules.get("veto") or {})
    variants = {"installed": ({}, None)}
    for w in WINDOWS:
        if w != cur:
            variants[f"window {w[0]}-{w[1] - 1}"] = ({key: w}, None)
    if has_veto:
        variants[f"installed window, veto {rules['veto'][a.spell]} lifted"] = ({}, a.spell)
        for w in WINDOWS:
            variants[f"window {w[0]}-{w[1] - 1}, veto lifted"] = ({key: w}, a.spell)
    allocs = {L: FR.allocation_at({"allocation": b["allocation"], "order": order}, L) for L in LEVELS}
    jobs = [(a.cls, rot, allocs[L], L, a.fights, s, kn, vd) for name, (kn, vd) in variants.items() for L in LEVELS for s in (1, 2)]
    keys = [(name, L, s) for name in variants for L in LEVELS for s in (1, 2)]
    with multiprocessing.Pool(a.jobs) as pool:
        res = dict(zip(keys, pool.map(_job, jobs, chunksize=1)))
    wsum = sum(L / 10 for L in LEVELS)

    def weighted(name, s):
        return sum(res[(name, L, s)] * L / 10 for L in LEVELS) / wsum

    base = {s: weighted("installed", s) for s in (1, 2)}
    rows = []
    for name in variants:
        g = {s: weighted(name, s) / base[s] - 1 for s in (1, 2)}
        per = {L: round((res[(name, L, 1)] + res[(name, L, 2)]) / (res[("installed", L, 1)] + res[("installed", L, 2)]) - 1, 4) for L in LEVELS}
        rows.append({"variant": name, "seed1": round(g[1], 4), "seed2": round(g[2], 4), "per_level": per})
        print(f"{name:45s} {g[1]:+.2%} {g[2]:+.2%}  " + " ".join(f"{L}:{v:+.1%}" for L, v in per.items()), flush=True)
    win = sorted((r for r in rows if r["variant"] != "installed" and r["seed1"] <= -BAR and r["seed2"] <= -BAR),
                 key=lambda r: r["seed1"] + r["seed2"])
    verdict = {"date": datetime.date.today().isoformat(), "rotation": rot, "rules_sha": rules_sha(rf), "build": b["id"], "rules_window": cur,
               "rules_veto": (rules.get("veto") or {}).get(a.spell), "fights": a.fights, "bar": BAR, "rows": rows,
               "winner": win[0]["variant"] if win else None}
    print("winner:", verdict["winner"] or f"none: the installed rules stand (no variant {BAR:.1%} faster on both seeds)")
    if win and a.install:
        kn, vd = variants[win[0]["variant"]]
        new = copy.deepcopy(rules)
        new.setdefault("knobs", {}).update(kn)
        if vd:
            new["veto"].pop(vd, None)
        new.setdefault("hand", []).append({"date": verdict["date"], "change": win[0]["variant"], "spell": a.spell,
                                           "why": f"fightlab/window_ab.py: {win[0]['seed1']:+.2%} seed 1, {win[0]['seed2']:+.2%} seed 2 per kill "
                                                  f"(20-60, {a.fights} fights) against the installed rules; the tune's screening had kept "
                                                  f"{cur} (E-list item 7, 2026-12-15)"})
        import install_guard as IG
        why = IG.install(a.cls, rot, rf, json.dumps(new, indent=1), a.jobs)
        if why:
            sys.exit("REFUSED, saved file kept: " + "; ".join(why))
        verdict["installed"] = True
        verdict["rules_sha"] = rules_sha(rf)
        print("installed into", rf)
    if a.write:
        rec = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
        rec.setdefault(a.cls, {}).setdefault(rot, {})[a.spell] = verdict
        OUT.write_text(json.dumps(rec, indent=1), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
