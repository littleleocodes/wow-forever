"""make_lists.py with no faction set made (the Delegator, 2026-12-11: no -alliance or -horde set until the user's answer on Alliance-only
lists). The no-PvP phase makes faction sets of its own (make_lists.nopvp), so its SIDES is emptied here; the maker's files and their
fingerprint stay as they are. Never with --phases sides.   python make_lists_nosides_1211.py <make_lists arguments>"""
import sys
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
if any("sides" in a for a in sys.argv[1:]) or "pairs" in " ".join(sys.argv[1:]):
    raise SystemExit("make_lists_nosides: the sides phase is held")
import make_lists as M   # noqa: E402
M.SIDES = ()
M.main()
