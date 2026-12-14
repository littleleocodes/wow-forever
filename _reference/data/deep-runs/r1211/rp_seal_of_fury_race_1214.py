"""Re-pin condition 1 (2026-12-14, the Delegator): the staged Seal of Fury edit must reproduce the old behaviour. The prot-tank entry's
first build plays a minimal rotation (keep Seal of Fury rank N up, judge it whenever ready) on the old pin's patched bench (the main
clone, 9774cb963) and the new one's (the worktree, 3e9640d89, with the staged edit), seeds 1 and 2, 3,000 fights each, for a rank
below 20 (rank 2, level 18: core.ForeverLowLevel applies) and rank 7 (level 58, the control). Prints Judgement of Fury's damage per cast
and the seal's proc damage per cast on each pin; writes r1211/rp-2-seal-of-fury.json.

    python _reference/data/deep-runs/r1211/rp_seal_of_fury_race_1214.py <old repo> <new repo>
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
import run as R  # noqa: E402

R.set_game("forever")
import apl_opt as A  # noqa: E402
import paths  # noqa: E402

RANKS = {"rank 2 (level 18)": 1311656, "rank 7 (level 58)": 20423}
JUDGEMENT = 20271
FIGHTS = 3000


def rotation(seal):
    return {"type": "TypeAPL", "prepullActions": [],
            "priorityList": [
                {"action": {"condition": {"not": {"val": {"auraIsActive": {"auraId": {"spellId": seal}}}}},
                            "castSpell": {"spellId": {"spellId": seal}}}},
                {"action": {"condition": {"auraIsActive": {"auraId": {"spellId": seal}}},
                            "castSpell": {"spellId": {"spellId": JUDGEMENT}}}}]}


def main():
    repos = {"old 9774cb963": pathlib.Path(sys.argv[1]), "new 3e9640d89": pathlib.Path(sys.argv[2])}
    specs = json.load(open(DATA / "raidsim" / "specs.json", encoding="utf-8"))
    entry = specs.get("forever", specs)["paladin"]["prot-tank"]
    data = {b["id"]: b for b in json.load(open(paths.builds_json("forever", "paladin"), encoding="utf-8"))["builds"]}
    bid = entry["builds"][0]
    out = {}
    for pin, repo in repos.items():
        R.bench_current(repo)
        trees = R.load_trees(repo, "paladin")
        t = R.talents_string(trees, R.alloc_of(data[bid]))
        for rk, sid in RANKS.items():
            for seed in (1, 2):
                rows = A.bench(entry, repo, [{"label": bid, "talents": t, "apl_json": rotation(sid)}], FIGHTS, seed, "raid",
                               f"rp2-sof-{pin.split()[0]}-{sid}-{seed}")
                acts = (rows.get(bid) or {}).get("actions") or []
                if not out:
                    print("action row keys:", sorted(acts[0]) if acts else None, flush=True)
                keep = [{k: a.get(k) for k in ("spellId", "tag", "name", "casts", "damage", "dps", "hits", "crits") if k in a}
                        for a in acts if not a.get("pet")]
                out.setdefault(pin, {}).setdefault(rk, {})[seed] = keep
                print(f"{pin} {rk} seed {seed}:", flush=True)
                for a in keep:
                    if a.get("casts") or a.get("damage") or a.get("dps"):
                        print("   ", a, flush=True)
    (HERE / "rp-2-seal-of-fury.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
