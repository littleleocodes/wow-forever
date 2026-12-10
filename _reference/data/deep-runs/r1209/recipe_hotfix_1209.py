"""Recipe changes in the live client (2026-12-09, stage D item 2, the Delegator's brief: Blizzard's profession hotfixes of 2026-12-08).

Read only. Every SpellReagents row the game's hotfix cache (DBCache.bin, read by hotfix_cache.py) holds that differs from the client's
base table (wago SpellReagents 1.60.1.71346, identical to 71309's), old -> new, per profession, with the push id; reputation crafts
(raidsim/recipe-rep.json) and writ crafts (a product a quest asks for, a quest named "... Writ") marked; whether Arcea's plan
(_characters/arcea/state.json, recipes.json) or the gold-recipes draft (deep-runs/arcea-gold-recipes-1207.json) holds the spell.
Also the Spell description rows of the same pushes whose text changed. Writes deep-runs/r1209/recipe-hotfix-1209.json and .md.
"""
import collections
import csv
import json
import pathlib
import struct
import sys

DATA = pathlib.Path(__file__).resolve().parents[2]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA)]
import hotfix_cache as H  # noqa: E402

WAGO = pathlib.Path.home() / ".wow-forever-tools" / "wago"
OUT = pathlib.Path(__file__).with_name("recipe-hotfix-1209")


def rows(name):
    return csv.DictReader(open(WAGO / name, encoding="utf-8"))


BASE = {}
for r in rows("SpellReagents-1.60.1.71346.csv"):
    BASE[int(r["ID"])] = (int(r["SpellID"]), tuple((int(r[f"Reagent_{i}"]), int(r[f"ReagentCount_{i}"])) for i in range(8)
                                                   if int(r[f"Reagent_{i}"])))
NAME = {int(r["ID"]): r["Name_lang"] for r in rows("SpellName-1.60.1.71309.csv")}
DESC = {int(r["ID"]): r["Description_lang"] for r in rows("Spell-1.60.1.71309.csv")}
ITEM = {int(r["ID"]): r["Display_lang"] for r in rows("ItemSparse-1.60.1.71309.csv")}
SKILL = {int(r["ID"]): r["DisplayName_lang"] for r in rows("SkillLine-1.60.1.71309.csv")}
SLA = {}
for r in rows("SkillLineAbility-1.60.1.71346.csv"):
    if int(r["SkillLine"]) in SKILL:
        SLA.setdefault(int(r["Spell"]), (SKILL[int(r["SkillLine"])], int(r["MinSkillLineRank"]), int(r["TrivialSkillLineRankLow"]),
                                         int(r["TrivialSkillLineRankHigh"])))
CREATES = {}
for r in rows("SpellEffect-1.60.1.71309.csv"):
    if r["Effect"] == "24" and r["EffectItemType"].isdigit() and int(r["EffectItemType"]):
        CREATES.setdefault(int(r["SpellID"]), int(r["EffectItemType"]))
REP = json.load(open(DATA / "raidsim" / "recipe-rep.json", encoding="utf-8"))["spells"]
GOLD = json.load(open(DATA / "deep-runs" / "arcea-gold-recipes-1207.json", encoding="utf-8"))
GOLD_SPELLS = {x["spell"]: prof for prof in ("Tailoring", "Enchanting") for x in GOLD[prof]}
KNOWN = {r["spell"] for r in json.load(open(ROOT / "_characters" / "arcea" / "recipes.json", encoding="utf-8"))}
STATE = (ROOT / "_characters" / "arcea" / "state.json").read_text(encoding="utf-8")
CHECK = (ROOT / "_characters" / "arcea" / "checklist.html").read_text(encoding="utf-8")


def fmt(reagents):
    return "; ".join(f"{n} {ITEM.get(i, i)}" for i, n in reagents) or "(none)"


