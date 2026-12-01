"""The audit session's addition to the boss-rule lane (2026-12-01): after the forced swaps, ONE normal one-slot pass (all slots, the usual
0.2% bar, the third-seed guard, list_guard and wear_check) on the 7 MAIN True Pre-BiS blocks whose set the forced pass changed (Balance,
Arcane, Arcane/Frost, Frostfire, Smite, Affliction, Aff/Destro): the ring that left carried stats the other slots were chosen around. Not
on the versions. slot_pass_1127.py itself, run with: its record moved to deep-runs/m1125/slot-pass-main7-1201.json (the 11-27 record
holds these blocks as done), True Pre-BiS only, the page picks from the pick table (the page run's reader refuses a record whose set has
just changed), and make_lists.mark left out (it would queue the versions' later steps, which the ruling keeps as they are). Adoptions
by the night rule, listed for the audit session."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "raidsim"), str(HERE.parent), str(HERE)]
import slot_pass_1127 as SP  # noqa: E402
import forced_slot_1201 as F  # noqa: E402,F401  (its import puts the pick-table reader on make_lists.page_picks)

SP.OUT = HERE / "m1125" / "slot-pass-main7-1201.json"
SP.ORDER = ("prebis",)
SP.M.mark = lambda *a, **k: None
SPECS = ["druid|Balance", "mage|Arcane", "mage|Hybrid Arcane/Frost", "mage|Hybrid Fire/Frost", "priest|Hybrid Discipline/Holy",
         "warlock|Affliction", "warlock|Hybrid Affliction/Destruction"]
if __name__ == "__main__":
    sys.argv = [sys.argv[0], "--part", "dps", "--spec", *SPECS] + sys.argv[1:]
    SP.main()
