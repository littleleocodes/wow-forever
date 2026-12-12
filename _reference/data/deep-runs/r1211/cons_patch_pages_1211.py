"""Puts the consumables section on the pushed raid pages (2026-12-11 night, the Delegator: the section goes out first, on today's pages,
with no other change). For each page raidsim/consumables-section.json names: origin/main's page text through consumables_section.apply(),
written into the given checkout (a worktree on origin/main). Nothing else on a page moves. Prints each page's line counts.
    python _reference/data/deep-runs/r1211/cons_patch_pages_1211.py <checkout> [--only <page path> ...]"""
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path.insert(0, str(DATA / "raidsim"))
import consumables_section as CS  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("checkout")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    co = pathlib.Path(a.checkout)
    files = sorted({v["file"] for v in CS.data()["pages"].values()})
    for rel in files:
        if a.only and rel not in a.only:
            continue
        old = subprocess.run(["git", "-C", str(ROOT), "show", f"origin/main:{rel}"], capture_output=True, text=True, encoding="utf-8",
                             check=True).stdout
        new = CS.apply(old, rel)
        if new == old:
            raise SystemExit(f"{rel}: unchanged")
        (co / rel).write_text(new, encoding="utf-8", newline="\n")
        print(f"{rel}: {old.count(chr(10))} -> {new.count(chr(10))} lines ({', '.join(CS.keys_for(rel))})")


if __name__ == "__main__":
    main()