cache = H.read()
latest = {}
spell_text = {}
for push, table, rec, valid, size, data in cache["records"]:
    if table == "SpellReagents" and valid and size >= 76:
        sp, = struct.unpack_from("<i", data, 0)
        reag = struct.unpack_from("<8i", data, 4)
        cnt = struct.unpack_from("<8h", data, 36)
        new = tuple((a, b) for a, b in zip(reag, cnt) if a)
        if rec not in latest or push >= latest[rec][0]:
            latest[rec] = (push, sp, new)
    elif table == "Spell" and valid:
        parts = data.split(b"\0")
        if len(parts) >= 3:
            spell_text[rec] = (push, parts[1].decode("utf-8", "replace"))

out = []
for rec, (push, sp, new) in sorted(latest.items(), key=lambda x: (SLA.get(x[1][1], ("~",))[0], NAME.get(x[1][1], ""))):
    old = BASE.get(rec, (sp, None))[1]
    if old == new:
        continue
    prof = SLA.get(sp)
    item = CREATES.get(sp)
    text = spell_text.get(sp)
    row = {"push": push, "record": rec, "spell": sp, "name": NAME.get(sp, str(sp)), "profession": prof[0] if prof else None,
           "skill": prof[1:] if prof else None, "creates": ITEM.get(item) if item else None,
           "old": fmt(old) if old is not None else "(no base row)", "new": fmt(new),
           "old_raw": old, "new_raw": new,
           "reputation": REP.get(str(sp)), "arcea_known": sp in KNOWN, "gold_list": GOLD_SPELLS.get(sp),
           "arcea_plan": (str(sp) in STATE) or (NAME.get(sp, "@@") in CHECK) or (item is not None and ITEM.get(item, "@@") in CHECK),
           "text_changed": bool(text and text[1] != DESC.get(sp, "")), "text_new": text[1] if text else None,
           "text_old": DESC.get(sp) if text else None}
    out.append(row)

texts = [{"spell": s, "push": p, "name": NAME.get(s, str(s)), "old": DESC.get(s, ""), "new": t}
         for s, (p, t) in sorted(spell_text.items()) if p >= 114700 and t != DESC.get(s, "")]
json.dump({"cache": {k: cache[k] for k in ("path", "build", "written")}, "rows": out, "texts": texts},
          open(OUT.with_suffix(".json"), "w", encoding="utf-8"), indent=1)

by = collections.defaultdict(list)
for r in out:
    by[r["profession"] or "(no profession row)"].append(r)
md = [f"# Recipe reagent changes in the live client (hotfix cache, build {cache['build']}, written {cache['written']})", "",
      f"{len(out)} recipes whose reagents differ from the client's base table (SpellReagents 71346 = 71309). Pushes: "
      + ", ".join(f"{p} ({n})" for p, n in sorted(collections.Counter(r['push'] for r in out).items())) + ".", ""]
for prof, rs in sorted(by.items()):
    md += [f"## {prof} ({len(rs)})", "", "| Recipe | Skill | Old | New | Push | Rep | Arcea |", "|---|---|---|---|---|---|---|"]
    for r in rs:
        rep = "rep" if r["reputation"] else ""
        a = ", ".join(x for x in ("known" if r["arcea_known"] else "", f"gold list" if r["gold_list"] else "",
                                  "plan" if r["arcea_plan"] else "") if x)
        md.append(f"| {r['name']} | {r['skill'][0] if r['skill'] else ''} | {r['old']} | {r['new']} | {r['push']} | {rep} | {a} |")
    md.append("")
md += [f"## Spell texts changed in pushes 114700+ ({len(texts)})", ""]
for t in texts[:400]:
    md.append(f"- {t['name']} ({t['spell']}, push {t['push']}): {t['old'][:160]!r} -> {t['new'][:160]!r}")
OUT.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"{len(out)} changed recipes, {len(texts)} changed texts; " + ", ".join(f"{k} {len(v)}" for k, v in sorted(by.items())))
print("gold list:", sum(1 for r in out if r["gold_list"]), "known:", sum(1 for r in out if r["arcea_known"]),
      "plan:", sum(1 for r in out if r["arcea_plan"]), "rep:", sum(1 for r in out if r["reputation"]))
