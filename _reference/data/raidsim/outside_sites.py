"""MythicSim and Zockify pre-raid lists for raidsim/outside-lists.json (2026-12-01; the user's question, first-hand through the audit session:
"Have we looked at this sites gear lists?" with mythicsim.com/wow-forever/bis and zockify.com/forever/bis). Facts only, as outside_lists.py:
the audit session read both sites in the user's Chrome on 2026-12-01 (robots allow; one page every 13 s) and saved outlines OUTSIDE the
repository (~/.wow-forever-tools/outside-lists/raw/2026-12-01/<site>/bis-pages.json); this module turns them into list records (site, URL,
read date, the page's own date and engine, the build as the page states it, the slots as item ids with the alternatives in page order).

MythicSim: per spec page, H3 slot headings (Ring 1/2 and Trinket 1/2 apart) with I lines (item id and name; the slot's first item is the
pick, the rest its alternatives as the page orders them, repeats dropped); the reference build in "the gear the <race> <build> reference
build wears", the talents in the Talents block, the engine and client line. Reference faction: the page's own words (its Horde list "swaps
each Alliance-only slot"; the outline holds one list).
Zockify: per spec page two lists (the page's two faction tabs), each a slot label followed by its items BY NAME (three a slot; Finger and
Trinket six, the first two the recommended pair); the lists end at "Where to Get This Gear". Names resolve through the simulator's item
database by exact name; a name with several ids or none is kept as a name ("unresolved"), never guessed. A list's faction is the faction
its faction-only items require (factionRestriction 1 Alliance, 2 Horde); none: "either". No enchants are on these pages' lists.

    python _reference/data/raidsim/outside_sites.py            # print what parses
    python _reference/data/raidsim/outside_sites.py --write    # replace the two sites' lists in outside-lists.json (others kept)"""
import argparse
import collections
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
RAW = pathlib.Path.home() / ".wow-forever-tools" / "outside-lists" / "raw"
OUT = HERE / "outside-lists.json"
READ = "2026-12-01"
READ_HOW = "read in the user's Chrome by the audit session on 2026-12-01 (robots allow; one page every 13 s), outline saved outside the repository"

M_SLOTS = {"head": [0], "neck": [1], "shoulders": [2], "shoulder": [2], "back": [3], "chest": [4], "wrists": [5], "wrist": [5],
           "hands": [6], "waist": [7], "legs": [8], "feet": [9], "ring 1": [10], "ring 2": [11], "trinket 1": [12], "trinket 2": [13],
           "main hand": [14], "two hand": [14], "two-hand": [14], "off hand": [15], "ranged": [16], "relic": [16], "idol": [16],
           "libram": [16], "totem": [16], "wand": [16]}
Z_SLOTS = {"Head": [0], "Neck": [1], "Shoulder": [2], "Back": [3], "Chest": [4], "Wrist": [5], "Hands": [6], "Waist": [7], "Legs": [8],
           "Feet": [9], "Finger": [10, 11], "Trinket": [12, 13], "Main Hand": [14], "Off Hand": [15], "Ranged": [16]}

