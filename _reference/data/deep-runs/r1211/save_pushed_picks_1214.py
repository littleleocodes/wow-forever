"""The pick table of a commit's own pages (2026-12-14, the Delegator after E-lite's stop 2: picks_compare had compared today's picks with a
table older than the last push, m1208's of 2026-12-08, and read five page numbers already pushed as moves). Every page push saves the
table of the commit it pushes, made from that commit's own page records: a detached worktree at the commit (under the scratch folder
given, else the system temp folder), d2f_pick_table_1201.py run there with WOW_FOREVER_PICK_TABLE_OUT, the table copied to
r1211/pushed-picks/pick-table-<short commit>.json (and .md), the worktree removed. picks_compare_1214.py reads the file of origin/main's
head and fails when it is missing. Run it before the push (the push step: deep-runs/r1211/push_step_1214.sh).
    python _reference/data/deep-runs/r1211/save_pushed_picks_1214.py <commit>
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "pushed-picks"


def git(*a, cwd=ROOT):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    commit = git("rev-parse", "--short=8", sys.argv[1])
    dest = OUT / f"pick-table-{commit}.json"
    if dest.exists():
        print(f"already saved: {dest.relative_to(ROOT).as_posix()}")
        return
    OUT.mkdir(exist_ok=True)
    wt = pathlib.Path(tempfile.mkdtemp(prefix=f"picks-{commit}-"))
    tmp_out = pathlib.Path(tempfile.mkdtemp(prefix=f"picks-out-{commit}-"))
    shutil.rmtree(wt)          # git worktree add wants a path that does not exist
    git("worktree", "add", "--detach", str(wt), commit)
    try:
        env = dict(os.environ, WOW_FOREVER_PICK_TABLE_OUT=str(tmp_out), PYTHONIOENCODING="utf-8")
        r = subprocess.run([sys.executable, "-u", str(wt / "_reference/data/deep-runs/d2f_pick_table_1201.py")], cwd=wt, env=env,
                           capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0 or not (tmp_out / "pick-table-1201.json").exists():
            print(r.stdout[-3000:], r.stderr[-3000:])
            sys.exit(f"the pick table of {commit} could not be made")
        dirty = git("status", "--short", cwd=wt)
        if dirty:
            sys.exit(f"the pick table run wrote into the worktree of {commit}:\n{dirty}")
        shutil.copyfile(tmp_out / "pick-table-1201.json", dest)
        shutil.copyfile(tmp_out / "pick-table-1201.md", dest.with_suffix(".md"))
    finally:
        git("worktree", "remove", "--force", str(wt))
        shutil.rmtree(tmp_out, ignore_errors=True)
    print(f"saved: {dest.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
