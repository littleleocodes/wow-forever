"""The Delegator's ruling of 2026-12-11 on the Arcanite Dragonling, into the maker's rules (run only while no maker runs: it changes
maker_fp). gear_lists.py: an item whose use has a cooldown of 30 minutes or more and that is worn for it (no stats but armor, no weapon
damage) is in no list; an item the client asks a profession for to wear (wear_skill.py) is marked, not removed."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "raidsim/gear_lists.py"
raw = p.read_bytes().decode("utf-8"); nl = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
if "def long_use(" not in s:
    rep('''def lists_of(it, ctx):
''', '''# (2026-12-11, the Delegator's ruling) the lists rank what a set is worth on every boss, and the simulator presses a use at every pull:
# an item worn for a use with a cooldown of 30 minutes or more is in no list (the pages name it in a note instead)
LONG_USE_MS = 30 * 60 * 1000


def long_use(it):
    """The longest use cooldown in ms of an item worn for that use (30 minutes or more; no stats but armor, no weapon damage), else 0."""
    cd = max([int((e.get("onUse") or {}).get("cooldownMs") or 0) for e in it.get("itemEffects") or []] or [0])
    if cd < LONG_USE_MS:
        return 0
    o = (it.get("scalingOptions") or {}).get("0") or {}
    if o.get("weaponDamageMax") or any(v for k, v in (o.get("stats") or {}).items() if str(k) != "27"):
        return 0
    return cd


def lists_of(it, ctx):
''')
    rep('''    if q < 2 or q >= 5 or it["id"] in ctx["G"].SUSPECT_ITEMS:
        return NONE
    out, kinds = set(), set()
''', '''    if q < 2 or q >= 5 or it["id"] in ctx["G"].SUSPECT_ITEMS or long_use(it):
        return NONE
    out, kinds = set(), set()
''')
    rep('''            m["profession"] = ctx["professions"].get(int(srcs[0]["crafted"].get("profession") or 0), "the profession")
        by_spell''', '''            m["profession"] = ctx["professions"].get(int(srcs[0]["crafted"].get("profession") or 0), "the profession")
        if wear_skill.need(it["id"]):   # (2026-12-11, the Delegator's ruling) the client asks a profession to wear it: marked, still eligible
            m["profession"] = wear_skill.need(it["id"])[0]
        by_spell''')
    BT = "import bind_types as BT  # noqa: E402"
    rep(BT, BT + chr(10) + "import wear_skill  # noqa: E402")
    p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied")