# which page of ours each outside page is compared with, by playstyle (the user's rule of 2026-11-24: like with like); None: no counterpart,
# with the reason. Our hunter pages: Beast Mastery and Beast-Marks play the turret rotation, Marksmanship turret (Lone Wolf), Survival and
# Beast-Survival melee (specs.json apl_raid of each pick's entry, 2026-12-01).
M_PAGES = {
    "warrior": ("warrior", "Fury"), "arms-warrior": ("warrior", "Arms"), "protection-warrior": ("warrior", "Protection|tank"),
    "fury-protection-warrior": (None, "a Fury-Protection shield tank; we have no such page"),
    "protection-paladin": ("paladin", "Protection|tank"),
    "ret-protection-paladin": (None, "a 0/21/30 hybrid TANK; our Protection/Retribution page is a damage page"),
    "holy-protection-paladin": (None, "a 23/28/0 hybrid tank; we have no such page"),
    "shockadin-paladin": ("paladin", "Hybrid Holy/Retribution"), "retribution-paladin": ("paladin", "Retribution"),
    "holy-paladin": ("paladin", "Holy|heal"),
    "hunter": (None, "Beast Mastery melee-weaving; our Beast Mastery page plays the turret rotation"),
    "hunter-turret": ("hunter", "Beast Mastery"),
    "marksmanship-hunter": (None, "Marksmanship melee-weaving; our Marksmanship page plays the turret rotation"),
    "marksmanship-hunter-turret": ("hunter", "Marksmanship"),
    "survival-hunter": (None, "Survival with light weaving; our Survival page is full melee"),
    "survival-hunter-melee": ("hunter", "Survival"),
    "assassination-rogue": ("rogue", "Assassination"), "combat-rogue": ("rogue", "Combat"), "subtlety-rogue": ("rogue", "Subtlety"),
    "shadow-priest": ("priest", "Shadow"), "smite-priest": ("priest", "Hybrid Discipline/Holy"),
    "discipline-priest": ("priest", "Discipline|heal"), "holy-priest": ("priest", "Holy|heal"),
    "elemental-shaman": ("shaman", "Elemental"), "enhancement-shaman": ("shaman", "Enhancement"),
    "elehance-shaman": (None, "a caster Elemental/Enhancement (staves, spell power); our Elemental/Enhancement page plays melee"),
    "restoration-shaman": ("shaman", "Restoration|heal"),
    "arcane-mage": ("mage", "Arcane"), "fire-mage": ("mage", "Fire"), "frost-mage": ("mage", "Frost"),
    "frostfire-mage": ("mage", "Hybrid Fire/Frost"),
    "affliction-warlock": ("warlock", "Affliction"), "demonology-warlock": ("warlock", "Demonology"),
    "demonology-warlock-fire": (None, "Fire Demonology (Imp); our Demonology page casts Shadow"),
    "destruction-warlock": ("warlock", "Destruction"),
    "destruction-warlock-fire": (None, "Fire Destruction (Incinerate); our Destruction page casts Shadow Bolt"),
    "balance-druid": ("druid", "Balance"), "feral-druid": ("druid", "Feral Combat"), "feral-bear-druid": ("druid", "Feral Combat|tank"),
    "restoration-druid": ("druid", "Restoration|heal"),
}
# extra pages of ours a list is also compared with (the same playstyle and close builds)
M_ALSO = {"hunter-turret": [("hunter", "Hybrid Beast Mastery/Marksmanship")], "survival-hunter-melee": [("hunter", "Hybrid Beast Mastery/Survival")]}
Z_PAGES = {
    "hunter/marksmanship": ("hunter", "Marksmanship"), "hunter/beast-mastery": ("hunter", "Beast Mastery"),
    "hunter/survival": ("hunter", "Survival"),
    "druid/balance": ("druid", "Balance"), "druid/feral": ("druid", "Feral Combat"), "druid/guardian": ("druid", "Feral Combat|tank"),
    "druid/restoration": ("druid", "Restoration|heal"),
    "mage/arcane": ("mage", "Arcane"), "mage/fire": ("mage", "Fire"), "mage/frostfire": ("mage", "Hybrid Fire/Frost"),
    "paladin/holy": ("paladin", "Holy|heal"), "paladin/protection": ("paladin", "Protection|tank"),
    "paladin/retribution": ("paladin", "Retribution"), "paladin/shockadin": ("paladin", "Hybrid Holy/Retribution"),
    "priest/discipline": ("priest", "Discipline|heal"), "priest/holy": ("priest", "Holy|heal"), "priest/shadow": ("priest", "Shadow"),
    "rogue/assassination": ("rogue", "Assassination"), "rogue/combat": ("rogue", "Combat"),
    "shaman/elemental": ("shaman", "Elemental"), "shaman/enhancement": ("shaman", "Enhancement"),
    "shaman/restoration": ("shaman", "Restoration|heal"),
    "warlock/affliction": ("warlock", "Affliction"), "warlock/demonology": ("warlock", "Demonology"),
    "warlock/destruction": ("warlock", "Destruction"),
    "warrior/arms": ("warrior", "Arms"), "warrior/fury": ("warrior", "Fury"), "warrior/protection": ("warrior", "Protection|tank"),
}
Z_PLAYSTYLE = {"hunter/survival": "not stated (melee or ranged): compared with our full-melee Survival page, marked"}


