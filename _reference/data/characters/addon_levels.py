"""GearCheck's Leveling tab data: every item a class can equip while leveling, with its stats and where it comes from (2026-12-04, the
user, relayed by the Delegator: "add a leveling tab as well that shows your current best upgrade for when you're leveling and where it
comes from"; the Addons session's wish list F:/wow-addons/docs/gearcheck-leveling-data.md, "Settled with the WoW session").

    python _reference/data/characters/addon_levels.py [classes] [--write]      # paladin first (the default)

Writes characters/addon/forever-gear-leveling.json (version 1): items (stats in forever-gear-values.json's keys, weapon dps and speed,
what the stats leave out), quests, npcs, dungeons, and check vectors scored by addon_values' own reference math. Sources:
- the CMaNGOS classic-db world database (github.com/cmangos/classic-db, GPL-3.0; the dump ~/.wow-forever-tools/cmangos/ClassicDB.sql.gz,
  the commit cmangos_extract.py read, c33f90b8e): quests (levels, givers, chains, exclusive groups, rewards), vendors and their stock,
  dungeon loot with chances (dungeon_loot.csv, CMaNGOS's loot rules), crafts and recipes, spawn positions, Classic item stats;
- the WoW: Forever client's item tables (wago.tools, product wowf; ItemSparse and its effect tables at ITEM_BUILD, the other tables at the
  newest build on disk) read by the wowsims/forever simulator's rules (forever_items.py, MIT), and the simulator's item database
  (assets/database/db.json, MIT) for items the client tables lack; Classic's stats where neither has the item ("classic_stats": true);
- the client's FactionTemplate (a vendor's side) and AreaTable (a quest's zone), Classic Era's UiMap bounds (uimap_bounds.json: map ids
  and percent positions).
Nothing comes from the RestedXP guides, the user's auction history, the user's characters or Wowhead's live counts (wish list point 5).
Left out (version 1): random-suffix items, grey items, white items no vendor sells, PvP and raid rewards, raid drops, trash drops under
1% and dungeon chests, quests whose title marks them unused, items with no source.
"""
import argparse
import csv
import datetime
import json
import math
import pathlib
import pickle
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
RAW = DATA / "raw" / "2026-11-09-cmangos-classic-db-c33f90b8e"
sys.path[:0] = [str(HERE), str(DATA / "raidsim"), str(DATA)]
import cmangos_extract as CE  # noqa: E402
import forever_items as FI  # noqa: E402
import item_pool as IP  # noqa: E402
import addon_values as AV  # noqa: E402
import data_build  # noqa: E402

TOOLS = pathlib.Path.home() / ".wow-forever-tools"
DUMP = TOOLS / "cmangos" / "ClassicDB.sql.gz"
DUMP_COMMIT = "c33f90b8e"
CACHE = TOOLS / "cmangos" / "classicdb-tables.pickle"
OUT = HERE / "addon" / "forever-gear-leveling.json"
ITEM_BUILD = "1.60.1.71091"   # the newest ItemSparse on disk (the client of the pages is data_build.BUILD)
VERSION = 1

TABLES = {"item_template", "quest_template", "creature_template", "creature", "gameobject", "gameobject_template", "creature_questrelation",
          "gameobject_questrelation", "npc_vendor", "npc_vendor_template", "spell_template", "npc_trainer", "npc_trainer_template",
          "creature_loot_template", "reference_loot_template", "gameobject_loot_template", "item_loot_template", "conditions"}

CLASS_BIT = {"warrior": 1, "paladin": 2, "hunter": 4, "rogue": 8, "priest": 16, "shaman": 64, "mage": 128, "warlock": 256, "druid": 1024}
# what a class may equip (Classic's proficiencies): armor subclasses (0 misc: necks, rings, trinkets, held items; 6 shield; 7 libram, 8 idol,
# 9 totem), weapon subclasses, and whether it uses the ranged slot's bows, guns, crossbows, thrown or wands
EQUIP = {"paladin": {"armor": {0, 1, 2, 3, 4, 6, 7}, "weapon": {0, 1, 4, 5, 6, 7, 8}}}
INVTYPE = {1: "INVTYPE_HEAD", 2: "INVTYPE_NECK", 3: "INVTYPE_SHOULDER", 5: "INVTYPE_CHEST", 6: "INVTYPE_WAIST", 7: "INVTYPE_LEGS",
           8: "INVTYPE_FEET", 9: "INVTYPE_WRIST", 10: "INVTYPE_HAND", 11: "INVTYPE_FINGER", 12: "INVTYPE_TRINKET", 13: "INVTYPE_WEAPON",
           14: "INVTYPE_SHIELD", 15: "INVTYPE_RANGED", 16: "INVTYPE_CLOAK", 17: "INVTYPE_2HWEAPON", 20: "INVTYPE_ROBE",
           21: "INVTYPE_WEAPONMAINHAND", 22: "INVTYPE_WEAPONOFFHAND", 23: "INVTYPE_HOLDABLE", 25: "INVTYPE_THROWN", 26: "INVTYPE_RANGEDRIGHT",
           28: "INVTYPE_RELIC"}
BIND = {0: "none", 1: "pickup", 2: "equip", 3: "pickup", 4: "pickup"}   # 3 on use, 4 quest item: neither can be traded once had
ALLIANCE, HORDE = 1 | 4 | 8 | 64, 2 | 16 | 32 | 128
RACES = {1: "Human", 2: "Orc", 4: "Dwarf", 8: "Night Elf", 16: "Undead", 32: "Tauren", 64: "Gnome", 128: "Troll"}
SKILL = {164: "Blacksmithing", 165: "Leatherworking", 171: "Alchemy", 182: "Herbalism", 186: "Mining", 197: "Tailoring", 202: "Engineering",
         333: "Enchanting", 393: "Skinning", 129: "First Aid", 185: "Cooking", 356: "Fishing"}
STANDING = ["Hated", "Hostile", "Unfriendly", "Neutral", "Friendly", "Honored", "Revered", "Exalted"]
# unused markers, case-sensitive (2026-12-04, the Delegator's check: with re.I, r"\bTEST\b" had dropped The Test of Righteousness, the
# paladin's Verigan's Fist quest, and 21 other real quests; no quest title in the dump carries a marker)
UNUSED = re.compile(r"UNUSED|DEPRECATED|\bNYI\b|\bTEST\b|^zz|<[^>]*>|\[[^\]]*\]")
NOT_ITEM = re.compile(r"^(?:QA|Monster -|Deprecated\b|OLD|\(OLD\)|\[PH\]|Test(?=[A-Z ]))|\bTest\b|\bTEST\b|\btest\b|\bDEPRECATED\b|"
                      r"\((?:old|OLD|UNUSED|Deprecated|test|Test|TEST)\)")   # (not "Old Greatsword", "Testament of Hope")

