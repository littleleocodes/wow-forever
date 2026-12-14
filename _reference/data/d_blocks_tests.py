"""Tests of stage D's block logic (2026-12-14): d_blocks' sha agrees with page_setting's; a D record counts only while its block's set is
unchanged; gear_tables shows D's ranked candidates only then, never a held one, and falls back when the slot's Best moved; the gate's
first, alts and effects checks catch a fault of each kind. Synthetic records in a temporary folder; no simulator run, nothing in the
repository written.
    python _reference/data/d_blocks_tests.py
"""
import json
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "raidsim")]
import d_blocks as DB  # noqa: E402
import page_setting as PS  # noqa: E402
import fresh_gate as FG  # noqa: E402
import gear_tables as GTB  # noqa: E402

FAILS = []


def check(name, cond):
    print(f"{'ok  ' if cond else 'FAIL'} {name}")
    if not cond:
        FAILS.append(name)


def real_case():
    """A real block (mage Frost True Pre-BiS) and, for one of its slots, two items the list admits that the set does not wear (Fire's and
    Arcane's items in that slot)."""
    sp = GTB.data()["specs"]
    rows = sp["mage|Frost"]["lists"]["prebis"]["rows"]
    own = {r["id"] for r in rows}
    for r in rows:
        alts = []
        for other in ("mage|Fire", "mage|Arcane", "mage|Hybrid Fire/Frost", "mage|Hybrid Arcane/Frost"):
            o = next((x for x in sp[other]["lists"]["prebis"]["rows"] if x["index"] == r["index"]), None)
            if o and o["id"] not in own and o["id"] not in alts:
                alts.append(o["id"])
        if len(alts) >= 2:
            return rows, r, alts[:2]
    return rows, None, []


def main():
    items = [{"id": 1, "enchant": 2}, {}, {"id": 3}, {}, {}]
    check("items_sha equals page_setting's (no bag)", DB.items_sha(items) == PS.items_sha(items))
    check("items_sha equals page_setting's (a hunter's bag)", DB.items_sha(items, "RibblysQuiver") == PS.items_sha(items, "RibblysQuiver"))
    check("trailing empty slots do not count", DB.items_sha(items[:3]) == DB.items_sha(items))

    with tempfile.TemporaryDirectory() as td:
        f = pathlib.Path(td) / "set.gear.json"
        f.write_text(json.dumps({"items": items}), encoding="utf-8")
        b = {"key": "mage|Frost|prebis", "cls": "mage", "spec": "Frost", "lk": "prebis", "role": None, "set": f.as_posix(), "bag": None}
        rec = {"blocks": {b["key"]: {"block": b, "set_sha": DB.block_sha(b), "done": "x", "slots": {}}}}
        DB._CACHE.clear()
        check("current: a record raced against the set on disk counts", DB.current(b["key"], b, rec) is not None)
        rec2 = {"blocks": {b["key"]: dict(rec["blocks"][b["key"]], done=None)}}
        check("current: an unfinished record does not count", DB.current(b["key"], b, rec2) is None)
        f.write_text(json.dumps({"items": [{"id": 9}] + items[1:]}), encoding="utf-8")
        DB._CACHE.clear()
        check("current: a record whose set changed does not count", DB.current(b["key"], b, rec) is None)

        # the reader: a real block, D's record pointing at its real set
        rows, row, alts = real_case()
        check("found a real slot with two admitted items not worn", row is not None)
        if row is not None:
            blk = next(x for x in DB.blocks(["mage|Frost"]) if x["lk"] == "prebis")
            ranked = [{"item": alts[0], "name": "A", "less": 0.004, "evidence": "both seeds", "gains": [-0.004, -0.004], "held": False},
                      {"item": alts[1], "name": "B", "less": 0.006, "evidence": "both seeds", "gains": [-0.006, -0.006], "held": False}]
            drec = {"blocks": {blk["key"]: {"block": blk, "set_sha": DB.block_sha(blk), "done": "x",
                                            "slots": {str(row["index"]): {"shown": row["id"], "ranked": ranked}}}}}
            keep = GTB._d_rec
            try:
                GTB._d_rec = lambda: drec
                DB._CACHE.clear()
                ctx = ("mage", "Frost", "prebis", frozenset(r["id"] for r in rows), None)
                got = GTB.ranked_alts(ctx, row, n=2)
                check("reader: D's two candidates, in D's order", [x["id"] for x in got] == alts[:2])
                check("reader: D's evidence and gap carried", got and got[0]["less"] == 0.004 and got[0]["evidence"] == "both seeds")
                ranked[0]["held"] = True
                got = GTB.ranked_alts(ctx, row, n=2)
                check("reader: a held candidate (stop 2) is never shown", [x["id"] for x in got] == [alts[1]])
                ranked[0]["held"] = False
                moved = dict(row, id=alts[1])
                check("reader: a slot whose Best is not the item D raced against falls back", GTB._d_slot(ctx, moved) is None)
                drec["blocks"][blk["key"]]["set_sha"] = "0" * 16
                DB._CACHE.clear()
                check("reader: a record raced against another set is not read", GTB._d_slot(ctx, row) is None)
            finally:
                GTB._d_rec = keep
                DB._CACHE.clear()

    # the gate's three stage D checks
    bl = [{"key": "a|B|prebis"}, {"key": "a|B|bis"}]
    snap = {"blocks": {"a|B|prebis": {"set_sha": "s1", "first": {"0": 5}}, "a|B|bis": {"set_sha": "s2", "first": {"0": 6}}}}
    sha = {"a|B|prebis": "s1", "a|B|bis": "s2"}
    first = {"a|B|prebis": {"0": 5}, "a|B|bis": {"0": 6}}
    check("first: clean", FG.first_problems(bl, snap, lambda b: sha[b["key"]], lambda b: first[b["key"]]) == [])
    check("first: a set changed", FG.first_problems(bl, snap, lambda b: dict(sha, **{"a|B|bis": "x"})[b["key"]],
                                                    lambda b: first[b["key"]]) != [])
    check("first: a first choice moved", any("slots ['0']" in p for p in FG.first_problems(
        bl, snap, lambda b: sha[b["key"]], lambda b: dict(first, **{"a|B|prebis": {"0": 7}})[b["key"]])))
    check("first: a block missing from the snapshot", FG.first_problems(bl + [{"key": "c|D|bis"}], snap, lambda b: "s",
                                                                        lambda b: {}) != [])
    check("alts: clean", FG.alts_problems(bl, lambda b: {}) == [])
    check("alts: a block without a current D record", len(FG.alts_problems(bl, lambda b: None if b["key"] == "a|B|bis" else {})) == 1)
    ie = {"a|B": {"True Pre-BiS": {"set_sha": "s1", "pin": "9774cb963"}}}
    check("effects: clean", FG.effects_problems(ie, lambda sk, lab: "s1", "9774cb963") == [])
    check("effects: the set changed since", FG.effects_problems(ie, lambda sk, lab: "s9", "9774cb963") != [])
    check("effects: another pin", FG.effects_problems(ie, lambda sk, lab: "s1", "14ebe8735") != [])
    check("effects: a point with no block", FG.effects_problems(ie, lambda sk, lab: None, "9774cb963") != [])
    print(f"{len(FAILS)} failures")
    raise SystemExit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