def _raw(site):
    fs = sorted(RAW.glob(f"*/{site}/bis-pages.json"))
    return (fs[-1], json.load(open(fs[-1], encoding="utf-8"))) if fs else (None, None)


def parse_mythicsim():
    f, d = _raw("mythicsim")
    if not d:
        return []
    out = []
    for path, lines in d["pages"].items():
        key = path.rstrip("/").split("/")[-1]
        title = next((x[3:] for x in lines if x.startswith("H1 ")), "").replace(" Pre-Raid Best in Slot in WoW Forever", "")
        eng = next((x[2:] for x in lines if x.startswith("P Engine ")), None)
        ref = next((x for x in lines if "reference build wears" in x), "")
        m = re.search(r"the gear the (.*?) reference build", ref)
        tal = next((x[2:] for x in lines if x.startswith("P ") and re.fullmatch(r"[0-5-]+", x[2:].strip()) and "-" in x), None)
        split = next((x[10:].replace("View tree", "").strip() for x in lines if x.startswith("L Talents ")), None)
        slots, cur, stop = {}, None, False
        for x in lines:
            if x.startswith("H2 Where to get it"):
                stop = True
            if stop:
                break
            if x.startswith("H3 "):
                lab = x[3:].strip().lower()
                cur = lab if lab in M_SLOTS else None
                if cur is not None:
                    slots.setdefault(cur, [])
                continue
            if x.startswith("H2 "):
                cur = None
                continue
            if cur is not None and x.startswith("I "):
                mm = re.match(r"I (\d+) (.*)$", x)
                if mm and int(mm.group(1)) not in [r["item"] for r in slots[cur]]:
                    slots[cur].append({"item": int(mm.group(1)), "name": mm.group(2).strip()})
        st = [{} for _ in range(17)]
        alts = {}
        for lab, rows in slots.items():
            for i in M_SLOTS[lab]:
                if rows and not st[i]:
                    st[i] = {"id": rows[0]["item"]}
                    alts[str(i)] = [r["item"] for r in rows[1:]]
        pg = M_PAGES.get(key, (None, "not mapped"))
        out.append({"site": "mythicsim", "page": key, "url": f"https://mythicsim.com{path}", "read": READ, "read_how": READ_HOW,
                    "page_date": None, "engine": eng, "for": list(pg) if pg[0] else None,
                    "also_for": [list(p) for p in M_ALSO.get(key, [])], "no_counterpart": None if pg[0] else pg[1],
                    "list_kind": "pre-raid (the page: no raid open in Forever yet)", "title": title,
                    "build": {"reference": m.group(1) if m else None, "split": split, "talents": tal},
                    "playstyle": title[title.find("(") + 1:title.find(")")] if "(" in title else "not stated",
                    "faction": "the reference race's faction (the page's Horde list swaps its Alliance-only slots; one list in the outline)",
                    "set": st, "alternatives": alts, "slots_raw": {k: [r["item"] for r in v] for k, v in slots.items()}})
    return out


def _names(db):
    byname = collections.defaultdict(list)
    for i, it in db.items():
        if it.get("name"):
            byname[it["name"]].append(i)
    return byname


