"""Keep-on-tie run again on lists already made (2026-12-12 04:0x): the pushed-sets snapshot (r1211/before/tiers) lacked three pushed Alliance
sets that origin/main holds (mage Arcane and Fire Easy, warlock Destruction Easy: pushed 2026-12-01, after the snapshot), so their makes
fell back to the refused pushed main as the counterpart and the new main stood unraced. With the three files copied in from origin/main,
this runs make_lists.keep_on_tie on the made file, as the lists phase does after a make; the lane's state is not touched (the step stays
marked). Arguments: "class|spec|tier" ...
  python -u _reference/data/deep-runs/r1211/keep_again_1212.py "mage|Fire|dungeon" "mage|Arcane|dungeon"   (make_lists' environment)"""
import argparse, sys, pathlib
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M  # noqa: E402
GT, R = M.GT, M.R
R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
for arg in sys.argv[1:]:
    cls, spec, tier = arg.split("|")
    s = next(x for x in M.specs([cls], [spec]) if x["spec"] == spec)
    print(arg, "->", M.keep_on_tie(s, tier, repo, db, zones), flush=True)
