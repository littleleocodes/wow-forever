"""(2026-12-09, the Delegator's condition (1) on the December re-pin's leveling lane) the Combat/Subtlety rogue's leveling order: the
record's new order (fightlab/open/rogue.json subtlety-leveling, the winner's allocation) against the pushed build's order
(combat-subtlety-open-leveling in proposed-builds.json), levels 20-60 by ten, weighted level / 10, 3,000 fights, seeds 3 and 4 (common
random numbers, each level judged as a level of the build's path); then the level each talent's first point arrives at in both orders,
the signature talents marked. Writes deep-runs/repin-1207/rogue-order-check-1209.json. Read-only otherwise."""
import json
import multiprocessing
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
FLD = DATA / "fightlab"
sys.path[:0] = [str(FLD), str(DATA / "scorer"), str(DATA)]
import fl_open_search as FO  # noqa: E402
import fl_talent_opt as FT  # noqa: E402
import fl_levels as FLV  # noqa: E402
import paths  # noqa: E402

CLS, ROT, BID = "rogue", "subtlety-leveling", "combat-subtlety-open-leveling"
LEVELS = [20, 30, 40, 50, 60]
FIGHTS = 3000


def first_levels(order):
    """{talent: the level its first point arrives} from an order (the order's points from level 10, one a level)."""
    out = {}
    for i, (_, t) in enumerate(FLV.expand(order)):
        out.setdefault(t, 10 + i)
    return out


def main():
    rec = json.load(open(FLD / "open" / "rogue.json", encoding="utf-8"))["rotations"][ROT]
    pushed = next(b for b in json.load(open(paths.builds_json("forever", CLS), encoding="utf-8"))["builds"] if b["id"] == BID)
    new = {"allocation": rec["winner"]["allocation"], "order": rec["order"]}
    old = {"allocation": pushed["allocation"], "order": pushed["order"]}
    same_alloc = {k: v for k, v in FT.flat_of(new).items() if v} == {k: v for k, v in FT.flat_of(old).items() if v}
    out = {"made": "2026-12-09", "levels": LEVELS, "fights": FIGHTS, "same_allocation": same_alloc, "seeds": {}}
    with multiprocessing.Pool(10, initializer=FT._init, initargs=("greens",)) as pool:
        for seed in (3, 4):
            wn, wo = FLV.evaluate(pool, CLS, ROT, [new, old], LEVELS, FIGHTS, seed)
            out["seeds"][seed] = {"new": round(wn, 3), "pushed": round(wo, 3), "gain": round(wo / wn - 1, 4)}
            print(f"seed {seed}: new order {wn:.2f} s, pushed order {wo:.2f} s, {wo / wn - 1:+.2%} faster", flush=True)
    fn, fo = first_levels(new["order"]), first_levels(old["order"])
    ss = json.load(open(DATA / "signature_spells.json", encoding="utf-8")).get(CLS, {})
    sig = set((ss.get("Hybrid Combat/Subtlety") or {}).get("required") or []) | set(ss["Subtlety"]["required"]) | set(ss["Combat"]["required"])
    rows = []
    for t in sorted(set(fn) | set(fo), key=lambda t: (fn.get(t, 99), t)):
        a, b = fn.get(t), fo.get(t)
        if a != b:
            rows.append({"talent": t, "new": a, "pushed": b, "later_by": (a - b) if a and b else None, "signature": t in sig})
    out["first_point_moves"] = rows
    out["later_than_two"] = [r for r in rows if r["later_by"] and r["later_by"] > 2]
    for r in rows:
        print(f"  {r['talent']}: pushed {r['pushed']} -> new {r['new']}" + (" (signature)" if r["signature"] else ""))
    (HERE / "repin-1207" / "rogue-order-check-1209.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
