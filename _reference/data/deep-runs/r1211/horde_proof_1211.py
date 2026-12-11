"""Grades horde_removal_1211.py's items: which sources prove the Horde side, and which rest on one unconfirmed record. -> horde-removal-1211.md"""
import csv, json, re, collections, pathlib
H = pathlib.Path(__file__).resolve().parent
B = H.parents[1] / "raw/2026-11-09-cmangos-classic-db-c33f90b8e"
mask = {int(r["quest"]): int(r["required_races"] or 0) for r in csv.DictReader(open(B / "quests.csv", encoding="utf-8"))}
by = collections.defaultdict(list)
for r in csv.DictReader(open(B / "quests.csv", encoding="utf-8")):
    for c in (r["rewards"] + ";" + r["choices"]).split(";"):
        if c.split(":")[0].isdigit():
            by[int(c.split(":")[0])].append(int(r["quest"]))
side = lambda m: "both" if not m else "Alliance" if m & 77 and not m & 178 else "Horde" if m & 178 and not m & 77 else "both"   # noqa: E731
api = json.load(open(H / "horde-quests-1211.json", encoding="utf-8"))
rows = json.load(open(H / "horde-removal-1211.json", encoding="utf-8"))
cnt = collections.Counter()
for x in rows:
    ev = " ; ".join(x["evidence"])
    qs = {int(q) for q in re.findall(r"(?:^|; |Wowhead: )quest (\d+)", ev)}
    other = [q for q in by.get(x["id"], []) if side(mask[q]) != "Horde"]
    g = []
    if "restricts it to the Horde" in ev: g.append("the database's restriction")
    if "race mask: the Horde" in ev: g.append("the client's race mask")
    if any((api.get(str(q)) or {}).get("faction") == "HORDE" for q in qs): g.append("Blizzard's quest API")
    if any(side(mask.get(q, 0)) == "Horde" for q in qs): g.append("the quest's races in Classic's database")
    if re.search(r"sold by [^;]*\(Horde\)", ev): g.append("a Horde vendor")
    if "PvP listing" in ev and not re.search(r"quest|sold by", ev): g.append("its rank or name (PvP)")
    if x["id"] in (14754,): pass
    weak = not g
    x["proof"], x["other_quests"] = g, other
    x["grade"] = "another quest gives it" if other else "unproven" if weak else "proven"
    cnt[x["grade"]] += 1
(H / "horde-removal-1211.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
print(cnt)
for x in rows:
    if x["grade"] != "proven":
        print(x["grade"], x["id"], x["name"], "twin" if x["twin"] else "NO TWIN", x["evidence"], x["other_quests"], list(x["worn"]))
L = ["# Items an Alliance-only rule takes out of the lists (2026-12-11, for the Delegator's read; nothing changed)", "",
     f"{len(rows)} items that a list takes today are read as the Horde's; {sum(1 for x in rows if x['twin'])} have an Alliance item with the same stats in the same list. "
     f"Proven Horde-only: {cnt['proven']}; not confirmed: {len(rows) - cnt['proven']} (listed last).", "",
     "## Worn by a set today or in the pushed pages", "", "| Item | Alliance item with the same stats | Proof | Worn in |", "|---|---|---|---|"]
for x in rows:
    if x["worn"]:
        L.append(f"| {x['name']} ({x['id']}) | " + (", ".join(f"{t['name']}" for t in x["twin"]) or "none") + f" | {', '.join(x['proof']) or x['grade']} | " +
                 "; ".join(f"{k}: {len(v)}" for k, v in x["worn"].items()) + " |")
L += ["", "## Not confirmed", ""] + [f"- {x['name']} ({x['id']}): {x['grade']}; {'; '.join(x['evidence'])}" for x in rows if x["grade"] != "proven"]
(H / "horde-removal-1211.md").write_text("\n".join(L) + "\n", encoding="utf-8")
