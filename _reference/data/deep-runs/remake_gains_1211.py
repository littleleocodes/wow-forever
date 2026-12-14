"""The class lines' gains on the audit session's base (2026-11-25): each main list set (Easy, True Pre-BiS, True BiS) of the 31 page specs
against the set before the lane (deep-runs/r1211/before/), only its illegal slots repaired (an item its list no longer takes, or a
repeated unique key, takes the new set's item for that slot), raced in a full raid at 12,000 fights on seeds 1 and 2. A set equal to its
repaired base is "forced, equal to the repaired set" when the before-set had an illegal slot, else "unchanged"; otherwise "changed by
choice". The hunters' ranged weapon before and after; Affliction's True Pre-BiS against 964 (the old set plus Ironbark Staff). Runs only
in a gap of the lane (one maker at a time). Output deep-runs/r1211/remake-gains-1211.json."""
import argparse
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "raidsim"), str(HERE.parent)]
import make_lists as M  # noqa: E402

GT, G, R = M.GT, M.G, M.R
ROOT = HERE.parents[2]
RG = G.SLOT_INDEX["ranged"]


def bench(repo, entry, tal, sets, seed, tag):
    rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in sets.items()],
                                         12000, seed, "raid"), tag)
    return {x: round((rows.get(x) or {}).get("dps") or 0.0, 2) for x in sets}


def main():
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    ctx = GT.rules_ctx(zones, repo)
    out = []
    only = {tuple(x.strip().split("|")) for x in sys.argv[1:] if x.strip()}   # "class|spec|list" to redo only those rows
    prev = {(r["class"], r["spec"], r["list"]): r for r in json.load(open(HERE / "r1211" / os.environ.get("WOW_FOREVER_GAINS_FILE", "remake-gains-1211.json"), encoding="utf-8"))} if only else {}
    for s in M.specs([], []):
        entry, tal = R.SPECS[s["cls"]][s["entry"]], M.talents_of(s, repo)
        rec = json.load(open(s["record"], encoding="utf-8"))
        for tier in os.environ.get("WOW_FOREVER_GAINS_TIERS", "dungeon,prebis").split(","):   # (2026-12-12) stage B: bis
            if only and (s["cls"], s["spec"], tier) not in only:
                if (s["cls"], s["spec"], tier) in prev:
                    out.append(prev[(s["cls"], s["spec"], tier)])
                continue
            g = (rec.get("gear") or {}).get(tier)
            if not isinstance(g, dict) or not g.get("gear"):
                continue
            new = GT.norm17(json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"])
            bp = HERE / "r1211" / "before" / "tiers" / pathlib.Path(g["gear"]).name
            cpn = GT.counterpart(ROOT / g["gear"])[1]   # (2026-12-12, the Delegator) the pushed Alliance set when one was pushed
            if cpn:
                bp = HERE / "r1211" / "before" / "tiers" / cpn
            if not bp.exists():
                out.append({"class": s["cls"], "spec": s["spec"], "list": tier, "note": "no before-set"})
                continue
            old = GT.norm17(json.load(open(bp, encoding="utf-8"))["items"])
            bad, held = [], set()
            for i in range(17):
                iid = old[i].get("id")
                if iid and (iid not in db or tier not in GT.GL.lists_of(db[iid], ctx)):
                    bad.append(i)
                k = G.unique_keys(db.get(iid)) if iid else set()
                if k & held and i not in bad:
                    bad.append(i)
                held |= k
            base = [dict(new[i]) if i in bad else dict(old[i]) for i in range(17)]
            for _ in range(17):   # (12:10) a re-filled slot can repeat a unique item the old set keeps elsewhere: re-fill until wearable
                w_ = GT.wear_check(s["cls"], base, db)
                if not w_:
                    break
                more = [int(x.split()[1]) for x in w_ if x.startswith("slot ")]
                more = [i for i in more if i not in bad] or [i for i in range(17) if i not in bad and base[i].get("id") != new[i].get("id")][:1]
                if not more:
                    break
                bad += more
                base = [dict(new[i]) if i in bad else dict(old[i]) for i in range(17)]
            if GT.wear_check(s["cls"], base, db):
                out.append({"class": s["cls"], "spec": s["spec"], "list": tier, "note": "no wearable repaired base"})
                continue
            key = lambda its: [(x.get("id"), x.get("enchant")) for x in its]  # noqa: E731
            row = {"class": s["cls"], "spec": s["spec"], "list": tier, "repaired_slots": bad, "base": bp.name}
            if key(base) == key(new):
                row["kind"] = "forced, equal to the repaired set" if bad else "unchanged"
            else:
                r = {sd: bench(repo, entry, tal, {"base": base, "new": new}, sd, f"gains-{s['cls']}-{tier}-{sd}") for sd in (1, 2)}
                row.update(kind="changed by choice" if not bad else "forced, then changed by choice",
                           dps={sd: r[sd] for sd in r}, gain=[round(r[sd]["new"] / r[sd]["base"] - 1, 5) for sd in (1, 2)])
            if s["cls"] == "hunter":
                row["ranged"] = [(db.get(old[RG].get("id")) or {}).get("name"), (db.get(new[RG].get("id")) or {}).get("name")]
            out.append(row)
            print(json.dumps(row)[:300], flush=True)
    (HERE / "r1211" / os.environ.get("WOW_FOREVER_GAINS_FILE", "remake-gains-1211.json")).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("done", flush=True)


if __name__ == "__main__":
    main()
