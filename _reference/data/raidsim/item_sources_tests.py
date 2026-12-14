"""Tests of item_sources.kinds_from_wowhead (2026-12-14, the Delegator's yes to the shape): a reward of Onyxia's head quests is "onyxia"
whatever the quest's own zone. The input is the reward-from-q block of Onyxia Blood Talisman's Wowhead Forever page as read on 2026-12-14
(the block's own rows, cut to the fields the parser reads: category, id, itemchoices, level, name, side). The quests sit in the capitals
(1519 Stormwind, 1637 Orgrimmar): read by zone alone they were plain "quest", open to every list, Easy included.
  1. 18406 Onyxia Blood Talisman -> two "onyxia" facts, each with "via";
  2. the same rows for an item not in gear_opt.RAID_QUEST -> "quest" (the rule is the name's, not the quests');
  3. the same rows with no name given -> "quest" (callers that pass none are unchanged).
Exit 1 on a failure.
    python _reference/data/raidsim/item_sources_tests.py
"""
import argparse
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import gear_tiers as GT  # noqa: E402
import item_sources as IS  # noqa: E402
import run as R  # noqa: E402

TAB = ("template: 'quest',\n    id: 'reward-from-q',\n    data: ["
       '{"category":1637,"id":7491,"itemchoices":[[18406,1],[18403,1],[18404,1]],"level":60,"name":"For All To See","side":2},'
       '{"category":1519,"id":7496,"itemchoices":[[18406,1],[18403,1],[18404,1]],"level":60,"name":"Celebrating Good Times","side":1}],\n')


def main():
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    args = (zones, GT, GT.G.RAID_OK, GT.G.RAID_NO, GT.DUNGEONS | IS.FOREVER_DUNGEONS)
    fails = []

    def check(label, got, want_kind, want_via):
        kinds = [k for k, _ in got]
        ok = len(got) == 2 and all(k == want_kind for k in kinds) and all(("via" in f) == want_via for _, f in got)
        print(f"{'ok  ' if ok else 'FAIL'} {label}: {kinds} via={[('via' in f) for _, f in got]}")
        if not ok:
            fails.append(label)

    tabs = {"reward-from-q": TAB}
    check("18406 Onyxia Blood Talisman", IS.kinds_from_wowhead(18406, tabs, *args, name="Onyxia Blood Talisman"), "onyxia", True)
    check("an item not in RAID_QUEST", IS.kinds_from_wowhead(18406, tabs, *args, name="Some Other Ring"), "quest", False)
    check("no name given", IS.kinds_from_wowhead(18406, tabs, *args), "quest", False)
    for iid in (18403, 18404):
        nm = (db.get(iid) or {}).get("name")
        check(f"{iid} {nm}", IS.kinds_from_wowhead(iid, tabs, *args, name=nm), "onyxia", True)
    print(f"{len(fails)} failures")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
