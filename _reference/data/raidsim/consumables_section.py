"""The raid pages' consumables section (2026-12-11; the user's request "each class and spec's raid pages to have a consumable list so you
can get raid ready"): raidsim/consumables-section.json (deep-runs/r1211/cons_section_1211.py) holds each page's section as Markdown lines,
keyed by page ("class|spec", a tank "class|spec (tank)", the five healer pages). apply() puts them on a rendered raid page: a page's
one-line "**Consumables:**" is taken out and its section goes in as its own "## " section before the next "## " heading (or the footer's
"---"), so it shows in GitHub's outline; a healer page, which has no such line, gets it after "## The numbers". A page with two lines (the
Feral Combat page: the cat, then the bear in "## Tanking") takes its keys in page order, the tank's last."""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
FILE = HERE / "consumables-section.json"
_D = {}
LINE = "**Consumables:** "
HEAD = "## Consumables: raid ready"


def data():
    if "d" not in _D:
        try:
            _D["d"] = json.loads(FILE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _D["d"] = {"pages": {}}
    return _D["d"]


def keys_for(rel):
    """The section keys of one page (its path relative to the repository, forward slashes), tank keys last."""
    ks = [k for k, v in data().get("pages", {}).items() if v.get("file") == rel]
    return sorted(ks, key=lambda k: k.endswith("(tank)"))


def _next_heading(lines, i):
    for j in range(i + 1, len(lines)):
        if lines[j].startswith("## ") or lines[j] == "---":
            return j
    return len(lines)


def apply(text, rel):
    """The page's text with its consumables sections in place; unchanged when the page has no section or already carries one."""
    ks = keys_for(rel)
    if not ks or HEAD in text:
        return text
    lines = text.split("\n")
    pos = [i for i, x in enumerate(lines) if x.startswith(LINE)]
    secs = [data()["pages"][k]["lines"] for k in ks]
    if not pos:   # a healer page
        start = next((i for i, x in enumerate(lines) if x == "## The numbers"), None)
        if start is None or len(secs) != 1:
            raise SystemExit(f"consumables_section: {rel}: no place for the section")
        j = _next_heading(lines, start)
        return "\n".join(lines[:j] + secs[0] + lines[j:])
    if len(pos) != len(secs):
        raise SystemExit(f"consumables_section: {rel}: {len(pos)} consumables lines for {len(secs)} sections")
    for i, sec in sorted(zip(pos, secs), reverse=True):   # from the bottom, so earlier positions hold
        j = _next_heading(lines, i)
        lines[j:j] = sec
        drop = 2 if i + 1 < len(lines) and lines[i + 1] == "" else 1
        del lines[i:i + drop]
    return "\n".join(lines)