def parse_zockify(db):
    f, d = _raw("zockify")
    if not d:
        return [], []
    byname = _names(db)
    out, unresolved = [], []
    for path, lines in d["pages"].items():
        key = path.strip("/").split("/", 1)[1]
        upd = next((x[2:].split("\n")[0].strip() for x in lines if x.startswith("U ")), None)
        t = [x[2:] for x in lines if x.startswith("T ")]
        lists, cur = [], None
        i = 0
        while i < len(t):
            x = t[i]
            if x == "Where to Get This Gear":
                cur = None
                i += 1
                continue
            if x == "Head" and cur is None:
                cur = []
                lists.append(cur)
            if cur is not None and x in Z_SLOTS:
                cur.append([x, []])
            elif cur is not None and cur:
                cur[-1][1].append(x)
            i += 1
        pg = Z_PAGES.get(key, (None, "not mapped"))
        for n, L in enumerate(lists):
            st, alts, names, sides = [{} for _ in range(17)], {}, {}, set()
            for lab, items in L:
                ids = []
                for nm in items:
                    c = byname.get(nm) or []
                    if len(c) == 1:
                        ids.append(c[0])
                        fr = (db.get(c[0]) or {}).get("factionRestriction")
                        if fr in (1, 2):
                            sides.add("Alliance" if fr == 1 else "Horde")
                    else:
                        ids.append(None)
                        unresolved.append({"page": key, "list": n + 1, "slot": lab, "name": nm,
                                           "ids": c, "why": "several ids" if c else "no item of that name in the database"})
                k = len(Z_SLOTS[lab])
                for j, idx in enumerate(Z_SLOTS[lab]):
                    if j < len(ids) and ids[j]:
                        st[idx] = {"id": ids[j]}
                    elif j < len(items):
                        st[idx] = {"name": items[j]}
                alts[str(Z_SLOTS[lab][0])] = [x for x in ids[k:] if x]
                names[lab] = items
            side = "either" if not sides else ("mixed: " + "+".join(sorted(sides)) if len(sides) > 1 else sides.pop())
            out.append({"site": "zockify", "page": key, "variant": f"list {n + 1} ({side})", "url": f"https://www.zockify.com{path}",
                        "read": READ, "read_how": READ_HOW, "page_date": upd, "engine": "not stated", "for": list(pg) if pg[0] else None,
                        "also_for": [], "no_counterpart": None if pg[0] else pg[1],
                        "list_kind": "pre-raid (the page: from the currently documented item pool)",
                        "build": {"reference": None, "split": None, "talents": "not stated"},
                        "playstyle": Z_PLAYSTYLE.get(key, "not stated"), "faction": side, "set": st, "alternatives": alts,
                        "slots_raw": names, "enchants": "none on the list"})
    return out, unresolved


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    import gear_tiers as GT
    import run as R
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, _ = GT.load_db(repo)
    m = parse_mythicsim()
    z, un = parse_zockify(db)
    for x in m + z:
        n = sum(1 for y in x["set"] if y.get("id"))
        print(f"{x['site']:9s} {x['page']:28s} {(x.get('variant') or ''):22s} {n:2d} slots  -> "
              + (f"{x['for'][0]} {x['for'][1]}" if x.get("for") else f"none ({x['no_counterpart']})"))
    print(f"mythicsim {len(m)} lists, zockify {len(z)} lists; zockify names unresolved {len(un)} ({len({u['name'] for u in un})} distinct)")
    for u in sorted({(u["name"], u["why"], tuple(u["ids"])) for u in un}):
        print("  unresolved:", u)
    if a.write:
        rec = json.load(open(OUT, encoding="utf-8"))
        keep = [x for x in rec.get("lists") or [] if x.get("site") not in ("mythicsim", "zockify")]
        rec["lists"] = keep + m + z
        rec.setdefault("unresolved", {})["zockify"] = un
        rec.setdefault("sites_read", {}).update({"mythicsim": READ, "zockify": READ})
        OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {OUT.name}: {len(keep)} lists kept, {len(m) + len(z)} added")


if __name__ == "__main__":
    main()