# item mod -> the values file's keys (wish list "Stat keys and units"); flat mana and health and resistances have no key and are left out
MOD_KEY = {3: "agility", 4: "strength", 5: "intellect", 6: "spirit", 7: "stamina", 12: "defense_rating", 13: "dodge_rating",
           14: "parry_rating", 15: "block_rating", 16: "hit_rating", 17: "hit_rating", 18: "hit_rating", 31: "hit_rating", 19: "crit_rating",
           20: "crit_rating", 21: "crit_rating", 32: "crit_rating", 28: "haste_rating", 29: "haste_rating", 30: "haste_rating", 36: "haste_rating",
           37: "expertise_rating", 38: "attack_power", 39: "ranged_attack_power", 40: "feral_attack_power", 41: "spell_healing",
           42: "spell_damage", 43: "mp5", 44: "armor_penetration", 45: "spell_power", 46: "health_regen", 47: "spell_penetration",
           48: "block_value", 50: "armor", 83: "weapon_skill", 84: "holy_damage", 85: "fire_damage", 86: "nature_damage", 87: "frost_damage",
           88: "shadow_damage", 89: "arcane_damage"}
# the simulator's proto Stat indices (db.json) -> keys; 4 healing and 5 spell damage together are "+N Spell Power" when equal
PROTO_KEY = {0: "strength", 1: "agility", 2: "stamina", 3: "intellect", 6: "arcane_damage", 7: "fire_damage", 8: "frost_damage",
             9: "holy_damage", 10: "nature_damage", 11: "shadow_damage", 12: "spell_penetration", 13: "spirit", 14: "attack_power",
             15: "ranged_attack_power", 16: "feral_attack_power", 17: "hit_rating", 18: "crit_rating", 19: "haste_rating",
             20: "armor_penetration", 21: "expertise_rating", 22: "defense_rating", 23: "block_rating", 24: "block_value", 25: "dodge_rating",
             26: "parry_rating", 27: "armor", 28: "armor", 31: "mp5"}
RATING = AV.RATINGS if hasattr(AV, "RATINGS") else {"hit_rating": 10, "crit_rating": 14, "haste_rating": 10, "expertise_rating": 10,
                                                    "dodge_rating": 12, "parry_rating": 15, "block_rating": 5, "defense_rating": 1}
SCHOOL_KEY = {2: "holy_damage", 4: "fire_damage", 8: "nature_damage", 16: "frost_damage", 32: "shadow_damage", 64: "arcane_damage"}
# Classic equip auras that are plain stats: aura -> (key, rating points per unit)
AURA_STAT = {54: ("hit_rating", RATING["hit_rating"]), 55: ("hit_rating", RATING["hit_rating"]), 52: ("crit_rating", RATING["crit_rating"]),
             57: ("crit_rating", RATING["crit_rating"]), 71: ("crit_rating", RATING["crit_rating"]), 99: ("attack_power", 1),
             124: ("ranged_attack_power", 1), 85: ("mp5", 1), 49: ("dodge_rating", RATING["dodge_rating"]),
             47: ("parry_rating", RATING["parry_rating"]), 51: ("block_rating", RATING["block_rating"]), 158: ("block_value", 1),
             161: ("health_regen", 1), 84: ("health_regen", 1)}
CONDITIONAL_AURAS = {59, 102, 131, 168, 180}   # damage, attack power, crit against a creature type; "when fighting ..."
DEFENSE_SKILL = 95
WEAPON_SKILLS = {43, 44, 54, 55, 160, 172, 173, 229, 136, 473, 45, 46, 226, 162}
# where each leveling dungeon's entrance is (uiMap of the zone you walk in from)
ENTRANCE = {"Ragefire Chasm": "Orgrimmar", "Wailing Caverns": "The Barrens", "The Deadmines": "Westfall", "Shadowfang Keep": "Silverpine Forest",
            "Blackfathom Deeps": "Ashenvale", "The Stockade": "Stormwind City", "Gnomeregan": "Dun Morogh", "Razorfen Kraul": "The Barrens",
            "Scarlet Monastery": "Tirisfal Glades", "Razorfen Downs": "The Barrens", "Uldaman": "Badlands", "Zul'Farrak": "Tanaris",
            "Maraudon": "Desolace", "Sunken Temple": "Swamp of Sorrows", "Blackrock Depths": "Burning Steppes",
            "Blackrock Spire": "Burning Steppes", "Dire Maul": "Feralas", "Scholomance": "Western Plaguelands",
            "Stratholme": "Eastern Plaguelands"}
DROP_FLOOR = 0.01   # trash drops under 1% are left out (wish list)
PVP_FACTIONS = {729, 730, 889, 890, 509, 510}   # Frostwolf Clan, Stormpike Guard, Warsong Outriders, Silverwing Sentinels, League of Arathor, The Defilers
BG_ZONES = {2597, 3277, 3358}   # Alterac Valley, Warsong Gulch, Arathi Basin: their quests reward battleground standing (Stormpike Insignia)
RAID_FACTIONS = {270, 910}   # Zandalar Tribe (Zul'Gurub), Brood of Nozdormu (Ahn'Qiraj)

CREDITS = (
    "GearCheck Leveling data (forever-gear-leveling.json), made by the wow-forever knowledge base.\n"
    "Quests, quest givers and positions, vendors, dungeon loot and drop chances, crafts and recipes, and the stats of items the WoW: Forever "
    "client tables lack come from the CMaNGOS classic-db world database (https://github.com/cmangos/classic-db, commit " + DUMP_COMMIT + "), "
    "Copyright (C) the CMaNGOS project, licensed under the GNU General Public License version 3. This data file is a work derived from it "
    "and is distributed under the same licence: GNU GPL v3 (https://www.gnu.org/licenses/gpl-3.0.html). You may copy, change and share it "
    "under that licence's terms; it comes with no warranty.\n"
    "Item stats: the WoW: Forever client's item tables (via wago.tools) read by the wowsims/forever simulator's rules, and the simulator's "
    "item database (https://github.com/wowsims/forever, MIT licence). Map positions use World of Warcraft Classic's map bounds.\n"
    "Quest levels, chains and drop chances are Classic's; WoW: Forever may differ. A reward marked checked is named as that item's source "
    "by the simulator's Forever item database."
)


# ------------------------------------------------------------------ inputs
def dump():
    if CACHE.exists() and CACHE.stat().st_mtime >= DUMP.stat().st_mtime:
        d = pickle.load(open(CACHE, "rb"))
        if TABLES <= set(d):
            return d
    CE.WANT.clear()
    CE.WANT.update(TABLES)
    d = CE.load(DUMP)
    pickle.dump(d, open(CACHE, "wb"))
    return d


def wago(table, build=None):
    """A client table: at `build`, else the newest build on disk (the static tables, armor and damage curves, change rarely)."""
    cands = sorted(FI.WAGO.glob(f"{table}-1.60.1.*.csv"), key=lambda p: int(p.stem.rsplit(".", 1)[1]))
    if build:
        cands = [p for p in cands if p.stem.endswith(build)] or cands
    if not cands:
        raise FileNotFoundError(table)
    with open(cands[-1], encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if r.get("ID") or r.get(next(iter(r)))]


USED_BUILDS = {}


def fi_read(table):
    """forever_items.read with ItemSparse and its effect tables at ITEM_BUILD and every other table at the newest build on disk."""
    want = ITEM_BUILD if table in ("ItemSparse", "Item") else None
    cands = sorted(FI.WAGO.glob(f"{table}-1.60.1.*.csv"), key=lambda p: int(p.stem.rsplit(".", 1)[1]))
    if want:
        cands = [p for p in cands if p.stem.endswith(want)] or cands
    p = cands[-1]
    USED_BUILDS[table] = p.stem.split("-", 1)[1]
    with open(p, encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if r.get("ID") or r.get("ItemLevel")]


