"""The second page pass of 2026-12-12 (the user: "I like B layout, but want all the sections to foldable ... I would rather have too many
consumables than not enough"; the Delegator, 09:23: folds, and a raid night of 4 hours and 20 boss pulls, 10 of them wipes). For each page
raidsim/consumables-section.json names: origin/main's page text, each consumables section swapped for the regenerated one (the old
section must sit in the page exactly as origin/main's consumables-section.json holds it), then page_layout.apply() (the fold pass).
Gates, fatal on any page:
  - each old consumables section found once and swapped; the new one in place;
  - nothing lost: every non-blank line of the swapped text appears in the folded text in the same order, and the folded text adds only
    fold lines (<details>, <details open>, </details>, a <summary> line);
  - the headings (##, ###, ####) are the same, in the same order (their anchors and GitHub's outline unchanged);
  - every "## " section's body is a fold ("How to play" / "How to heal" open), the folds nest and close;
  - apply twice = the same bytes; no money figure outside code blocks;
  - no in-repo link with a fragment points into a raid page (none did before the pass).
    python _reference/data/deep-runs/r1211/fold_patch_pages_1212.py [--only <page> ...] [--draft <dir>] [--dry-run]
  --draft writes <dir>/<class>-<page>-fold-draft-1212.md instead of the page itself."""
import argparse
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]
import consumables_section as CS  # noqa: E402
import page_layout as PL  # noqa: E402

FOLD_LINE = re.compile(r"^(<details>|<details open>|</details>|<summary>.*</summary>)$")


def git_show(path):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"origin/main:{path}"], capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


def nonblank(text):
    return [x for x in text.split("\n") if x.strip()]


def subsequence(small, big):
    it = iter(big)
    return all(any(x == y for y in it) for x in small)


def nesting_ok(text):
    depth = 0
    for x in text.split("\n"):
        if x.startswith("<details"):
            depth += 1
        elif x == "</details>":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def sections_folded(text):
    lines = text.split("\n")
    foot = max((i for i, x in enumerate(lines) if x == "---"), default=len(lines))
    for i, x in enumerate(lines[:foot]):
        if x.startswith("## "):
            nxt = [y for y in lines[i + 1:i + 4] if y]
            want = "<details open>" if x[3:] in PL.OPEN else "<details>"
            if nxt[:1] != [want] or not nxt[1].startswith("<summary>") or (x[3:] != "The numbers" and nxt[1] != f"<summary>{PL.SUMMARIES.get(x[3:], x[3:])}</summary>"):
                return False
    return True


def fragment_links_into_raid_pages():
    out = subprocess.run(["git", "-C", str(ROOT), "grep", "-nE", r"raid/[a-z0-9-]+\.md#", "--", "*.md", "*.html", "*.json"],
                         capture_output=True, text=True, encoding="utf-8").stdout
    return [x for x in out.splitlines() if x]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--draft")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    old_cs = json.loads(git_show("_reference/data/raidsim/consumables-section.json"))
    new_cs = CS.data()
    files = sorted({v["file"] for v in new_cs["pages"].values()})
    bad, tot = [], {"pages": 0, "sections": 0, "folds": 0, "lists": 0}
    for rel in files:
        if a.only and rel not in a.only:
            continue
        old = git_show(rel)
        swapped, swaps = old, []
        for k in CS.keys_for(rel):
            ob = "\n".join(old_cs["pages"][k]["lines"]).strip("\n")
            nb = "\n".join(new_cs["pages"][k]["lines"]).strip("\n")
            swaps.append(swapped.count(ob) == 1)
            swapped = swapped.replace(ob, nb)
        new = PL.apply(swapped)
        added = [x for x in nonblank(new)]
        extra = list(added)
        for x in nonblank(swapped):   # remove the swapped text's lines in order; what is left must be fold lines
            extra.remove(x)
        heads = lambda t: [x for x in t.split("\n") if re.match(r"#{2,4} ", x)]  # noqa: E731
        checks = {
            "consumables swapped": all(swaps) and all("\n".join(new_cs["pages"][k]["lines"]).strip("\n") in swapped
                                                      for k in CS.keys_for(rel)),
            "nothing lost": subsequence(nonblank(swapped), nonblank(new)),
            "only fold lines added": all(FOLD_LINE.match(x) for x in extra),
            "headings unchanged": heads(new) == heads(old),
            "sections folded": sections_folded(new),
            "folds nest and close": nesting_ok(new) and new.count("<details") == new.count("</details>"),
            "idempotent": PL.apply(new) == new,
            "no money": not PL.money_hits(new),
        }
        fails = [k for k, v in checks.items() if not v]
        if fails:
            bad.append((rel, fails))
        tot["pages"] += 1
        tot["sections"] += sum(1 for x in old.split("\n") if x.startswith("## "))
        tot["folds"] += new.count("<details") - old.count("<details")
        tot["lists"] += sum(1 for x in old.split("\n") if x in PL.LISTS)
        print(f"{rel}: {old.count(chr(10))} -> {new.count(chr(10))} lines; {new.count('<details') - old.count('<details')} folds added"
              + (f"; FAIL {', '.join(fails)}" if fails else ""), flush=True)
        if a.dry_run or fails:
            continue
        if a.draft:
            d = pathlib.Path(a.draft)
            d.mkdir(parents=True, exist_ok=True)
            (d / (rel.replace("/raid/", "-").replace(".md", "") + "-fold-draft-1212.md")).write_text(new, encoding="utf-8", newline="\n")
        else:
            (ROOT / rel).write_text(new, encoding="utf-8", newline="\n")
    links = fragment_links_into_raid_pages()
    print(json.dumps(tot), "fragment links into raid pages:", len(links))
    if links:
        bad.append(("links", links[:5]))
    if bad:
        raise SystemExit(f"{len(bad)} page(s) failed: {bad}")
    print("all pages pass")


if __name__ == "__main__":
    main()
