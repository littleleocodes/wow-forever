"""Puts the page layout (_reference/data/page_layout.py) on the raid pages (2026-12-12, the Delegator 03:03: a prepared commit on a local
branch off abd263f2, LAYOUT "B" and FOLD_HORDE, pushed only on the user's word). For each page raidsim/consumables-section.json names:
the checkout's committed page text (git show HEAD:) through page_layout.apply(), written back. Checks on every page, fatal: apply twice
gives the same bytes; no money figure outside code blocks; every <details> closed; each gear table keeps its rows (the old tables' rows =
the new tables' rows = the folds' rows); as many Horde tables as "**Horde**" labels before. Prints each page's counts.
    python _reference/data/deep-runs/r1211/layout_patch_pages_1212.py [<checkout>] [--layout A|B] [--dry-run]"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]
import consumables_section as CS  # noqa: E402
import page_layout as PL  # noqa: E402

OLD_HEAD = "| Slot | Best | 2nd best | 3rd best |"


def rows_after(text, head):
    n, lines = 0, text.split("\n")
    for i, ln in enumerate(lines):
        if ln == head:
            j = i + 2
            while j < len(lines) and lines[j].startswith("| "):
                n += 1
                j += 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("checkout", nargs="?", default=str(DATA.parents[1]))
    ap.add_argument("--layout", default=None)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    co = pathlib.Path(a.checkout)
    layout = a.layout or PL.LAYOUT
    head, fold = ((PL.MARKS[1], "| Slot | 2nd best | 3rd best | Enchant materials |") if layout == "B"
                  else (PL.MARKS[0], "| Slot | Where the best comes from | 2nd best | 3rd best |"))
    files = sorted({v["file"] for v in CS.data()["pages"].values()})
    bad, tot = [], {"pages": 0, "tables": 0, "rows": 0, "horde": 0}
    for rel in files:
        old = subprocess.run(["git", "-C", str(co), "show", f"HEAD:{rel}"], capture_output=True, text=True, encoding="utf-8",
                             check=True).stdout
        new = PL.apply(old, layout)
        t_old, r_old = old.count(OLD_HEAD), rows_after(old, OLD_HEAD)
        checks = {
            "changed": new != old,
            "idempotent": PL.apply(new, layout) == new,
            "no money": not PL.money_hits(new),
            "folds closed": new.count("<details>") == new.count("</details>"),
            "tables": new.count(head) == t_old and OLD_HEAD not in new,
            "rows": rows_after(new, head) == r_old == rows_after(new, fold),
            "horde": new.count("<summary>Horde set</summary>") == old.count("\n**Horde**\n"),
        }
        fails = [k for k, v in checks.items() if not v]
        if fails:
            bad.append((rel, fails))
        tot["pages"] += 1
        tot["tables"] += t_old
        tot["rows"] += r_old
        tot["horde"] += old.count("\n**Horde**\n")
        if not a.dry_run and not fails:
            (co / rel).write_text(new, encoding="utf-8", newline="\n")
        print(f"{rel}: {old.count(chr(10))} -> {new.count(chr(10))} lines; {t_old} tables, {r_old} rows, "
              f"{old.count(chr(10) + '**Horde**' + chr(10))} Horde{'; FAIL ' + ', '.join(fails) if fails else ''}")
    print(json.dumps(tot), "layout", layout)
    if bad:
        raise SystemExit(f"{len(bad)} page(s) failed: {bad}")
    print("all pages pass")


if __name__ == "__main__":
    main()