FI.read = fi_read


def bounds():
    return json.loads((HERE / "uimap_bounds.json").read_text(encoding="utf-8"))["maps"]


# ------------------------------------------------------------------ positions
class Places:
    def __init__(self, d):
        self.maps = bounds()
        self.map_id = {v["name"]: int(k) for k, v in self.maps.items() if v["x1"] - v["x0"] < 9000}
        self.spawn = {}   # creature -> [(map, x, y)]
        for r in sorted(d["creature"], key=lambda r: int(r["guid"])):
            self.spawn.setdefault(int(r["id"]), []).append((int(r["map"]), float(r["position_x"]), float(r["position_y"])))
        self.gspawn = {}
        for r in sorted(d["gameobject"], key=lambda r: int(r["guid"])):
            self.gspawn.setdefault(int(r["id"]), []).append((int(r["map"]), float(r["position_x"]), float(r["position_y"])))
        area = {int(r["ID"]): r for r in wago("AreaTable")}
        self.area = area
        self.dungeon_map = {m: IP.DUNGEONS[z][0] for m, z in IP.MAP_TO_ZONE.items()}

    def zone_name(self, area_id):
        a = self.area.get(area_id)
        seen = 0
        while a and int(a["ParentAreaID"] or 0) and seen < 6:
            a = self.area.get(int(a["ParentAreaID"]))
            seen += 1
        return a["AreaName_lang"] if a else None

    def where(self, spots, prefer=None):
        """{zone, map, x, y} of the first spawn on a continent (map 0 or 1), {zone, dungeon} of one in a leveling dungeon, else None."""
        import detours
        for m, x, y in spots or ():
            if m in (0, 1):
                z = detours.zone_of((m, x, y), self.maps, prefer)
                if z and z[0] in self.map_id:
                    return {"zone": z[0], "map": self.map_id[z[0]], "x": z[1], "y": z[2]}
        for m, x, y in spots or ():
            if m in self.dungeon_map:
                return {"zone": self.dungeon_map[m], "dungeon": slug(self.dungeon_map[m])}
        return None


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("'", "")).strip("-")


