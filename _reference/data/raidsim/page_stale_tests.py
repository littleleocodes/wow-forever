"""Tests of page_setting.stale_entries (2026-12-14, the Delegator after E-lite's stop 2: the stale test read the sets alone, so a changed
raid rotation and a moved simulator commit left page records "current"). Each case copies one real page record into a temporary
raidsim folder (paths.raidsim_dir patched), stamps it as fresh, then changes one thing:
  1. fresh: nothing changed -> not stale;
  2. sim.commit -> stale ("simulator commit");
  3. the stored rotation sha -> stale ("raid rotation");
  4. no rotation stamp, the rotation file newer than the record -> stale; older -> not stale;
  5. the set's content_sha -> stale (the old rule still holds).
Read-only for the project. Exit 1 on a failure.
    python _reference/data/raidsim/page_stale_tests.py
"""
import json
import os
import pathlib
import shutil
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import page_setting as PS  # noqa: E402
import paths  # noqa: E402
import run as R  # noqa: E402

CLS, ENTRY = "hunter", "bm-raid"


def main():
    import argparse
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    src = paths.raidsim_dir(CLS) / f"{ENTRY}-page.json"
    base = json.load(open(src, encoding="utf-8"))
    entry = R.SPECS[CLS][ENTRY]
    commit = R.git_commit(repo)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="page-stale-test-"))
    real = paths.raidsim_dir
    paths.raidsim_dir = lambda cls: tmp if cls == CLS else real(cls)
    fails = []

    def fresh():
        p = json.loads(json.dumps(base))
        p["sim"]["commit"] = commit
        p["rotation"] = PS.rotation_stamp(entry, repo)
        for r in p["results"]:   # the sets as they are now
            g = r["gear"]
            gf = PS.ROOT / g["file"]
            g["content_sha"] = PS.content_sha(gf, PS.list_bag(CLS, r.get("spec") or "", g.get("tier") or PS.PAGE_TIER))
        return p

    def check(name, p, want, why=None, mtime_shift=None):
        f = tmp / f"{ENTRY}-page.json"
        f.write_text(json.dumps(p), encoding="utf-8")
        if mtime_shift is not None:
            rf = PS.ROOT / p.get("rotation", {}).get("file", "") if p.get("rotation") else PS.ROOT / PS.rotation_stamp(entry, repo)["file"]
            t = rf.stat().st_mtime + mtime_shift
            os.utime(f, (t, t))
        got = PS.stale_entries((CLS,)).get(CLS, {}).get(ENTRY)
        ok = bool(got) == want and (not why or all(why in x for x in got))
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {'stale ' + str(got[:1]) if got else 'not stale'}")
        if not ok:
            fails.append(name)

    try:
        check("fresh record", fresh(), False)
        p = fresh(); p["sim"]["commit"] = "0000000000"
        check("sim.commit moved", p, True, "simulator commit")
        p = fresh(); p["rotation"]["sha"] = "0" * 16
        check("rotation sha changed", p, True, "raid rotation")
        p = fresh(); p.pop("rotation")
        check("no stamp, rotation newer than the record", p, True, "no stamp", mtime_shift=-60)
        p = fresh(); p.pop("rotation")
        check("no stamp, rotation older than the record", p, False, mtime_shift=+60)
        p = fresh(); p["results"][0]["gear"]["content_sha"] = "0" * 16
        check("set content changed", p, True)
    finally:
        paths.raidsim_dir = real
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{len(fails)} failures")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
