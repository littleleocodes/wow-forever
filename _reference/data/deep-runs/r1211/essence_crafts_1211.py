"""The crafts that need Malleable Essence of Nature (274030) and their evidence in the user's auction history (2026-12-11, the Delegator's
rule: the essence, the pattern or the crafted item seen there, a counted Forever drop of the pattern, or a vendor selling it).
Read-only on the add-on's database (never between :25 and :30). Writes r1211/essence-crafts-1211.json."""
import collections, csv, datetime, json, os, pathlib
import duckdb
HERE = pathlib.Path(__file__).resolve().parent
W = os.path.expanduser("~/.wow-forever-tools/wago/")
if 25 <= datetime.datetime.now().minute <= 30:
    raise SystemExit("the add-on writes now: later")
db = json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"), encoding="utf-8"))
gear = {x["id"]: x for x in db["items"]}
spells = {}
for r in csv.DictReader(open(W + "SpellReagents-1.60.1.71346.csv", encoding="utf-8")):
    reag = {int(r[f"Reagent_{k}"]): int(r[f"ReagentCount_{k}"]) for k in range(8) if int(r[f"Reagent_{k}"])}
    if 274030 in reag:
        spells[int(r["SpellID"])] = reag
names = {}
for b in ("71309", "71139"):
    for r in csv.DictReader(open(W + f"SpellName-1.60.1.{b}.csv", encoding="utf-8")):
        if int(r["ID"]) in spells:
            names.setdefault(int(r["ID"]), r["Name_lang"])
byname = collections.defaultdict(list)
for i, x in gear.items():
    byname[x["name"]].append(i)
con = duckdb.connect("F:/wow-addons/data/forever_ah.duckdb", read_only=True)
try:
    nm = {}
    seen = {i: (n, lo) for i, n, lo in con.execute("select a.item_id, count(distinct a.file_id), min(a.unit_price) from api_auctions a join "
            "api_files f using (file_id) where f.house = 110 and a.item_id >= 270000 group by 1").fetchall()}
    cols = [c[1] for c in con.execute("pragma table_info('items')").fetchall()]
    for r in con.execute("select * from items").fetchall():
        d = dict(zip(cols, r))
        nm[d.get("item_id") or d.get("id")] = d.get("name") or ""
finally:
    con.close()
print("item columns", cols)
pat = {n.split(": ", 1)[1]: i for i, n in nm.items() if n and n.split(":")[0] in ("Pattern", "Plans", "Schematic", "Recipe", "Formula", "Design")}
out = []
for s, reag in sorted(spells.items()):
    n = names.get(s)
    for i in byname.get(n, []) or [None]:
        out.append({"spell": s, "name": n, "item": i, "essence": reag[274030], "craft_seen": seen.get(i, (0, 0))[0] if i else 0,
                    "pattern": pat.get(n), "pattern_seen": seen.get(pat.get(n), (0, 0))[0] if pat.get(n) else 0})
json.dump({"essence": seen.get(274030), "crafts": out}, open(HERE / "essence-crafts-1211.json", "w", encoding="utf-8", newline="\n"), indent=1)
g = [c for c in out if c["item"]]
print("essence seen", seen.get(274030), "spells", len(spells), "gear crafts", len(g), "craft seen", sum(c["craft_seen"] > 0 for c in g), "pattern seen", sum(c["pattern_seen"] > 0 for c in g),
      "neither", sum(not c["craft_seen"] and not c["pattern_seen"] for c in g), "no gear", [c["name"] for c in out if not c["item"]])
print("neither:", [(c["item"], c["name"]) for c in g if not c["craft_seen"] and not c["pattern_seen"]])
