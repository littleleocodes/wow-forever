"""A character's recipe facts for the checklist's recipe tabs (characters/recipe_tabs.py; 2026-12-14, the Delegator, for the user's
first-hand ask: "combine both my list and your revised list and what is actually high priority and add it to its own tab on the checklist.
And do the same for tailoring"). Read-only, made at every refresh from the fresh armory. For each recipe of the user's lists (ENCH, TAIL
below, the user's names and tiers as given):
- the client's recipe spell (SkillLineAbility 333/197 of the newest client tables in ~/.wow-forever-tools/wago) and its trivial range;
- the skill: Classic's learn rank where the Classic dump has one ("Classic learn rank"), else the client's yellow rank ("client yellow rank");
  the recipe item's own RequiredSkillRank (client ItemSparse) beside it where an item teaches it;
- the recipe items that teach it (ItemEffect -> the spell, or a learn spell whose SpellEffect 36 names it), with the item's faction and
  standing (MinFactionID/MinReputation), class lock (AllowableClass), binding, vendor price;
- Classic's sources (professions.learn_sources: trainer, formula vendors with price and place; dungeon drops with chances; quest rewards;
  vendor reputations);
- whether the character knows it (the armory's professions document) and its skills;
- the lower ranks the recipe replaces (SupercedesSpell chain) and whether they are known;
- Enchanting: list demand from the gear guide (best pick enchant names over every spec, tier and slot: uses and specs).

    python _reference/data/characters/recipe_facts.py <name> [--out file.json]"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(HERE), str(DATA / "raidsim"), str(DATA)]
import professions as P  # noqa: E402
import gear_lists as GL  # noqa: E402

W = pathlib.Path.home() / ".wow-forever-tools" / "wago"
CL = P.CLASSIC
RANKS = ["Hated", "Hostile", "Unfriendly", "Neutral", "Friendly", "Honored", "Revered", "Exalted"]
CLASSES = {1: "Warrior", 2: "Paladin", 4: "Hunter", 8: "Rogue", 16: "Priest", 64: "Shaman", 128: "Mage", 256: "Warlock", 1024: "Druid"}

ENCH = {
    "Weapon": ["Crusader", "Revelation", "Insight", "Recovery", "Agility", "Strength", "Fiery Weapon", "Superior Striking", "Mighty Intellect",
               "Mighty Spirit"],
    "2H Weapon": ["Spellblasting", "Mighty Spell Power", "Mighty Healing Power", "Agility", "Strength", "Superior Impact"],
    "Necklace": ["Spell Power", "Healing Power", "Agility", "Strength", "Deflection"],
    "Cloak": ["Agility", "Greater Resistance", "Superior Defense", "Greater Fire Resistance", "Greater Nature Resistance"],
    "Chest": ["Greater Stats", "Stats", "Major Intellect", "Superior Intellect", "Major Stamina", "Absorption"],
    "Bracer": ["Greater Spellpower", "Healing Power", "Superior Agility", "Superior Strength", "Superior Stamina", "Superior Intellect",
               "Superior Deflection", "Mana Regeneration"],
    "Gloves": ["Greater Agility", "Greater Strength", "Superior Strength", "Minor Haste", "Arcane Power", "Natural Power", "Holy Power"],
    "Boots": ["Speed", "Minor Speed", "Greater Agility", "Greater Stamina", "Spirit"],
    "Off-Hand": ["Wisdom"], "Shield": ["Greater Stamina", "Superior Spirit"],
    "Oil": ["Wizard Oil", "Lesser Wizard Oil", "Lesser Mana Oil"],
}
SLOT = {"Weapon": "Weapon", "2H Weapon": "2H Weapon", "Necklace": "Necklace", "Cloak": "Cloak", "Chest": "Chest", "Bracer": "Bracer",
        "Gloves": "Gloves", "Boots": "Boots", "Off-Hand": "Off-Hand", "Shield": "Shield"}
ENCH_HIGH_USER = ["Weapon: Crusader", "Weapon: Revelation", "Weapon: Insight", "2H Weapon: Spellblasting", "Bracer: Greater Spellpower",
                  "Bracer: Superior Agility", "Bracer: Healing Power", "Necklace: Spell Power", "Necklace: Agility", "Necklace: Strength",
                  "Necklace: Healing Power", "Cloak: Agility", "Gloves: Greater Agility", "Boots: Speed", "Off-Hand: Wisdom"]
TAIL = {
    "S": ["Mooncloth", "Blueprint: Loom", "Robe of the Archmage", "Belt of the Archmage", "Gloves of Spell Mastery", "Felcloth Gloves",
          "Felcloth Shoulders", "Robe of Winter Night", "Inferno Gloves", "Mantle of the Timbermaw", "Wisdom of the Timbermaw", "Mooncloth Bag",
          "Mooncloth Reagent Bag", "Bottomless Bag", "Bottomless Reagent Bag", "Big Bag of Enchantment"],
    "A": ["Cloak of Warding", "Mooncloth Robe", "Mooncloth Shoulders", "Mooncloth Circlet", "Mooncloth Gloves", "Runecloth Cuffs",
          "Swarmtender's Footpads", "Runecloth Bag", "Runecloth Reagent Bag", "Felcloth Bag", "Satchel of Cenarius"],
    "B": ["Mooncloth Leggings", "Mooncloth Vest", "Venomspew Gloves", "Venomspew Cord", "Venomspew Footpads", "Swarmtender's Gloves",
          "Swarmtender's Cord", "Argent Boots", "Argent Shoulders", "Runed Stygian Belt", "Runed Stygian Boots", "Runed Stygian Leggings",
          "Red Mageweave Bag", "Mageweave Reagent Bag", "Enchanted Runecloth Bag", "Cenarion Herb Bag", "Soul Pouch"],
    "Class-specific": ["Robe of the Void", "Truefaith Vestments"],
    "Crafted Tier 1": ["Manaflare Pants", "Manaflare Gloves", "Manaflare Mantle", "Manaflare Boots", "Demonheart Leggings", "Demonheart Gloves",
                       "Demonheart Spaulders", "Demonheart Boots", "Pants of Conviction", "Gloves of Conviction", "Mantle of Conviction",
                       "Treads of Conviction", "Leggings of Conviction", "Handguards of Conviction", "Pauldrons of Conviction",
                       "Boots of Conviction"],
}


def newest(t):
    return sorted(W.glob(f"{t}-1.60.1.*.csv"), key=lambda p: int(p.stem.split(".")[-1]))[-1]


def rows(t):
    p = newest(t)
    return p.stem.split("-", 1)[1], list(csv.DictReader(open(p, encoding="utf-8")))


def ccsv(name):
    return list(csv.DictReader(open(CL / f"{name}.csv", encoding="utf-8")))


def facts(name):
    """The facts dict for the character `name` (its folder under _characters/)."""
    builds = {}
    b, sn = rows("SpellName")
    builds["SpellName"] = b
    names = {int(r["ID"]): r["Name_lang"] for r in sn}
    b, sla = rows("SkillLineAbility")
    builds["SkillLineAbility"] = b
    sla = [r for r in sla if r["SkillLine"] in ("333", "197")]
    by_name = {}
    sla_of = {}
    for r in sla:
        sp = int(r["Spell"])
        by_name.setdefault((r["SkillLine"], names.get(sp, "?").lower()), []).append(sp)
        sla_of[sp] = r
    b, se = rows("SpellEffect")
    builds["SpellEffect"] = b
    learners = {}
    for r in se:
        if r["Effect"] == "36" and r["EffectTriggerSpell"] not in ("", "0"):
            learners.setdefault(int(r["EffectTriggerSpell"]), set()).add(int(r["SpellID"]))
    b, ie = rows("ItemEffect")
    builds["ItemEffect"] = b
    eff_spell = {int(r["ID"]): int(r["SpellID"]) for r in ie}
    b, ixe = rows("ItemXItemEffect")
    builds["ItemXItemEffect"] = b
    items_of_spell = {}
    for r in ixe:
        sp = eff_spell.get(int(r["ItemEffectID"]))
        if sp:
            items_of_spell.setdefault(sp, set()).add(int(r["ItemID"]))
    b, isp = rows("ItemSparse")
    builds["ItemSparse"] = b
    sparse = {int(r["ID"]): r for r in isp}
    b, fac = rows("Faction")
    builds["Faction"] = b
    fname = {int(r["ID"]): r["Name_lang"] for r in fac}

    src = P.learn_sources()
    vrep = {}
    for r in ccsv("vendor_rep"):
        vrep[int(r["item"])] = (r["rep_faction"], r["rep_rank"])
    ddrops = {}
    for r in ccsv("dungeon_drops"):
        ddrops.setdefault(int(r["item"]), []).append({"map": r["map"], "creature": r["name"], "chance": r["chance"]})
    for r in ccsv("dungeon_loot"):
        ddrops.setdefault(int(r["item"]), []).append({"map": r["map"], "creature": r["name"], "chance": r["chance"]})
    qrew = {}
    for r in ccsv("quests"):
        for fld in ("rewards", "choices"):
            for x in (r[fld] or "").replace(";", " ").replace(",", " ").split():
                if x.isdigit():
                    qrew.setdefault(int(x), []).append({"quest": int(r["quest"]), "title": r["title"], "level": r["quest_level"]})
    world = {}
    for r in ccsv("mob_loot"):
        world.setdefault(int(r["item"]), []).append(int(r["level"]))

    arm = ROOT / "_characters" / name / "armory"
    prof = json.load(open(arm / "professions.json", encoding="utf-8"))
    known = P.armory_known(prof)
    fetched = (arm / "fetched.txt").read_text().strip()
    skills = {p["profession"]["name"]: [t.get("skill_points") for t in p.get("tiers", [])][0] for p in prof.get("primaries", [])}

    def items_for(sp):
        out = set(items_of_spell.get(sp, set()))
        for l in learners.get(sp, ()):
            out |= items_of_spell.get(l, set())
        return sorted(out)

    makes = {}
    for r in se:
        if r["Effect"] == "24" and r.get("EffectItemType") not in (None, "", "0"):
            makes.setdefault(int(r["SpellID"]), int(r["EffectItemType"]))

    def product(sp):
        it = makes.get(sp)
        if not it:
            return None
        x = sparse.get(it) or {}
        cls = int(x.get("AllowableClass") or -1)
        return {"item": it, "name": x.get("Display_lang"),
                "classes": None if cls in (-1, 0) or cls & 0x5DF == 0x5DF else [n for m, n in CLASSES.items() if cls & m],
                "faction": fname.get(int(x.get("MinFactionID") or 0)) if int(x.get("MinFactionID") or 0) else None,
                "standing": RANKS[int(x["MinReputation"])] if int(x.get("MinFactionID") or 0) else None}

    def lower_chain(sp):
        out = []
        r = sla_of.get(sp)
        while r and r["SupercedesSpell"] not in ("", "0"):
            low = int(r["SupercedesSpell"])
            out.append({"spell": low, "name": names.get(low), "known": low in known})
            r = sla_of.get(low)
        return out

    def fact(line, label, sp_list):
        out = []
        for sp in sp_list:
            r = sla_of[sp]
            s = src.get(sp) or {}
            its = []
            for it in items_for(sp):
                x = sparse.get(it) or {}
                nm_ = x.get("Display_lang") or ""
                if ":" not in nm_:   # the enchanting scrolls and rows the client's ItemSparse lacks teach nothing
                    continue
                fid = int(x.get("MinFactionID") or 0)
                cls = int(x.get("AllowableClass") or -1)
                its.append({"item": it, "name": x.get("Display_lang"),
                            "faction": fname.get(int(x.get("MinFactionID") or 0)) if int(x.get("MinFactionID") or 0) else None,
                            "standing": RANKS[int(x["MinReputation"])] if fid else None, "faction_id": fid or None,
                            "rep_mark": GL.rep_capped(fid, int(x["MinReputation"])) if fid else None,
                            "classes": None if cls in (-1, 0) or cls & 0x5DF == 0x5DF else [n for m, n in CLASSES.items() if cls & m],
                            "item_skill": int(x.get("RequiredSkillRank") or 0) or None, "bind": int(x.get("Bonding") or 0),
                            "buy_copper": int(x.get("BuyPrice") or 0), "classic_vendor_rep": vrep.get(it),
                            "classic_vendors": [v for v in P.vendors_for({"vendors": (s.get("vendors") if s.get("item") == it else [])},
                                                                         "alliance")],
                            "classic_drops": ddrops.get(it, [])[:6], "classic_world_drop_levels": sorted(set(world.get(it, [])))[:20],
                            "classic_quests": qrew.get(it, [])[:4]})
            skill, basis = (s["skill"], "Classic learn rank") if s.get("skill") else (int(r["TrivialSkillLineRankLow"]), "client yellow rank")
            out.append({"spell": sp, "name": names.get(sp), "classic": bool(s), "classic_kind": s.get("kind"), "skill": skill,
                        "skill_basis": basis, "trivial": [int(r["TrivialSkillLineRankLow"]), int(r["TrivialSkillLineRankHigh"])],
                        "acquire": int(r["AcquireMethod"]), "known": sp in known, "items": its, "lower": lower_chain(sp),
                        "product": product(sp)})
        return out

    ench = []
    for slot, lst in ENCH.items():
        for n in lst:
            key = n.lower() if slot == "Oil" else f"enchant {SLOT[slot].lower()} - {n.lower()}"
            sps = by_name.get(("333", key), [])
            ench.append({"label": f"{slot}: {n}", "user_high": f"{slot}: {n}" in ENCH_HIGH_USER, "recipes": fact("333", n, sps)})
    tail = []
    for tier, lst in TAIL.items():
        for n in lst:
            key = n.lower()
            sps = by_name.get(("197", key), []) or by_name.get(("197", key.split(": ", 1)[-1]), [])
            tail.append({"label": n, "tier": tier, "recipes": fact("197", n, sps)})

    # demand from the guide: best-pick enchant names over every spec, tier and slot
    guide = json.load(open(DATA / "characters" / "addon" / "forever-gear-guide.json", encoding="utf-8"))
    demand = {}

    tiers_seen = set()
    for cls, specs in (guide.get("lists") or {}).items():
        for spec, e in specs.items():
            for tier, t in e.items():
                if not isinstance(t, dict) or "slots" not in t:
                    continue
                tiers_seen.add(tier)
                for slot, row in t["slots"].items():
                    for nm in row.get("enchant_names") or []:
                        d = demand.setdefault(nm, {"uses": 0, "specs": set()})
                        d["uses"] += 1
                        d["specs"].add(f"{cls}|{spec}")
    import datetime
    return {"made": datetime.date.today().isoformat(), "client_tables": builds, "armory_fetched": fetched, "skills": skills, "enchanting": ench, "tailoring": tail,
           "demand": {k: {"uses": v["uses"], "specs": len(v["specs"])} for k, v in sorted(demand.items(), key=lambda kv: -kv[1]["uses"])},
           "guide_commit": guide.get("commit"), "guide_tiers": sorted(tiers_seen)}


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--out")
    a = ap.parse_args()
    out = facts(a.name)
    if a.out:
        pathlib.Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{a.name}: {len(out['enchanting'])} enchanting rows, {len(out['tailoring'])} tailoring rows, demand names {len(out['demand'])}; "
          f"armory {out['armory_fetched']}; skills {out['skills']}")


if __name__ == "__main__":
    main()