# ------------------------------------------------------------------ stats
def client_stats(iid):
    """(stats by key, dps, speed, uncounted set) from the Forever client's tables, or None when they lack the item."""
    T = FI.tables()
    s = T["sparse"].get(iid)
    if s is None or iid not in T["item"]:
        return None
    b = FI.build_item(iid)
    if b is None:
        return None
    cls_id, sub, inv = int(T["item"][iid]["ClassID"]), int(T["item"][iid]["SubclassID"]), int(s["InventoryType"])
    q, ilvl = int(s["OverallQualityID"]), int(s["ItemLevel"])
    st_type = FI.suffix_type(cls_id, sub, inv)
    budget = T["rpp"].get(ilvl, {}).get(q, [0] * 5)
    out = {}

    def add(key, v):
        if key and v:
            out[key] = out.get(key, 0) + v
    if q in (2, 3, 4) and st_type >= 0:
        for i in range(10):
            mod, alloc = int(s[f"StatModifier_bonusStat_{i}"]), FI.num(s[f"StatPercentEditor_{i}"])
            if mod >= 0 and alloc:
                add(MOD_KEY.get(mod), round(alloc * budget[st_type] * 0.0001))
        f4 = int(s["Flags_4"])
        if f4 & 0x200 or f4 & 0x400:
            b0 = budget[0]
            if f4 & 0x400:
                h = 37600 * b0 // 10000
                add("spell_healing", h)
                add("spell_damage", h // 3)
            else:
                add("spell_power", 20000 * b0 // 10000)
    so = b["scalingOptions"]["0"]
    armor = so["stats"].get("27", 0) + so["stats"].get("28", 0)
    if armor:
        out["armor"] = round(armor)
    if so["stats"].get("24") and "block_value" not in out:
        out["block_value"] = round(so["stats"]["24"])
    dps = speed = None
    if so.get("weaponDamageMax"):
        speed = b.get("weaponSpeed") or 2.0
        dps = (so["weaponDamageMin"] + so["weaponDamageMax"]) / 2 / speed
    return out, dps, speed


def client_effects():
    """{item: [(trigger, spell)]} from ItemXItemEffect and ItemEffect at the newest build whose link table is whole: the 71091 download
    holds 10,416 links against 12,684 at 71037 (Verigan's Fist's Holyfire proc among the missing; 2026-12-04), so a build with under 95%
    of the largest table's rows is passed over."""
    files = sorted(FI.WAGO.glob("ItemXItemEffect-1.60.1.*.csv"), key=lambda p: int(p.stem.rsplit(".", 1)[1]))
    sizes = {p: sum(1 for _ in open(p, encoding="utf-8")) for p in files}
    build = next(p for p in reversed(files) if sizes[p] >= 0.95 * max(sizes.values())).stem.split("-", 1)[1]
    USED_BUILDS["ItemXItemEffect"] = build
    eff = {int(r["ID"]): (int(r["TriggerType"]), int(r["SpellID"])) for r in wago("ItemEffect", build) if r.get("ID")}
    out = {}
    for r in wago("ItemXItemEffect", build):
        if r.get("ItemID") and int(r["ItemEffectID"]) in eff:
            out.setdefault(int(r["ItemID"]), []).append(eff[int(r["ItemEffectID"])])
    return out


def db_stats(it):
    """(stats by key, dps, speed) from the simulator's item database (rating points as the simulator holds them)."""
    so = (it.get("scalingOptions") or {}).get("0") or {}
    raw = {int(k): v for k, v in (so.get("stats") or {}).items() if v}
    out = {}
    heal, dmg = raw.pop(4, 0), raw.pop(5, 0)
    if heal and dmg and abs(heal - dmg) < 0.5:
        out["spell_power"] = round(dmg)
    else:
        if dmg:
            out["spell_damage"] = round(dmg)
        if heal:
            out["spell_healing"] = round(heal)
    for k, v in raw.items():
        key = PROTO_KEY.get(k)
        if key:
            out[key] = out.get(key, 0) + round(v)
    if out.get("attack_power") and out.get("ranged_attack_power") == out["attack_power"]:
        out.pop("ranged_attack_power")   # one "+N Attack Power" line: the simulator books it as melee and ranged
    dps = speed = None
    if it.get("type") == 13 and so.get("weaponDamageMax"):
        speed = it.get("weaponSpeed") or 2.0
        dps = (so["weaponDamageMin"] + so["weaponDamageMax"]) / 2 / speed
    return out, dps, speed


class Spells:
    """Classic equip spells read as stats (aura -> key) or sorted into what the stats leave out."""

    def __init__(self, d):
        self.sp = {int(r["Id"]): r for r in d["spell_template"]}

    def auras(self, sid):
        r = self.sp.get(sid)
        if not r:
            return []
        out = []
        for k in (1, 2, 3):
            if r.get(f"Effect{k}") == "6":
                out.append((int(r.get(f"EffectApplyAuraName{k}") or 0), int(r.get(f"EffectBasePoints{k}") or 0) + 1,
                            int(r.get(f"EffectMiscValue{k}") or 0)))
        return out

    def as_stats(self, sid):
        """{key: value} when every aura of the spell is a plain stat, else None (then it is an effect the stats leave out)."""
        a = self.auras(sid)
        if not a:
            return None
        out = {}
        for aura, v, misc in a:
            if aura == 13:   # spell damage, by school mask
                key = "spell_damage" if misc & 126 == 126 else SCHOOL_KEY.get(misc)
                if not key:
                    return None
                out[key] = out.get(key, 0) + v
            elif aura == 135:
                out["spell_healing"] = out.get("spell_healing", 0) + v
            elif aura == 30 and misc == DEFENSE_SKILL:
                out["defense_rating"] = out.get("defense_rating", 0) + v * RATING["defense_rating"]
            elif aura == 30 and misc in WEAPON_SKILLS:
                out["weapon_skill"] = out.get("weapon_skill", 0) + v
            elif aura == 123 and v < 0:
                out["spell_penetration"] = out.get("spell_penetration", 0) - v
            elif aura in AURA_STAT:
                key, per = AURA_STAT[aura]
                out[key] = out.get(key, 0) + v * per
            else:
                return None
        if out.get("spell_damage") and out.get("spell_damage") == out.get("spell_healing"):
            out["spell_power"] = out.pop("spell_damage")
            out.pop("spell_healing")
        return out

    def kind(self, trigger, sid):
        """What an effect the stats leave out is: use (0), proc (2 chance on hit), equip, or conditional (a creature-type bonus)."""
        if trigger == 0:
            return "use"
        if trigger == 2:
            return "proc"
        if any(a in CONDITIONAL_AURAS for a, _, _ in self.auras(sid)):
            return "conditional"
        return "equip"


def classic_stats(r, spells):
    """(stats, dps, speed, uncounted) from Classic's item_template: stat lines, armor, block, equip spells that are plain stats."""
    out, unc = {}, set()
    for k in range(1, 11):
        t, v = int(r[f"stat_type{k}"]), int(r[f"stat_value{k}"])
        key = {3: "agility", 4: "strength", 5: "intellect", 6: "spirit", 7: "stamina"}.get(t)
        if key and v:
            out[key] = out.get(key, 0) + v
    if int(r["armor"]):
        out["armor"] = int(r["armor"])
    if int(r["block"] or 0):
        out["block_value"] = int(r["block"])
    for k in range(1, 6):
        sid, trig = int(r[f"spellid_{k}"] or 0), int(r[f"spelltrigger_{k}"] or 0)
        if not sid:
            continue
        st = spells.as_stats(sid) if trig == 1 else None
        if st:
            for key, v in st.items():
                out[key] = out.get(key, 0) + v
        else:
            unc.add(spells.kind(trig, sid))
    dps = speed = None
    if r["class"] == "2" and int(r["delay"] or 0):
        speed = int(r["delay"]) / 1000.0
        dps = (float(r["dmg_min1"]) + float(r["dmg_max1"])) / 2 / speed
    return out, dps, speed, unc


# ------------------------------------------------------------------ the export
def usable(r, cls):
    c, sc, inv = int(r["class"]), int(r["subclass"]), int(r["InventoryType"])
    eq = EQUIP[cls]
    if inv not in INVTYPE or inv in (15, 25, 26):   # no ranged slot for a paladin
        return False
    if c == 4 and sc not in eq["armor"]:
        return False
    if c == 2 and sc not in eq["weapon"]:
        return False
    if c not in (2, 4):
        return False
    if c == 4 and sc == 7 and inv != 28:
        return False
    m = int(r["AllowableClass"])
    return m in (-1, 0) or (m & 0x7FF) == 0x7FF or bool(m & CLASS_BIT[cls])


def build(classes):
    d = dump()
    spells = Spells(d)
    places = Places(d)
    items_t = {int(r["entry"]): r for r in d["item_template"]}
    cname = {int(r["Entry"]): r for r in d["creature_template"]}
    gname = {int(r["entry"]): r["name"] for r in d["gameobject_template"]}
    db = IP.sim_db()
    db_items = {it["id"]: it for it in db["items"]}
    fx = client_effects()
    sparse = FI.tables()["sparse"]
    ftpl = {int(r["ID"]): r for r in wago("FactionTemplate")}
    factions = {int(r["ID"]): r["Name_lang"] for r in wago("Faction")}

    # the candidate items: every class in `classes` may equip it, level 1-60, no random suffix, no PvP rank, quality 1-5
    cand = {}
    for iid, r in items_t.items():
        q = int(r["Quality"])
        if q < 1 or q > 5 or int(r["RandomProperty"] or 0) or int(r["requiredhonorrank"] or 0) or int(r["RequiredLevel"]) > 60:
            continue
        if NOT_ITEM.search(r["name"]) or not any(usable(r, c) for c in classes):
            continue
        if int(r["RequiredReputationFaction"] or 0) in PVP_FACTIONS | RAID_FACTIONS:
            continue   # a battleground's or a raid faction's reward, whatever gives it
        cand[iid] = r

    sources = {}

    def src(iid, s):
        sources.setdefault(iid, []).append(s)

    # quests
    starters = {}
    for t, kind in (("creature_questrelation", "npc"), ("gameobject_questrelation", "object")):
        for r in d[t]:
            starters.setdefault(int(r["quest"]), []).append((kind, int(r["id"])))
    for iid, r in items_t.items():
        if int(r.get("startquest") or 0):
            starters.setdefault(int(r["startquest"]), []).append(("item", iid))
    qt = {int(r["entry"]): r for r in d["quest_template"]}
    db_quest = {}
    for it in db["items"]:
        for s in it.get("sources") or []:
            if "quest" in s:
                db_quest.setdefault(it["id"], set()).add(s["quest"]["id"])
    keep_q = {}
    for q, r in qt.items():
        if (UNUSED.search(r["Title"] or "") or int(r["Type"] or 0) in (41, 62) or q not in starters
                or int(r["ZoneOrSort"] or 0) in IP.RAIDS | BG_ZONES):   # a raid's quest (The Fall of Kel'Thuzad), a battleground's
            continue
        rc = int(r["RequiredClasses"] or 0)
        if rc and not any(rc & CLASS_BIT[c] for c in classes):
            continue
        rew = [int(r[f"RewItemId{k}"]) for k in range(1, 5) if int(r[f"RewItemId{k}"] or 0)]
        cho = [int(r[f"RewChoiceItemId{k}"]) for k in range(1, 7) if int(r[f"RewChoiceItemId{k}"] or 0)]
        hit = [i for i in rew + cho if i in cand]
        if not hit:
            continue
        keep_q[q] = (rew, cho)
        for i in rew:
            if i in cand:
                src(i, {"kind": "quest", "quest": q})
        for i in cho:
            if i in cand:
                src(i, {"kind": "quest", "quest": q, "choice": True})

    # vendors. Left out (2026-12-04, the Addons session's run through the Delegator: the Silverwing and Warsong supply officers' stock
    # read as plain vendor buys at 18-20): a vendor row with a condition (a reputation through the condition table, an event, a quest
    # done: npc_vendor.condition_id), every vendor that sells a battleground faction's reward (PVP_FACTIONS, by the item's own standing or
    # a row condition), and items whose standing is with a raid's faction (RAID_FACTIONS). A standing on the item itself is kept as "rep".
    cond_txt = {int(r["condition_entry"]): r.get("comments", "") for r in d.get("conditions", [])}
    vrep = {int(r["item"]): {int(x) for x in r["factions"].split("|")} for r in csv.DictReader(open(RAW / "vendor_rep.csv", encoding="utf-8"))}
    vtpl = {}
    for r in d["npc_vendor_template"]:
        vtpl.setdefault(int(r["entry"]), []).append(r)
    sold, stock = {}, {}
    rows = [(int(r["entry"]), r) for r in d["npc_vendor"]]
    for e, cr in cname.items():
        rows += [(e, r) for r in vtpl.get(int(cr.get("VendorTemplateId") or 0), [])]
    for e, r in rows:
        sold.setdefault(int(r["item"]), []).append((e, int(r["maxcount"] or 0), int(r.get("condition_id") or 0)))
        stock.setdefault(e, []).append(int(r["item"]))

    def item_rep(iid):
        x = items_t.get(iid) or {}
        return {int(x.get("RequiredReputationFaction") or 0)} - {0} | vrep.get(iid, set())
    pvp_vendor = {e for e, its in stock.items() if any(item_rep(i) & PVP_FACTIONS for i in its)}
    vendors, skipped = {}, {"condition": 0, "pvp vendor": 0, "raid faction": 0}
    for iid, lst in sold.items():
        if iid not in cand:
            continue
        r = cand[iid]
        for npc, maxc, cond in sorted(set(lst)):
            w = places.where(places.spawn.get(npc))
            if not w or "dungeon" in w:
                continue
            if npc in pvp_vendor:
                skipped["pvp vendor"] += 1
                continue
            if cond:
                skipped["condition"] += 1
                continue
            rf = int(r["RequiredReputationFaction"] or 0)
            if rf in RAID_FACTIONS:
                skipped["raid faction"] += 1
                continue
            s = {"kind": "vendor", "npc": npc, "price": int(r["BuyPrice"] or 0)}
            if maxc:
                s["limited"] = True
            if rf:
                s["rep"] = {"faction": factions.get(rf, str(rf)), "standing": STANDING[min(7, int(r["RequiredReputationRank"] or 0))]}
            src(iid, s)
            vendors[npc] = True
    print("vendor rows left out:", skipped, "vendors left out as battleground quartermasters:", len(pvp_vendor),
          sorted({cname[e]["Name"] for e in pvp_vendor if e in cname}))

    # dungeon drops (CMaNGOS's loot rules, dungeon_loot.csv): bosses and rare spawns, chance >= 1%
    dmap = places.dungeon_map
    counts = {}
    for r in d["creature"]:
        if int(r["map"]) in dmap:
            counts[(int(r["id"]), int(r["map"]))] = counts.get((int(r["id"]), int(r["map"])), 0) + 1
    bosses = {}
    # every creature with loot spawned in a leveling dungeon, by CMaNGOS's loot rules; all qualities (2026-12-04: dungeon_loot.csv keeps
    # green and better only, so Rhahk'Zor's Hammer, a white boss drop Tara wears, was missing); its spawn kind from that file
    spawn_kind = {}
    for r in csv.DictReader(open(RAW / "dungeon_loot.csv", encoding="utf-8")):
        if r["source"] == "creature":
            spawn_kind[int(r["id"])] = r["spawn"]
    cl, rl = {}, {}
    for r in d["creature_loot_template"]:
        cl.setdefault(int(r["entry"]), []).append(r)
    for r in d["reference_loot_template"]:
        rl.setdefault(int(r["entry"]), []).append(r)
    where_map = {}
    for r in d["creature"]:
        if int(r["map"]) in dmap:
            where_map.setdefault(int(r["id"]), int(r["map"]))
    for e, m in sorted(where_map.items()):
        cr = cname.get(e) or {}
        lid = int(cr.get("LootId") or 0)
        if not lid or e in IP.EVENT_NPCS:
            continue
        rank = cr.get("Rank", "0")
        # a rare: a rare rank (2 rare elite, 4 rare) that a pool or a spawn point can leave out (Miner Johnson); a boss: rank 3, or one
        # spawn of it in the dungeon (Edwin VanCleef is rank 2 but always there); anything else is trash, left out
        rare = rank in ("2", "4") and spawn_kind.get(e) in ("pool", "spawn point")
        if not rare and rank != "3" and counts.get((e, m), 0) != 1:
            continue
        for iid, ch in CE.loot_chances_cmangos(cl, rl, lid).items():
            if iid not in cand or ch < DROP_FLOOR:
                continue
            src(iid, {"kind": "drop", "npc": e, "chance": round(ch, 4), "basis": "classic"})
            bosses[e] = (cr.get("Name", ""), m, "rare" if rare else "boss")

    # crafts
    learn = {int(r["spell"]): int(r["learns"]) for r in csv.DictReader(open(RAW / "learn_spells.csv", encoding="utf-8"))}
    trainer = {}
    for r in csv.DictReader(open(RAW / "trainer_spells.csv", encoding="utf-8")):
        c = learn.get(int(r["spell"]))
        if c and int(r["reqskill"]):
            if c not in trainer or int(r["reqskillvalue"]) < trainer[c][1]:
                trainer[c] = (int(r["reqskill"]), int(r["reqskillvalue"]))
    pattern = {}
    for r in csv.DictReader(open(RAW / "recipe_items.csv", encoding="utf-8")):
        c = learn.get(int(r["teaches"]))
        if c:
            how = "a vendor" if r["vendor"] == "1" else "a drop" if r["drop"] == "1" else "a quest or other source"
            pattern.setdefault(c, (int(r["item"]), r["name"], int(r["required_skill"]), int(r["required_rank"]), how))
    for r in csv.DictReader(open(RAW / "craft_spells.csv", encoding="utf-8")):
        if not r["creates"]:
            continue
        iid, sp = int(r["creates"]), int(r["spell"])
        if iid not in cand:
            continue
        reag = []
        for part in filter(None, (r["reagents"] or "").split(";")):
            a, n = part.split(":")
            reag.append([int(a), (items_t.get(int(a)) or {}).get("name", ""), int(n)])
        if sp in trainer and trainer[sp][0] in SKILL:
            s = {"kind": "craft", "profession": SKILL[trainer[sp][0]], "skill": trainer[sp][1], "recipe": "trainer", "reagents": reag}
        elif sp in pattern and pattern[sp][2] in SKILL:
            p = pattern[sp]
            s = {"kind": "craft", "profession": SKILL[p[2]], "skill": p[3], "recipe": "pattern", "pattern_item": p[0],
                 "pattern_from": f"{p[1]}: {p[4]}", "reagents": reag}
        else:
            continue
        if int(cand[iid]["bonding"] or 0) == 1:
            s["maker_only"] = True
        src(iid, s)

    # world drops: fixed-stat items the leveling mobs drop (mob_loot.csv: normal-rank mobs by level)
    world = {}
    for r in csv.DictReader(open(RAW / "mob_loot.csv", encoding="utf-8")):
        iid = int(r["item"])
        if iid in cand and int(cand[iid]["Quality"]) >= 2 and int(cand[iid]["bonding"] or 0) != 1 and float(r["per_kill"]) > 0:
            lv = int(r["level"])
            lo, hi = world.get(iid, (lv, lv))
            world[iid] = (min(lo, lv), max(hi, lv))
    for iid, (lo, hi) in world.items():
        src(iid, {"kind": "world", "mob_levels": [lo, hi]})

    # Forever's own quests (the simulator's database names them as sources; no Classic record): name and zone only
    fq_cache = HERE / "cache" / "quests-forever-us.json"
    fq = json.loads(fq_cache.read_text(encoding="utf-8")) if fq_cache.exists() else {}
    forever_q = {}
    for iid, qs in db_quest.items():
        if iid not in cand:
            continue
        for q in qs:
            if q >= IP.FOREVER_QUEST:
                src(iid, {"kind": "quest", "quest": q})
                forever_q[q] = forever_q.get(q) or next(s["quest"].get("name") for s in db_items[iid]["sources"] if "quest" in s and s["quest"]["id"] == q)

    # ---------------------------------------------------------- records
    items, quests, npcs, dungeons = {}, {}, {}, {}
    stat_from = {"client": 0, "simulator": 0, "classic": 0}
    for iid, srcs in sorted(sources.items()):
        r = cand[iid]
        # quality, required level and binding: Forever's own (the client's tables, else the simulator's database), else Classic's
        # (2026-12-04: Forever made Rhahk'Zor's Hammer a level-16 blue; Classic's white had kept it out)
        sp_row, db_row = sparse.get(iid), db_items.get(iid)
        q = int(sp_row["OverallQualityID"]) if sp_row else int(db_row["quality"]) if db_row and db_row.get("quality") else int(r["Quality"])
        req = (int(sp_row["RequiredLevel"] or 0) if sp_row else int(db_row["reqLvl"]) if db_row and db_row.get("reqLvl") is not None
               else int(r["RequiredLevel"] or 0))
        bond = int(sp_row["Bonding"] or 0) if sp_row else int(r["bonding"] or 0)
        if req > 60 or q > 5 or q < 1:
            continue
        if q == 1 and not any(s["kind"] in ("vendor", "drop") for s in srcs):
            continue
        if q == 1:   # a white item: from a vendor or a boss (Rhahk'Zor's Hammer) only
            srcs = [s for s in srcs if s["kind"] in ("vendor", "drop")]
        cs = client_stats(iid)
        unc = set()
        classic_flag = False
        if cs:
            st, dps, speed = cs
            stat_from["client"] += 1
            # the client's effect tables list about 7,500 items (Verigan's Fist's chance on hit is not among them, while Wowhead's
            # Forever tooltip shows it): Classic's spells of the item join them; a Classic equip spell that is a plain stat is a stat
            # line in Forever's tables already
            classic_fx = [(int(r[f"spelltrigger_{k}"] or 0), int(r[f"spellid_{k}"] or 0)) for k in range(1, 6) if int(r[f"spellid_{k}"] or 0)]
            for trig, sid in fx.get(iid, []) + classic_fx:
                if trig == 1 and spells.as_stats(sid) is not None and sid < 1000000:
                    continue   # a Classic stat spell the client still lists: its stat is already a stat line
                if trig == 1 and sid >= 1000000:
                    continue   # Forever's own passive behind a rating line (Rune of the Guard Captain: hit rating + 1318000)
                unc.add(spells.kind(trig, sid))
            if int(sparse[iid].get("ItemSet") or 0):
                unc.add("set")
        elif iid in db_items:
            st, dps, speed = db_stats(db_items[iid])
            stat_from["simulator"] += 1
            _, _, _, unc = classic_stats(r, spells)
            unc = {u for u in unc}
            if int(r["itemset"] or 0):
                unc.add("set")
        else:
            st, dps, speed, unc = classic_stats(r, spells)
            stat_from["classic"] += 1
            classic_flag = True
            if int(r["itemset"] or 0):
                unc.add("set")
        inv = int(r["InventoryType"])
        if q >= 2 and not st and dps is None and not unc:
            continue
        x = {"name": (sparse.get(iid) or {}).get("Display_lang") or r["name"], "quality": q, "equip": INVTYPE[inv],
             "class_id": int(r["class"]), "subclass_id": int(r["subclass"]),
             "level": req, "bind": BIND.get(bond, "none")}
        m = int(r["AllowableClass"])
        if m not in (-1, 0) and (m & 0x7FF) != 0x7FF:
            x["classes"] = [c for c, b in CLASS_BIT.items() if m & b]
        race = int(r["AllowableRace"])
        if race not in (-1, 0) and (race & 0xFF) != 0xFF:
            if race & ALLIANCE and not race & HORDE:
                x["side"] = "alliance"
            elif race & HORDE and not race & ALLIANCE:
                x["side"] = "horde"
        if int(r["maxcount"] or 0) == 1:
            x["unique"] = True
        x["stats"] = {k: v for k, v in sorted(st.items()) if v}
        if dps is not None:
            x["dps"] = round(dps, 1)
            x["speed"] = round(speed, 2)
        if unc:
            x["uncounted"] = sorted(unc)
        if classic_flag:
            x["classic_stats"] = True
        x["sources"] = srcs
        items[str(iid)] = x

    used_q = {s["quest"] for it in items.values() for s in it["sources"] if s["kind"] == "quest"}
    excl = {}
    for q, r in qt.items():
        g = int(r["ExclusiveGroup"] or 0)
        if g > 0:
            excl.setdefault(g, []).append(q)
    nxt = {}
    for q, r in qt.items():
        n = int(r["NextQuestInChain"] or 0)
        if n:
            nxt.setdefault(n, q)

    def prev_of(q):
        r = qt.get(q)
        p = int(r["PrevQuestId"] or 0) if r else 0
        if p > 0:
            return p
        return nxt.get(q)

    dq = {int(r["quest"]): int(r["map"]) for r in csv.DictReader(open(RAW / "dungeon_quests.csv", encoding="utf-8"))}
    for q in sorted(used_q):
        if q >= IP.FOREVER_QUEST:
            f = fq.get(str(q)) or {}
            rec = {"name": forever_q.get(q) or f.get("title") or str(q), "level_unknown": True, "kind": "normal", "checked": "forever"}
            if f.get("area"):
                rec["giver"] = {"type": "unknown", "zone": f["area"]}
                if f["area"] in places.map_id:
                    rec["giver"]["map"] = places.map_id[f["area"]]
            if (f.get("faction") or "").lower() in ("alliance", "horde"):
                rec["side"] = f["faction"].lower()
            quests[str(q)] = rec
            continue
        r = qt[q]
        rec = {"name": r["Title"]}
        lvl = int(r["QuestLevel"] or 0)
        if lvl > 0:
            rec["level"] = lvl
        else:
            rec["level_unknown"] = True
        rec["min_level"] = int(r["MinLevel"] or 0)
        races = int(r["RequiredRaces"] or 0)
        if races and races & 0xFF != 0xFF:
            if races & ALLIANCE and not races & HORDE:
                rec["side"] = "alliance"
            elif races & HORDE and not races & ALLIANCE:
                rec["side"] = "horde"
            if races & 0xFF not in (ALLIANCE, HORDE):
                rec["races"] = [n for b, n in RACES.items() if races & b]
        rc = int(r["RequiredClasses"] or 0)
        if rc:
            rec["classes"] = [c for c, b in CLASS_BIT.items() if rc & b]
        sk = int(r["RequiredSkill"] or 0)
        if sk in SKILL:
            rec["profession"] = {"name": SKILL[sk], "skill": int(r["RequiredSkillValue"] or 0)}
        t, sf = int(r["Type"] or 0), int(r["SpecialFlags"] or 0)
        rec["kind"] = ("repeatable" if sf & 1 else "dungeon" if t == 81 else "group" if t == 1 or int(r["SuggestedPlayers"] or 0) > 1 else "normal")
        if t == 84:
            rec["escort"] = True
        zone = places.zone_name(int(r["ZoneOrSort"])) if int(r["ZoneOrSort"] or 0) > 0 else None
        giver = None
        for kind, gid in starters.get(q, []):
            if kind == "npc":
                w = places.where(places.spawn.get(gid), zone)
                if w:
                    giver = dict({"type": "npc", "id": gid, "name": cname[gid]["Name"] if gid in cname else ""}, **w)
                    break
            elif kind == "object":
                w = places.where(places.gspawn.get(gid), zone)
                if w:
                    giver = dict({"type": "object", "id": gid, "name": gname.get(gid, "")}, **w)
                    break
            else:
                giver = {"type": "item", "id": gid, "name": items_t[gid]["name"]}
                best = None
                for row in csv.DictReader(open(RAW / "quest_item_sources.csv", encoding="utf-8")):
                    if int(row["item"]) == gid and row["kind"] == "c" and (best is None or float(row["chance"]) > best[1]):
                        best = (int(row["id"]), float(row["chance"]))
                if best:
                    w = places.where(places.spawn.get(best[0]), zone)
                    if w:
                        giver.update(w)
                break
        if giver is None and starters.get(q):
            kind, gid = starters[q][0]
            giver = {"type": kind, "id": gid, "name": (cname.get(gid) or {}).get("Name", "") if kind == "npc" else gname.get(gid, "")}
            if zone:
                giver["zone"] = zone
        if giver:
            rec["giver"] = giver
        if q in dq and dq[q] in dmap:
            rec["dungeon"] = slug(dmap[dq[q]])
        elif giver and giver.get("dungeon"):
            rec["dungeon"] = giver["dungeon"]
        chain, p, seen = [], prev_of(q), {q}
        while p and p not in seen and len(chain) < 25:
            chain.append(p)
            seen.add(p)
            p = prev_of(p)
        if chain:
            rec["chain"] = list(reversed(chain))
        g = int(r["ExclusiveGroup"] or 0)
        if g > 0 and len(excl.get(g, [])) > 1:
            rec["either"] = sorted(excl[g])
        rew, cho = keep_q[q]
        if rew:
            rec["rewards"] = rew
        if cho:
            rec["choices"] = cho
        if any(q in db_quest.get(i, ()) for i in rew + cho):
            rec["checked"] = "forever"
        quests[str(q)] = rec

    used_npc = {s["npc"] for it in items.values() for s in it["sources"] if s["kind"] in ("drop", "vendor")}
    for e in sorted(used_npc):
        cr = cname.get(e, {})
        if e in bosses:
            name, m, rank = bosses[e]
            npcs[str(e)] = {"name": name, "level": int(cr.get("MaxLevel") or 0), "rank": rank, "dungeon": slug(dmap[m])}
        else:
            w = places.where(places.spawn.get(e)) or {}
            rec = {"name": cr.get("Name", ""), "rank": "vendor"}
            if cr.get("SubName"):
                rec["title"] = cr["SubName"]
            rec.update({k: w[k] for k in ("zone", "map", "x", "y") if k in w})
            ft = ftpl.get(int(cr.get("Faction") or 0))
            if ft:
                en, fr = int(ft["EnemyGroup"]), int(ft["FriendGroup"]) | int(ft["FactionGroup"])
                if (en & 4 or fr & 2) and not (en & 2 or fr & 4):
                    rec["side"] = "alliance"
                elif (en & 2 or fr & 4) and not (en & 4 or fr & 2):
                    rec["side"] = "horde"
            npcs[str(e)] = rec
    for m, name in sorted(dmap.items(), key=lambda kv: kv[1]):
        z = next(zz for zz, v in IP.DUNGEONS.items() if v[0] == name)
        _, lo, hi, side = IP.DUNGEONS[z]
        rec = {"name": name, "min": lo, "max": hi}
        if side:
            rec["side"] = side
        ent = ENTRANCE.get(name)
        if ent:
            rec["zone"] = ent
            if ent in places.map_id:
                rec["map"] = places.map_id[ent]
        dungeons[slug(name)] = rec
    return items, quests, npcs, dungeons, stat_from


# ------------------------------------------------------------------ check vectors
def item_vals(x):
    """An item record's stats in the values' keys, with weapon damage routed to the main hand (a paladin has no off-hand weapon)."""
    st = dict(x["stats"])
    if "dps" in x:
        st["mh_weapon_dps"] = x["dps"]
    return st


def vectors(items, quest_levels, cls="paladin", entry_id="leveling-retribution"):
    vals_file = json.loads((HERE / "addon" / "forever-gear-values.json").read_text(encoding="utf-8"))
    entry = next(e for e in vals_file["classes"][cls]["leveling"] if e["build"] == entry_id)
    out = []

    def avail(v):
        """The level an item comes within reach: its required level, else its quest's level or its boss's, else its mobs' lowest."""
        if v["level"]:
            return v["level"]
        lv = []
        for s in v["sources"]:
            if s["kind"] == "quest" and (quest_levels.get(str(s["quest"])) or {}).get("level"):
                lv.append(quest_levels[str(s["quest"])]["level"])
            elif s["kind"] == "world":
                lv.append(s["mob_levels"][0])
        return min(lv) if lv else 0

    def by(pred, level, unc=False):
        c = [(k, v) for k, v in items.items() if level - 8 <= avail(v) <= level and pred(v) and bool(v.get("uncounted")) == unc
             and v["quality"] >= 2 and not v.get("classes")]
        return sorted(c, key=lambda kv: (-avail(kv[1]), int(kv[0])))

    def one(name, level, equipped, new, hit_cur=0.0, slot_note=None):
        e20 = entry["levels"]["20"]
        ut = e20["gear"][0][e20["unit"] + "_total"] + 15
        spk, vals = AV.lev_at(entry, level, ut)
        caps = AV.caps_for("leveling", vals, False, hit_cur=hit_cur)
        old = {}
        for _, iid in equipped:
            for k, v in item_vals(items[str(iid)]).items():
                old[k] = old.get(k, 0.0) + v
        dlt = AV.delta(vals, old, item_vals(items[str(new)]), caps)
        v = {"name": name, "class": cls, "entry": entry_id, "mode": "leveling", "level": level, "unit": e20["unit"], "unit_total": ut,
             "current_hit_pct": hit_cur, "equipped": [{"slot": s, "item": int(i)} for s, i in equipped], "new": {"item": int(new)},
             "expected": {"seconds_per_kill": round(spk, 6), "gain_seconds": round(dlt, 6), "pct_faster": round(100 * dlt / spk, 6)},
             "tolerance": AV.TOLERANCE}
        if slot_note:
            v["note"] = slot_note
        out.append(v)

    chest = by(lambda v: v["equip"] in ("INVTYPE_CHEST", "INVTYPE_ROBE") and v["subclass_id"] == 3 and any(s["kind"] == "quest" for s in v["sources"]), 23)
    if len(chest) >= 2:
        one(f"paladin retribution, level 23: {chest[0][1]['name']} over {chest[1][1]['name']}", 23, [(5, chest[1][0])], chest[0][0])
    ring = by(lambda v: v["equip"] == "INVTYPE_FINGER" and any(k in v["stats"] for k in ("strength", "agility", "attack_power")), 25)
    if ring:
        one(f"paladin retribution, level 25: {ring[0][1]['name']} into an empty ring slot", 25, [], ring[0][0])
    two = by(lambda v: v["equip"] == "INVTYPE_2HWEAPON" and "dps" in v, 24)
    if len(two) >= 2:
        one(f"paladin retribution, level 24: {two[0][1]['name']} over {two[1][1]['name']}", 24, [(16, two[1][0])], two[0][0])
    hit = by(lambda v: v["stats"].get("hit_rating") and v["equip"] not in ("INVTYPE_2HWEAPON", "INVTYPE_WEAPON"), 60)
    if hit:
        k, h = hit[0]
        lv = 60
        same = by(lambda v: v["equip"] == h["equip"] and not v["stats"].get("hit_rating"), lv)
        eq = [(None, same[0][0])] if same else []
        one(f"paladin retribution, level {lv}: {h['name']} with hit, 4% hit worn (one point below the 5% cap)", lv,
            [(AV_SLOT.get(h["equip"], 0), i) for _, i in eq], k, hit_cur=4.0)
    plate = by(lambda v: v["subclass_id"] == 4 and v["class_id"] == 4 and v["equip"] == "INVTYPE_HAND", 45)
    if len(plate) >= 2:
        one(f"paladin retribution, level 45: {plate[0][1]['name']} over {plate[1][1]['name']}", 45, [(10, plate[1][0])], plate[0][0])
    unc = by(lambda v: "proc" in v.get("uncounted", []) and v["equip"] == "INVTYPE_2HWEAPON" and "dps" in v, 30, unc=True)
    two30 = by(lambda v: v["equip"] == "INVTYPE_2HWEAPON" and "dps" in v, 30)
    if unc and two30:
        k, u = unc[0]
        old = next((kv for kv in two30 if kv[0] != k), None)
        if old:
            one(f"paladin retribution, level 30: {u['name']} (its chance-on-hit effect is not counted) over {old[1]['name']}", 30,
                [(16, old[0])], k, slot_note="uncounted: the proc is left out of the score, as the tooltip says")
    neck = by(lambda v: v["equip"] == "INVTYPE_NECK" and v["stats"].get("strength"), 40)
    if len(neck) >= 2:
        one(f"paladin retribution, level 40: {neck[0][1]['name']} over {neck[1][1]['name']}", 40, [(2, neck[1][0])], neck[0][0])
    trink = by(lambda v: v["equip"] == "INVTYPE_TRINKET" and v["stats"], 40)
    if trink:
        one(f"paladin retribution, level 40: {trink[0][1]['name']} into an empty trinket slot", 40, [], trink[0][0])
    return out


AV_SLOT = {"INVTYPE_HEAD": 1, "INVTYPE_NECK": 2, "INVTYPE_SHOULDER": 3, "INVTYPE_CHEST": 5, "INVTYPE_ROBE": 5, "INVTYPE_WAIST": 6,
           "INVTYPE_LEGS": 7, "INVTYPE_FEET": 8, "INVTYPE_WRIST": 9, "INVTYPE_HAND": 10, "INVTYPE_FINGER": 11, "INVTYPE_TRINKET": 13,
           "INVTYPE_CLOAK": 15, "INVTYPE_2HWEAPON": 16, "INVTYPE_WEAPON": 16, "INVTYPE_SHIELD": 17}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*", default=["paladin"])
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    for c in a.classes:
        if c not in EQUIP:
            sys.exit(f"{c}: no equip rule yet (EQUIP)")
    items, quests, npcs, dungeons, stat_from = build(a.classes)
    vec = vectors(items, quests) if "paladin" in a.classes else []
    note = (f"Items every class in 'classes' can equip at required level 1-60, both factions, with a quest, vendor, dungeon boss or rare, "
            f"craft or world-drop source. Stats in forever-gear-values.json's keys and units (rating points; spell lines split as the "
            f"tooltip shows them; armor is the whole armor; weapon damage in dps). Stats from the WoW: Forever client's item tables "
            f"(ItemSparse {USED_BUILDS.get('ItemSparse', ITEM_BUILD)}: {stat_from['client']} items), else the wowsims/forever simulator's "
            f"item database ({stat_from['simulator']}), else Classic's item table and its equip spells read as stats "
            f"({stat_from['classic']} items, marked classic_stats). An npc's 'side' (extra field) is read from its faction template; "
            f"'title' is its subtitle. Drop chances are Classic's (basis classic); trash drops under 1%, dungeon chests and summoned bosses "
            f"are left out, as are random-suffix items, grey items, white items no vendor or boss gives, PvP and raid rewards, the battleground "
            f"quartermasters' stock, vendor rows with a condition (an event, a quest done, a standing through the condition table) and "
            f"raid factions' wares; a standing on the item itself is kept as the vendor source's rep. Version 1 holds Classic's items and "
            f"quests only: WoW: Forever's own items (ids 100000 and up) and quests (90000 and up) are not in it yet. Nothing "
            f"from the RestedXP guides, the user's auction history or characters, or Wowhead's live counts.")
    o = {"version": VERSION, "made": datetime.date.today().isoformat(), "client_build": data_build.BUILD, "sample": False, "note": note,
         "credits": CREDITS, "classes": a.classes, "items": items, "quests": quests, "npcs": npcs, "dungeons": dungeons, "vectors": vec}
    import collections
    print(f"items {len(items)}, quests {len(quests)}, npcs {len(npcs)}, dungeons {len(dungeons)}, vectors {len(vec)}; stats {stat_from}")
    print("sources", collections.Counter(s["kind"] for it in items.values() for s in it["sources"]))
    txt = json.dumps(o, indent=1, ensure_ascii=False) + "\n"
    print(f"{len(txt.encode('utf-8')) / 1e6:.2f} MB as indented JSON, {len(json.dumps(o, separators=(',', ':'), ensure_ascii=False)) / 1e6:.2f} MB compact")
    for v in vec:
        print(f"  {v['name']}: {v['expected']['pct_faster']:.3f}%")
    if a.write:
        OUT.write_text(txt, encoding="utf-8", newline="\n")
        print("wrote", OUT)


if __name__ == "__main__":
    main()
