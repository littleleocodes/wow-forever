"""The guide export's carry guard (2026-12-14, the Delegator; addon_guide.pushed_carry, carry_guard): an export with the carry off is
refused while the pushed one was made with it on, unless WOW_FOREVER_CARRY_OFF=1; the live origin/main export is read as it stands.
Exit 1 on a failure.

    python _reference/data/characters/addon_carry_test.py
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import addon_guide as AG  # noqa: E402

fails = []


def check(name, got, want):
    print(("ok  " if got == want else "FAIL"), name, got)
    if got != want:
        fails.append(name)


def refused(pushed, on, off_ok):
    try:
        AG.carry_guard(pushed, on, off_ok)
        return False
    except SystemExit:
        return True


with_field_on = json.dumps({"carry": True, "lists": {}})
with_field_off = json.dumps({"carry": False, "lists": {"x": {"second_none": AG.CARRY_SECOND}}})
old_marked = json.dumps({"lists": {"x": {"y": {"slots": {"head": {"second_none": AG.CARRY_SECOND}}}}}}, indent=1)
old_clean = json.dumps({"lists": {"x": {"y": {"slots": {"head": {"second": {"items": [1]}}}}}}}, indent=1)
check("field true reads on", AG.pushed_carry(with_field_on), True)
check("field false wins over a marked second", AG.pushed_carry(with_field_off), False)
check("no field, a marked second reads on", AG.pushed_carry(old_marked), True)
check("no field, no marked second reads off", AG.pushed_carry(old_clean), False)
check("pushed on, carry unset: refused", refused(True, False, False), True)
check("pushed on, carry set: written", refused(True, True, False), False)
check("pushed on, carry ended on purpose: written", refused(True, False, True), False)
check("pushed off, carry unset: written", refused(False, False, False), False)
check("origin/main's export (fe5996ea, made with the carry on) reads on", AG.pushed_carry(), True)
check("records remade and not committed: refused",
      AG.uncommitted_inputs(" M _reference/data/raidsim/gear-links.json\n"), ["_reference/data/raidsim/gear-links.json"])
check("records committed: written", AG.uncommitted_inputs(""), [])
G = json.loads((AG.OUT).read_text(encoding="utf-8"))
check("the export carries its own records' pin and values date", (G["pin"], G["values_made"]), (AG.LINKS.get("commit"), AG.VALUES.get("made")))
print(f"{len(fails)} failures")
sys.exit(1 if fails else 0)
