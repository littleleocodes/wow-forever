"""Tests of the interim carry (2026-12-12, the Delegator's interim export; gear_tables.carry_stale, CARRY_NOTE, consumables_section.marked).
No run, no page written: each case renders lists sections and consumables sections in memory against a synthetic "pushed" gear-links file
in the scratch folder given as the first argument.
  python deep-runs/r1211/carry_tests_1212.py <scratch dir>"""
import copy
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "raidsim"))
import gear_tables as GT   # noqa: E402
import consumables_section as CS   # noqa: E402

TMP = pathlib.Path(sys.argv[1])
TMP.mkdir(parents=True, exist_ok=True)
CUR = json.load(open(HERE / "raidsim" / "gear-links.json", encoding="utf-8"))
FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def carry(pushed):
    """Turn the carry on against `pushed` (a gear-links dict), or off with None."""
    GT._carry.cache_clear()
    if pushed is None:
        os.environ.pop("WOW_FOREVER_CARRY", None)
        return
    pl = TMP / "pushed-links.json"
    json.dump(pushed, open(pl, "w", encoding="utf-8"))
    cf = TMP / "carry.json"
    json.dump({"pushed_links": str(pl)}, open(cf, "w", encoding="utf-8"))
    os.environ["WOW_FOREVER_CARRY"] = str(cf)


def section(cls, spec, role=None):
    GT.COUNT.clear()
    return GT.lists_section(cls, spec, role)


CASES = [("mage", "Fire", None), ("hunter", "Survival", None), ("warrior", "Protection", "tank"), ("priest", "Holy", "heal"),
         ("druid", "Balance", None)]

# 1. off: no note, no "not measured again yet"
carry(None)
off = {c: section(*c) for c in CASES}
check(all(GT.CARRY_NOTE not in "\n".join(v) and GT.NOT_AGAIN not in "\n".join(v) for v in off.values()), "carry off: no note, no stale cell")

# 2. on, pushed = today's: the note once, every other line identical
carry(CUR)
for c in CASES:
    on = section(*c)
    at = [i for i, x in enumerate(on) if GT.CARRY_NOTE in x]
    rest = on[:at[0]] + on[at[0] + 2:] if len(at) == 1 else on
    check(len(at) == 1 and rest == off[c], f"carry on, nothing changed: {c} the note once, the tables as without the carry")

# 3. one slot changed in the pushed True BiS of Fire: that row reads "not measured again yet" twice, the others are unchanged
P = copy.deepcopy(CUR)
rows = P["specs"]["mage|Fire"]["lists"]["bis"]["rows"]
ch = rows[1]
ch["id"] = -1
carry(P)
on = section("mage", "Fire")
at = [i for i, x in enumerate(on) if GT.CARRY_NOTE in x]
on = on[:at[0]] + on[at[0] + 2:]
diff = [(a, b) for a, b in zip(off[CASES[0]], on) if a != b]
slot = ch["slot"]
check(len(on) == len(off[CASES[0]]), "one slot changed: same number of lines")
stale_lines = [b for a, b in diff]
check(all(b.startswith(f"| {slot} |") and b.endswith(f"| {GT.NOT_AGAIN} | {GT.NOT_AGAIN} |") for b in stale_lines) and len(stale_lines) >= 1,
      f"one slot changed: only {slot} rows differ ({len(stale_lines)}), and they read '{GT.NOT_AGAIN}' in both cells")
# the True BiS table holds the slot once; a side or no-PvP table of True BiS takes the base list's row when the pushed page lacks its key
bis_keys = [k for k in CUR["specs"]["mage|Fire"]["lists"] if k.startswith("bis")]
print("     Fire's True BiS tables:", bis_keys, "stale rows:", len(stale_lines))

# 4. the base-list fallback: a key the pushed page lacks compares with its base list
P2 = copy.deepcopy(CUR)
L2 = P2["specs"]["mage|Fire"]["lists"]
extra = [k for k in L2 if k.startswith("bis-")]
for k in extra:
    del L2[k]
