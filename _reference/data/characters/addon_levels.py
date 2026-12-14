"""GearCheck's Leveling tab data: every item a class can equip while leveling, with its stats and where it comes from (2026-12-04, the
user, relayed by the Delegator: "add a leveling tab as well that shows your current best upgrade for when you're leveling and where it
comes from"; the Addons session's wish list F:/wow-addons/docs/gearcheck-leveling-data.md, "Settled with the WoW session").

    python _reference/data/characters/addon_levels.py [classes] [--write]      # paladin first (the default)

Writes characters/addon/forever-gear-leveling-<class>.json (version 1, one class per file): items (stats in forever-gear-values.json's keys, weapon dps and speed,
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
Data 1.2 (2026-12-05, the Delegator after Tara's first in-game screenshot; fields settled with the Addons session, "version" stays 1):
a world event's quests and npcs carry "event" (CMaNGOS's game_event tables), a quest "needs" (a standing, a rare catch, a repeatable's
or an event's hand-in items), a quest with no level a level_estimate, an outdoor npc of Classic's its Classic rank (rank_basis), and a
quest that needs a raid faction's standing is a raid reward.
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
FOREVER = True   # version 1.1 (2026-12-04): WoW: Forever's own items (ids 100000 and up) from the simulator's database; --no-forever leaves them out
ITEM_BUILD = "1.60.1.71091"   # the newest ItemSparse on disk (the client of the pages is data_build.BUILD)
VERSION = 1

TABLES = {"item_template", "quest_template", "creature_template", "creature", "gameobject", "gameobject_template", "creature_questrelation",
          "gameobject_questrelation", "npc_vendor", "npc_vendor_template", "spell_template", "npc_trainer", "npc_trainer_template",
          "creature_loot_template", "reference_loot_template", "gameobject_loot_template", "item_loot_template", "conditions", "skinning_loot_template",
          "game_event", "game_event_creature", "game_event_gameobject", "game_event_quest", "creature_involvedrelation",
          "gameobject_involvedrelation", "fishing_loot_template"}

CLASS_BIT = {"warrior": 1, "paladin": 2, "hunter": 4, "rogue": 8, "priest": 16, "shaman": 64, "mage": 128, "warlock": 256, "druid": 1024}
# what a class may equip (Classic's proficiencies): armor subclasses (0 misc: necks, rings, trinkets, held items; 6 shield; 7 libram, 8 idol,
# 9 totem), weapon subclasses, and whether it uses the ranged slot's bows, guns, crossbows, thrown or wands
# "ranged": the ranged-slot weapon subclasses (2 bow, 3 gun, 16 thrown, 18 crossbow, 19 wand); armor 7 libram, 8 idol, 9 totem are relics
EQUIP = {"paladin": {"armor": {0, 1, 2, 3, 4, 6, 7}, "weapon": {0, 1, 4, 5, 6, 7, 8}, "ranged": set()},
         "mage": {"armor": {0, 1}, "weapon": {7, 10, 15}, "ranged": {19}},
         "priest": {"armor": {0, 1}, "weapon": {4, 10, 15}, "ranged": {19}},       # one-hand maces, staves, daggers, wands
         "warlock": {"armor": {0, 1}, "weapon": {7, 10, 15}, "ranged": {19}},      # one-hand swords, staves, daggers, wands
         # Classic's weapon skills; Forever gives the shaman no Dual Wield (no talent or spell of that name), the hunter, rogue and
         # warrior dual wield; idols, totems and shields as Classic
         "druid": {"armor": {0, 1, 2, 8}, "weapon": {4, 5, 10, 13, 15}, "ranged": set()},
         "shaman": {"armor": {0, 1, 2, 3, 6, 9}, "weapon": {0, 1, 4, 5, 10, 13, 15}, "ranged": set()},
         "hunter": {"armor": {0, 1, 2, 3}, "weapon": {0, 1, 6, 7, 8, 10, 13, 15}, "ranged": {2, 3, 16, 18}, "dual": True},
         "rogue": {"armor": {0, 1, 2}, "weapon": {4, 7, 13, 15}, "ranged": {2, 3, 16, 18}, "dual": True},
         "warrior": {"armor": {0, 1, 2, 3, 4, 6}, "weapon": {0, 1, 4, 5, 6, 7, 8, 10, 13, 15}, "ranged": {2, 3, 16, 18}, "dual": True}}
RANGED_INV = (15, 25, 26)
# armor a class learns from its trainer, not at level 1: the client's SkillLineAbility gives Mail (8737) to warriors, paladins,
# hunters and shamans and Plate Mail (750) to warriors and paladins with no level; Classic's trainers teach the hunter's and the
# shaman's Mail and the Plate Mail at 40 (basis classic). An item of that armor class is worn from that level, whatever its own.
LEARNED_AT = {c: [dict(x, basis="classic") for x in v] for c, v in {
    "hunter": [{"class_id": 4, "subclass_id": 3, "name": "Mail", "level": 40}],
    "shaman": [{"class_id": 4, "subclass_id": 3, "name": "Mail", "level": 40}],
    "paladin": [{"class_id": 4, "subclass_id": 4, "name": "Plate Mail", "level": 40}],
    "warrior": [{"class_id": 4, "subclass_id": 4, "name": "Plate Mail", "level": 40}]}.items()}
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



# (2026-12-14, the user through the Delegator: "It's said they are sold for gold but they all cost a different currency", then "Show the
# amount of reals needed for those items") a vendor row whose Wowhead Forever listing is not gold (raidsim/vendor-costs.json: Pix Xizzix's
# Tarnished Undermine Reals, Dala Fairmaw's Deadwood Tribal Beads, Jang's coins and fish) carries `cost` {kind currency|item, id, currency,
# amount} and no copper `price` (the client's BuyPrice is no price there: no price is better than a wrong one); a vendor that sells
# nothing for gold loses the price on every item, with `cost_unread` where the item is not on its read list
VENDOR_COSTS = json.load(open(HERE.parent / "raidsim" / "vendor-costs.json", encoding="utf-8"))["vendors"]
VENDOR_COST_COUNT = {"cost": 0, "unread": 0}


def vendor_cost(s, iid):
    v = VENDOR_COSTS.get(str(s.get("npc")))
    if not v:
        return s
    costs = v["items"].get(str(iid))
    if costs or v.get("all_rows_not_gold"):
        s.pop("price", None)
        if costs:
            s["cost"] = costs[0]
            if len(costs) > 1:
                s["cost_options"] = costs
            VENDOR_COST_COUNT["cost"] += 1
        else:
            s["cost_unread"] = True
            VENDOR_COST_COUNT["unread"] += 1
    return s

def guide_items():
    """(2026-12-14, E-lite, the Delegator's yes) every item the gear guide export names (characters/addon/forever-gear-guide.json: any
    list, first choices and alternatives): such an item keeps its boss or rare drop whatever DROP_FLOOR says."""
    f = HERE / "addon" / "forever-gear-guide.json"
    if not f.exists():
        return set()
    out = set()
    for specs in json.load(open(f, encoding="utf-8")).get("lists", {}).values():
        for blk in specs.values():
            for L in blk.values():
                for rec in ((L or {}).get("slots") or {}).values() if isinstance(L, dict) else ():
                    for k in ("items", "second", "third", "fallback", "second_no_auction"):
                        v = rec.get(k)
                        out.update(v if k == "items" else (v or {}).get("items") or [])
    return out

HORDE_REMOVED = {}


def horde_removal(items, quests, npcs):
    """(2026-12-14, E-lite, the Delegator: "Alliance only is the user's rule, and a Horde quest in GearCheck's Everything view is a visible
    error"; the rule of deep-runs/r1211/levels-horde-removal-1211.md) every Horde way goes: a quest source whose quest has side "horde",
    a vendor row whose npc has side "horde". An item left with no way leaves; then the Horde quest records, and the Horde npc records no
    remaining source, quest giver or chain names. Drops, world drops and crafts carry no side and stay; so do the dungeons. In place."""
    hq = {k for k, q in quests.items() if q.get("side") == "horde"}
    hn = {k for k, n in npcs.items() if n.get("side") == "horde"}
    st = {"ways": 0, "items_left": [], "items_lost_a_way": 0}
    for iid in list(items):
        it = items[iid]
        ss = it.get("sources") or []
        keep = [x for x in ss if not ((x.get("kind") == "quest" and str(x.get("quest")) in hq)
                                      or (x.get("kind") == "vendor" and str(x.get("npc")) in hn))]
        if len(keep) == len(ss):
            continue
        st["ways"] += len(ss) - len(keep)
        if keep:
            it["sources"] = keep
            st["items_lost_a_way"] += 1
        else:
            st["items_left"].append((iid, it.get("name")))
            del items[iid]
    for k in hq:
        del quests[k]
    used = set()
    for it in items.values():
        for x in it.get("sources") or []:
            if x.get("npc") is not None:
                used.add(str(x["npc"]))
    for q in quests.values():
        g = q.get("giver") or {}
        if g.get("type") == "npc" and g.get("id") is not None:
            used.add(str(g["id"]))
    gone_npcs = [k for k in hn if k not in used]
    for k in gone_npcs:
        del npcs[k]
    st.update(quests=len(hq), npcs=len(gone_npcs), npcs_kept=len(hn) - len(gone_npcs))
    HORDE_REMOVED.clear()
    HORDE_REMOVED.update(st)
    return st


def horde_check(items, quests, npcs, vec):
    """Fatal: no Horde quest, no vendor row of a Horde npc, no record naming an item or quest that left."""
    bad = [f"quest {k}" for k, q in quests.items() if q.get("side") == "horde"]
    bad += [f"item {iid}: vendor {x.get('npc')}" for iid, it in items.items() for x in it.get("sources") or []
            if x.get("kind") == "vendor" and (npcs.get(str(x.get("npc"))) or {}).get("side") == "horde"]
    bad += [f"item {iid}: quest {x.get('quest')} not in quests" for iid, it in items.items() for x in it.get("sources") or []
            if x.get("kind") == "quest" and str(x.get("quest")) not in quests]
    left = {str(i) for i, _ in HORDE_REMOVED.get("items_left", [])}
    for v in vec:
        named = [str(e.get("item")) for e in v.get("equipped") or []] + [str((v.get("new") or {}).get("item"))]
        bad += [f"vector {v.get('name')!r}: removed item {x}" for x in named if x in left]
    for k, q in quests.items():
        bad += [f"quest {k} choices: removed item {c}" for c in (q.get("choices") or []) + (q.get("rewards") or [])
                if str(c) in left]
    if bad:
        sys.exit(f"FATAL (Horde removal): {len(bad)}: " + "; ".join(bad[:15]))

PVP_FACTIONS = {729, 730, 889, 890, 509, 510}   # Frostwolf Clan, Stormpike Guard, Warsong Outriders, Silverwing Sentinels, League of Arathor, The Defilers
BG_ZONES = {2597, 3277, 3358}   # Alterac Valley, Warsong Gulch, Arathi Basin: their quests reward battleground standing (Stormpike Insignia)
RAID_FACTIONS = {270, 910}
RAID_ITEMS = set()
RAID_WHY = {}   # what made a quest or craft a raid reward (printed with --why)   # filled by build(): the loot of every raid creature
# world events (data 1.2, 2026-12-05; Tara's first in-game screenshot: the fishing contest's Lucky Fishing Hat read "Sure thing"):
# CMaNGOS's game_event tables link quests, creature and object spawns to events. A quest is an event's when game_event_quest names it,
# when every giver, or every npc or object it is handed in to, spawns only during events, or when its earlier part is an event's. An
# npc is an event's when every spawn of it is. Day and night, the hourly bells and the daytime windows are no events (cosmetic). Names
# read after "only during" (the Addons session's field, GearCheck 0.6.0).
EVENT_COSMETIC = {27, 400, 401, 1024}
EVENT_WORDS = [({1}, "the Midsummer Fire Festival"), ({2, 21}, "the Feast of Winter Veil"), ({4, 5, 23, 26, 28, 37}, "the Darkmoon Faire"),
               ({6}, "New Year's Eve"), ({7}, "the Lunar Festival"), ({8}, "Love is in the Air"), ({9}, "Noblegarden"),
               ({10}, "Children's Week"), ({11, 13, 38, 39}, "an Elemental Invasion"), ({12, 24, 25}, "Hallow's End"),
               ({14, 15, 34}, "the Stranglethorn Fishing Extravaganza"), ({16}, "the Gurubashi Arena Booty Run"),
               ({17} | set(range(89, 100)), "the Scourge Invasion"), ({18, 19, 20}, "a battleground's Call to Arms weekend"),
               ({22} | set(range(120, 136)), "the Ahn'Qiraj War Effort"), ({29, 30, 31, 32}, "the Edge of Madness"),
               ({33}, "the Harvest Festival"), ({35}, "the winter fishing season"), ({36}, "the summer fishing season"),
               ({85}, "the Spirit of Competition"), ({100}, "the Before the Storm event")]
EVENT_NPC = {}   # npc id -> event words, filled by build()
EVENT_QUEST = {}   # quest id -> event words
EVENT_WHY = {}   # quest id -> why (game_event_quest, giver, hand-in, earlier part)
RANK_WORD = {"0": "normal", "1": "elite", "2": "rare", "3": "boss", "4": "rare"}   # Classic's creature_template.Rank; 2 is a rare elite
REP_STANDING = [(42000, "Exalted"), (21000, "Revered"), (9000, "Honored"), (3000, "Friendly"), (0, "Neutral")]


def event_words(ids):
    ws = [w for ids_, w in EVENT_WORDS if ids & ids_]
    ws += [f"event {i}" for i in sorted(ids) if not any(i in ids_ for ids_, _ in EVENT_WORDS)]
    return " or ".join(dict.fromkeys(ws))


RAID_MAPS = {249, 309, 409, 469, 509, 531, 533}   # Onyxia's Lair, Zul'Gurub, Molten Core, Blackwing Lair, Ahn'Qiraj 20 and 40, Naxxramas   # Zandalar Tribe (Zul'Gurub), Brood of Nozdormu (Ahn'Qiraj)

CREDITS = (
    "GearCheck Leveling data (forever-gear-leveling-<class>.json), made by the wow-forever knowledge base.\n"
    "Quests, quest givers and positions, vendors, dungeon loot and drop chances, crafts and recipes, and the stats of items the WoW: Forever "
    "client tables lack come from the CMaNGOS classic-db world database (https://github.com/cmangos/classic-db, commit " + DUMP_COMMIT + "), "
    "Copyright (C) the CMaNGOS project, licensed under the GNU General Public License version 3. This data file is a work derived from it "
    "and is distributed under the same licence: GNU GPL v3 (https://www.gnu.org/licenses/gpl-3.0.html). You may copy, change and share it "
    "under that licence's terms; it comes with no warranty.\n"
    "Item stats: the WoW: Forever client's item tables (via wago.tools) read by the wowsims/forever simulator's rules, and the simulator's "
    "item database (https://github.com/wowsims/forever, MIT licence), which also names the sources of WoW: Forever's own items; their "
    "crafts' reagents and their zones' dungeons come from the client's spell and map tables. Map positions use World of Warcraft Classic's "
    "map bounds.\n"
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


_FX_AURAS = {}
# a Forever spell's plain stat aura and the stat key it matches on the item's own lines (2026-12-04, the Delegator's check: Forever's
# own equip spells had all been read as rating lines, and Jewel of the Guard Captain's spell power, the Seals' mana and resistances, Rune
# of the Guard Captain's attack power and their "tripled in Forest and Grassland areas" twins were neither counted nor marked)
STAT_AURA = {99: "attack_power", 124: "attack_power", 13: "spell_power", 135: "spell_power", 85: "mp5", 189: None}


def forever_fx_kind(trig, sid, st, spells):
    """None when the effect is already a stat line, else the uncounted kind. A Forever spell (id 1,000,000 and up) is read from the
    client's SpellEffect: rating auras are the item's rating lines; attack power, spell power and mana regeneration count only when the
    item's lines hold that much; anything else is an effect the stats leave out (aura 42, a proc trigger, is "proc")."""
    if sid < 1000000:
        if trig == 1 and spells.as_stats(sid) is not None:
            return None
        return spells.kind(trig, sid)
    if not _FX_AURAS:
        for r in wago("SpellEffect"):
            s = int(r["SpellID"] or 0)
            if s >= 1000000:
                _FX_AURAS.setdefault(s, []).append((int(r["Effect"] or 0), int(r["EffectAura"] or 0), float(r["EffectBasePointsF"] or 0)))
    if trig != 1:
        return spells.kind(trig, sid)
    auras = [(a, b) for e, a, b in _FX_AURAS.get(sid, []) if e == 6]
    if not auras:
        return "equip"
    if any(a == 42 for a, _ in auras):
        return "proc"
    for a, b in auras:
        if a not in STAT_AURA:
            return "equip"
        key = STAT_AURA[a]
        if key and st.get(key, 0) + 0.5 < b:
            return "equip"
    return None


def effect_marks(effects, st, spells):
    """The uncounted kinds of an item's effects. Two equip spells of one name are a base effect and its area twin ("tripled in Forest
    and Grassland areas": Jewel of the Guard Captain, the Seals), so the pair adds "conditional"."""
    out = set()
    names = {}
    for trig, sid in effects:
        k = forever_fx_kind(trig, sid, st, spells)
        if k:
            out.add(k)
        if trig == 1 and sid >= 1000000:
            names.setdefault(spell_name(sid), []).append(sid)
    if any(len(v) > 1 for n, v in names.items() if n):
        out.add("conditional")
    return out


_SPELL_NAMES = {}


def spell_name(sid):
    if not _SPELL_NAMES:
        _SPELL_NAMES.update({int(r["ID"]): r["Name_lang"] for r in wago("SpellName") if r.get("ID")})
    return _SPELL_NAMES.get(sid, "")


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
    if inv not in INVTYPE:
        return False
    if inv in RANGED_INV:   # the ranged slot: only the class's own ranged weapons (a paladin has none, a mage wands)
        return int(r["class"]) == 2 and int(r["subclass"]) in eq.get("ranged", set()) and (
            int(r["AllowableClass"]) in (-1, 0) or (int(r["AllowableClass"]) & 0x7FF) == 0x7FF or bool(int(r["AllowableClass"]) & CLASS_BIT[cls]))
    if c == 4 and sc not in eq["armor"]:
        return False
    if c == 2 and sc not in eq["weapon"]:
        return False
    if inv == 22 and not eq.get("dual"):   # an off-hand weapon: only a class that dual wields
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

    # what only a raid gives (2026-12-04, the mage build: Onyxia Tooth Pendant, a reward for Onyxia's head, and the Onyxia Scale crafts
    # had come in): the loot of every creature spawned in a raid, and those creatures. A quest that asks for that loot or that kill, and a
    # craft that needs it as a reagent or as its pattern, is a raid reward
    # only what no creature outside a raid drops (cloth, trade goods and potions drop in raids and everywhere else)
    spawn_maps = {}
    for r in d["creature"]:
        spawn_maps.setdefault(int(r["id"]), set()).add(int(r["map"]))
    raid_npc = {e for e, ms in spawn_maps.items() if ms <= RAID_MAPS}
    cl, rl = {}, {}
    for r in d["creature_loot_template"]:
        cl.setdefault(int(r["entry"]), []).append(r)
    for r in d["reference_loot_template"]:
        rl.setdefault(int(r["entry"]), []).append(r)
    in_raid, elsewhere, seen_lid = set(), set(), {}
    sl = {}
    for r in d["skinning_loot_template"]:
        sl.setdefault(int(r["entry"]), []).append(r)
    for e, ms in spawn_maps.items():   # skinning: Onyxia's scales, the Zul'Gurub tigers' and bats' leather
        sid = int((cname.get(e) or {}).get("SkinningLootId") or 0)
        if sid and sid in sl:
            got = set(CE.loot_chances_cmangos(sl, rl, sid))
            (in_raid if e in raid_npc else elsewhere).update(got)
    gl = {}
    for r in d["gameobject_loot_template"]:
        gl.setdefault(int(r["entry"]), []).append(r)
    go_maps = {}
    for r in d["gameobject"]:
        go_maps.setdefault(int(r["id"]), set()).add(int(r["map"]))
    gathered_elsewhere = set()
    for r in d["gameobject_template"]:   # chests and nodes (type 3, loot id in data1); a node spawned only in raids is a raid's
        if r["type"] != "3" or int(r["data1"] or 0) not in gl or int(r["entry"]) not in go_maps:
            continue
        got = set(CE.loot_chances_cmangos(gl, rl, int(r["data1"])))
        if go_maps[int(r["entry"])] <= RAID_MAPS:
            in_raid.update(got)
        else:
            gathered_elsewhere.update(got)
    for e, ms in spawn_maps.items():
        lid = int((cname.get(e) or {}).get("LootId") or 0)
        if not lid:
            continue
        if lid not in seen_lid:
            seen_lid[lid] = set(CE.loot_chances_cmangos(cl, rl, lid))
        if e in raid_npc:
            in_raid |= seen_lid[lid]
        else:
            elsewhere |= seen_lid[lid]
    # nor what a craft makes, a vendor sells or a node or chest gives (Delicate Arcanite Converter drops in raids and is an Engineering craft)
    made = {int(r["creates"]) for r in csv.DictReader(open(RAW / "craft_spells.csv", encoding="utf-8")) if r["creates"]}
    raid_rep = {i for i, r in items_t.items() if int(r["RequiredReputationFaction"] or 0) in RAID_FACTIONS}
    sold_any = ({int(r["item"]) for r in d["npc_vendor"]} | {int(r["item"]) for r in d["npc_vendor_template"]}) - raid_rep
    raid_items = (in_raid - elsewhere - made - sold_any - gathered_elsewhere) | raid_rep   # a raid faction's wares: its patterns
    raid_out = {"quests": 0, "crafts": 0}
    RAID_ITEMS.clear()
    RAID_ITEMS.update(raid_items)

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
    ev_spawn = {}
    for t, k in (("game_event_creature", "c"), ("game_event_gameobject", "g")):
        for r in d[t]:
            if int(r["event"]) > 0 and int(r["event"]) not in EVENT_COSMETIC:
                ev_spawn.setdefault((k, int(r["guid"])), set()).add(int(r["event"]))
    guids = {}
    for t, k in (("creature", "c"), ("gameobject", "g")):
        for r in d[t]:
            guids.setdefault((k, int(r["id"])), []).append(int(r["guid"]))

    def only_events(k, e):   # the events every spawn of it belongs to; None when one spawn is always there (or none exists)
        gs = guids.get((k, e))
        if not gs or not all((k, g) in ev_spawn for g in gs):
            return None
        return set().union(*(ev_spawn[(k, g)] for g in gs))
    EVENT_NPC.clear()
    for (k, e) in guids:
        if k == "c":
            x = only_events(k, e)
            if x:
                EVENT_NPC[e] = event_words(x)
    enders = {}
    for t, kind in (("creature_involvedrelation", "npc"), ("gameobject_involvedrelation", "object")):
        for r in d[t]:
            enders.setdefault(int(r["quest"]), []).append((kind, int(r["id"])))
    geq = {}
    for r in d["game_event_quest"]:
        if int(r["event"]) not in EVENT_COSMETIC:
            geq.setdefault(int(r["quest"]), set()).add(int(r["event"]))

    def by_people(lst):   # every npc or object of the list is an event's: their events
        if not lst or any(kind == "item" for kind, _ in lst):
            return None
        xs = [only_events("c" if kind == "npc" else "g", e) for kind, e in lst]
        return set().union(*xs) if all(xs) else None
    EVENT_QUEST.clear()
    EVENT_WHY.clear()
    evq = {}
    for q in qt:
        for why, x in (("game_event_quest", geq.get(q)), ("giver", by_people(starters.get(q))), ("hand-in", by_people(enders.get(q)))):
            if x:
                evq.setdefault(q, set()).update(x)
                EVENT_WHY.setdefault(q, why)
    while True:
        more = {q: evq[int(r["PrevQuestId"])] for q, r in qt.items() if q not in evq and int(r["PrevQuestId"] or 0) in evq}
        if not more:
            break
        for q, x in more.items():
            evq[q] = set(x)
            EVENT_WHY[q] = "earlier part"
    EVENT_QUEST.update({q: event_words(x) for q, x in evq.items()})
    # a rare catch: an item fishing gives (any zone's pool, its references followed) that no creature drops and no vendor sells
    fl = {}
    for r in d["fishing_loot_template"]:
        fl.setdefault(int(r["entry"]), []).append(r)
    rl0 = {}
    for r in d["reference_loot_template"]:
        rl0.setdefault(int(r["entry"]), []).append(r)
    fished = set()
    for z in fl:
        fished |= set(CE.loot_chances_cmangos(fl, rl0, z))
    gl0 = {}
    for r in d["gameobject_loot_template"]:
        gl0.setdefault(int(r["entry"]), []).append(r)
    for r in d["gameobject_template"]:   # the pools you fish from (type 25: School of Tastyfish holds the contest's three rare fish)
        if r["type"] == "25" and int(r["data1"] or 0) in gl0:
            fished |= set(CE.loot_chances_cmangos(gl0, rl0, int(r["data1"])))
    dropped = set()
    for r in d["creature_loot_template"]:
        if int(r.get("mincountOrRef") or 0) > 0:
            dropped.add(int(r["item"]))
    sold_v = {int(r["item"]) for r in d["npc_vendor"]} | {int(r["item"]) for r in d["npc_vendor_template"]}
    rare_catch = fished - dropped - sold_v
    db_quest = {}
    for it in db["items"]:
        for s in it.get("sources") or []:
            if "quest" in s:
                db_quest.setdefault(it["id"], set()).add(s["quest"]["id"])
    # raid-gated quests through their chains (Atiesh: its Frame is the reward of a quest that asks for 40 Splinters from Naxxramas): a
    # quest whose earlier part is raid-gated, or that asks for an item only raid-gated quests give, is raid-gated too
    def req_items(r):
        return {int(r[f"ReqItemId{k}"] or 0) for k in range(1, 5)} - {0}

    def rewards(r):
        return ({int(r[f"RewItemId{k}"] or 0) for k in range(1, 5)} | {int(r[f"RewChoiceItemId{k}"] or 0) for k in range(1, 7)}) - {0}
    given_by = {}
    for q, r in qt.items():
        for i in rewards(r):
            given_by.setdefault(i, set()).add(q)
    gated = {q for q, r in qt.items() if req_items(r) & raid_items
             or int(r["RequiredMinRepFaction"] or 0) in RAID_FACTIONS   # a standing only a raid gives (Treasure of the Timeless One)
             or ({int(r[f"ReqCreatureOrGOId{k}"] or 0) for k in range(1, 5)} - {0}) & raid_npc}
    while True:
        g_items = {i for i, qs in given_by.items() if qs <= gated and i not in made and i not in sold_any and i not in elsewhere}
        more = {q for q, r in qt.items() if q not in gated and (int(r["PrevQuestId"] or 0) in gated or req_items(r) & g_items)}
        if not more:
            break
        gated |= more
    raid_items |= g_items
    RAID_ITEMS.update(g_items)
    keep_q = {}
    for q, r in qt.items():
        # (2026-12-14, E-lite) Classic types Blackrock Spire's quests as raid quests (62: For The Horde!, General Drakkisath's Demise, Eye
        # of the Beast's): a type-62 quest whose zone is a 5-player dungeon (item_pool.DUNGEONS) stays
        t62 = int(r["Type"] or 0) == 62 and int(r["ZoneOrSort"] or 0) not in IP.DUNGEONS
        if (UNUSED.search(r["Title"] or "") or int(r["Type"] or 0) == 41 or t62 or q not in starters
                or int(r["ZoneOrSort"] or 0) in IP.RAIDS | BG_ZONES):   # a raid's quest (The Fall of Kel'Thuzad), a battleground's
            continue
        rc = int(r["RequiredClasses"] or 0)
        if rc and not any(rc & CLASS_BIT[c] for c in classes):
            continue
        if q in gated:
            raid_out["quests"] += 1
            RAID_WHY[("quest", q, r["Title"])] = sorted(({int(r[f"ReqItemId{k}"] or 0) for k in range(1, 5)} & raid_items)
                                                         | ({int(r[f"ReqCreatureOrGOId{k}"] or 0) for k in range(1, 5)} & raid_npc))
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
            s = vendor_cost({"kind": "vendor", "npc": npc, "price": int(r["BuyPrice"] or 0)}, iid)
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
    GUIDE = guide_items()
    WORLD_ITEMS = {int(r["item"]) for r in csv.DictReader(open(RAW / "mob_loot.csv", encoding="utf-8")) if float(r["per_kill"]) > 0}
    trash_dun = {}   # (2026-12-14) {item: {map}}: a guide list's item the dungeon's trash drops
    trash_npc = {}   # {npc: (name, map, Classic rank)}: the live-source record's trash creatures, as drop sources
    # (2026-12-14, E-lite: the Delegator's Levels check) bosses a script or a player summons have no spawn row in the Classic dump, so
    # their loot never came in (Bonecreeper Stylus, Darkmaster Gandling's). Each with its dungeon's map id (MAP_TO_ZONE): Classic facts
    # by hand. Summoned by an item or a quest: Lord Valthalak, Isalien, Jarien and Sothos, Kormok, Mor Grayhoof (Tier 0.5), Death Knight
    # Darkreaver, Lord Hel'nurath; by an event script, below. Kept out: the world's and the raids' (the Abyssal lords, the dragons, Nefarian, Ragnaros).
    SUMMONED = {1853: 289, 10506: 289, 14516: 289, 16118: 289,                     # Scholomance
                10429: 229, 10339: 229, 10264: 229, 10268: 229, 10584: 229, 16042: 229, 16080: 229,   # Blackrock Spire
                10439: 329, 10813: 329, 10808: 329, 11143: 329, 16101: 329, 16102: 329,   # Stratholme
                16097: 429, 14506: 429,                                            # Dire Maul
                9027: 230, 9028: 230, 9029: 230, 9030: 230, 9031: 230, 9032: 230, 9476: 230, 9537: 230,   # Blackrock Depths
                8580: 109, 8443: 109, 5720: 109, 5721: 109, 5712: 109, 5713: 109, 5714: 109, 5715: 109, 5716: 109, 5717: 109,
                7355: 129, 7356: 129,                                              # Razorfen Downs
                7361: 90, 3654: 43, 3671: 43, 626: 36, 643: 36,
                # spawned by a dungeon's event script: the Zul'Farrak stairs (Sezz'ziz, Nekrum), Gahz'rilla's gong, Ironaya's seal
                7275: 209, 7796: 209, 7273: 209, 7228: 70}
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
    for e, m in SUMMONED.items():   # (2026-12-14) one per run, a boss
        if m in dmap and e not in where_map:
            where_map[e] = m
            counts[(e, m)] = 1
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
            # (2026-12-14, E-lite; the Delegator after Addons' dry run) a guide list's item that only the dungeon's trash drops stays a
            # dungeon source (below, after the bosses); other trash stays out
            for iid in CE.loot_chances_cmangos(cl, rl, lid):
                if iid in GUIDE and iid in cand and iid not in WORLD_ITEMS:   # (2026-12-14) a world drop stays "world"
                    trash_dun.setdefault(iid, set()).add(m)
            continue
        for iid, ch in CE.loot_chances_cmangos(cl, rl, lid).items():
            # (2026-12-14) the guide's exemption keeps a boss's own drop under the floor, never a world drop's reference row (Glowing
            # Brightwood Staff had come in from a dozen bosses at 0.0%, where it had read "world"), and no chance rounds to 0
            if iid not in cand or (ch < DROP_FLOOR and (iid not in GUIDE or iid in WORLD_ITEMS)) or round(ch, 4) <= 0:
                continue
            src(iid, {"kind": "drop", "npc": e, "chance": round(ch, 4), "basis": "classic"})
            bosses[e] = (cr.get("Name", ""), m, "rare" if rare else "boss")

    # (2026-12-14, the Delegator after Addons' dry run) a guide list's item that only a dungeon's trash drops (no boss or rare source):
    # the live-source record's creatures with a counted chance (raidsim/item-sources.json, Wowhead Forever's counts: basis "forever",
    # Marksman Bands), else a drop in the dungeon with no npc and no chance (Barbed Thorn Necklace, Belt of Valor; the Gordok Tribute's
    # items, objects in the full E)
    isrc = json.load(open(HERE.parent / "raidsim" / "item-sources.json", encoding="utf-8"))
    isrc = isrc.get("items", isrc)
    TRASH_COUNT = {"npc": 0, "dungeon": 0}
    for iid, maps in sorted(trash_dun.items()):
        if any(x["kind"] == "drop" for x in sources.get(iid, [])):
            continue
        m0 = sorted(maps)[0]
        facts = [f for f in ((isrc.get(str(iid)) or {}).get("facts") or [])
                 if f.get("kind") == "dungeon_drop" and f.get("npc") and f.get("chance") is not None and round(float(f["chance"]), 4) > 0]
        if facts:
            for f in facts:
                src(iid, {"kind": "drop", "npc": int(f["npc"]), "chance": round(float(f["chance"]), 4), "basis": "forever"})
                trash_npc[int(f["npc"])] = (f.get("name") or (cname.get(int(f["npc"])) or {}).get("Name", ""), m0,
                                            (cname.get(int(f["npc"])) or {}).get("Rank", "0"))
            TRASH_COUNT["npc"] += 1
        else:
            src(iid, {"kind": "drop", "dungeon": slug(dmap[m0]), "basis": "classic"})
            TRASH_COUNT["dungeon"] += 1
    print(f"guide items from dungeon trash: {TRASH_COUNT['npc']} with the live record's creatures, {TRASH_COUNT['dungeon']} as a dungeon drop",
          file=sys.stderr)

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
        if any(a in raid_items for a, _, _ in reag) or (sp in pattern and pattern[sp][0] in raid_items):
            raid_out["crafts"] += 1
            RAID_WHY[("craft", sp, r["name"])] = sorted({a for a, _, _ in reag if a in raid_items} | (
                {pattern[sp][0]} & raid_items if sp in pattern else set()))
            continue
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

    print("raid-gated, left out:", raid_out)
    if "--why" in sys.argv:
        for k, v in sorted(RAID_WHY.items(), key=str):
            print("  ", k, [(i, (items_t.get(i) or cname.get(i) or {}).get("name") or (cname.get(i) or {}).get("Name")) for i in v])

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
        # a binding we can back (2026-12-04, the Delegator's ruling): the client's; Classic's only for an item Forever did not re-make
        # (marked bind_basis classic); none for a re-made item with no client row (absent = unknown)
        remade = bool(sp_row or db_row) and (q != int(r["Quality"]) or req != int(r["RequiredLevel"] or 0))
        bond = int(sp_row["Bonding"] or 0) if sp_row else None if remade else int(r["bonding"] or 0)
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
            unc |= effect_marks(fx.get(iid, []) + classic_fx, st, spells)
            if int(sparse[iid].get("ItemSet") or 0):
                unc.add("set")
        elif iid in db_items:
            st, dps, speed = db_stats(db_items[iid])
            stat_from["simulator"] += 1
            _, _, _, unc = classic_stats(r, spells)
            unc = {u for u in unc}
            if fx.get(iid):   # (2026-12-14, E-lite) the client's effect tables count here too: Eye of the Beast and Blackhand's
                unc |= effect_marks(fx[iid], st, spells)   # Breadth, crit trinkets with no client stat row, had read as no stat and no effect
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
        if inv == 28 and not st:   # a relic whose whole value is an effect scores nothing (the Addons session, 2026-12-04)
            continue
        x = {"name": (sparse.get(iid) or {}).get("Display_lang") or r["name"], "quality": q, "equip": INVTYPE[inv],
             "class_id": int(r["class"]), "subclass_id": int(r["subclass"]),
             "level": req}
        if bond is not None:
            x["bind"] = BIND.get(bond, "none")
            if not sp_row:
                x["bind_basis"] = "classic"
        if remade:
            x["remade"] = True   # Forever changed its quality or required level: a Classic drop chance is Classic's, not Forever's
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

    fstats = forever_items(classes, items, db, db_items, sparse, fx, spells, factions, cname, places, forever_q, stat_from) if FOREVER else {}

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
        if q >= IP.FOREVER_QUEST or q not in qt:
            f = fq.get(str(q)) or {}
            rec = {"name": forever_q.get(q) or f.get("title") or str(q), "level_unknown": True, "kind": "normal", "checked": "forever"}
            if f.get("area"):
                rec["giver"] = {"type": "unknown", "zone": f["area"]}
                if f["area"] in places.map_id:
                    rec["giver"]["map"] = places.map_id[f["area"]]
            elif (fstats.get("quest_zone") or {}).get(q):
                rec["giver"] = {"type": "unknown", "zone": fstats["quest_zone"][q]}
                if fstats["quest_zone"][q] in places.map_id:
                    rec["giver"]["map"] = places.map_id[fstats["quest_zone"][q]]
            if (f.get("faction") or "").lower() in ("alliance", "horde"):
                rec["side"] = f["faction"].lower()
            elif (fstats.get("quest_side") or {}).get(q):
                rec["side"] = fstats["quest_side"][q]
            est = level_estimate(q, items, fstats)
            if est:
                rec["level_estimate"] = est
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
        if q in EVENT_QUEST:
            rec["event"] = EVENT_QUEST[q]
        t, sf = int(r["Type"] or 0), int(r["SpecialFlags"] or 0)
        # what the hand-in asks that a character cannot simply go and do (data 1.2, the Addons session's "needs"): a standing, a rare
        # catch; and for a repeatable or an event's quest, every item it asks for (Darkmoon decks, valor tokens, the contest's fish)
        needs = []
        rf, rv = int(r["RequiredMinRepFaction"] or 0), int(r["RequiredMinRepValue"] or 0)
        if rf:
            needs.append(f"{next(n for v, n in REP_STANDING if rv >= v)} with {factions.get(rf, str(rf))}")
        for k in range(1, 5):
            i, n = int(r[f"ReqItemId{k}"] or 0), int(r[f"ReqItemCount{k}"] or 0)
            if not i or i not in items_t:
                continue
            nm = items_t[i]["name"]
            if i in rare_catch:
                needs.append(f"a rare catch: {nm}" if n <= 1 else f"a catch of {n} {nm}")
            elif sf & 1 or q in EVENT_QUEST:
                needs.append(nm if n <= 1 else f"{n} {nm}")
        if needs:
            rec["needs"] = needs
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
        rew, cho = keep_q.get(q, ([], []))
        if rew:
            rec["rewards"] = rew
        if cho:
            rec["choices"] = cho
        if any(q in db_quest.get(i, ()) for i in rew + cho):
            rec["checked"] = "forever"
        if rec.get("level_unknown"):   # the contest's hand-ins carry no level: the same estimate as Forever's own quests
            z = (giver or {}).get("zone") or zone
            est = level_estimate(q, items, {"quest_zone": {q: z}} if z else {})
            if est:
                rec["level_estimate"] = est
        quests[str(q)] = rec

    used_npc = {s["npc"] for it in items.values() for s in it["sources"] if s["kind"] in ("drop", "vendor") and s.get("npc")}
    for e in sorted(used_npc):
        if e in (fstats.get("npcs") or {}) and e not in bosses:
            npcs[str(e)] = fstats["npcs"][e]
            continue
        cr = cname.get(e, {})
        if e in trash_npc and e not in bosses:   # (2026-12-14) a dungeon's trash creature: Classic's rank, the dungeon
            name, m, rk = trash_npc[e]
            npcs[str(e)] = {"name": name, "level": int(cr.get("MaxLevel") or 0), "rank": "elite" if rk == "1" else "normal",
                            "rank_basis": "classic", "dungeon": slug(dmap[m])}
            continue
        if e in bosses:
            name, m, rank = bosses[e]
            npcs[str(e)] = {"name": name, "level": int(cr.get("MaxLevel") or 0), "rank": rank, "dungeon": slug(dmap[m])}
            if e in EVENT_NPC:
                npcs[str(e)]["event"] = EVENT_NPC[e]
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
            if e in EVENT_NPC:
                rec["event"] = EVENT_NPC[e]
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
    for k, rec in (fstats.get("dungeons") or {}).items():
        dungeons.setdefault(k, rec)
    stat_from["forever_absent"] = fstats.get("absent", 0)
    return items, quests, npcs, dungeons, stat_from


# ------------------------------------------------------------------ WoW: Forever's own items (version 1.1)
# the simulator's database (wowsims/forever, MIT) names each one's source: a drop's npc and zone, a quest's id, name and zone, a vendor,
# a reputation, a craft spell. It gives no drop chance, quest level or position, and none is guessed or copied from Classic: a drop has
# no "chance", a quest a level_estimate, an npc a position only when it is one of Classic's with a CMaNGOS spawn.
DB_TYPE = {1: 1, 2: 2, 3: 3, 4: 16, 5: 5, 6: 9, 7: 10, 8: 6, 9: 7, 10: 8, 11: 11, 12: 12}   # proto ItemType -> InventoryType
DB_ARMOR = {1: 1, 2: 2, 3: 3, 4: 4}   # proto ArmorType -> Classic armor subclass
DB_WEAPON = {1: (0, 1), 2: (15, 15), 3: (13, 13), 4: (4, 5), 6: (6, 6), 8: (10, 10), 9: (7, 8)}   # proto WeaponType -> (1H, 2H) subclass
DB_RANGED = {1: (15, 2), 2: (26, 18), 3: (26, 3), 4: (25, 16), 5: (26, 19)}   # proto RangedWeaponType -> (InventoryType, subclass)
DB_SIDE = {1: "alliance", 2: "horde"}
CLASS_OF = {v: k for k, v in IP.CLASS_ID.items()}


def db_slot(it):
    """(InventoryType, class id, subclass id) of a database item with no client row, else None."""
    t = it.get("type")
    if t in DB_TYPE:
        inv = DB_TYPE[t]
        if inv in (2, 11, 12):
            return inv, 4, 0
        if inv == 16:
            return inv, 4, 1
        return inv, 4, DB_ARMOR.get(it.get("armorType") or 0, 0)
    if t == 13:
        w, h = it.get("weaponType"), it.get("handType")
        if w == 7:
            return 14, 4, 6
        if w == 5:
            return 23, 4, 0
        if w not in DB_WEAPON:
            return None
        one, two = DB_WEAPON[w]
        if h == 4:
            return 17, 2, two
        return {1: 21, 2: 13, 3: 22}.get(h, 13), 2, one
    if t == 14 and it.get("rangedWeaponType") in DB_RANGED:
        inv, sc = DB_RANGED[it["rangedWeaponType"]]
        return inv, 2, sc
    return None


def forever_items(classes, items, db, db_items, sparse, fx, spells, factions, cname, places, forever_q, stat_from):
    item_t = FI.tables()["item"]
    zname = {z["id"]: z["name"] for z in db["zones"]}
    dbnpc = {n["id"]: n for n in db["npcs"]}
    area = {int(r["ID"]): r for r in wago("AreaTable")}
    maps = {int(r["ID"]): r for r in wago("Map")}
    sla = {}
    for r in wago("SkillLineAbility"):
        if r.get("Spell"):
            sla.setdefault(int(r["Spell"]), r)
    reag = {}
    for r in wago("SpellReagents"):
        if r.get("SpellID"):
            reag[int(r["SpellID"])] = [(int(r[f"Reagent_{k}"]), int(r[f"ReagentCount_{k}"] or 0)) for k in range(8) if int(r[f"Reagent_{k}"] or 0) > 0]
    dz = {z: v for z, v in IP.DUNGEONS.items()}

    def instance(zone):
        """1 a dungeon, 2 a raid, 0 the open world, None not in the client's area table."""
        a = area.get(zone or 0)
        if not a:
            return None
        mp = maps.get(int(a["ContinentID"]))
        return int(mp["InstanceType"]) if mp else None

    def raid(zone):
        return (zone in IP.RAIDS) or instance(zone) == 2

    def ilvl(iid, it):
        sp = sparse.get(iid)
        return int(sp["ItemLevel"]) if sp else int(((it.get("scalingOptions") or {}).get("0") or {}).get("ilvl") or 0)

    def req_of(iid, it):
        sp = sparse.get(iid)
        return int(sp["RequiredLevel"] or 0) if sp else int(it.get("reqLvl") or 0)

    # a zone's spread of required levels: every database item with a source there (Forever's own zones and dungeons)
    zone_req = {}
    # drops only, required level above 1: Forever's own quest rewards carry 1 in the client too (Survivor's Amulet, item level 43)
    for it in db["items"]:
        rl = int(it.get("reqLvl") or 0)
        if rl <= 1 or rl > 60:
            continue
        for sv in it.get("sources") or []:
            if "drop" in sv and sv["drop"].get("zoneId"):
                zone_req.setdefault(sv["drop"]["zoneId"], []).append(rl)

    def spread(z):
        v = sorted(zone_req.get(z, []))
        if not v:
            return None
        return v[int(0.1 * (len(v) - 1))], v[int(0.9 * (len(v) - 1))]

    fdungeons, fnpcs, quest_zone, quest_side, quest_zone_id = {}, {}, {}, {}, {}

    def dungeon_key(z):
        """The dungeon record a zone's drops belong to: Classic's leveling dungeons by their name, Forever's own instances made here."""
        if z in dz:
            return slug(dz[z][0])
        if instance(z) != 1:
            return None
        k = slug(zname.get(z) or area[z]["AreaName_lang"])
        if k not in fdungeons:
            sp = spread(z)
            if not sp:
                return None
            fdungeons[k] = {"name": zname.get(z) or area[z]["AreaName_lang"], "min": sp[0], "max": sp[1], "levels_estimated": True,
                            "forever": True}
        return k

    def npc_rec(e, rank, z, name):
        cr = cname.get(e)
        w = places.where(places.spawn.get(e)) if cr else None
        if w and "dungeon" in w:
            rec = {"name": cr["Name"], "level": int(cr.get("MaxLevel") or 0), "rank": "boss", "dungeon": w["dungeon"]}
            if e in EVENT_NPC:
                rec["event"] = EVENT_NPC[e]
            return rec
        # an outdoor creature of Classic's: its own rank (data 1.2: Humar the Pridelord, a rare, had read "boss")
        if cr and rank == "boss" and w:
            rank = RANK_WORD.get(str(cr.get("Rank") or "0"), "normal")
        rec = {"name": name or (cr or {}).get("Name", ""), "rank": rank}
        if cr and w and rank != "vendor":
            rec["rank_basis"] = "classic"
        if e in EVENT_NPC:
            rec["event"] = EVENT_NPC[e]
        if cr and cr.get("SubName") and rank == "vendor":
            rec["title"] = cr["SubName"]
        if w:
            rec.update({k: w[k] for k in ("zone", "map", "x", "y") if k in w})
            return rec
        dk = dungeon_key(z) if z else None
        if dk:
            rec["dungeon"] = dk
        elif z and zname.get(z):
            rec["zone"] = zname[z]
            if zname[z] in places.map_id:
                rec["map"] = places.map_id[zname[z]]
        return rec

    stat = {"items": 0, "no_source": 0, "absent": 0, "dropped_pvp": 0, "dropped_raid": 0}
    for it in db["items"]:
        iid = it["id"]
        if iid < 100000 or it.get("randomSuffixOptions") or NOT_ITEM.search(it.get("name") or ""):
            continue
        sp, ir = sparse.get(iid), item_t.get(iid)
        q = int(sp["OverallQualityID"]) if sp else int(it.get("quality") or 0)
        req = req_of(iid, it)
        if q < 1 or q > 5 or req > 60:
            continue
        if ir:
            inv, cid, scid = int(ir["InventoryType"]), int(ir["ClassID"]), int(ir["SubclassID"])
        else:
            slot = db_slot(it)
            if not slot:
                continue
            inv, cid, scid = slot
        # who may wear it: Classic's proficiencies (EQUIP) on the item's own class and subclass, and the database's class list
        mask = sum(CLASS_BIT[CLASS_OF[c]] for c in it.get("classAllowlist") or [] if c in CLASS_OF) or -1
        rr = {"class": cid, "subclass": scid, "InventoryType": inv, "AllowableClass": mask}
        if not any(usable(rr, c) for c in classes):
            continue
        srcs, reps, vend = [], [], []
        had = False
        for sv in it.get("sources") or []:
            had = True
            if "pvp" in sv:
                stat["dropped_pvp"] += 1
                continue
            if "drop" in sv:
                dr = sv["drop"]
                z = dr.get("zoneId")
                if raid(z) or dr.get("npcId") in IP.EVENT_NPCS:
                    stat["dropped_raid"] += 1
                    continue
                s = {"kind": "drop", "basis": "forever"}
                if dr.get("npcId"):
                    s["npc"] = dr["npcId"]
                    n = dbnpc.get(dr["npcId"]) or {}
                    fnpcs.setdefault(dr["npcId"], npc_rec(dr["npcId"], "boss", z or n.get("zoneId"), n.get("name")))
                else:
                    dk = dungeon_key(z) if z else None
                    if dk:
                        s["dungeon"] = dk
                    elif z and zname.get(z):
                        s["zone"] = zname[z]
                    else:
                        continue
                srcs.append(s)
            elif "quest" in sv:
                qq = sv["quest"]
                z = qq.get("zoneId")
                if z and raid(z):
                    stat["dropped_raid"] += 1
                    continue
                srcs.append({"kind": "quest", "quest": qq["id"], "basis": "forever"})
                forever_q.setdefault(qq["id"], qq.get("name"))
                if z and zname.get(z):
                    quest_zone.setdefault(qq["id"], zname[z])
                    quest_zone_id.setdefault(qq["id"], z)
                if qq.get("faction") in DB_SIDE:
                    quest_side.setdefault(qq["id"], DB_SIDE[qq["faction"]])
            elif "soldBy" in sv:
                v = sv["soldBy"]
                if not v.get("npcId"):
                    continue
                s = {"kind": "vendor", "npc": v["npcId"], "basis": "forever"}
                if sp and int(sp.get("BuyPrice") or 0):
                    s["price"] = int(sp["BuyPrice"])
                vend.append(vendor_cost(s, iid))
                fnpcs.setdefault(v["npcId"], npc_rec(v["npcId"], "vendor", v.get("zoneId"), v.get("npcName")))
            elif "rep" in sv:
                rf = sv["rep"].get("repFactionId")
                if rf in PVP_FACTIONS | RAID_FACTIONS:
                    stat["dropped_pvp"] += 1
                    continue
                lvl = int(sv["rep"].get("repLevel") or 0)
                reps.append({"faction": factions.get(rf, str(rf)), "standing": STANDING[min(7, max(0, lvl - 1))]})
            elif "crafted" in sv:
                c = sv["crafted"]
                ab = sla.get(c.get("spellId") or 0)
                prof = SKILL.get(int(ab["SkillLine"])) if ab else IP.PROFESSION.get(c.get("profession"))
                if not prof:
                    continue
                # no "skill": the client's SkillLineAbility holds none (MinSkillLineRank is 1 for Classic's Mithril crafts too; the
                # trivial ranks are the recipe's colors), and the trainer data with it is Classic's
                s = {"kind": "craft", "profession": prof, "basis": "forever"}
                rg = reag.get(c.get("spellId") or 0)
                if rg and any(rid in RAID_ITEMS for rid, _ in rg):
                    stat["dropped_raid"] += 1
                    continue
                if rg:
                    s["reagents"] = [[rid, (sparse.get(rid) or {}).get("Display_lang") or (db_items.get(rid) or {}).get("name") or "", n]
                                     for rid, n in rg]
                srcs.append(s)
        # a standing goes on the item's vendor sources (Timbermaw's shape); with no vendor named, on a vendor source of its own
        for s in vend:
            if reps:
                s["rep"] = reps[0]
            srcs.append(s)
        if reps and not vend:
            srcs.append({"kind": "vendor", "basis": "forever", "rep": reps[0]})
        # a required level neither the client nor the database holds: unknown, so only a source that gates itself stays (a quest by
        # its estimate, a dungeon boss by the dungeon); a vendor's or a craft's item would read as open from level 1
        lvl_unknown = not sp and "reqLvl" not in it
        if lvl_unknown:
            srcs = [s for s in srcs if s["kind"] == "quest" or (s["kind"] == "drop" and (fnpcs.get(s.get("npc")) or {}).get("dungeon"))]
            if not srcs:
                stat["level_unknown_out"] = stat.get("level_unknown_out", 0) + 1
                continue
        if not srcs:
            if not had:
                stat["no_source"] += 1
            continue
        if q == 1 and not any(s["kind"] in ("vendor", "drop") for s in srcs):
            continue
        cs = client_stats(iid)
        unc = set()
        if cs:
            st, dps, speed = cs
            stat_from["client"] += 1
            unc |= effect_marks(fx.get(iid, []), st, spells)
        else:
            st, dps, speed = db_stats(it)
            stat_from["simulator"] += 1
            # the client's effect links hold items its ItemSparse download lacks (Lookie's Spyglass: Longsight on use)
            unc |= effect_marks(fx.get(iid, []), st, spells)
            for e in it.get("itemEffects") or []:
                unc.add("proc" if "proc" in e else "use" if "onUse" in e else "equip")
        if it.get("areaStats") or it.get("mobTypeStats"):
            unc.add("conditional")   # stats that hold only in an area or against a creature type
        if (sp and int(sp.get("ItemSet") or 0)) or it.get("setId"):
            unc.add("set")
        if q >= 2 and not st and dps is None and not unc:
            continue
        if inv == 28 and not st:   # a relic whose whole value is an effect scores nothing (the Addons session, 2026-12-04)
            continue
        x = {"name": (sp or {}).get("Display_lang") or it["name"], "quality": q, "equip": INVTYPE[inv], "class_id": cid,
             "subclass_id": scid, "level": req, "forever": True}
        if lvl_unknown:
            x["level_unknown"] = True
        if sp:
            x["bind"] = BIND.get(int(sp["Bonding"] or 0), "none")
        if it.get("classAllowlist"):
            x["classes"] = sorted(CLASS_OF[c] for c in it["classAllowlist"] if c in CLASS_OF)
        if it.get("factionRestriction") in DB_SIDE:
            x["side"] = DB_SIDE[it["factionRestriction"]]
        if it.get("unique"):
            x["unique"] = True
        x["stats"] = {k: v for k, v in sorted(st.items()) if v}
        if dps is not None:
            x["dps"] = round(dps, 1)
            x["speed"] = round(speed, 2)
        if unc:
            x["uncounted"] = sorted(unc)
        x["ilvl"] = ilvl(iid, it)
        x["sources"] = srcs
        items[str(iid)] = x
        stat["items"] += 1
    # Forever items the client lists that the simulator's database does not hold (Slain Baron's Signet, Catacomb Cloak): no source known
    for iid, sp in sparse.items():
        ir = item_t.get(iid)
        if iid < 100000 or iid in db_items or not ir or int(ir["ClassID"]) not in (2, 4):
            continue
        if int(sp["RequiredLevel"] or 0) > 60 or not (1 <= int(sp["OverallQualityID"] or 0) <= 5) or NOT_ITEM.search(sp["Display_lang"] or ""):
            continue
        inv = int(ir["InventoryType"])
        if inv not in INVTYPE or inv in (0, 15, 25, 26, 28):
            continue
        r = {"class": ir["ClassID"], "subclass": ir["SubclassID"], "InventoryType": str(inv), "AllowableClass": sp["AllowableClass"]}
        if any(usable(r, c) for c in classes):
            stat["absent"] += 1
    print("Forever items:", stat)
    return {"npcs": fnpcs, "dungeons": fdungeons, "quest_zone": quest_zone, "quest_side": quest_side, "quest_zone_id": quest_zone_id,
            "spread": spread, "absent": stat["absent"], "stat": stat}


def level_estimate(q, items, fstats):
    """The gate of a quest with no level (accepted 2026-12-04): its items' lowest required level above 0; else its zone's range (a
    Classic zone's usual range, a Classic dungeon's, or the spread of the required levels of Forever's items from the zone); else its
    items' lowest item level minus 5, plus or minus 2."""
    its = [v for v in items.values() if any(s["kind"] == "quest" and s["quest"] == q for s in v["sources"])]
    req = [v["level"] for v in its if (v.get("level") or 0) > 1]   # 1 gates nothing (Forever's own quest rewards carry it)
    if req:
        return {"from": "item", "min": min(req), "max": min(req)}
    zn, zid = (fstats.get("quest_zone") or {}).get(q), (fstats.get("quest_zone_id") or {}).get(q)
    if zn in IP.ZONE_LEVELS:
        lo, hi = IP.ZONE_LEVELS[zn]
        return {"from": "zone", "min": lo, "max": hi}
    if zid in IP.DUNGEONS:
        return {"from": "zone", "min": IP.DUNGEONS[zid][1], "max": IP.DUNGEONS[zid][2]}
    sp = fstats["spread"](zid) if zid and fstats.get("spread") else None
    if sp:
        return {"from": "zone", "min": sp[0], "max": sp[1]}
    il = [v["ilvl"] for v in its if v.get("ilvl")]
    if il:
        return {"from": "item_level", "min": max(1, min(il) - 7), "max": min(60, min(il) - 3)}
    return None


# ------------------------------------------------------------------ check vectors
def item_vals(x):
    """An item record's stats in the values' keys: a wand's damage as wand_dps, another ranged weapon's as ranged_weapon_dps, an
    off-hand weapon's as oh_weapon_dps, any other weapon's as the main hand's."""
    st = dict(x["stats"])
    if "dps" in x:
        if x["equip"] in ("INVTYPE_RANGED", "INVTYPE_RANGEDRIGHT", "INVTYPE_THROWN"):
            st["wand_dps" if x["subclass_id"] == 19 else "ranged_weapon_dps"] = x["dps"]
        elif x["equip"] == "INVTYPE_WEAPONOFFHAND":
            st["oh_weapon_dps"] = x["dps"]
        else:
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
            elif s["kind"] == "quest" and (quest_levels.get(str(s["quest"])) or {}).get("level_estimate"):
                lv.append(quest_levels[str(s["quest"])]["level_estimate"]["min"])
            elif s["kind"] == "world":
                lv.append(s["mob_levels"][0])
        return min(lv) if lv else 0

    def by(pred, level, unc=False, forever=False):
        c = [(k, v) for k, v in items.items() if level - 8 <= avail(v) <= level and pred(v) and bool(v.get("uncounted")) == unc
             and v["quality"] >= 2 and not v.get("classes") and bool(v.get("forever")) == forever]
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
    # version 1.1: WoW: Forever's own items (an armor piece, a weapon, one with an uncounted effect)
    fa = by(lambda v: v["class_id"] == 4 and v["equip"] in ("INVTYPE_CHEST", "INVTYPE_ROBE", "INVTYPE_LEGS") and v["stats"], 30, forever=True)
    if fa:
        k, f = fa[0]
        old = by(lambda v: v["equip"] == f["equip"] and v["subclass_id"] == f["subclass_id"] and not v.get("forever"), 30)
        if old:
            one(f"paladin retribution, level 30: {f['name']} (a WoW: Forever item) over {old[0][1]['name']}", 30,
                [(AV_SLOT[f["equip"]], old[0][0])], k)
    fw = by(lambda v: v["equip"] == "INVTYPE_2HWEAPON" and "dps" in v, 40, forever=True)
    if fw:
        k, f = fw[0]
        old = by(lambda v: v["equip"] == "INVTYPE_2HWEAPON" and "dps" in v and not v.get("forever"), 40)
        if old:
            one(f"paladin retribution, level 40: {f['name']} (a WoW: Forever weapon) over {old[0][1]['name']}", 40, [(16, old[0][0])], k)
    fu = [kv for lv in (50, 40, 30, 20) for kv in by(lambda v: v["equip"] in AV_SLOT and v["equip"] not in ("INVTYPE_TRINKET",) and v["stats"],
                                                       lv, unc=True, forever=True)]
    fu = sorted(fu, key=lambda kv: kv[1]["uncounted"] == ["set"])   # an effect of the item itself first, a set bonus last
    if fu:
        k, f = fu[0]
        lv = max(avail(f), 10)
        old = by(lambda v: v["equip"] == f["equip"] and not v.get("forever"), lv)
        eq = [(AV_SLOT[f["equip"]], old[0][0])] if old else []
        one(f"paladin retribution, level {lv}: {f['name']} (a WoW: Forever item; its {', '.join(f['uncounted'])} effect is not counted)"
            + (f" over {old[0][1]['name']}" if old else " into an empty slot"), lv, eq, k,
            slot_note="uncounted: " + ", ".join(f["uncounted"]) + " left out of the score")
    return out


# each class's check vectors on its default leveling page pick (forever-gear-values.json "default"): its main armor, a ring, its leveling
# weapon, a wand or ranged weapon, hit near the cap, gloves, an uncounted proc, a neck, a trinket, and three WoW: Forever items
CLASS_VEC = {"mage": {"armor": 1, "weapon": ("INVTYPE_2HWEAPON",), "stat": ("intellect", "spell_power", "spell_damage", "frost_damage"),
                      "ranged": {19}},
             "priest": {"armor": 1, "weapon": ("INVTYPE_2HWEAPON",), "stat": ("intellect", "spell_power", "spell_damage", "shadow_damage"),
                        "ranged": {19}},
             "warlock": {"armor": 1, "weapon": ("INVTYPE_2HWEAPON",), "stat": ("intellect", "spell_power", "spell_damage", "shadow_damage",
                                                                               "fire_damage"), "ranged": {19}},
             "druid": {"armor": 2, "weapon": ("INVTYPE_2HWEAPON",), "stat": ("strength", "agility", "attack_power", "feral_attack_power")},
             "shaman": {"armor": 2, "armor_late": 3, "weapon": ("INVTYPE_2HWEAPON",), "stat": ("strength", "agility", "attack_power")},
             "hunter": {"armor": 2, "armor_late": 3, "weapon": ("INVTYPE_WEAPON", "INVTYPE_WEAPONMAINHAND"),
                        "stat": ("agility", "strength", "attack_power"), "ranged": {2, 3, 18}, "dual": True},
             "rogue": {"armor": 2, "weapon": ("INVTYPE_WEAPON", "INVTYPE_WEAPONMAINHAND"), "stat": ("agility", "strength", "attack_power"),
                       "dual": True},
             "warrior": {"armor": 3, "armor_late": 4, "weapon": ("INVTYPE_2HWEAPON",), "stat": ("strength", "agility", "attack_power")}}


def class_vectors(items, quest_levels, cls):
    vals_file = json.loads((HERE / "addon" / "forever-gear-values.json").read_text(encoding="utf-8"))
    entries = vals_file["classes"][cls]["leveling"]
    entry = next((e for e in entries if e.get("default")), entries[0])
    cfg = CLASS_VEC[cls]
    tag = f"{cls} {entry['spec'].lower()}"
    out = []

    def avail(v):
        if v["level"]:
            return v["level"]
        lv = []
        for s in v["sources"]:
            q = quest_levels.get(str(s.get("quest"))) or {}
            if s["kind"] == "quest" and q.get("level"):
                lv.append(q["level"])
            elif s["kind"] == "quest" and q.get("level_estimate"):
                lv.append(q["level_estimate"]["min"])
            elif s["kind"] == "world":
                lv.append(s["mob_levels"][0])
        return min(lv) if lv else 0

    def by(pred, level, unc=False, forever=False):
        c = [(k, v) for k, v in items.items() if level - 8 <= avail(v) <= level and pred(v) and bool(v.get("uncounted")) == unc
             and v["quality"] >= 2 and not v.get("classes") and bool(v.get("forever")) == forever]
        return sorted(c, key=lambda kv: (-avail(kv[1]), int(kv[0])))

    def has_stat(v):
        return any(k in v["stats"] for k in cfg["stat"])

    def one(name, level, equipped, new, hit_cur=0.0, slot_note=None, oh=False):
        e20 = entry["levels"]["20"]
        ut = e20["gear"][0][e20["unit"] + "_total"] + 15
        spk, vals = AV.lev_at(entry, level, ut)
        caps = AV.caps_for("leveling", vals, e20.get("caster", False), hit_cur=hit_cur)

        def iv(i):   # an off-hand swap: the weapon's dps as oh_weapon_dps
            x = item_vals(items[str(i)])
            if oh and "mh_weapon_dps" in x:
                x["oh_weapon_dps"] = x.pop("mh_weapon_dps")
            return x
        old = {}
        for _, iid in equipped:
            for k, v in iv(iid).items():
                old[k] = old.get(k, 0.0) + v
        dlt = AV.delta(vals, old, iv(new), caps)
        v = {"name": f"{tag}, level {level}: {name}", "class": cls, "entry": entry["build"], "mode": "leveling", "level": level,
             "unit": e20["unit"], "unit_total": ut, "current_hit_pct": hit_cur, "equipped": [{"slot": s, "item": int(i)} for s, i in equipped],
             "new": {"item": int(new)},
             "expected": {"seconds_per_kill": round(spk, 6), "gain_seconds": round(dlt, 6), "pct_faster": round(100 * dlt / spk, 6)},
             "tolerance": AV.TOLERANCE}
        if slot_note:
            v["note"] = slot_note
        out.append(v)

    def swap(label, level, pred, slot, forever=False, against=None):
        new = by(pred, level, forever=forever)
        if not new:
            return
        k, f = new[0]
        old = by(against or pred, level)
        old = [kv for kv in old if kv[0] != k]
        if old:
            one(f"{f['name']}{label} over {old[0][1]['name']}", level, [(slot, old[0][0])], k)

    chest = lambda v: v["equip"] in ("INVTYPE_CHEST", "INVTYPE_ROBE") and v["class_id"] == 4 and v["subclass_id"] == cfg["armor"] and has_stat(v)
    swap("", 23, chest, 5)
    ring = by(lambda v: v["equip"] == "INVTYPE_FINGER" and has_stat(v), 25)
    if ring:
        one(f"{ring[0][1]['name']} into an empty ring slot", 25, [], ring[0][0])
    weapon = lambda v: v["equip"] in cfg["weapon"] and "dps" in v and has_stat(v)
    swap("", 24, weapon, 16)
    if cfg.get("dual"):   # one off-hand swap (the tab scores single swaps, never a pair)
        offh = by(lambda v: v["equip"] in ("INVTYPE_WEAPON", "INVTYPE_WEAPONOFFHAND") and "dps" in v and has_stat(v), 26)
        if len(offh) >= 2:
            one(f"{offh[0][1]['name']} over {offh[1][1]['name']} in the off hand", 26, [(17, offh[1][0])], offh[0][0], oh=True,
                slot_note="off hand: its dps as oh_weapon_dps; a single swap, never a pair")
    if cfg.get("ranged"):
        swap("", 30, lambda v: v["equip"] in ("INVTYPE_RANGED", "INVTYPE_RANGEDRIGHT", "INVTYPE_THROWN") and v["subclass_id"] in cfg["ranged"]
             and "dps" in v, 18)
    hit = by(lambda v: v["stats"].get("hit_rating") and has_stat(v) and v["equip"] in AV_SLOT
             and v["equip"] not in ("INVTYPE_2HWEAPON", "INVTYPE_WEAPON"), 60)
    if hit:
        k, h = hit[0]
        same = by(lambda v: v["equip"] == h["equip"] and not v["stats"].get("hit_rating"), 60)
        one(f"{h['name']} with hit, 4% hit worn", 60, [(AV_SLOT[h["equip"]], i) for i, _ in same[:1]], k, hit_cur=4.0)
    gloves = lambda v: (v["equip"] == "INVTYPE_HAND" and v["class_id"] == 4 and v["subclass_id"] == cfg.get("armor_late", cfg["armor"])
                        and has_stat(v))
    swap("", 45, gloves, 10)
    unc = [kv for lv in (30, 40, 50) for kv in by(lambda v: v["equip"] in AV_SLOT and set(v.get("uncounted", [])) & {"proc", "equip", "use"}
                                                   and v["stats"], lv, unc=True)]
    if unc:
        k, u = unc[0]
        lv = max(avail(u), 10)
        old = [kv for kv in by(lambda v: v["equip"] == u["equip"], lv) if kv[0] != k]
        if old:
            one(f"{u['name']} (its {', '.join(x for x in u['uncounted'] if x != 'set')} effect is not counted) over {old[0][1]['name']}", lv,
                [(AV_SLOT[u["equip"]], old[0][0])], k, slot_note="uncounted: left out of the score")
    swap("", 40, lambda v: v["equip"] == "INVTYPE_NECK" and has_stat(v), 2)
    trink = by(lambda v: v["equip"] == "INVTYPE_TRINKET" and has_stat(v), 40)
    if trink:
        one(f"{trink[0][1]['name']} into an empty trinket slot", 40, [], trink[0][0])
    # WoW: Forever's own items: an armor piece, the leveling weapon, one with an uncounted effect
    armor = lambda v: v["class_id"] == 4 and v["equip"] in ("INVTYPE_CHEST", "INVTYPE_ROBE", "INVTYPE_LEGS") and v["subclass_id"] == cfg["armor"] and has_stat(v)
    fa = by(armor, 30, forever=True)
    if fa:
        k, f = fa[0]
        swap(" (a WoW: Forever item)", 30, lambda v: armor(v) and v["equip"] == f["equip"], AV_SLOT[f["equip"]], forever=True)
    swap(" (a WoW: Forever weapon)", 40, weapon, 16, forever=True)
    fu = [kv for lv in (50, 40, 30, 20) for kv in by(lambda v: v["equip"] in AV_SLOT and v["stats"], lv, unc=True, forever=True)]
    fu = sorted(fu, key=lambda kv: kv[1]["uncounted"] == ["set"])
    if fu:
        k, f = fu[0]
        lv = max(avail(f), 10)
        old = [kv for kv in by(lambda v: v["equip"] == f["equip"], lv) if kv[0] != k]
        eq = [(AV_SLOT[f["equip"]], old[0][0])] if old else []
        one(f"{f['name']} (a WoW: Forever item; its {', '.join(f['uncounted'])} effect is not counted)"
            + (f" over {old[0][1]['name']}" if old else " into an empty slot"), lv, eq, k,
            slot_note="uncounted: " + ", ".join(f["uncounted"]) + " left out of the score")
    return out


AV_SLOT = {"INVTYPE_HEAD": 1, "INVTYPE_NECK": 2, "INVTYPE_SHOULDER": 3, "INVTYPE_CHEST": 5, "INVTYPE_ROBE": 5, "INVTYPE_WAIST": 6,
           "INVTYPE_LEGS": 7, "INVTYPE_FEET": 8, "INVTYPE_WRIST": 9, "INVTYPE_HAND": 10, "INVTYPE_FINGER": 11, "INVTYPE_TRINKET": 13,
           "INVTYPE_CLOAK": 15, "INVTYPE_2HWEAPON": 16, "INVTYPE_WEAPON": 16, "INVTYPE_SHIELD": 17, "INVTYPE_WEAPONMAINHAND": 16,
           "INVTYPE_WEAPONOFFHAND": 17, "INVTYPE_HOLDABLE": 17, "INVTYPE_RANGED": 18, "INVTYPE_RANGEDRIGHT": 18, "INVTYPE_THROWN": 18}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*", default=["paladin"])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--no-forever", action="store_true", help="leave WoW: Forever's own items out (version 1)")
    ap.add_argument("--out", help="write here instead of the add-on's path")
    ap.add_argument("--why", action="store_true", help="print why each raid-gated quest or craft was left out")
    a = ap.parse_args()
    for c in a.classes:
        if c not in EQUIP:
            sys.exit(f"{c}: no equip rule yet (EQUIP)")
    global FOREVER
    FOREVER = not a.no_forever
    items, quests, npcs, dungeons, stat_from = build(a.classes)
    if len(a.classes) != 1:
        sys.exit("one class per file (forever-gear-leveling-<class>.json)")
    cls = a.classes[0]
    hr = horde_removal(items, quests, npcs)
    print(f"Horde removal: {hr['ways']} ways, {len(hr['items_left'])} items left with no way, {hr['items_lost_a_way']} items lost a way, "
          f"{hr['quests']} quest records, {hr['npcs']} npc records ({hr['npcs_kept']} Horde npcs kept: a drop's creature)", flush=True)
    vec = vectors(items, quests) if cls == "paladin" else class_vectors(items, quests, cls)
    horde_check(items, quests, npcs, vec)
    note = (f"Items every class in 'classes' can equip at required level 1-60, for the Alliance (since 2026-12-14 Horde quests and Horde vendors are left out, and an item only they gave), with a quest, vendor, dungeon boss or rare, "
            f"craft or world-drop source; 'learned_at' gives the armor the class learns later (Mail or Plate Mail at 40: such an item is "
            f"worn from then, whatever its own level). Stats in forever-gear-values.json's keys and units (rating points; spell lines split as the "
            f"tooltip shows them; armor is the whole armor; weapon damage in dps). Stats from the WoW: Forever client's item tables "
            f"(ItemSparse {USED_BUILDS.get('ItemSparse', ITEM_BUILD)}: {stat_from['client']} items), else the wowsims/forever simulator's "
            f"item database ({stat_from['simulator']}), else Classic's item table and its equip spells read as stats "
            f"({stat_from['classic']} items, marked classic_stats). An npc's 'side' (extra field) is read from its faction template; "
            f"'title' is its subtitle. Drop chances are Classic's (basis classic); trash drops under 1% and dungeon chests are left out "
            f"(summoned bosses are in since 2026-12-14, as bosses), as are random-suffix items, grey items, white items no vendor or boss gives, relics with no stat, off-hand "
            f"weapons for a class that does not dual wield, PvP and raid rewards (a quest or craft is a raid reward when it needs what only "
            f"a raid gives: Head of Onyxia, Fiery Core, Primal Bat Leather, the chains after them), the battleground "
            f"quartermasters' stock, vendor rows with a condition (an event, a quest done, a standing through the condition table) and "
            f"raid factions' wares and quests that need a raid faction's standing; a standing on the item itself is kept as the vendor source's rep. "
            f"A quest that exists only during a world event (Classic's game_event tables: the event names the quest, or every npc or object "
            f"that gives it or takes it spawns only then, or its earlier part is an event's) carries 'event', worded to follow 'only during'; "
            f"whether and when WoW: Forever runs Classic's events is unknown. An npc that spawns only during an event carries 'event' too. "
            f"'needs' lists what a quest's hand-in asks that a character cannot simply go and do: a minimum standing, a rare catch (an item "
            f"only fishing gives), and every item a repeatable or an event's quest asks for. A quest with no level of its own gets a "
            f"level_estimate as Forever's own quests do. An outdoor npc of Classic's carries Classic's rank (rank_basis classic: normal, "
            f"elite, rare for a rare or rare elite, boss). A binding is the client's, else Classic's "
            f"(bind_basis classic) for an item Forever did not re-make; an item Forever re-made (its quality or required level moved, "
            f"marked remade) with no client row has none. " + (
            f"WoW: Forever's own items (ids 100000 and up, marked forever) come from the simulator's item database, which names their "
            f"source (a boss and zone, a quest, a vendor, a reputation, a craft) but no drop chance, quest level or position: their drops "
            f"have no chance, their quests a level_estimate (from the item's required level, the zone's range, or the item level), their "
            f"npcs no position unless the npc is one of Classic's with a CMaNGOS spawn, and a dungeon of Forever's own its levels from its "
            f"items (levels_estimated). A drop the database names no npc for gives its dungeon or zone; a reputation reward with no vendor named "
            f"is a vendor source with its rep and no npc; a craft has no skill (the client holds none). An item whose required level "
            f"neither the client nor the database holds is marked level_unknown and keeps only its quest and dungeon sources. PvP, battleground, raid and raid-faction rewards and items the database names no source for are "
            f"left out; {stat_from.get('forever_absent', 0)} Forever items the client lists are not in the simulator's database at all. "
            if FOREVER else f"Version 1 holds Classic's items and quests only: WoW: Forever's own items (ids 100000 and up) and quests "
            f"(90000 and up) are not in it yet. ") + f"Nothing "
            f"from the RestedXP guides, the user's auction history or characters, or Wowhead's live counts.")
    # (2026-12-10, the Delegator) the values file the vectors were scored on: addon_values.py refuses to finish while a class's file names
    # another one (the 2026-12-05 vectors had stood under the values of 2026-12-10)
    values_made = json.loads((HERE / "addon" / "forever-gear-values.json").read_text(encoding="utf-8")).get("made")
    o = {"version": VERSION, "made": datetime.date.today().isoformat(), "values_made": values_made, "client_build": data_build.BUILD,
         "sample": False, "note": note,
         "credits": CREDITS, "classes": a.classes, "forever_items": FOREVER and any(v.get("forever") for v in items.values()),
         "forever_items_missing": stat_from.get("forever_absent", 0) if FOREVER else 0,
         "learned_at": LEARNED_AT.get(cls, []),
         "forever_quests": FOREVER and any(q.get("checked") == "forever" and q.get("level_unknown") for q in quests.values()), "items": items, "quests": quests, "npcs": npcs, "dungeons": dungeons, "vectors": vec}
    import collections
    print(f"items {len(items)}, quests {len(quests)}, npcs {len(npcs)}, dungeons {len(dungeons)}, vectors {len(vec)}; stats {stat_from}")
    print("sources", collections.Counter(s["kind"] for it in items.values() for s in it["sources"]))
    txt = json.dumps(o, indent=1, ensure_ascii=False) + "\n"
    if a.write or a.out:
        import addon_privacy
        addon_privacy.check(o, f"forever-gear-leveling-{cls}.json")
    print(f"{len(txt.encode('utf-8')) / 1e6:.2f} MB as indented JSON, {len(json.dumps(o, separators=(',', ':'), ensure_ascii=False)) / 1e6:.2f} MB compact")
    for v in vec:
        print(f"  {v['name']}: {v['expected']['pct_faster']:.3f}%")
    if a.write or a.out:
        out = pathlib.Path(a.out) if a.out else OUT.with_name(f"forever-gear-leveling-{cls}.json")
        out.write_text(txt, encoding="utf-8", newline="\n")
        print("wrote", out)


if __name__ == "__main__":
    main()
