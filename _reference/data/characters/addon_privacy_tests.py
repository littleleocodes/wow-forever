"""Tests of addon_privacy.rel (2026-12-14, the Delegator's guard after a doubled path emptied 8 heal points' output fields): the same
answer from every working folder, an absolute path inside the repository made relative, a path outside left as is, a doubled path
refused. `python addon_privacy_tests.py` prints each case and exits 1 on any failure."""
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import addon_privacy as AP  # noqa: E402

SET = "_reference/data/raidsim/gear_sets/forever/tiers/priest-holy-prebis.gear.json"


def main():
    fails = []

    def case(name, got, want):
        ok = got == want
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {got!r}" + ("" if ok else f" (want {want!r})"))
        if not ok:
            fails.append(name)
    here = os.getcwd()
    try:
        for cwd in (ROOT, ROOT / "_reference", ROOT / "_reference" / "data", HERE):
            os.chdir(cwd)
            case(f"relative, cwd {cwd.relative_to(ROOT).as_posix() or '.'}", AP.rel(SET, ROOT), SET)
            case(f"absolute, cwd {cwd.relative_to(ROOT).as_posix() or '.'}", AP.rel(str(ROOT / SET), ROOT), SET)
            case(f"backslashes, cwd {cwd.relative_to(ROOT).as_posix() or '.'}", AP.rel(SET.replace("/", "\\"), ROOT), SET)
    finally:
        os.chdir(here)
    out = pathlib.Path(ROOT.anchor) / "elsewhere" / "x.json"
    case("outside the repository, as is", AP.rel(str(out), ROOT), str(out).replace("\\", "/"))
    try:
        AP.rel("_reference/data/" + SET, ROOT)
        case("a doubled path is refused", "accepted", "refused")
    except SystemExit:
        case("a doubled path is refused", "refused", "refused")
    print(f"{len(fails)} failures")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
