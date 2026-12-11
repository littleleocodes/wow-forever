"""The Delegator's question of 2026-12-11 (Band of the Cultist): which gear items come only from quests whose required items drop only
from a raid, a world boss or a summoned Abyssal boss? Read-only survey for the next guide export and the page render.

Quest requirements and drop tables: the Classic dump (cmangos classic-db, ~/.wow-forever-tools/cmangos/classicdb-tables.pickle).
Item sources: raidsim/item-sources.json (Wowhead Forever's facts). Where items stand: the pages' rows (gear_tables.data) and the
guide on origin (second, third, no-auction, fallback).

    python _reference/data/deep-runs/r1210/raid_turnin_survey_1211.py        writes deep-runs/r1210/raid-turnin-survey-1211.md
"""
import collections
import json
import os
import pathlib
import pickle
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path.insert(0, str(DATA))
sys.path.insert(0, str(DATA / "raidsim"))
import gear_tables as G  # noqa: E402

D = pickle.load(open(os.path.expanduser("~/.wow-forever-tools/cmangos/classicdb-tables.pickle"), "rb"))
QT = {int(r["entry"]): r for r in D["quest_template"]}
RAID_MAPS = {409: "Molten Core", 249: "Onyxia's Lair", 469: "Blackwing Lair", 309: "Zul'Gurub", 509: "Ruins of Ahn'Qiraj",
             531: "Temple of Ahn'Qiraj", 533: "Naxxramas"}
WORLD_BOSSES = {6109, 12397, 14887, 14888, 14889, 14890}
LORDS = {15203, 15204, 15205, 15305}
DUKES = {15206, 15207, 15208, 15220}
NAME = {int(r["Entry"]): r["Name"] for r in D["creature_template"]}
MAPS = collections.defaultdict(set)
for r in D["creature"]:
    MAPS[int(r["id"])].add(int(r["map"]))

# references: a reference entry's items count as the referencing creature's
REF = collections.defaultdict(set)
for r in D["reference_loot_template"]:
    REF[int(r["entry"])].add(int(r["item"]))
DROPS = collections.defaultdict(set)   # item -> creatures
for r in D["creature_loot_template"]:
    m = int(r["mincountOrRef"])
    items = REF.get(-m, set()) if m < 0 else {int(r["item"])}
    for i in items:
        DROPS[i].add(int(r["entry"]))
OTHER = set(int(r["item"]) for r in D["gameobject_loot_template"]) | set(int(r["item"]) for r in D["npc_vendor"]) \
    | set(int(r["item"]) for r in D["item_loot_template"])


def creature_class(c):
    if c in LORDS:
        return "summoned Abyssal lord"
    if c in DUKES:
        return "summoned Abyssal duke"
    if c in WORLD_BOSSES:
        return "world boss"
    maps = MAPS.get(c, set())
    if maps and maps <= set(RAID_MAPS):
        return "raid: " + "/".join(sorted(RAID_MAPS[m] for m in maps))
    return None


def req_class(item):
    """The kind every source of a required item shares when all are raid-class, else None."""
    cs = DROPS.get(item, set())
    if not cs or item in OTHER:
        return None
    kinds = {creature_class(c) for c in cs}
    if None in kinds:
        return None
    return ", ".join(sorted(kinds)) + " (" + ", ".join(sorted(NAME.get(c, str(c)) for c in cs)) + ")"


def quest_class(q):
    r = QT.get(q)
    if not r:
        return None
    reqs = [int(r.get(f"ReqItemId{k}") or 0) for k in range(1, 5)]
    out = []
    for i in (x for x in reqs if x):
        k = req_class(i)
        if k:
            out.append(f"{i} {k}")
    return "; ".join(out) or None   # one raid-class requirement is enough: the quest cannot be done without it


SRC = json.load(open(DATA / "raidsim" / "item-sources.json", encoding="utf-8"))["items"]
touched = {}
for iid, rec in SRC.items():
    facts = rec.get("facts") or []
    qf = [f for f in facts if f.get("kind") == "quest"]
    if not qf:
        continue
    why = {f["quest"]: quest_class(f["quest"]) for f in qf if f.get("quest")}
    if not why or not all(why.values()):
        continue
    other = sorted({f.get("kind") for f in facts if f.get("kind") != "quest"})
    touched[int(iid)] = {"name": rec.get("name"), "quests": {q: (QT[q]["Title"] if q in QT else "?", w) for q, w in why.items()},
                         "other_kinds": other, "lists": rec.get("lists")}

# where they stand
first = collections.defaultdict(list)
for k, s in G.data()["specs"].items():
    for lk, lst in (s.get("lists") or {}).items():
        for r in lst["rows"]:
            if r["id"] in touched:
                first[r["id"]].append(f"{k} {lk} {r.get('slot')}")
import subprocess  # noqa: E402
guide = json.loads(subprocess.check_output(["git", "-C", str(DATA.parents[1]), "show",
                                            "origin/main:_reference/data/characters/addon/forever-gear-guide.json"]))
alts = collections.defaultdict(list)


def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("second", "third", "second_no_auction", "fallback") and isinstance(v, dict):
                for i in v.get("items") or []:
                    if i in touched:
                        alts[i].append(f"{path} {k}")
            else:
                walk(v, f"{path}/{k}")


walk(guide["lists"], "")

o = ["# Quest rewards whose turn-in items drop only from raid-class creatures (2026-12-11, survey)", "",
     "Quest requirements and drops: the Classic dump; sources: item-sources.json; first picks: the pages' rows (local, repin-1204); "
     "alternatives: the guide on origin (b79172e9).", "",
     f"Items whose every quest source needs such an item: {len(touched)}; in a list as a first pick: {len(first)}; as an "
     f"alternative in the guide: {len(alts)}.", ""]
for iid, t in sorted(touched.items(), key=lambda x: x[1]["name"]):
    if iid not in first and iid not in alts:
        continue
    o.append(f"## {t['name']} ({iid})")
    o.append(f"- source lists today: {t['lists']}; other kinds: {t['other_kinds'] or 'none'}")
    for q, (title, w) in t["quests"].items():
        o.append(f"- quest {q} {title}: needs {w}")
    o.append(f"- first pick in {len(first[iid])} rows: " + "; ".join(first[iid][:12]) + (" ..." if len(first[iid]) > 12 else ""))
    o.append(f"- guide alternative in {len(alts[iid])} records: " + "; ".join(alts[iid][:8]) + (" ..." if len(alts[iid]) > 8 else ""))
    o.append("")
o.append("## Touched but in no list")
o += [f"- {t['name']} ({iid}): " + "; ".join(f"{q} {title}" for q, (title, w) in t["quests"].items())
      for iid, t in sorted(touched.items(), key=lambda x: x[1]["name"]) if iid not in first and iid not in alts]
(HERE / "raid-turnin-survey-1211.md").write_text("\n".join(o) + "\n", encoding="utf-8")
print("\n".join(o[:6]))
