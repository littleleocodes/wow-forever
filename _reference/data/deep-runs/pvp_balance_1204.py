"""The Balance duel-lab re-run (2026-12-04, the narrow re-pin; the user's yes on STOP B, relayed by the Delegator: "the Balance duel-lab
re-run (about an hour), so the Balance PvP page can leave 'Being checked'"; Balance only, the other classes' duel numbers wait for the
re-make). Client 1.60.1.71139's Balance rework left the round-2 Balance seeds illegal (Improved Wrath and Improved Moonfire renamed,
Improved Starfire 5 -> 2 ranks, Moonfury gone), so:
1. the round-2 record duellab/search/druid-balance.json is kept as duellab/search-r2-druid-balance.json (outside search/, which the renderers read whole);
2. every Balance start pvp_search_all.starts_for gives is checked against the current trees; an illegal one is repaired with
   repair_builds.repair (renames, rank caps, refill by the stats model, as the builds of 2026-12-04 were) into
   deep-runs/m1125/pvp-balance-1204/<name>.json, a legal one used as it is;
3. pvp_search.search on Balance with round 2's settings (20 steps, batch 48, 40 duels a screen, 120 a confirmation); record
   duellab/search/druid-balance.json, round "r3-balance-1204".
Then (the lane script): blind_spots.py druid:Balance --fresh, blind_followups.py improve/battleground --only druid:Balance,
render_pvp_research.py, render_pvp_pages.py.
    python _reference/data/deep-runs/pvp_balance_1204.py [--workers N] [--dry-run]
"""
import argparse
import json
import os
import pathlib
import shutil
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "duellab"), str(DATA), str(DATA / "scorer")]
import duel_run as DR  # noqa: E402
import pvp_search as PS  # noqa: E402
import pvp_search_all as A  # noqa: E402

CLS, TREE, ROUND = "druid", "Balance", "r3-balance-1204"
SEEDS = HERE / "m1125" / "pvp-balance-1204"


def legal(VB, trees, ref, alloc):
    b = {"id": ref, "allocation": {t: [[n, alloc[n]] for n in trees[t]["talents"] if alloc.get(n)] for t in trees}}
    unknown = [n for n in alloc if alloc[n] and not any(n in trees[t]["talents"] for t in trees)]
    return (VB.validate_build(trees, b, ref) or []) + [f"{n} is no talent now" for n in unknown]


def repaired(VB, trees, ref, alloc):
    import repair_builds as RB
    from optimize import Optimizer
    by_tree = {}
    for n, r in alloc.items():
        t = next((t for t in trees if n in trees[t]["talents"]), None)
        n2 = RB.RENAMES.get(CLS, {}).get(n, n)
        t = t or next((t for t in trees if n2 in trees[t]["talents"]), None) or next(
            (t for t in trees if n in (RB.RENAMES.get(CLS) or {})), TREE)
        by_tree.setdefault(t or TREE, []).append([n, r])
    b = {"id": ref, "content": "pvp", "allocation": {t: by_tree.get(t, []) for t in trees}}
    lead = max(b["allocation"], key=lambda t: sum(r for _, r in b["allocation"][t]))
    opt = Optimizer("forever", CLS, *RB.model_for(CLS, b, lead))
    flat, log = RB.repair(CLS, b, opt)
    return flat, log


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    os.chdir(ROOT)
    TO, VB = PS.talent_opt()
    trees = VB.load_forever()[CLS]
    refs = A.starts_for(CLS, trees).get(TREE, [])
    SEEDS.mkdir(parents=True, exist_ok=True)
    use = []
    for ref in refs:
        alloc = DR.load_build(CLS, ref)[1]
        errs = legal(VB, trees, ref, alloc)
        if not errs:
            use.append(ref)
            print(f"start {ref}: legal")
            continue
        flat, log = repaired(VB, trees, ref, alloc)
        e2 = legal(VB, trees, ref, flat)
        name = pathlib.Path(ref).stem
        print(f"start {ref}: illegal ({errs[0]}...); repaired: {'; '.join(log)}" + (f"; STILL ILLEGAL {e2}" if e2 else ""))
        if e2:
            continue
        p = SEEDS / f"{name}.json"
        p.write_text(json.dumps({"id": f"r3-{name}", "class": CLS, "tree": TREE, "kind": "repaired-1204", "from": ref, "repair": log,
                                 "allocation": flat}, indent=1) + "\n", encoding="utf-8")
        use.append(p.relative_to(ROOT).as_posix())
    print(f"{len(use)} starts: {use}")
    if a.dry_run or not use:
        return
    out = DATA / "duellab" / "search" / "druid-balance.json"
    old = DATA / "duellab" / "search-r2-druid-balance.json"   # outside search/: the renderers read every file there
    if out.exists() and not old.exists():
        shutil.copyfile(out, old)
    t0 = time.time()
    rec = PS.search(CLS, use, TREE, 20, 48, 40, 120, workers=a.workers, log=lambda m: print(m, flush=True))
    rec["round"] = ROUND
    rec["minutes"] = round((time.time() - t0) / 60, 1)
    out.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    race = ", ".join(f"{pathlib.Path(k).name} {v['win']:.1%} (J {v['J']:.3f})" for k, v in rec["race"].items())
    print(f"== druid Balance: final win {rec['win']:.1%}, J {rec['J']:.3f} in {rec['minutes']} min; race: {race}", flush=True)


if __name__ == "__main__":
    main()
