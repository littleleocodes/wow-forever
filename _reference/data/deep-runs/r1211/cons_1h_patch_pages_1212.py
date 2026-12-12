"""The 1-hour elixir pass (2026-12-12, the Delegator: Blizzard's hotfix list of 2026-12-11 made every 30-minute stat elixir last 1 hour;
the counts, the shopping lists, the per-hour line and the clean-night share follow; one Natural-flasks line in "Not in the model").
The pushed pages carry the consumables sections already folded by page_layout.py, so the section is not one block on the page. This pass
works line by line: for each section key of a page (consumables_section.keys_for order), origin/main's consumables-section.json lines
(old) against the working file's (new) by difflib; every old line is found on origin/main's page in order (a subsequence, from a cursor);
a replaced line is swapped where it sits, an inserted block goes after the page line of the old line before it.
Gates, fatal on any page:
  - every old non-blank line found in order; each opcode is a same-length replace or an insert (nothing deleted);
  - the changed page lines are all old section lines, and the new page lines all new section lines (nothing else moves);
  - page_layout.apply() on the result gives the same bytes (the folds stay balanced; the layout pass is a no-op);
  - the pass run twice gives the same bytes; no money figure outside code blocks (page_layout's own check).
    python _reference/data/deep-runs/r1211/cons_1h_patch_pages_1212.py [--dry-run]"""
import argparse
import difflib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]
import consumables_section as CS  # noqa: E402
import page_layout as PL  # noqa: E402
import re  # noqa: E402

ALERT = re.compile(r"^> \[![A-Z]+\]$")


def origin(rel):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"origin/main:{rel}"], capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


def patch(page, old_secs, new_secs):
    """page: origin/main's page text; old_secs, new_secs: the page's sections' lines in key order. Returns (text, problems)."""
    lines = page.split("\n")
    out = list(lines)
    inserts = {}   # page index -> lines to insert after it
    problems = []
    cur = 0
    for old, new in zip(old_secs, new_secs):
        pos = {}
        for i, x in enumerate(old):
            if not x.strip() or ALERT.match(x):   # page_layout.unalert() drops "> [!TIP]" inside a fold
                continue
            j = cur
            while j < len(lines) and lines[j] != x:
                j += 1
            if j == len(lines):
                problems.append(f"old line not found in order: {x[:70]}")
                return page, problems
            pos[i] = j
            cur = j + 1
        sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            if tag == "replace" and i2 - i1 == j2 - j1:
                for k in range(i2 - i1):
                    if i1 + k not in pos:
                        problems.append(f"replace of a blank line: {new[j1 + k][:70]}")
                        continue
                    out[pos[i1 + k]] = new[j1 + k]
            elif tag == "insert":
                prev = max((i for i in pos if i < i1), default=None)
                if prev is None:
                    problems.append("insert before the section's first line")
                    continue
                # the inserted block follows old[i1-1]; blank lines of old between prev and i1 are carried in the page as they are
                inserts.setdefault(pos[prev], []).extend(new[j1:j2])
            else:
                problems.append(f"{tag} {i1}:{i2} -> {j1}:{j2}: {old[i1:i2][:2]} -> {new[j1:j2][:2]}")
    res = []
    for i, x in enumerate(out):
        res.append(x)
        if i in inserts:
            res.extend(inserts[i])
    return "\n".join(res), problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    old_d = json.loads(origin("_reference/data/raidsim/consumables-section.json"))["pages"]
    new_d = CS.data()["pages"]
    if set(old_d) != set(new_d):
        raise SystemExit("the section keys differ")
    files = sorted({v["file"] for v in new_d.values()})
    failed, changed = [], 0
    for rel in files:
        ks = CS.keys_for(rel)
        page = origin(rel)
        o_lines = [old_d[k]["lines"] for k in ks]
        n_lines = [new_d[k]["lines"] for k in ks]
        text, probs = patch(page, o_lines, n_lines)
        again, _ = patch(page, o_lines, n_lines)
        if again != text:
            probs.append("not deterministic")
        oldset = {x for s in o_lines for x in s}
        newset = {x for s in n_lines for x in s}
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, page.split("\n"), text.split("\n"), autojunk=False).get_opcodes():
            if tag == "equal":
                continue
            gone = [x for x in page.split("\n")[i1:i2] if x not in oldset]
            came = [x for x in text.split("\n")[j1:j2] if x not in newset and x.strip()]
            if gone or came:
                probs.append(f"a non-section line moved: {(gone or came)[0][:70]}")
        if PL.apply(text) != text:
            probs.append("page_layout.apply() is not a no-op on the result")
        n = sum(1 for x, y in zip(page.split("\n"), text.split("\n")) if x != y)
        print(f"{rel}: {page.count(chr(10))} -> {text.count(chr(10))} lines; {'FAIL ' + '; '.join(probs) if probs else 'ok'}")
        if probs:
            failed.append(rel)
            continue
        if text != page:
            changed += 1
        if not a.dry_run:
            (ROOT / rel).write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(files)} pages, {changed} changed, {len(failed)} failed")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
