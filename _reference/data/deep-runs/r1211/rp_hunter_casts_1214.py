"""Re-pin step 1 (2026-12-14, the Delegator's stop 1: "the three hunter rotations' casts"): the hunter entries that play an official
rotation, each build the entry lists, on the patched bench of the worktree at 3e9640d89, under (a) the committed conversion
(apls/hunter/upstream/, made at 9774cb963) and (b) a fresh conversion of the head's .siml (reconvert_upstream_1204.convert), both in
the page setting (run.page_gear), a full raid, 3,000 fights, seed 1. Prints DPS and casts per fight by name, (a) -> (b); writes
r1211/rp-1-hunter-casts.json. Nothing in the repository's rotations changes.

    WOW_FOREVER_SIM=<worktree> python _reference/data/deep-runs/r1211/rp_hunter_casts_1214.py
"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path[:0] = [str(HERE.parent), str(DATA / "raidsim"), str(DATA)]
import run as R  # noqa: E402

R.set_game("forever")
import apl_opt as A  # noqa: E402
import reconvert_upstream_1204 as RC  # noqa: E402
import paths  # noqa: E402

ENTRIES = {"mm-lonewolf-raid": "turret", "bm-raid": "turret_hawk", "mm-raid": "turret"}   # mm-raid plays its tuned file; its base is turret
FIGHTS = 3000


def main():
    ap = argparse.ArgumentParser()
    ap.parse_args()
    repo = pathlib.Path(R.repo_path(argparse.Namespace(repo=None)))
    print("checkout", repo, R.git_commit(repo), flush=True)
    specs = json.load(open(DATA / "raidsim" / "specs.json", encoding="utf-8"))
    specs = specs.get("forever", specs)["hunter"]
    data = {b["id"]: b for b in json.load(open(paths.builds_json("forever", "hunter"), encoding="utf-8"))["builds"]}
    trees = R.load_trees(repo, "hunter")
    names = R.spell_names(repo, "hunter")
    out = {}
    for ename, fname in ENTRIES.items():
        entry = specs[ename]
        old = json.load(open(DATA / "raidsim" / "apls" / "hunter" / "upstream" / f"{fname}.apl.json", encoding="utf-8"))
        new = RC.convert(repo, RC.source(repo, "hunter", fname))
        own = json.load(open(R.apl_path(entry, repo, "raid"), encoding="utf-8"))
        page = R.page_gear("hunter", ename)
        bids = [b for b in entry.get("builds", []) if b in data]
        rots = {"committed": old, "fresh": new} if ename != "mm-raid" else {"own (tuned)": own}
        out[ename] = {}
        for label, rot in rots.items():
            builds = [dict({"label": b, "talents": R.talents_string(trees, R.alloc_of(data[b])), "apl_json": rot},
                           **({"gear_json": {"items": page[b]}} if b in page else {})) for b in bids]
            rows = A.bench(entry, repo, builds, FIGHTS, 1, "raid", f"rp1-{ename}-{label.split()[0]}")
            out[ename][label] = {b: {"dps": round((rows.get(b) or {}).get("dps") or 0, 2),
                                     "casts": {k: round(v, 2) for k, v in
                                               R.action_casts((rows.get(b) or {}).get("actions"), names)[1].items()}
                                     if (rows.get(b) or {}).get("actions") else {}} for b in bids}
        print(f"== {ename} ({fname})", flush=True)
        for b in bids:
            parts = []
            for label in rots:
                r = out[ename][label][b]
                parts.append(f"{label} {r['dps']}")
            print(f"  {b}: " + " | ".join(parts), flush=True)
            if len(rots) == 2:
                a, c = out[ename]["committed"][b]["casts"], out[ename]["fresh"][b]["casts"]
                for k in sorted(set(a) | set(c), key=str):
                    x, y = a.get(k, 0), c.get(k, 0)
                    if abs((x or 0) - (y or 0)) >= 0.05:
                        print(f"      {k}: {x} -> {y}", flush=True)
            else:
                print("      " + ", ".join(f"{k} {v}" for k, v in sorted(out[ename][label][b]["casts"].items(), key=lambda kv: -float(kv[1] or 0))[:14]), flush=True)
    (HERE / "rp-1-hunter-casts.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