carry(P2)
ok = True
for k in [k for k in CUR["specs"]["mage|Fire"]["lists"] if k.startswith("bis-")]:
    for r in CUR["specs"]["mage|Fire"]["lists"][k]["rows"]:
        base = {x["index"]: x["id"] for x in CUR["specs"]["mage|Fire"]["lists"]["bis"]["rows"]}
        want = base.get(r["index"]) != r["id"]
        ok &= GT.carry_stale(("mage", "Fire", k, frozenset(), None), r) == want
check(ok, f"base-list fallback: {extra} judged against the pushed True BiS rows")

# 5. role keys: a tank reads "<class>|<spec>|tank", a healer "<class>|<spec>|heal"
P3 = copy.deepcopy(CUR)
P3["specs"]["warrior|Protection|tank"]["lists"]["prebis"]["rows"][0]["id"] = -1
P3["specs"]["priest|Holy|heal"]["lists"]["prebis"]["rows"][2]["id"] = -1
carry(P3)
t0 = CUR["specs"]["warrior|Protection|tank"]["lists"]["prebis"]["rows"][0]
h2 = CUR["specs"]["priest|Holy|heal"]["lists"]["prebis"]["rows"][2]
t1 = CUR["specs"]["warrior|Protection|tank"]["lists"]["prebis"]["rows"][1]
check(GT.carry_stale(("warrior", "Protection", "prebis", frozenset(), "tank"), t0)
      and not GT.carry_stale(("warrior", "Protection", "prebis", frozenset(), "tank"), t1), "tank key: the tank's own pushed rows")
check(GT.carry_stale(("priest", "Holy", "prebis", frozenset(), "heal"), h2), "healer key: the healer's own pushed rows")

# 6. the consumables mark: on exactly the pages whose True Pre-BiS changed, once, on the gains line
P4 = copy.deepcopy(CUR)
for k in ("mage|Fire", "warrior|Protection|tank", "priest|Holy|heal"):
    P4["specs"][k]["lists"]["prebis"]["rows"][0]["id"] = -1
carry(P4)
pages = CS.data()["pages"]
marked = {k for k in pages if GT.cons_stale(k)}
check(marked == {"mage|Fire", "warrior|Protection (tank)", "priest|Holy"}, f"consumables mark on the changed pages only: {sorted(marked)}")
for k in sorted(marked):
    a, b = pages[k]["lines"], CS.marked(k, pages[k]["lines"])
    new = [y for y in b if y not in a]
    i = b.index(new[0]) if new else -1
    check(len(b) == len(a) + 1 and len(new) == 1 and GT.CONS_MARK in new[0].lower() and "True Pre-BiS" in b[i - 1] and b[:i] + b[i + 1:] == a,
          f"consumables mark: {k} one line after '{b[i - 1][:60] if new else '-'}'")
carry(CUR)
check(not any(GT.cons_stale(k) for k in pages), "consumables: no mark when no True Pre-BiS changed")
# every page's gains line takes the mark (the line exists once on every page)
carry(P4)
bad = []
for k in pages:
    n = sum(1 for x in pages[k]["lines"] if x.startswith("> ") and "True Pre-BiS" in x)
    if n != 1:
        bad.append((k, n))
check(not bad, f"every consumables section has one measurement line the mark can follow: {bad}")
try:
    P5 = copy.deepcopy(CUR)   # the mark on every page at once (all True Pre-BiS changed): no page fails
    for sk, v in P5["specs"].items():
        if (v.get("lists") or {}).get("prebis"):
            v["lists"]["prebis"]["rows"][0]["id"] = -1
    carry(P5)
    ok5 = all(len(CS.marked(k, pages[k]["lines"])) == len(pages[k]["lines"]) + 1 for k in pages)
except SystemExit as e:
    ok5 = False
    print("    ", e)
check(ok5, f"every page takes the mark when its True Pre-BiS changed ({len(pages)} pages)")

carry(None)
print("carry tests:", "PASSED" if not FAILS else f"{len(FAILS)} FAILED")
sys.exit(1 if FAILS else 0)
