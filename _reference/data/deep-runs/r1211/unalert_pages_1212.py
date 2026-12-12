"""Fix A of 2026-12-12 (the Delegator, 09:43): GitHub's file view renders no alert box nested in a <details>, so on the folded pages
(88417d28) every "> [!TIP]" / "> [!NOTE]" showed as a plain quote starting with the literal marker. page_layout.unalert() turns an
alert inside a fold into an ordinary quote (the marker line goes where the box opens with its own bold line, else a bold label and a
">" line). This pass runs page_layout.apply() over each raid page as committed and checks, fatal per page:
  - the only change is that swap: the removed lines are alert markers inside a fold, the added lines are "> **<Kind>**" and ">";
  - no "> [!" left inside a fold; folds nest and close; apply twice = the same bytes; headings unchanged.
    python _reference/data/deep-runs/r1211/unalert_pages_1212.py [--dry-run]

THE PRE-PUSH RENDER CHECK for pages is GitHub's blob renderer, not the /markdown endpoint: the contents API with the html media type,
    gh api -H "Accept: application/vnd.github.html+json" "repos/<owner>/<repo>/contents/<page>?ref=<ref>"
(the /markdown endpoint renders alerts nested in <details>, the file view does not: the preview of 88417d28 looked right and the pushed
pages did not). It renders only what is on GitHub, so it reads a pushed ref; check the rendered text for a literal "[!"."""
import argparse
import difflib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]
import page_layout as PL  # noqa: E402

LABEL = re.compile(r"^> \*\*(Note|Tip|Important|Warning|Caution)\*\*$")


def inside_alerts(text):
    out, depth = [], 0
    for n, x in enumerate(text.split("\n"), 1):
        if x.startswith("<details"):
            depth += 1
        elif x == "</details>":
            depth -= 1
        if depth > 0 and x.startswith("> [!"):
            out.append(n)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    bad, tot = [], {"pages": 0, "dropped": 0, "labelled": 0}
    for p in sorted(ROOT.glob("*/raid/*.md")):
        if p.name == "README.md":
            continue
        old = p.read_text(encoding="utf-8")
        new = PL.apply(old)
        d = [x for x in difflib.ndiff(old.split("\n"), new.split("\n")) if x[:2] in ("- ", "+ ")]
        gone = [x[2:] for x in d if x.startswith("- ")]
        came = [x[2:] for x in d if x.startswith("+ ")]
        heads = lambda t: [x for x in t.split("\n") if re.match(r"#{2,4} ", x)]  # noqa: E731
        depth = 0
        for x in new.split("\n"):
            depth += x.startswith("<details")
            depth -= x == "</details>"
            if depth < 0:
                break
        checks = {
            "only the swap": all(PL.ALERT.match(x) for x in gone) and all(LABEL.match(x) or x == ">" for x in came),
            "every marker in a fold went": len(gone) == len(inside_alerts(old)),
            "no alert left in a fold": not inside_alerts(new),
            "folds nest and close": depth == 0 and new.count("<details") == new.count("</details>"),
            "idempotent": PL.apply(new) == new,
            "headings unchanged": heads(new) == heads(old),
        }
        fails = [k for k, v in checks.items() if not v]
        if fails:
            bad.append((str(p.relative_to(ROOT)), fails))
        tot["pages"] += 1
        tot["dropped"] += len(gone) - sum(1 for x in came if LABEL.match(x))
        tot["labelled"] += sum(1 for x in came if LABEL.match(x))
        if not a.dry_run and not fails and new != old:
            p.write_text(new, encoding="utf-8", newline="\n")
    print(tot)
    if bad:
        raise SystemExit(f"{len(bad)} page(s) failed: {bad}")
    print("all pages pass")


if __name__ == "__main__":
    main()
