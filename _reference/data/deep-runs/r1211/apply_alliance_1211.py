"""The user's decision of 2026-12-11 ("Alliance only, no friend uses Horde so it can be totally scraped"), into the maker's rules (run only
while no maker runs: it changes maker_fp): no list takes an item only the Horde can get, and no faction set is made."""
import pathlib
D = pathlib.Path(__file__).resolve().parents[2] / "raidsim"


def edit(name, pairs, done):
    p = D / name
    raw = p.read_bytes().decode("utf-8"); nl = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
    if done in s:
        return print(name, "already applied")
    for a, b in pairs:
        assert s.count(a) == 1, (name, a, s.count(a)); s = s.replace(a, b)
    p.write_bytes(s.replace("\n", nl).encode("utf-8")); print(name, "applied")


edit("gear_lists.py", [('''def lists_of(it, ctx):
''', '''# (2026-12-11) the user: "Alliance only, no friend uses Horde so it can be totally scraped". No list takes an item only the Horde can get
# (faction_of); no faction set is made (make_lists.SIDES). The 796 items of that day: deep-runs/r1211/horde-removal-1211.md.
ALLIANCE_ONLY = True


def lists_of(it, ctx):
'''), ('''in ctx["G"].SUSPECT_ITEMS or long_use(it):
        return NONE
''', '''in ctx["G"].SUSPECT_ITEMS or long_use(it):
        return NONE
    if ALLIANCE_ONLY and faction_of(it, ctx) == "Horde":
        return NONE
''')], "ALLIANCE_ONLY = True")
edit("make_lists.py", [('''SIDES = ("Alliance", "Horde")
''', '''SIDES = ()   # (2026-12-11) the user: "Alliance only"; one list each, made from an Alliance pool (gear_lists.ALLIANCE_ONLY), no faction set
'''), ('default="lists,down,nopvp,sides,tanks-healers,check,rank"', 'default="lists,down,nopvp,tanks-healers,check,rank"')], "SIDES = ()")
