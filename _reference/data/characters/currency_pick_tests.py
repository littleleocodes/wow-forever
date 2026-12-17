"""Tests of the currency source pick (2026-12-15, the Delegator: Arcea's refresh at 22:04 printed 910 Merchant's Favor, the export's 19:10
reading, while ForeverTape's saved file held 55 read at 22:03): todo.pick_currency_rows takes the set stamped newest, the export on a
tie, and marks a reading that trails the bags record; bags.currency_rows parses a saved file's currencies block, the newest of two
"Name-Realm" keys. `python currency_pick_tests.py` prints each case and exits 1 on any failure. No saved file of this PC is read."""
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bags  # noqa: E402
import todo  # noqa: E402

T_OLD, T_NEW, T_BAGS = 1797380000, 1797390181, 1797390211   # 19:13, 22:03:01, 22:03:31 on 2026-12-15


def row(q, t, cid="3402", src=None):
    r = {"character": "Arcea", "kind": "currency", "currency_id": cid, "name": "Merchant's Favor", "quantity": str(q), "read_at": str(t)}
    if src:
        r["source"] = src
    return r


SAVED = """ForeverTapeDB = {
["currencies"] = {
["Arcea-OldRealm"] = {
["list"] = {
{
["id"] = 3402,
["qty"] = 910,
["name"] = "Merchant's Favor",
},
},
["t"] = %d,
},
["Arcea-"] = {
["comprehension"] = {
["max"] = 300,
["rank"] = 242,
},
["list"] = {
{
["id"] = 3402,
["qty"] = 55,
["name"] = "Merchant's Favor",
},
},
["rank"] = {
["need"] = 750,
["level"] = 0,
["points"] = 0,
},
["t"] = %d,
},
},
}
""" % (T_OLD, T_NEW)


def main():
    fails = []

    def case(name, got, want):
        ok = got == want
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {got!r}" + ("" if ok else f" (want {want!r})"))
        if not ok:
            fails.append(name)

    def fav(rows):
        return next((r["quantity"] for r in rows if r.get("currency_id") == "3402"), None)

    # the case of 2026-12-15: the export behind the saved file
    got = todo.pick_currency_rows([row(910, T_OLD)], [row(55, T_NEW, src="saved file")], T_BAGS)
    case("saved file newer than the export: its reading", fav(got), "55")
    case("saved file newer: not stale (within a minute of the bags)", got[0]["stale"], False)
    got = todo.pick_currency_rows([row(55, T_NEW)], [row(910, T_OLD, src="saved file")], T_BAGS)
    case("export newer than the saved file: its reading", fav(got), "55")
    got = todo.pick_currency_rows([row(55, T_NEW)], [row(56, T_NEW, src="saved file")], T_BAGS)
    case("a tie: the export", fav(got), "55")
    case("no export rows: the saved file", fav(todo.pick_currency_rows([], [row(55, T_NEW)], T_BAGS)), "55")
    case("no saved rows: the export", fav(todo.pick_currency_rows([row(910, T_OLD)], [], T_BAGS)), "910")
    old = todo.pick_currency_rows([row(910, T_OLD)], [], T_BAGS)
    case("a reading older than the bags record is stale", old[0]["stale"], True)
    case("the stale reading says so", "may be out of date" in todo.cur_read(old[0]), True)
    case("two minutes behind the bags record is stale", todo.pick_currency_rows([row(55, T_BAGS - 120)], [], T_BAGS)[0]["stale"], True)
    case("without a bags record nothing is stale", todo.pick_currency_rows([row(910, T_OLD)], [], None)[0]["stale"], False)

    # the saved file's block: the newest of two keys, rows in the export's shape
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "WTF" / "Account" / "X" / "SavedVariables"
        f.mkdir(parents=True)
        (f / "ForeverTape.lua").write_text(SAVED, encoding="utf-8")
        rows = bags.currency_rows({"wow_dir": d}, "Arcea")
    case("saved file: the newer key's Favor", fav(rows), "55")
    case("saved file: read_at is the block's t", {r["read_at"] for r in rows}, {str(T_NEW)})
    case("saved file: rank and Comprehension rows", sorted(r["kind"] for r in rows), ["currency", "rank_points", "skill"])
    print(f"{len(fails)} failed" if fails else "all passed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
