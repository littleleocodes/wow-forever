"""The columns render's report (2026-12-11, for the Delegator): the 2nd and 3rd best counts by evidence, the rows whose 2nd moved against
the pre-screen's order, the alternatives level with or ahead of Best (list findings, no swap), and the Fire mage page's gear section.

    python _reference/data/deep-runs/r1210/gear_columns_report_1211.py      writes deep-runs/r1210/gear-columns-1211.md
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path.insert(0, str(DATA))
import gear_tables as G  # noqa: E402
import collections  # noqa: E402

G.REPORT_CHANGES = True
for k in sorted(G.data()["specs"]):
    p = k.split("|")
    G.lists_section(p[0], p[1], p[2] if len(p) > 2 else None)
F = list(dict.fromkeys(G.FINDINGS))
reo = [x[1] for x in F if x[0] == "reordered"]
lvl = [x for x in F if x[0] == "level"]
CH = list(dict.fromkeys(G.CHANGES))
c = G.COUNT
ev = ["both seeds", "healer capacity", "seed 1", "screen", "pre-screen"]
o = ["# The 2nd/3rd best columns: render report (2026-12-11)", "",
     f"Layout {G.LIST_LAYOUT} (gear_tables.LIST_LAYOUT). Counts are table rows over every raid page's gear lists (a set shown "
     "for each faction counts once a table).", "",
     "| | " + " | ".join(ev) + " | not raced |", "|---|" + "---|" * (len(ev) + 1)]
for w in ("2nd", "3rd"):
    nr = c[f"{w} not raced"] + c.get(f"{w} not raced (a fallback named)", 0)
    o.append(f"| {w} | " + " | ".join(str(c.get(f"{w} {e}", 0)) for e in ev) + f" | {nr} |")
o += ["", f"2nd not raced with a fallback named in its cell: {c.get('2nd not raced (a fallback named)', 0)}.",
      f"3rd within 0.25% of the 2nd (\"about the same as the 2nd\"): {c['3rd about the same as the 2nd']}.", "",
      f"## Rows whose 2nd moved against the pre-screen's order ({len(reo)})", ""] + [f"- {x}" for x in reo]
def cat(cc):
    return cc.split(" (")[0] if cc.startswith("not in ") else cc
o += ["", f"## Cells the lists' rules of today change ({len(CH)}: the Delegator's finding 1)", "",
      "| cell | cause | count |", "|---|---|---|"]
for (lab, cz), n in sorted(collections.Counter((x[0], cat(x[1])) for x in CH).items()):
    o.append(f"| {lab} | {cz} | {n} |")
o += ["", "By the kinds that keep an item out:", "", "| cell | cause | count |", "|---|---|---|"]
for (lab, cz), n in sorted(collections.Counter((x[0], x[1]) for x in CH if x[1].startswith("not in ")).items(), key=lambda z: -z[1]):
    o.append(f"| {lab} | {cz} | {n} |")
o += ["", "Every change:", ""] + [f"- {x[0]}: {x[2]} ({x[1]})" for x in CH]


def band(g):
    return "level (within 0.25%)" if g < 0.0025 else "ahead 0.25-0.5%" if g < 0.005 else "ahead more than 0.5%"
sp = collections.Counter((x[3], band(x[2])) for x in lvl)
bands = ["level (within 0.25%)", "ahead 0.25-0.5%", "ahead more than 0.5%"]
o += ["", f"## Alternatives level with or ahead of Best ({len(lvl)}; printed \"about the same\", no swap)", "",
      "| evidence | " + " | ".join(bands) + " |", "|---|---|---|---|"]
for e in ("both seeds", "seed 1", "screen", "pre-screen"):
    o.append(f"| {e} | " + " | ".join(str(sp.get((e, b), 0)) for b in bands) + " |")
big = [x for x in lvl if x[2] >= 0.005 and x[3] in ("both seeds", "seed 1")]
o += ["", f"Ahead by more than 0.5% on both seeds or on seed 1 at 12,000 fights ({len(big)}): list findings before the combined gear run.",
      ""] + [f"- {x[1]}" for x in big] + ["", "Every one:", ""] + [f"- {x[1]}" for x in lvl]
page = (ROOT / "mage" / "raid" / "fire.md").read_text(encoding="utf-8").splitlines()
a = next(n for n, x in enumerate(page) if x.startswith("**Gear: the three lists**"))
b = next(n for n, x in enumerate(page) if x.startswith("**Open in the simulator**"))
o += ["", "## The Fire mage page's gear section, as rendered", ""] + page[a:b]
(HERE / "gear-columns-1211.md").write_text("\n".join(o) + "\n", encoding="utf-8")
print(len(reo), "reordered;", len(lvl), "level;", len(CH), "changed;", dict(c))
