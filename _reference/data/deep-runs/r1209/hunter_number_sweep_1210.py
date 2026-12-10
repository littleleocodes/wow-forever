"""Sweep for the hunter raid numbers from before the Hunter's Mark fix (2026-12-10, the Delegator's read of the stage D render).
Every old page, tier and alternative number of the five hunter picks (and the alternatives the fix moved), whole words, decimals
included, in the player pages, the hunter research READMEs and the sources their prose comes from. Prints each hit with context;
read only."""
import pathlib
import re
import sys

ROOT = pathlib.Path("F:/wow-forever")
OLD = ["993", "995", "984", "964", "966", "922", "928", "933", "1003", "976",
       "993.5", "995.0", "984.1", "964.2", "964.0", "965.6", "879.3", "905.6", "904.5", "839.0", "849.0", "1003.2", "976.2", "970.5",
       "993.47", "995.0", "984.08", "963.96", "964.21"]
PAT = re.compile(r"(?<![\d.])(" + "|".join(re.escape(x) for x in sorted(set(OLD), key=len, reverse=True)) + r")(?![\d])")
FILES = (list((ROOT / "hunter").glob("*.md")) + list((ROOT / "hunter/raid").glob("*.md")) + list((ROOT / "hunter/leveling").glob("*.md"))
         + list((ROOT / "hunter/pvp").glob("*.md")) + [ROOT / "hunter/research/raid/README.md", ROOT / "hunter/research/README.md",
         ROOT / "tier-list.md", ROOT / "README.md", ROOT / "_reference/dps-rankings.md",
         ROOT / "_reference/data/guides/hunter.json", ROOT / "_reference/data/level-guides/hunter.json",
         ROOT / "_reference/data/raidsim/page-texts.json", ROOT / "_reference/data/spec_modes.py"])
SKIP = re.compile(r"talentsforever\.com|wowsims\.com|wowhead\.com/forever/item=|item=\d")
hits = 0
for f in FILES:
    if not f.exists():
        continue
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if "hunter" not in str(f) and "hunter" not in line.lower() and "Hunter" not in line:
            continue
        for m in PAT.finditer(line):
            ctx = line[max(0, m.start() - 90): m.end() + 50]
            if SKIP.search(line[max(0, m.start() - 300): m.end() + 5]) and not re.search(r"\s" + re.escape(m.group(1)) + r"\b", ctx):
                continue
            hits += 1
            print(f"{f.relative_to(ROOT)}:{i}: ...{ctx}...")
print("hits:", hits)
sys.exit(0)
