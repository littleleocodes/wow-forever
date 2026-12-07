"""The community's PvP builds in the duel lab (2026-12-07, the method approved that day: each community build gets one duel-lab note,
its win rate against the field; the lab never picks between community builds).

    python _reference/data/duellab/community_eval.py [classes] [--workers 10] [--fresh]

Every counted build and every mode variant with a link in pvp-community.json (pvp_community.sources, decoded and legal) duels the
field with blind_spots.evaluate: 240 duels a matchup, both start orders, seeds 3 and 4 (the improved builds' seeds), each gear row the
build allows. Record duellab/community-eval.json keyed by the link; a link already measured is kept unless --fresh, and the record
carries the field and the client it was measured on.

--lab also duels each tree's own duel build (render_pvp_pages.rows: the blind-spot check's improved build, else the search's winner)
the same way, keyed "lab:<class>:<tree>", so a community page compares the two on the same code, fights and seeds (2026-12-07: the
lab rows' numbers were the 2026-11-18 records', seed 3 only, before later lab changes, and three of today's profiles reversed their gaps).
"""
import argparse
import concurrent.futures as CF
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import blind_spots as B  # noqa: E402
import data_build  # noqa: E402
import pvp_community as PC  # noqa: E402
import pvp_field as PF  # noqa: E402

N, SEEDS = 240, (3, 4)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--lab", action="store_true", help="also duel each tree's lab build (keys lab:<class>:<tree>)")
    a = ap.parse_args()
    rec = json.loads(PC.EVAL.read_text(encoding="utf-8")) if PC.EVAL.exists() else {}
    builds = rec.get("builds") or {}
    cands, lab_links = [], {}
    for cls in sorted(PC.load()["classes"]):
        if a.classes and cls not in a.classes:
            continue
        for s in PC.sources(cls):
            if not s.get("flat") or s.get("errors") or not (s.get("counted") or s.get("variant")):
                continue
            if s["link"] in builds and not a.fresh:
                continue
            cands.append((s["link"], cls, s["flat"], s["id"]))
        if a.lab:
            import render_pvp_pages as RPP
            for x in RPP.rows(cls):
                key = f"lab:{cls}:{x['tree']}"
                if key in builds and not a.fresh and builds[key].get("link") == x["link"]:
                    continue
                cands.append((key, cls, x["duel"], "lab"))
                lab_links[key] = x["link"]
    print(f"{len(cands)} builds to duel", flush=True)
    if not cands:
        return
    with CF.ProcessPoolExecutor(max_workers=a.workers) as pool:
        res = {sd: B.evaluate([(lk, c, fl) for lk, c, fl, _ in cands], N, sd, pool) for sd in SEEDS}
    for lk, c, fl, sid in cands:
        r3, r4 = res[SEEDS[0]][lk], res[SEEDS[1]][lk]
        builds[lk] = {"class": c, "source": sid, "split": PC.split(c, fl), "win": round((r3["win"] + r4["win"]) / 2, 4),
                      "win3": round(r3["win"], 4), "win4": round(r4["win"], 4), "margin": round((r3["margin"] + r4["margin"]) / 2, 4),
                      "by": r3["by"], "casts": r3["casts"], "gear": r3.get("gear"), "date": datetime.date.today().isoformat()}
        if sid == "lab":
            builds[lk]["link"] = lab_links[lk]
        print(f"{c} {sid} {builds[lk]['split']}: {builds[lk]['win']:.1%} (seed 3 {r3['win']:.1%}, seed 4 {r4['win']:.1%})", flush=True)
    rec = {"about": __doc__.strip().splitlines()[0], "client": data_build.BUILD, "field": [list(x) for x in PF.FIELD],
           "duels": N, "seeds": list(SEEDS), "builds": dict(sorted(builds.items()))}
    tmp = PC.EVAL.with_name(PC.EVAL.name + ".tmp")
    tmp.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(PC.EVAL)
    print(f"wrote {PC.EVAL}")


if __name__ == "__main__":
    main()
