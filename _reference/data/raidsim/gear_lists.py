"""The three gear lists (2026-11-22): True BiS, True Pre-BiS and Easy Pre-BiS, for items and for enchants and other modifiers.

The user, 2026-11-22, first-hand to the audit session, after a community Survival list beat our Pre-BiS set by 2.8%:
- "True BiS": "all obtainable items like PvP rewards, raids, dungeons, 0.5 quest chain, etc.";
- "True Pre-BiS": "everything that doesn't include raids";
- "Easy Pre-BiS": "things just like dungeons and quests and doesn't include recipes and using the AH";
- "As for enchants and gear modifiers it should work the same way."; "All BoE's should also count if you can buy off the AH";
  Alterac Valley is open; the Tier 0.5 chain works;
- "Molten Core is not in Forever right now. No raid is. And the only raids coming are the 3 you mentioned. So only use their loot tables
  for now" (The Barrow Deeps, Hyjal Summit, Onyxia's Lair, 2026-12-09).
The audit session's six readings, accepted by the user ("Yes I like it"): (1) raids are those three, world bosses are raids, content
not in the game stays out; (2) PvP rank gear in both true lists, labelled; (3) raid-material crafts and raid quest rewards are raid
items; (4) Easy = dungeon drops, one-time quest rewards (Alterac Valley's included), reputation to Honored; not crafts, the auction
house, Tier 0.5, Exalted or event-currency vendors; (5) Easy enchants = trainer-taught and quest modifiers; (6) one-faction items show
the other faction's alternative.

The internal keys stay the tiers' (gear_tiers, the records, the set files): "bis" = True BiS, "prebis" = True Pre-BiS, "dungeon" =
Easy Pre-BiS. ITEM_KINDS and ENCHANT_KINDS below are the rules: every source of an item (or an enchant) is one kind, an item is in a
list when one of its kinds is, and `--table` prints them as implemented.

    python _reference/data/raidsim/gear_lists.py --table [--counts]
"""
import argparse
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE)]
import bind_types as BT  # noqa: E402
import wear_skill  # noqa: E402

LISTS = ("bis", "prebis", "dungeon")
LABEL = {"bis": "True BiS", "prebis": "True Pre-BiS", "dungeon": "Easy Pre-BiS"}
RULES = "lists-2026-12-11"   # the rules a set was made under (written into each set's record; the pages label a set by it)
# changes made under a label without bumping it (2026-11-24, the audit session's ruling: the label plus its amendments describes every set
# on the pages; the label is bumped at the next full make with the amendments folded in). gear_check --lists-final runs list_guard on every
# list file, so a set an amendment rules out fails it.
AMENDMENTS = {"lists-2026-11-23b": [
    {"date": "2026-11-24", "kind": "quest_tickets", "change": "Darkmoon Faire ticket turn-ins above 1,199 tickets (Orb and Amulet of the "
     "Darkmoon) out of Easy Pre-BiS; the True lists keep them",
     "sets": "the six Easy Pre-BiS sets that held one re-made (Feral Combat, Hybrid Discipline/Holy, Affliction, Destruction, Hybrid "
     "Affliction/Destruction, and the bear tank's), with their side sets",
     "why": "1,200 tickets is weeks of turn-ins on the weeks the Faire is in town: not something you can count on, Easy's definition "
     "(the audit session's page read, item 8)"},
], "lists-2026-12-11": [
    {"date": "2026-12-11", "kind": "raid_not_seen, summon_boss", "change": "a raid's item is in True BiS only once a drop of it is counted on the live "
     "game; the Abyssal lords' items are in no list", "sets": "every list made again in the combined gear run",
     "why": "the Delegator's kill-seen rule; the user, of the Abyssal lords: \"I don't think they are killable yet\""},
    {"date": "2026-12-11", "kind": "quest_traded, rep_above_honored, dungeon_drop_easy", "change": "Malyfous Darkhammer's three turn-ins and "
     "Greater Friend of the Library's rewards out of Easy; a Forever dungeon's drop whose chance the live page gives counts by that chance",
     "sets": "every list made again in the combined gear run", "why": "the pins of December list those quests and drops as plain sources"},
]}
T, P, E = "bis", "prebis", "dungeon"
ALL3, TRUE2, BIS, NONE = frozenset((T, P, E)), frozenset((T, P)), frozenset((T,)), frozenset()
# Honor-rank gear's own scope (2026-11-23, the user's approval of the audit session's recommendation: "Battleground reputation rewards stay
# in the main True Pre-BiS and True BiS sets, marked PvP. Honor-rank gear ... is not in the main set. It appears as a short 'if you have the
# rank' variant under the list"): pseudo-lists only the rank variants' makes admit (gear_tiers.pool_of(..., rank=True), the rank phase)
RANK = frozenset(("prebis-rank", "bis-rank"))

NEW_RAIDS = {"The Barrow Deeps", "Barrow Deeps", "Hyjal Summit"}   # no zone of theirs in the database at the pin of 2026-11-22
LATER_RAIDS = {"Blackwing Lair", "Zul'Gurub", "Ahn'Qiraj", "Ruins of Ahn'Qiraj", "Temple of Ahn'Qiraj", "Gates of Ahn'Qiraj", "Naxxramas"}
MC_ZONE, ONY_ZONE, MC_QUEST_ZONE, ONY_QUEST_ZONE = "Molten Core", "Onyxia's Lair", 2717, 2159
MC_MATS = {17010: "Fiery Core", 17011: "Lava Core", 17012: "Core Leather", 17203: "Sulfuron Ingot"}
ONY_MATS = {15410: "Scale of Onyxia"}
ONY_MADE = {"Onyxia Scale Cloak", "Onyxia Scale Breastplate"}   # gear_opt.PHASE1_RAID_MADE's Onyxia part; the rest is Molten Core's
# battlegrounds (the database's vendors and reputations; the user confirmed Alterac Valley, the database dates Warsong Gulch's and Arathi
# Basin's rewards phase 1, i.e. in the game now)
BG_VENDORS = {"Grunnda Wolfheart": "Alterac Valley", "Jekyll Flandring": "Alterac Valley", "Gaelden Hammersmith": "Alterac Valley",
              "Thanthaldis Snowgleam": "Alterac Valley", "Kelm Hargunth": "Warsong Gulch", "Illiyana Moonblaze": "Warsong Gulch",
              "Samuel Hawke": "Arathi Basin", "Rutherford Twing": "Arathi Basin"}
BG_FACTIONS = {729: "Alterac Valley", 730: "Alterac Valley", 889: "Warsong Gulch", 890: "Warsong Gulch", 509: "Arathi Basin",
               510: "Arathi Basin",
               # (2026-11-24, the audit session's ruling on the client check) Forever's own battleground: BattlemasterList 1157 "Darkspear
               # Islands" (instance type 3, levels 30-60, 8-15 players, a call-to-arms world state like Warsong Gulch's and Arathi
               # Basin's), Map 2997; both factions' parents are Alliance Forces 891 / Horde Forces 892, as for every battleground faction;
               # their quests are QuestInfo 41 "PvP" (Wowhead). Client 71091's tables on wago.tools, read 2026-11-24
               2798: "Darkspear Islands", 2799: "Darkspear Islands"}
HONOR_VENDORS = {"Mokvar", "Deliana", "Ironforge Guard", "Kor'kron Elite", "Sergeant Ba'sha", "Master Sergeant Biggins", "Officer Areyn",
                 "Sergeant Major Clate", "Lady Palanseer", "Lieutenant Jackspring", "Sergeant Thunderhorn"}
EVENT_VENDORS = {"Lhara": "the Darkmoon Faire"}
CLIENT_HONORED = 5   # ItemSparse MinReputation: 4 Friendly, 5 Honored, 6 Revered, 7 Exalted
QUEST_REVERED = 21000   # Classic's quest_template RequiredMinRepValue at Revered (3,000 Friendly, 9,000 Honored, 42,000 Exalted)
# Forever's raid materials (2026-11-23, the audit session from Wowhead's Forever pages; the client's tooltips): a craft whose client
# reagents hold one is a raid item (the accepted reading 3), True BiS from 2026-12-09. Only this reagent's tooltip names the new raids.
NEW_RAID_MATS = {274030: "Malleable Essence of Nature (disenchanted from Hyjal Summit and Barrow Deeps items)"}
# The user's answers (2026-11-23, first-hand to the audit session, which put the three questions):
# - "Yes, I don't consider Upper Blackrock Spire a raid. It's within the dungeon and quests realm": its bosses' drops and the quests whose
#   objective is inside it are in Easy Pre-BiS (the user's decision; the switch stays for the record);
UBRS_EASY = True
# quests whose turn-in item comes from the auction house (2026-11-23, the audit session's rule): the Darkmoon Faire's four deck quests
# (Classic's ids; the deck is eight cards that drop rarely in the world and are traded); their rewards are True lists only
TURNIN_GATHER = {(7, 9): "a herb (herbalism)", (7, 7): "metal or stone (mining)", (7, 6): "leather (skinning)"}
TICKETS_EASY_MAX = 1199   # (2026-11-24, the audit session's page read item 8) a Darkmoon ticket reward above this is True lists only
# (2026-12-11) and Malyfous Darkhammer's three: Arcanite Bars or Thorium and The Beast's skinned hide (quest_geo.csv's objectives; the bars
# are class 7 subclass 0 in Classic's item table, which TURNIN_GATHER misses), in the database as plain quests since the pins of December
TRADED_TURNIN_QUESTS = {5063: "Cap of the Scarlet Savant", 5067: "Leggings of Arcana", 5068: "Breastplate of Bloodthirst", 7907: "Darkmoon Beast Deck", 7927: "Darkmoon Portals Deck", 7928: "Darkmoon Warlords Deck", 7929: "Darkmoon Elementals Deck"}
# - Warsong Gulch and Arathi Basin "Yes they are" open, with their reputation vendors: all three battlegrounds follow one rule (the audit
#   session's reading): rewards up to Honored in Easy (battleground_easy, marked PvP), Revered and Exalted in the True lists, a standing no
#   source gives out of Easy. True open, None as the database dates them (the True lists), False closed (no list);
BG_OPEN = {"Alterac Valley": True, "Warsong Gulch": True, "Arathi Basin": True,
           # not confirmed open (2026-11-24): waits for the research and the user's word; None = the True lists only, PvP-labelled
           # open by the known sources (2026-11-24, the audit session's web research: Blizzard's preview of 2026-10-07, three
           # guides on the marks farm); not confirmed by the user
           "Darkspear Islands": True}
# - which honor ranks and rank gear a player can have now: "Not sure". The rank gear the database dates phase 1 stays in both True lists,
#   marked PvP, with a non-PvP alternative (pvp_alternatives); no rank cap is guessed (the launch checklist asks).

STANDING_FROM = ("the standing, in this order: the client's MinReputation when set (empty on the Alterac Valley rewards that ask "
                 "Honored to Exalted), Classic's item_template RequiredReputationRank, else Classic's vendor condition (npc_vendor "
                 "condition_id, type 5: where the dump keeps the Warsong Gulch gates), the database's rep source, Wowhead's Forever "
                 "tooltip from the archive (bind_types.WOWHEAD_REP; nothing left to pull at this pin)")
# (kind, lists, what it is, where the fact comes from): items
ITEM_KINDS = [
    ("dungeon_drop_easy", ALL3, "a named creature's drop in a dungeon at about one run in twelve or better by live drop counts where there are "
     "enough (300 kills of the creature: 8% a run, its kill rate times its share of runs; lists-2026-11-25, the audit session's ruling 2; "
     "per run since 2026-11-30, the audit session: the bar had been scaled by the share too), otherwise "
     "Classic's table at 10% a run or more (since 2026-11-23b, the user's approval: the "
     "chance a kill times the creature's chance to be in the run, every such creature of the dungeon together; the Blackrock Depths "
     "arena's six bosses one run in six, the rule's figure; a key or event boss every group can do counts as there; before, 5% a kill), "
     "Upper Blackrock Spire's bosses included (the user: \"I don't consider Upper Blackrock Spire a raid\"); the chance must be known "
     "(since 2026-11-23, the audit session's G13: the creature's own row, spawned or summoned, else the item's best row in the dungeon, a "
     "chest included)",
     "database drop (zone, creature); cmangos dungeon_loot.csv chance (drop_chance)"),
    ("dungeon_drop", TRUE2, "any other dungeon drop: trash, drops under 10% a run or of unknown chance (unknown_chances), a class quest's "
     "summon (CLASS_SUMMONS), a rare spawn (a creature a spawn pool can leave out, or one Classic ranks rare that the dump does not "
     "spawn outright or by an event script; ENCOUNTER_RARES aside), a contested spawn (CONTESTED_SPAWNS)",
     "database drop; cmangos dungeon_loot.csv rank and spawn"),
    ("world_drop", TRUE2, "a drop in the open world (one that binds when equipped sells on the auction house)", "database drop"),
    ("quest", ALL3, "a quest reward of the game now (Alterac Valley's included; Forever's own quests count)",
     "database quest; cmangos quests.csv zone"),
    ("quest_traded", TRUE2, "a quest whose turn-in item comes from the auction house (TRADED_TURNIN_QUESTS: the Darkmoon decks), not "
     "Easy (the audit session, 2026-11-23)", "TRADED_TURNIN_QUESTS"),
    ("quest_tickets", TRUE2, "a Darkmoon Faire ticket turn-in of 1,200 tickets or more (TICKETS_EASY_MAX: Orb and Amulet of the Darkmoon): "
     "weeks of turn-ins on the weeks the Faire is in town, not something you can count on, so not Easy (the audit session, 2026-11-24)",
     "database quest name (\"<N> Tickets - <item>\")"),
    ("quest_ubrs", TRUE2, "a quest whose objective is inside Upper Blackrock Spire, only if UBRS_EASY were off (the user put the Spire "
     "in Easy, so no item takes this kind)", "cmangos quest_geo.csv objectives, quest_item_sources.csv"),
    ("tier05", TRUE2, "Tier 0.5 (the level-58 chain: 10-player Upper Blackrock Spire, the vendors' gold), and the loot of the bosses its "
     "braziers and banner summon (T05_SUMMONS, T05_CHESTS; 2026-11-23, the audit session's G13)", "item set name (gear_tiers.T05_SETS); database drop"),
    ("craft", TRUE2, "a craft whose recipe and materials the game has now (from a trainer, a vendor, a drop or a reputation)",
     "database crafted; client SpellReagents 71037 (Classic's craft_spells.csv where the client has no row)"),
    ("rep_to_honored", ALL3, "a reputation reward at Friendly or Honored", STANDING_FROM),
    ("rep_above_honored", TRUE2, "a reputation reward at Revered or Exalted, or one whose standing no source gives", STANDING_FROM),
    ("battleground_easy", ALL3, "a battleground quartermaster's or reputation's reward that a source puts at Honored or below (Alterac "
     "Valley, Warsong Gulch, Arathi Basin: the user says all three are open), labelled PvP", "database soldBy / rep; " + STANDING_FROM),
    ("battleground", TRUE2, "any other battleground reward: Revered or Exalted, or a standing no source gives, labelled PvP",
     "database soldBy / rep; " + STANDING_FROM),
    ("bg_closed", NONE, "a battleground the user says is closed (none: BG_OPEN)", "BG_OPEN"),
    ("pvp", RANK, "honor rank gear the database dates phase 1: not in the main True lists since 2026-11-23b (the user's approval: the "
     "\"if you have the rank\" variant under each True list, from a make with rank gear allowed; the user is not sure which ranks a player "
     "can hold now; no rank cap is guessed), labelled PvP", "database pvp, honor vendors"),
    ("vendor", TRUE2, "a vendor's stock for gold or a currency", "database soldBy"),
    ("dungeon_currency", TRUE2, "a currency vendor's stock whose currency dungeon bosses drop (CURRENCY_VENDORS: Pix Xizzix in Booty Bay, "
     "Tarnished Undermine Reals from the bosses of Blackrock Depths, Blackrock Spire, Scholomance, Stratholme and the Temple of "
     "Atal'Hakkar); the True lists until the Reals a boss drops are known (the audit session, 2026-11-23)",
     "database soldBy; Wowhead Forever's vendor and currency pages, read by the audit session 2026-11-23"),
    ("auction", TRUE2, "no source in the database, binds when equipped and Classic's world creatures drop it: the auction house; or "
     "(2026-11-30, the audit session's ruling: an item listed on the auction house is seen on the live game; \"never seen\" needs both no "
     "Wowhead source and no auction listing) no source on the live game's data and listed in the user's auction history (an item-sources.json "
     "auction fact): the True lists, never Easy; the page prints its usual price",
     "bind type (client ItemSparse, else Classic item_template); cmangos mob_loot.csv; item-sources.json auction facts from "
     "characters/cache/market-110.json"),
    ("vetted", TRUE2, "no source in the database, used by a launch or pre-raid preset of the simulator, item level 70 at most",
     "the simulator's presets"),
    ("onyxia", BIS, "Onyxia's Lair: her quest rewards (Dragonslayer's Signet, Onyxia Tooth Pendant, Onyxia Blood Talisman), her drops "
     "when the database lists them (none at this pin), crafts from Scale of Onyxia", "database quest / drop; cmangos reagents"),
    ("new_raid", BIS, "The Barrow Deeps and Hyjal Summit, from 2026-12-09: their drops (none in the database at this pin) and crafts "
     "from their materials (Malleable Essence of Nature: 97 Forever recipes, the Hyjal vendor's 72 item-level-61 patterns and 25 "
     "item-level-65 epics)", "database drop zone; client SpellReagents 71037; the reagent's tooltip"),
    ("molten_core", NONE, "Molten Core: its drops, its quest rewards (Rhok'delar, Lok'delar), crafts from its materials (Fiery Core, Lava "
     "Core, Core Leather, Sulfuron Ingot: Flarecore, Corehound, Molten, Fiery Chain, Dark Iron, Thorium Brotherhood's weapons). In no list: "
     "Molten Core has no date, and the user (2026-11-24): \"I believe Molten Core is planned eventually, but most likely will be "
     "different entirely\", so its Classic loot table is not assumed for Forever",
     "database drop zone / quest zone; cmangos reagents; gear_opt.PHASE1_RAID_MADE"),
    ("later_raid", NONE, "Blackwing Lair, Zul'Gurub, Ahn'Qiraj, Naxxramas: drops, quest rewards, crafts from their materials",
     "database zone; gear_opt.LATER_PREFIXES"),
    ("world_boss", NONE, "a world boss's drop (Azuregos, Kazzak, the Dragons of Nightmare): a raid, and none is in the game; since "
     "2026-12-01 any boss-class creature outside a dungeon or raid instance whose content is not live (boss_kind)",
     "gear_opt.WORLD_BOSSES; boss_kind (the creature's classification, item-sources.json)"),
    ("summon_boss", NONE, "in no list since 2026-12-11 (the user, of the Abyssal lords: \"I don't think they are killable yet\"; their kill "
     "counts on Wowhead Forever have not moved), until a kill is seen. Before: a summoned boss of live content outside any instance (the Silithus wind stones' Abyssal Council: LIVE_SUMMONS): "
     "raid-class, so True BiS only (2026-12-01, the user: \"I would count them as raids\", of the lords)",
     "boss_kind; LIVE_SUMMONS"),
    ("event", NONE, "events: the Scourge Invasion's bosses, the Darkmoon Faire's vendors, items the client ties to a holiday",
     "gear_opt.EVENT_NPCS; client RequiredHoliday"),
    ("later", NONE, "later content: the database's phase 2, a later reputation (Brood of Nozdormu), a later quest (Paragons of Power, "
     "A Collection of Heads), a raid's or Silithus's quest, a crafted-only item of item level 65+ no preset uses whose reagents the "
     "client does not give",
     "database phase; gear_opt.LATER_FACTIONS, LATER_QUESTS; gear_tiers.NO_QUEST_ZONES, CRAFTED_MAX_ILVL"),
]
ITEM_KINDS.append(("rep_unattainable", NONE, "a reputation reward at a standing the live game does not reach yet (raidsim/rep-attainable.json: "
                   "the audit session's ruling of 2026-11-24, The Watchers' Revered and Exalted first): in no list since the audit session's "
                   "amendment of 2026-11-25 (it can't be had today and has no confirmed date: a True BiS set holding it would print a number "
                   "no player can reach); the True BiS table says \"Left out, not obtainable yet\" for it",
                   "rep-attainable.json"))
ITEM_KINDS.append(("vendor_unread", TRUE2, "a vendor's stock whose requirement (gold, another currency, a standing or a rank) is not read: the "
                   "database gives a vendor row none of them (the audit session's ruling 4 of 2026-11-24); the True lists until the item's page "
                   "on the live game's data is read", "database soldBy"))
ITEM_KINDS.append(("no_live_source", NONE, "an item whose page on the live game's data shows no source (the audit session's ruling 1 "
                   "of 2026-11-25, amended the same day): in no list, True BiS included (no date and no source: the True BiS table says "
                   "\"Left out, not obtainable yet\" for it); it enters again the day a read shows a source",
                   "item-sources.json (Wowhead Forever's item pages)"))
ITEM_KINDS.append(("pvp_honor", TRUE2, "an honor purchase with no rank and no standing on the live tooltip (the audit session's ruling 3 "
                   "of 2026-11-25: Forever's Premier pieces): the True lists, PvP-labelled, out of the without-PvP sets; honor price not read",
                   "Wowhead Forever's item page (sold-by) and tooltip"))
ITEM_KINDS.append(("container", TRUE2, "inside a container whose own source is not placed (item-sources.json: the audit session's ruling of "
                   "2026-11-24, the True lists until the container is read)", "Wowhead's Forever item page (contained-in-item)"))
ITEM_KINDS.append(("raid_not_seen", NONE, "an item of the live raids (Hyjal Summit, The Barrow Deeps, Onyxia's Lair) with no drop seen on the "
                   "live game: listed, not seen yet (2026-12-11, the Delegator's kill-seen rule)", "raid-sources.json"))
ITEM_LISTS = {k: l for k, l, _, _ in ITEM_KINDS}

# (2026-12-01) THE BOSS RULE. A drop from a boss-class creature (classification 3) outside any dungeon or raid instance is raid-class:
# allowed in True BiS while its content is live (LIVE_SUMMONS), else in no list (world_boss), and never in True Pre-BiS or Easy Pre-BiS.
# The user's word, of the summoned Abyssal lords (2026-12-01 ~12:15, through the audit session): "Yes, I haven't seen anyone do them or
# even streamers or content creators. I believe they are pretty difficult to do so I would count them as raids". The user's reading (1)
# of 2026-11-23, "world bosses are raids", had been implemented as six ids (gear_opt.WORLD_BOSSES), and the live-record path
# (added_sources) never consulted them: this rule covers both paths. Classification comes from item-sources.json's facts (Wowhead
# Forever's pages, the only record that carries it). Test cases: 6109 Azuregos, 12397 Lord Kazzak, 14887-14890 the Dragons of Nightmare
# (world_boss); 15203 Prince Skaldrenox, 15305 Lord Skwol (summon_boss); 10997 Cannon Master Willey (inside Stratholme: no change).
# The Abyssal LORDS (15203, 15204, 15205, 15305) are raids on the user's word; the DUKES (15206, 15207, 15208, 15220, about five players)
# are treated the same by this rule's reach and the audit session's extension, NOT the user's word (no list holds a duke-only item today).
LIVE_SUMMONS = {15203, 15204, 15205, 15305, 15206, 15207, 15208, 15220}
# Classic's Gates of Ahn'Qiraj war bosses: they spawn only in that event, and Forever has no Ahn'Qiraj; Wowhead's "Forever" counts for them
# are Classic's (the audit session, 2026-12-01): no source at all, as the event set
WAR_BOSSES = {15818, 15740, 15741, 15742}


def npc_class():
    """{npc: classification} from item-sources.json's facts."""
    global _NPC_CLASS
    try:
        return _NPC_CLASS
    except NameError:
        pass
    _NPC_CLASS = {}
    p = pathlib.Path(__file__).resolve().parent / "item-sources.json"
    if p.exists():
        for r in json.load(open(p, encoding="utf-8")).get("items", {}).values():
            for f in r.get("facts") or []:
                if f.get("npc") and f.get("classification") is not None:
                    _NPC_CLASS[int(f["npc"])] = f["classification"]
    return _NPC_CLASS


def boss_kind(npc, classification=None):
    """The boss rule for a drop outside any dungeon or raid instance: "event" for the war bosses, "summon_boss" for a live summon,
    "world_boss" for any other boss-class creature, None for an ordinary world drop."""
    if npc in WAR_BOSSES:
        return "event"
    cl = classification if classification is not None else npc_class().get(int(npc)) if npc else None
    if cl == 3 or npc in LIVE_SUMMONS:
        return "summon_boss" if npc in LIVE_SUMMONS else "world_boss"
    return None
ADDED_KINDS = {"auction": "auction", "quest": "quest", "dungeon_drop_easy": "dungeon_drop_easy", "dungeon_drop": "dungeon_drop", "world_drop": "world_drop",
               "vendor": "vendor", "craft_recipe_not_found": "craft", "container": "container", "onyxia": "onyxia",
               "molten_core": "molten_core", "later_raid": "later_raid", "rep_above_honored": "rep_above_honored"}


_REP_CAPS = {}


def rep_capped(fid, rank):
    """The mark when a reputation requirement is above the standing the live game reaches today (raidsim/rep-attainable.json, hand-kept:
    the audit session's ruling of 2026-11-24), else None."""
    if "t" not in _REP_CAPS:
        p = pathlib.Path(__file__).resolve().parent / "rep-attainable.json"
        _REP_CAPS["t"] = {int(r["id"]): r for r in json.load(open(p, encoding="utf-8")).get("factions") or []} if p.exists() else {}
    r = _REP_CAPS["t"].get(int(fid)) if fid is not None else None
    if fid and (not r or r.get("max_standing") is None) and rank is not None:   # faction 0 = no gate
        # (2026-11-24, the audit session's rule 8, for Forever's factions; 2026-11-30, the step-2 pause: for every faction id) a faction
        # is not assumed reachable until a row says how far: Zandalar Tribe, Brood of Nozdormu and Hydraxian Waterlords had passed as
        # reachable for having a Classic id
        return f"needs {(r or {}).get('name') or 'faction ' + str(fid)} {RANKS.get(rank, rank)}: a faction with no known route yet"
    if not r or rank is None or r.get("max_standing") is None or rank <= r["max_standing"]:
        return None
    return f"needs {r['name']} {RANKS.get(rank, rank)}: not obtainable yet ({r.get('expected_change') or 'no date known'})"


_RECIPES = {}


def recipe_capped(spell):
    """The mark when every recipe that teaches a crafting spell asks a reputation standing above what the live game reaches today
    (raidsim/recipe-rep.json through rep-attainable.json; the audit session's ruling 3 of 2026-11-24), else None. A spell with no recipe
    row is a trainer's; a recipe with no gate makes the craft reachable."""
    if "t" not in _RECIPES:
        q = pathlib.Path(__file__).resolve().parent / "recipe-rep.json"
        _RECIPES["t"] = json.load(open(q, encoding="utf-8")).get("spells") or {} if q.exists() else {}
    rows = _RECIPES["t"].get(str(spell))
    if not rows:
        return None
    marks = [rep_capped(f, rk) for _, f, rk in rows]
    if any(m is None for m in marks):
        return None
    return "the recipe " + marks[0]


# (2026-11-25, the audit session's ruling 2; reason) the 10% line was drawn on Classic's table, where the class dungeon-set pieces read
# 11.1%; all 17 such pieces with live counts read 8.5-9.9% a kill (about 9.5%), so Forever's rates run about a seventh under Classic's
# table, and a line that dropped those pieces from Easy over one point would not mean what Easy means: on live counts the line is 8% a
# kill ("about one run in twelve"), from 300 kills of the creature; with fewer kills or no counts Classic's table decides at 10%
LIVE_MIN_KILLS = 300
LIVE_RUN_MIN = 0.08


def live_records():
    """{"live": {item: [dungeon facts: npc, count, outof, zones]}, "nolive": {item: fetched date}, "honor_only": {item ids}} from the
    live game's data read on Wowhead (raidsim/item-sources.json: the audit session's reads of 2026-11-24 and -25; tooltip-standing.json's
    honor_only). nolive: a page read with no source tab mapped (the audit session's ruling 1 of 2026-11-25: out of Easy and True Pre-BiS,
    True BiS only marked, re-checked by the next read)."""
    here = pathlib.Path(__file__).resolve().parent
    p = here / "item-sources.json"
    live, nolive = {}, {}
    if p.exists():
        for iid, r in json.load(open(p, encoding="utf-8")).get("items", {}).items():
            facts = [f for f in r.get("facts") or [] if f.get("kind") in ("dungeon_drop", "dungeon_drop_easy")]
            if facts:
                live[int(iid)] = facts
            if r.get("status") == "no source found" and r.get("fetched"):
                nolive[int(iid)] = str(r["fetched"])[:10]
    q = here / "tooltip-standing.json"
    honor = set(json.load(open(q, encoding="utf-8")).get("honor_only") or []) if q.exists() else set()
    return {"live": live, "nolive": nolive, "honor_only": honor}


def quest_raid():
    """{item: [kind, quest, chain part, raid item]}: quest rewards whose chain starts from or needs an item only a raid gives
    (raidsim/quest-raid-items.json, deep-runs/quest_raid_items_1125.py; the audit session's check of 2026-11-25 after Rhok'delar)."""
    p = pathlib.Path(__file__).resolve().parent / "quest-raid-items.json"
    return {int(k): v for k, v in json.load(open(p, encoding="utf-8")).get("items", {}).items()} if p.exists() else {}


def added_facts():
    """{item id: [facts]} of item-sources.json (the overlay's craft facts carry the creating spell: 2026-11-25, the raid-material rule)."""
    p = pathlib.Path(__file__).resolve().parent / "item-sources.json"
    if not p.exists():
        return {}
    return {int(k): r.get("facts") or [] for k, r in json.load(open(p, encoding="utf-8")).get("items", {}).items()}


def added_sources():
    """{item id: [(kind, detail)]} for the items the simulator's database leaves unsourced, from raidsim/item-sources.json (2026-11-24,
    the audit session's rulings: Wowhead's Forever item pages as the source of record, the client's crafts first, Classic's dump for
    Classic ids; raidsim/item_sources.py maps each source onto these kinds by the lists' own rules). A row not placed gives no kind."""
    p = pathlib.Path(__file__).resolve().parent / "item-sources.json"
    if not p.exists():
        return {}
    out = {}
    for iid, r in json.load(open(p, encoding="utf-8")).get("items", {}).items():
        ks = []
        for f in r.get("facts") or []:
            k = ADDED_KINDS.get(f.get("kind"))
            if f.get("npc") in WAR_BOSSES:   # (2026-12-01, the boss rule) no source at all
                k = "event"
            elif k == "world_drop" and f.get("npc"):   # the boss rule on the live-record path (it had never met WORLD_BOSSES)
                k = boss_kind(int(f["npc"]), f.get("classification")) or k
            if k:
                ks.append((k, f"{f.get('name')} (item-sources.json: {f.get('placed') or 'Wowhead'}"
                              + (f", {f['objectives']}" if f.get("objectives") else "") + ")"))
        if ks:
            out[int(iid)] = ks
    # (2026-12-11) the raids' items (raidsim/raid-sources.json): the Delegator's kill-seen rule; True BiS only, whatever else the file says
    for iid, r in raid_sources().items():
        k = r.get("kind")
        if k not in ("new_raid", "onyxia"):
            raise SystemExit(f"gear_lists: raid-sources.json {iid}: kind {k!r} (only new_raid and onyxia: the file is not in maker_fp)")
        if r.get("seen"):
            out[iid] = [(k, f"{r['boss']} ({r['raid']}), seen: {r['count']}")]
    return out


_RAID = {}


def raid_sources():
    """{item id: row} of raidsim/raid-sources.json (2026-12-11; the Delegator's answer to the combined run's plan): the raid items read on
    Wowhead Forever, each {name, raid, boss, npc, count, kind, seen, test, why}. `seen`: a drop of it counted on the live game by a count
    that cannot be Classic's. A listed item with no such count ("listed, not seen yet") has seen false and is in no list, whatever
    source the simulator's database gives it (item_kinds)."""
    if "v" not in _RAID:
        p = pathlib.Path(__file__).resolve().parent / "raid-sources.json"
        _RAID["v"] = {int(k): v for k, v in json.load(open(p, encoding="utf-8")).get("items", {}).items()} if p.exists() else {}
    return _RAID["v"]
# enchants and modifiers (the same rules; the reading (5) for Easy)
ENCHANT_KINDS = [
    ("taught", ALL3, "a recipe a profession trainer teaches", "cmangos trainer_spells.csv, learn_spells.csv"),
    ("easy_recipe", ALL3, "a common recipe with ordinary materials (since 2026-11-23b, the user's approval of the audit session's item 4: "
     "\"Easy takes enchants whose recipe is common and whose materials are ordinary\"): a vendor's formula with no reputation asked, a "
     "reputation's at Honored or below, or a dungeon drop at 10% a run or more; every reagent a vendor's, a disenchanting dust, essence or "
     "shard (no epic one), gathered (cloth, leather, metal and stone, herb), an elemental when EASY_ELEMENTALS, or a trainer craft from "
     "those (easy_enchant)", "client SpellReagents, ItemXItemEffect and Item class 71037 (raw/2026-11-23-wago-1.60.1.71037); "
     "gear_lists.standing; cmangos npc_vendor"),
    ("quest", ALL3, "a quest's modifier of the game now", "database quest"),
    ("vendor", TRUE2, "a formula or modifier a vendor sells", "database soldBy"),
    ("rep", TRUE2, "a reputation's formula or modifier (any standing)", "database rep"),
    ("drop", TRUE2, "a formula that drops in a dungeon or the open world", "database drop"),
    ("craft", TRUE2, "a crafted modifier (kits, scopes, spurs) not taught by a trainer", "database crafted"),
    ("vetted", TRUE2, "no source in the database, used by a pre-raid preset on that kind of item", "the simulator's presets"),
    ("onyxia", BIS, "a formula from Onyxia's Lair", "database drop zone"),
    ("new_raid", BIS, "a formula from The Barrow Deeps or Hyjal Summit, the live raids since 2026-12-09 (re-pin step 3, 2026-12-14: Enchant "
     "Weapon - Spell Power's drops there had read as a dungeon's; the Delegator: True BiS only, as the raids' items)", "database drop zone"),
    ("molten_core", NONE, "Molten Core's formulas (Enchant Weapon - Spell Power 2504, - Healing Power 2505)", "database drop zone"),
    ("later", NONE, "later content (phase 2, Zul'Gurub, Naxxramas, Ahn'Qiraj's formulas: gear_tiers.ENCHANTS_OUT), a creature type's "
     "bonus (the bench's target is an Elemental), the held scope (gear_tiers.ENCHANTS_HELD)", "database phase and zone; our lists"),
    ("event", NONE, "a world boss's or an event's drop", "gear_opt.WORLD_BOSSES, EVENT_NPCS"),
]
ENCHANT_LISTS = {k: l for k, l, _, _ in ENCHANT_KINDS}
_CTX = {}


def context(G, Tm, zones, repo):
    """What the rules read, loaded once per (zones, repo): G = the gear_opt module the pool uses, Tm = gear_tiers."""
    key = (id(zones), str(repo))
    if key in _CTX:
        return _CTX[key]
    raw = json.load(open(pathlib.Path(repo) / "assets" / "database" / "db.json", encoding="utf-8"))
    npcs = {n["id"]: n.get("name") for n in raw.get("npcs", [])}
    # (2026-12-01, the audit session's ruling) an item's brackets: the same name, item type, armor type, hand and weapon type, quality
    brackets = {}
    for it_ in raw.get("items", []):
        brackets.setdefault(bracket_key(it_), []).append(it_)
    cm = Tm.CMANGOS
    # drop chances (2026-11-23, the audit session's G13): dungeon_loot.csv, every creature with loot spawned in a dungeon or spawned nowhere
    # and every chest, by CMaNGOS's rules (dungeon_drops.csv, the planner's, holds spawned creatures at 1% or more only)
    chance, loot_rows, map_best, by_name, rank = {}, set(), {}, {}, {}
    for r in csv.DictReader(open(cm / "dungeon_loot.csv", encoding="utf-8")):
        i, it, ch, m = int(r["id"]), int(r["item"]), float(r["chance"]), int(r["map"])
        if r["source"] == "creature":
            chance[(i, it)] = ch
            loot_rows.add(i)
            loot_rows.add(r["name"])   # a name with rows (drop_chance's same-name fallback)
            by_name[(r["name"], it)] = max(ch, by_name.get((r["name"], it), 0.0))
            rank[i] = rank[r["name"]] = (r["rank"], r.get("spawn") or "")
        if m and ch > map_best.get((m, it), (0.0, None))[0]:
            map_best[(m, it)] = (ch, r["name"])
    loot_rows |= {("classic item", int(r["item"])) for r in csv.DictReader(open(cm / "item_names.csv", encoding="utf-8"))}
    quests = {int(r["quest"]): (int(r["zone_or_sort"] or 0), int(r["quest_level"] or 0), int(r["required_races"] or 0))
              for r in csv.DictReader(open(cm / "quests.csv", encoding="utf-8"))}
    reagents = {}
    for r in csv.DictReader(open(cm / "craft_spells.csv", encoding="utf-8")):
        reagents[int(r["spell"])] = {int(x.split(":")[0]) for x in (r["reagents"] or "").split(";") if x}
    world_loot = {int(r["item"]) for r in csv.DictReader(open(cm / "mob_loot.csv", encoding="utf-8"))}
    quest_rep = {int(r["quest"]): (int(r["rep_faction"]), int(r["rep_min"])) for r in csv.DictReader(open(cm / "quest_rep.csv", encoding="utf-8"))}
    trainer = {int(r["spell"]) for r in csv.DictReader(open(cm / "trainer_spells.csv", encoding="utf-8"))}
    taught = set(trainer) | {int(r["learns"]) for r in csv.DictReader(open(cm / "learn_spells.csv", encoding="utf-8")) if int(r["spell"]) in trainer}
    if not Tm.VETTED_PRE:
        raise SystemExit("gear_lists: gear_tiers.VETTED_PRE is empty: load the database through gear_tiers.load_db first")
    # quests whose objective is inside Upper Blackrock Spire: one of its bosses to kill, or an item one of them drops (Classic's dump)
    cnames = {int(r["id"]): r["name"] for r in csv.DictReader(open(cm / "source_names.csv", encoding="utf-8")) if r["kind"] == "c"}
    ubrs_ids = {i for i, n in cnames.items() if n in Tm.UBRS_BOSSES}
    item_from = {}
    for r in csv.DictReader(open(cm / "quest_item_sources.csv", encoding="utf-8")):
        if r["kind"] == "c":
            item_from.setdefault(int(r["item"]), set()).add(int(r["id"]))
    ubrs_quests = set()
    for r in csv.DictReader(open(cm / "quest_geo.csv", encoding="utf-8")):
        for part in (r["objectives"] or "").split(";"):
            k, _, rest = part.partition(":")
            oid = int(rest.split(":")[0]) if rest else 0
            if (k == "c" and oid in ubrs_ids) or (k == "i" and item_from.get(oid, set()) & ubrs_ids):
                ubrs_quests.add(int(r["quest"]))
    # quests whose turn-in needs a bought or crafted item (2026-11-23, the audit session's rule; TURNIN_GATHER): a profession's craft,
    # a gathering profession's material, a drop under 5% at its best source
    item_cls = {int(r["item"]): (int(r["class"] or 0), int(r["subclass"] or 0)) for r in csv.DictReader(open(cm / "item_names.csv", encoding="utf-8"))}
    recipe_teaches = {int(r["teaches"]) for r in csv.DictReader(open(cm / "recipe_items.csv", encoding="utf-8")) if (r["teaches"] or "").isdigit()}
    prof_made = {}
    for r in csv.DictReader(open(cm / "craft_spells.csv", encoding="utf-8")):
        if (r["creates"] or "").isdigit() and (int(r["spell"]) in taught or int(r["spell"]) in recipe_teaches):
            prof_made[int(r["creates"])] = r["name"]
    best_drop = {}
    for (_, it_), ch in chance.items():
        best_drop[it_] = max(ch, best_drop.get(it_, 0.0))
    for r in csv.DictReader(open(cm / "quest_item_sources.csv", encoding="utf-8")):
        try:
            best_drop[int(r["item"])] = max(float(r["chance"] or 0), best_drop.get(int(r["item"]), 0.0))
        except ValueError:
            pass
    traded_turnins = {}
    for r in csv.DictReader(open(cm / "quest_geo.csv", encoding="utf-8")):
        for part in (r["objectives"] or "").split(";"):
            if not part.startswith("i:"):
                continue
            iid = int(part.split(":")[1])
            why = (f"crafted ({prof_made[iid]})" if iid in prof_made else TURNIN_GATHER.get(item_cls.get(iid))
                   or (f"a drop at {best_drop[iid]:.1f}% at best" if 0 < best_drop.get(iid, 0) < 5 else None))
            if why:
                traded_turnins.setdefault(int(r["quest"]), []).append((iid, why))
    ed = _enchant_data(cm)
    ctx = {"G": G, "T": Tm, "zones": zones, "npcs": npcs, "chance": chance, "loot_rows": loot_rows, "map_best": map_best, "by_name": by_name, "rank": rank,
           "traded_turnins": traded_turnins,
           "quests": quests, "reagents": reagents,
           "world_loot": world_loot, "quest_rep": quest_rep, "taught": taught | ed["client_taught"], "bind": BT.load(), "client_reagents": BT.reagents(),
           **ed,
           "ubrs_quests": ubrs_quests, "professions": professions(repo), "added": added_sources(), "added_facts": added_facts(), "quest_raid": quest_raid(), "brackets": brackets,
           "by_id": {it_["id"]: it_ for it_ in raw.get("items", [])}, **live_records()}
    _CTX[key] = ctx
    return ctx


def _enchant_data(cm):
    """The enchant rule's data (2026-11-23b): each enchant's reagents and the reagents' client classes (bind_types
    --extract-enchant-reagents), Classic's vendor items, and the crafts that make an item (Classic's and the client's) with their reagents."""
    import bind_types as BT
    d = BT.CLIENT_REAGENTS
    er = {(int(r["effect"]), int(r["item"])): [int(x.split(":")[0]) for x in r["reagents"].split(";") if x]
          for r in csv.DictReader(open(d / "SpellReagents-enchants.csv", encoding="utf-8"))}
    ri = {int(r["item"]): ((int(r["class"] or -1), int(r["subclass"] or -1)), int(r["quality"] or 0), r["name"] or r["item"])
          for r in csv.DictReader(open(d / "reagent-items.csv", encoding="utf-8"))}
    vendor = {int(r["item"]) for r in csv.DictReader(open(cm / "item_names.csv", encoding="utf-8")) if int(r.get("vendor") or 0)}
    makes, craft_reagents = {}, {}
    for r in csv.DictReader(open(cm / "craft_spells.csv", encoding="utf-8")):
        if (r["creates"] or "").isdigit():
            makes.setdefault(int(r["creates"]), []).append(int(r["spell"]))
            craft_reagents[int(r["spell"])] = [int(x.split(":")[0]) for x in (r["reagents"] or "").split(";") if x]
    for r in csv.DictReader(open(d / "SpellReagents-crafts.csv", encoding="utf-8")):
        makes.setdefault(int(r["creates"]), []).append(int(r["spell"]))
        craft_reagents[int(r["spell"])] = [int(x.split(":")[0]) for x in (r["reagents"] or "").split(";") if x]
    # (2026-12-15, the Delegator's Q1 on mage/raid/fire.md) the client's other profession crafts: the two tables above hold Classic's crafts
    # and the crafts of the simulator database's items only, so Forever's own materials (Cerulean and Magenta Dye, Sulfuric Acid) had no
    # craft and Enchant Necklace - Spell Power read "no ordinary source". A craft no recipe item teaches is the trainer's (client_taught).
    client_taught = set()
    for c in BT.profession_crafts():
        if c["spell"] in craft_reagents:
            continue
        makes.setdefault(c["creates"], []).append(c["spell"])
        craft_reagents[c["spell"]] = c["reagents"]
        if not c["recipe"]:
            client_taught.add(c["spell"])
    return {"enchant_reagents": er, "reagent_items": ri, "vendor_items": vendor, "makes": makes, "craft_reagents": craft_reagents,
            "client_taught": client_taught}


def professions(repo):
    """{number: name} of the simulator proto's Profession enum (as raidsim/gear_links.professions reads it)."""
    import re
    txt = (pathlib.Path(repo) / "proto" / "common.proto").read_text(encoding="utf-8")
    m = re.search(r"enum Profession [{]([^}]*)[}]", txt)
    return {int(n): name for name, n in re.findall(r"([A-Za-z]+) = ([0-9]+);", m.group(1) if m else "")}


RANKS = {0: "Hated", 1: "Hostile", 2: "Unfriendly", 3: "Neutral", 4: "Friendly", 5: "Honored", 6: "Revered", 7: "Exalted"}
# Reagents to watch (the audit session, 2026-11-23): not tied to the raids by any tooltip, but Hyjal by name; an item made with one that
# a True Pre-BiS set takes is named to the audit session before the push (the launch checklist asks where they come from)
WATCH_MATS = {248822: "Death Lotus", 260823: "Dimensional Transporter - Mt. Hyjal"}


_TIPS = {}


def tooltip_standing():
    """{item id: [faction id, standing, fetched]} read on Wowhead Forever's live tooltips (raidsim/tooltip-standing.json)."""
    if "t" not in _TIPS:
        q = pathlib.Path(__file__).resolve().parent / "tooltip-standing.json"
        _TIPS["t"] = json.load(open(q, encoding="utf-8")).get("items") or {} if q.exists() else {}
    return _TIPS["t"]


def standing(it, b):
    """(faction, rank on the client's scale, source) of the reputation an item asks, in the audit session's order of trust (2026-11-23:
    Don Julio's Band asks Exalted, and the client's MinReputation is empty on it): the client's MinFactionID / MinReputation when set;
    Classic's item_template RequiredReputationFaction / Rank; the database's rep source (its RepLevel is one above the client's scale);
    else (None, None, None): unknown, which never puts an item in Easy."""
    if b.get("min_faction"):
        return b["min_faction"], b.get("min_rep", 0), "client"
    tip = tooltip_standing().get(str(it.get("id")))
    if tip and tip[0]:   # (2026-11-24, the audit session's ruling) the live tooltip's "Requires <faction> - <standing>" comes next
        return tip[0], tip[1], "Wowhead tooltip " + str(tip[2] or "")[:10]
    if b.get("classic_rep_faction"):
        return b["classic_rep_faction"], b.get("classic_rep_rank", 0), "Classic"
    if b.get("vendor_rep_faction"):   # Classic's vendor condition (the Warsong Gulch quartermasters' gates live there, not in the item)
        return b["vendor_rep_faction"], b.get("vendor_rep_rank", 0), "Classic vendor"
    reps = [s["rep"] for s in it.get("sources") or [] if s.get("rep") and s["rep"].get("repFactionId")]
    if reps:
        r = max(reps, key=lambda x: int(x.get("repLevel") or 0))
        return r["repFactionId"], int(r.get("repLevel") or 0) - 1, "database"
    if b.get("wowhead_rep_rank") is not None:   # the fourth source: Wowhead's Forever tooltip, archived (bind_types.WOWHEAD_REP)
        return b.get("wowhead_rep_faction"), b["wowhead_rep_rank"], "Wowhead"
    return None, None, None


def bg_kind(bg, to_honored):
    """A battleground reward's kind by the user's answer to question B (BG_OPEN) and the standing it asks."""
    st = BG_OPEN.get(bg)
    if st is False:
        return "bg_closed"
    return "battleground_easy" if st is True and to_honored else "battleground"


def ilvl(it):
    return it.get("scalingOptions", {}).get("0", {}).get("ilvl", 0)


# The dungeons' Classic map ids (cmangos_extract.DUNGEON_MAPS): a drop with no row for its own creature takes the item's best row in its
# dungeon's map (a chest there, such as the Gordok Tribute, or another creature). Forever's own dungeons have no Classic map.
ZONE_MAP = {"Ragefire Chasm": 389, "Wailing Caverns": 43, "The Deadmines": 36, "Shadowfang Keep": 33, "Blackfathom Deeps": 48,
            "The Stockade": 34, "Gnomeregan": 90, "Razorfen Kraul": 47, "Scarlet Monastery": 189, "Razorfen Downs": 129, "Uldaman": 70,
            "Zul'Farrak": 209, "Maraudon": 349, "Sunken Temple": 109, "The Temple of Atal'Hakkar": 109, "Blackrock Depths": 230,
            "Blackrock Spire": 229, "Dire Maul": 429, "Scholomance": 289, "Stratholme": 329}
# Summons that are not plain dungeon content (the audit session's G13, 2026-11-23): the Tier 0.5 chain's (its braziers and the Banner of
# Provocation; Jarien and Sothos's loot is the database's "Sothos and Jarien's Heirlooms") are Tier 0.5, out of Easy by the reading (4);
# a class quest's (the warlock's Dreadsteed, the paladin's Charger) needs that class in the group: True lists only.
T05_SUMMONS = {16042: "Lord Valthalak", 16080: "Mor Grayhoof", 16097: "Isalien", 16118: "Kormok", 16059: "Theldren"}
T05_CHESTS = {"Sothos and Jarien's Heirlooms"}
CLASS_SUMMONS = {14506: "Lord Hel'nurath (the warlock's Dreadsteed quest)", 14516: "Death Knight Darkreaver (the paladin's Charger quest)"}
# Rare spawns (the audit session, 2026-11-23): a creature Classic ranks rare (creature_template Rank 2 rare elite, 4 rare) is no Easy source,
# whatever its chance per kill: the chance per run is not known (Phase Blade, 50% from the Burning Felguard), unless the dump shows it
# is a set encounter (the audit session's test: "a creature in a pool with a chance or with alternatives is a rare spawn; one spawned
# outright is not"; dungeon_loot.csv's spawn column): spawned outright (Edwin VanCleef, Lord Roccor, Pyromancer Loregrain, Warder
# Stilgiss, Verek, Quartermaster Zigris, Razorfen Spearhide, and Hearthsinger Forresten at one of his four spots) or summoned by a db
# script (Urok Doomhowl, the Challenge's event). Timmy the Cruel is summoned by a C++ script the dump does not hold; the audit session
# accepted him as an encounter (ENCOUNTER_RARES). By the same test a creature a spawn pool can leave out is a rare spawn whatever its
# rank (Tsu'zee in Dire Maul, Ragglesnout in Razorfen Downs: Classic ranks them elite).
RARE_RANKS = {"2", "4"}
SET_SPAWNS = {"outright", "event script"}
# Timmy the Cruel: the dump holds no summon of his (a C++ script); the audit session's reading, from its memory of Classic and not a
# source: he appears when the square is entered (2026-11-23)
ENCOUNTER_RARES = {"Timmy the Cruel"}
# Easy's drop rule per run (2026-11-23b, the user's approval of the audit session's recommendation, "Go with all your recommendations"): the
# chance that counts is the chance one run gives the item, each creature's chance to be in the run times its drop chance a kill, every
# Easy creature of the dungeon that drops it together (per_run: 1 - prod(1 - appear x chance)); the bar is gear_tiers.RUN_MIN (10%; the
# user approved "about 10%"). The Blackrock Depths arena (the Ring of Law) fights one of its six bosses a run: one in six is the rule's
# figure (the C++ script that picks the boss is not in Classic's dump, which spawns the six "nowhere"). A boss behind a key or an event
# every group can do counts as there (Postmaster Malown, Gandling, the Atal'Hakkar dragons). A database name for several creatures every
# run kills counts each (Balcony Minibosses: the Temple of Atal'Hakkar's six minibosses, 9.33% a kill each, about 44% a run).
ARENA_BOSSES = {"Gorosh the Dervish", "Grizzle", "Eviscerator", "Ok'thor the Breaker", "Anub'shiah", "Hedrum the Creeper"}
ARENA_SHARE = 1 / 6
GROUP_CREATURES = {"Balcony Minibosses": ("Gasher", "Hukku", "Loro", "Mijan", "Zolo", "Zul'Lor")}


def per_run(parts):
    """The chance one run gives the item: 1 - prod(1 - appear x chance) over [(creature, chance a kill, appear)], 6 decimals."""
    miss = 1.0
    for _, c, a in parts:
        miss *= 1 - a * (c or 0.0)
    return round(1 - miss, 6)


def run_text(run, parts):
    """"5.8% a run (35.0% a kill, one run in six)", "44.4% a run (6 creatures, 9.3% a kill each)", "14.8% a run (2 creatures)"."""
    if len(parts) == 1:
        _, c, a = parts[0]
        return f"{run:.1%} a run" + (f" ({c:.1%} a kill, one run in six)" if a < 1 else "")
    cs = {round(c, 4) for _, c, _ in parts}
    return f"{run:.1%} a run ({len(parts)} creatures" + (f", {next(iter(cs)):.1%} a kill each)" if len(cs) == 1 else ")")
# Spawns the sources disagree on: not Easy (the audit session, 2026-11-23: "Where sources disagree the item is not Easy"); a third source (a
# Classic sniff, Wowhead Forever's kill counts against a sure boss of the same run) reopens one
CONTESTED_SPAWNS = {"Hearthsinger Forresten": "the dump's pool keeps him up at one of four spots, always; Classic ranks him rare elite "
                                              "and players knew him as not always there"}
# A vendor whose currency dungeon bosses drop (the audit session's read of Wowhead Forever, 2026-11-23: Pix Xizzix sells 54 items, every one
# for currency 3469, Tarnished Undermine Real, which 42 bosses of Blackrock Depths, Blackrock Spire, Scholomance, Stratholme and the
# Temple of Atal'Hakkar drop; how many a boss drops is not shown): {vendor: (currency, where, how you get it)}, prices {item: Reals}
# from his "Sells" list (the audit session's browser read the same day; 272400 and 272412 were not in it; the five flask recipes, 50 each,
# are not gear)
CURRENCY_VENDORS = {"Pix Xizzix": ("Tarnished Undermine Reals", "Pix Xizzix in Booty Bay", "dungeon bosses drop the Reals")}
CURRENCY_PRICES = {**{i: 100 for i in (272393, 272394, 272395, 272396, 272397, 272398, 272399, 272401, 272402, 272403, 272404, 272405,
                                       272410)},   # the belts
                   **{i: 75 for i in (272406, 272407, 272408, 272409, 272411, 272413, 272414, 272415)},   # the rings and the cloaks
                   **{i: 50 for i in range(272427, 272437)},   # the idols, totems and librams
                   **{i: 125 for i in (272437, 272438, 272439, 272440)},   # the trinkets
                   228175: 15, 228176: 15, 17010: 15, 17011: 15, 17012: 10}   # two relics, Fiery Core, Lava Core, Core Leather


def currency_text(iid, vendor):
    """The record's and the page's words for a currency vendor's item: "125 Tarnished Undermine Reals from Pix Xizzix in Booty Bay;
    dungeon bosses drop the Reals" (the audit session's wording)."""
    cur, where, how = CURRENCY_VENDORS[vendor]
    price = CURRENCY_PRICES.get(iid)
    return f"{price} {cur} from {where}; {how}" if price else f"{cur} (the price not read) from {where}; {how}"


def currency_cost(items, db):
    """What a set costs in each vendor currency (the audit session, 2026-11-23: "the page should say what the set costs in Reals"):
    {currency: total} over the set's items a currency vendor sells, and the items whose price is not read."""
    total, unpriced = {}, []
    for x in items[:17]:
        it = db.get((x or {}).get("id"))
        for s in (it or {}).get("sources") or []:
            vn = (s.get("soldBy") or {}).get("npcName")
            if vn in CURRENCY_VENDORS:
                cur = CURRENCY_VENDORS[vn][0]
                if it["id"] in CURRENCY_PRICES:
                    total[cur] = total.get(cur, 0) + CURRENCY_PRICES[it["id"]]
                else:
                    unpriced.append(it["name"])
                break
    return {"total": total, **({"unpriced": unpriced} if unpriced else {})} if total or unpriced else {}
# Drop chances Classic's dump cannot give (Forever's own loot), read from Wowhead's Forever item pages ("Dropped by": count of outof) by
# the audit session on 2026-11-23 and decided Easy there (its G13 (c) decisions): {item: (creature, count, outof)}
WOWHEAD_READ = "Wowhead Forever, read by the audit session 2026-11-23"
EASY_DECIDED = {276456: ("Black Guard Swordsmith", 120, 371), 276419: ("Crimson Hammersmith", 158, 484),
                276403: ("Crimson Hammersmith", 158, 484), 276396: ("Ezra Grimm", 131, 443), 276395: ("Ezra Grimm", 118, 443),
                276394: ("Ezra Grimm", 132, 443), 276397: ("Malor the Zealous", 242, 726), 276399: ("Malor the Zealous", 216, 726),
                276398: ("Malor the Zealous", 236, 726), 275864: ("Lord Vyletongue", 247, 1184)}


def drop_chance(iid, npc, z, ctx):
    """(chance, where it comes from) of a dungeon drop, from Classic's dump by CMaNGOS's loot rules (dungeon_loot.csv: creatures spawned
    in a dungeon or nowhere, chests, every equippable green or better at 0.1% or more): the creature's own row; else a row of a creature
    of the same name (the database's 10812 is "Balnazzar", Classic's 10812 is Grand Crusader Dathrohan and its Balnazzar 10813 holds
    the loot); else the item's best row in the dungeon's map (a chest, or another creature: the database names Cho'Rush the Observer for
    the Gordok Tribute's Tarnished Elven Ring); else 0.0 when the creature has rows and none for this item (under 0.1%); else
    (None, None): unknown."""
    if npc and (int(npc), iid) in ctx["chance"]:
        return ctx["chance"][(int(npc), iid)], None
    who = ctx["npcs"].get(npc)
    if who and (who, iid) in ctx["by_name"]:
        return ctx["by_name"][(who, iid)], None
    best = ctx["map_best"].get((ZONE_MAP.get(z), iid))
    if best:
        return best
    # "under 0.1%" only for an item Classic has: Forever's own items on a Classic creature (Idol of the Dream on Hazzas) are unknown
    if npc and (int(npc) in ctx["loot_rows"] or who in ctx["loot_rows"]) and ("classic item", iid) in ctx["loot_rows"]:
        return 0.0, None
    dec = EASY_DECIDED.get(iid)   # Forever's own loot: Wowhead's count, for the creature it names
    if dec and dec[0] == who:
        return dec[1] / dec[2], f"{WOWHEAD_READ}: {dec[1]} of {dec[2]}"
    return None, None


def dungeon_kind(it, npc, z, d, ctx, info=None):
    """(kind, detail) of a drop in a dungeon (2026-11-23, the audit session's G13: until then a drop whose chance Classic's dump did not give
    counted as Easy; 463 of the 2,548 Easy items were in by that alone): Easy needs a named creature (the database's) and a known chance
    of DROP_MIN or more; the Tier 0.5 summons' loot is tier05, a class quest's summon is a plain dungeon drop, and an unknown chance is a
    plain dungeon drop (unknown_chances lists them; EASY_DECIDED gives Wowhead's chance for the ones decided); a creature Classic ranks
    rare is no Easy source unless the dump spawns it outright or by an event script (RARE_RANKS, SET_SPAWNS, ENCOUNTER_RARES).
    2026-11-23b: the bar is per run (per_run, gear_tiers.RUN_MIN). With `info` (item_kinds) an Easy-eligible source comes back as
    dungeon_drop_easy with its creatures in info["parts"], and item_kinds applies the bar over the dungeon's sources together; without
    it, the bar applies to this source alone."""
    Tm, npcs = ctx["T"], ctx["npcs"]
    who = npcs.get(npc) or d.get("otherName") or "trash"
    if npc in T05_SUMMONS or d.get("otherName") in T05_CHESTS:
        return "tier05", f"{z}, {who} (a Tier 0.5 summon)"
    if npc in CLASS_SUMMONS:
        return "dungeon_drop", f"{z}, {CLASS_SUMMONS[npc]}"
    ch, src = drop_chance(it["id"], npc, z, ctx)
    say = ("chance unknown" if ch is None else "under 0.1%" if ch == 0 else f"{ch:.1%}" + (f" from {src}" if src else ""))
    rk, spawn = ctx["rank"].get(int(npc), ctx["rank"].get(who, ("", ""))) if npc else ("", "")
    if who in CONTESTED_SPAWNS:
        return "dungeon_drop", f"{z}, {who}, {say}, a contested spawn ({CONTESTED_SPAWNS[who]})"
    if spawn == "pool" or (rk in RARE_RANKS and spawn not in SET_SPAWNS and who not in ENCOUNTER_RARES):
        return "dungeon_drop", f"{z}, {who}, {say}, a rare spawn (" + ("a spawn pool can leave it out" if spawn == "pool" else
                                                                       f"Classic's rank; the dump spawns it: {spawn}") + ")"
    # (2026-12-11; the re-pin checklist's pool fault of 2026-12-03) Forever's own drops: since the pins of December the database names their
    # creature but no chance, and that row hid our own reading of the live page (item-sources.json: Easy by item_sources.py's rule)
    if ch is None and npc and who not in ARENA_BOSSES:
        for f in (ctx.get("added_facts") or {}).get(it["id"], []):
            if f.get("kind") == "dungeon_drop_easy" and (int(f.get("npc") or 0) == int(npc) or f.get("name") == who):
                return "dungeon_drop_easy", (f"{z}, {who}, {f.get('chance') or 0:.1%} a kill; live counts {f.get('count')}/{f.get('outof')} "
                                             "(Wowhead)")
    if not (bool(npc) and (UBRS_EASY or who not in Tm.UBRS_BOSSES) and ch is not None):
        return "dungeon_drop", f"{z}, {who}, {say}"
    if who in GROUP_CREATURES:   # each creature's own row of Classic's dump
        parts = [(m, ctx["by_name"].get((m, it["id"]), 0.0), 1.0) for m in GROUP_CREATURES[who]]
    else:
        parts = [(who, ch, ARENA_SHARE if who in ARENA_BOSSES else 1.0)]
    if info is not None:
        info.update(zone=z, who=who, parts=parts)
        return "dungeon_drop_easy", f"{z}, {who}, {say}"
    run = per_run(parts)
    return ("dungeon_drop_easy" if run >= Tm.RUN_MIN - 1e-9 else "dungeon_drop"), f"{z}, {who}, {run_text(run, parts)}"


def unknown_chances(db, ctx):
    """The dungeon drops a named creature gives whose chance no Classic row gives (the creature has no rows and the dungeon's map has no
    row for the item: Forever's own dungeons, creatures the dump lacks), not Tier 0.5 or a class quest's summon: [(item, name, quality,
    zone, creature)], the list for the G13 decisions."""
    zones, npcs = ctx["zones"], ctx["npcs"]
    out = []
    for iid, it in db.items():
        for s in it.get("sources") or []:
            d = s.get("drop") or {}
            z, npc = zones.get(d.get("zoneId")), d.get("npcId")
            if not npc or z not in ctx["T"].DUNGEONS or npc in T05_SUMMONS or npc in CLASS_SUMMONS:
                continue
            if drop_chance(iid, npc, z, ctx)[0] is None:
                out.append((iid, it.get("name"), it.get("quality"), z, npcs.get(npc)))
    return sorted(set(out), key=lambda x: (x[3], x[4] or "", x[1] or ""))


def raid_chain(kinds, iid, ctx):
    """(2026-11-25) a quest chain that needs a raid's item: the reward takes the raid's kind. Since 2026-12-11 also a reward whose own
    turn-in items drop only from raid bosses or the summoned lords and dukes (Band of the Cultist: the Abyssal Scepter), on the
    database's and the live-record path alike."""
    if iid not in (ctx.get("quest_raid") or {}):
        return kinds
    k_, q0_, q_, need_ = ctx["quest_raid"][iid]
    return [(k_, f"quest {q0_}: its chain (quest {q_}) needs item {need_}, a raid's drop") if k == "quest" else (k, d) for k, d in kinds]


# (2026-12-11) The Abyssal lords of Silithus: their Wowhead Forever kill counts stood still from 2026-11-25 to 2026-12-11 while General
# Drakkisath's went from 2,258 to 11,574, and the user: "I don't think they are killable yet". Until a kill shows, their items are no
# alternative in any list; a set that holds one keeps it, marked, until the combined gear run (page-audit S68). Re-read at each export.
UNAVAILABLE = {"why": "the Abyssal lords can't be killed yet, as far as we know", "asof": "2026-12-11"}


def unavailable(it, ctx):
    """UNAVAILABLE for an item every source of which is a summoned lord's or duke's (its drop, or a quest that asks for their drops),
    else None."""
    ks = item_kinds(it, ctx)
    lord = lambda k, d: k == "summon_boss" or (k == "later" and str(d).endswith("summon_boss"))   # noqa: E731
    return dict(UNAVAILABLE) if ks and all(lord(k, d) for k, d in ks) else None


def spell_made(f, ctx):
    """[(kind, detail)] of an item a spell with no profession skill makes (Call of Sul'thraze, Summon Thunderstrike, Imbue Blade), from
    its fact's `inputs` in item-sources.json (the client's SpellReagents for the reagents, ItemEffect and ItemXItemEffect for the item
    that casts the spell). The Delegator's rule of 2026-12-14: the item passes when every input is obtainable now by the lists' rules and
    takes the kind of its hardest input; an input with no source keeps it out (no_live_source). An input is judged by its own kinds in the
    database (item_kinds), else by the read recorded in the fact (`judged`), else by item-sources.json; where several items serve as one
    input (two ids of one casting item), the easiest counts. "Hardest": the fewest lists."""
    def lists(ks):
        return frozenset().union(*[ITEM_LISTS[k] for k, _ in ks]) if ks else NONE
    worst = None
    for grp in f["inputs"]:
        best = None
        for x, nm in zip(grp["ids"], grp["names"]):
            it_ = ctx["by_id"].get(x)
            ks = item_kinds(it_, ctx) if it_ is not None and it_.get("sources") else []
            j = (grp.get("judged") or {}).get(str(x))
            if not ks and j and j.get("kind"):
                ks = [(j["kind"], j["why"])]
            if not ks and not j:
                ks = list(ctx["added"].get(x, []))
            if ks and (best is None or len(lists(ks)) > len(lists(best[1]))):
                best = (nm, ks)
        if best is None:
            return [("no_live_source", f"made by {f.get('name')}: its {grp['need']} ({' or '.join(sorted(set(grp['names'])))}) has no source")]
        if worst is None or len(lists(best[1])) < len(lists(worst[1])):
            worst = best
    nm, ks = worst
    return [(k, f"made by {f.get('name')}; its hardest input, {nm}: {d}") for k, d in ks]


def item_kinds(it, ctx):
    """[(kind, detail)] for every source of the item (see ITEM_KINDS), the phase gate and the vetoes applied."""
    G, Tm, zones, npcs = ctx["G"], ctx["T"], ctx["zones"], ctx["npcs"]
    name, iid = it.get("name", ""), it["id"]
    b = ctx["bind"].get(iid) or {}
    if b.get("holiday"):
        return [("event", f"holiday {b['holiday']}")]
    rs_ = raid_sources().get(iid)
    if rs_ and not rs_.get("seen"):   # (2026-12-11) a raid's item with no drop seen on the live game, whatever the database says
        return [("raid_not_seen", f"{rs_['boss']} ({rs_['raid']}), listed, not seen yet")]
    if not it.get("sources") and iid in ctx.get("added", {}):   # (2026-11-24) a source the database lacks, from item-sources.json
        f_, rk_, _ = standing(it, b)   # (2026-11-25) the live tooltip's standing goes through the reputation table here too
        if rep_capped(f_, rk_):        # (the Barkskin vendor items had kept their plain vendor kind)
            return [("rep_unattainable", rep_capped(f_, rk_))]
        if name in G.PHASE1_QUEST:     # (2026-11-25, the audit session's point 4) Rhok'delar and Lok'delar need Molten Core's leaf:
            return [("molten_core", "a Molten Core quest reward (the Ancient Petrified Leaf)")]   # Wowhead's craft had made them True
        out_ = []
        for k_, d_ in ctx["added"][iid]:   # an overlay craft goes through the same raid-material rule as the database's crafts
            made_ = [f for f in (ctx.get("added_facts") or {}).get(iid, []) if f.get("inputs")] if k_ == "craft" else []
            if made_:   # (2026-12-14) an item a spell with no profession makes: judged by its inputs (spell_made)
                out_ += spell_made(made_[0], ctx)
                continue
            if k_ == "craft":
                facts_ = {str(f.get("name")): f.get("spell") for f in (ctx.get("added_facts") or {}).get(iid, [])}
                mats_ = set()
                for sp_ in facts_.values():
                    if sp_:
                        mats_ |= ctx["client_reagents"][0].get(int(sp_)) or ctx["reagents"].get(int(sp_), set())
                if mats_ & set(NEW_RAID_MATS):
                    k_ = "new_raid"
                elif mats_ & set(MC_MATS):
                    k_ = "molten_core"
                elif mats_ & set(ONY_MATS):
                    k_ = "onyxia"
            if k_ == "dungeon_drop_easy":   # (2026-11-30, the audit session) a one-in-six arena boss's drop meets the same per-run bar
                for f_ in (ctx.get("added_facts") or {}).get(iid, []):
                    if f_.get("kind") == "dungeon_drop_easy" and f_.get("name") in ARENA_BOSSES and d_.startswith(str(f_.get("name"))):
                        live_ = (f_.get("outof") or 0) >= LIVE_MIN_KILLS and f_.get("count", -1) >= 0
                        ch_ = f_["count"] / f_["outof"] if live_ else (f_.get("chance") or 0.0)
                        run_ = per_run([(f_["name"], ch_, ARENA_SHARE)])
                        if run_ < (LIVE_RUN_MIN if live_ else Tm.RUN_MIN) - 1e-9:
                            k_ = "dungeon_drop"
                            d_ = f"{d_}; {run_text(run_, [(f_['name'], ch_, ARENA_SHARE)])}, under Easy's bar"
            out_.append((k_, d_))
        return raid_chain(out_, iid, ctx)
    out, easy_src = [], []
    has_pvp = any("pvp" in s for s in it.get("sources") or [])
    for s in it.get("sources") or []:
        if "drop" in s:
            d = s["drop"]
            z, npc = zones.get(d.get("zoneId")), d.get("npcId")
            if npc in G.WORLD_BOSSES:
                out.append(("world_boss", npcs.get(npc)))
            elif npc in G.EVENT_NPCS or npc in WAR_BOSSES:
                out.append(("event", npcs.get(npc)))
            elif z == MC_ZONE:
                out.append(("molten_core", "drop"))
            elif z == ONY_ZONE or z in NEW_RAIDS:   # (2026-12-11) a raid's drop counts once a drop of it is seen (raid-sources.json)
                k_ = "onyxia" if z == ONY_ZONE else "new_raid"
                out.append((k_, f"{rs_['boss']}, seen: {rs_['count']}") if rs_ and rs_.get("seen") else ("raid_not_seen", f"{z}, not read"))
            elif z in LATER_RAIDS:
                out.append(("later_raid", z))
            elif z in Tm.DUNGEONS:
                inf = {}
                out.append(dungeon_kind(it, npc, z, d, ctx, info=inf))
                if inf:
                    easy_src.append((len(out) - 1, inf))
            else:   # (2026-12-01) the boss rule: a boss-class creature outside the instances is raid-class
                bk = boss_kind(npc)
                out.append((bk, npcs.get(npc)) if bk else ("world_drop", z or d.get("otherName") or "world"))
        elif "quest" in s:
            q = s["quest"]
            zone, _, _ = ctx["quests"].get(int(q.get("id") or 0), (0, 0, 0))
            qn = q.get("name", "")
            if zone == MC_QUEST_ZONE:
                out.append(("molten_core", "quest " + qn))
            elif zone == ONY_QUEST_ZONE or name in G.RAID_QUEST:
                out.append(("onyxia", "quest " + qn))
            elif zone in Tm.NO_QUEST_ZONES or qn.startswith(G.LATER_QUESTS):
                out.append(("later", "quest " + qn))
            elif it.get("setName") in Tm.T05_SETS:
                out.append(("tier05", qn))
            elif ctx["quest_rep"].get(int(q.get("id") or 0), (0, 0))[1] >= QUEST_REVERED:
                out.append(("rep_above_honored", f"quest {qn} asks reputation {ctx['quest_rep'][int(q['id'])][0]} at "
                            f"{ctx['quest_rep'][int(q['id'])][1]:,}"))
            elif any(k_ == "rep_above_honored" for k_, _ in ctx["added"].get(iid, ())):   # (2026-12-11) the live page's reading of the
                out.append(("rep_above_honored", qn))   # quest (Greater Friend of the Library) over the database's plain quest row
            elif not UBRS_EASY and int(q.get("id") or 0) in ctx["ubrs_quests"]:
                out.append(("quest_ubrs", qn))
            elif re.match(r"(\d+) Tickets - ", qn) and int(re.match(r"(\d+)", qn).group(1)) > TICKETS_EASY_MAX:
                out.append(("quest_tickets", qn))
            elif int(q.get("id") or 0) in TRADED_TURNIN_QUESTS or qn in TRADED_TURNIN_QUESTS.values():
                out.append(("quest_traded", qn))
            elif int(q.get("id") or 0) in ctx.get("traded_turnins", {}):   # a bought or crafted turn-in (2026-11-23)
                out.append(("quest_traded", qn))
            else:
                out.append(("quest", qn))
        elif "crafted" in s:
            sp = int(s["crafted"].get("spellId") or 0)
            cmats = ctx["client_reagents"][0].get(sp)
            if cmats is None:   # the client's other spells that make the item
                cs = [ctx["client_reagents"][0][x] for x in ctx["client_reagents"][1].get(iid, []) if x in ctx["client_reagents"][0]]
                cmats = set().union(*cs) if cs else None
            mats = cmats if cmats is not None else ctx["reagents"].get(sp, set())
            prof = ctx["professions"].get(int(s["crafted"].get("profession") or 0), "")
            if mats & set(NEW_RAID_MATS):
                out.append(("new_raid", "craft from " + ", ".join(NEW_RAID_MATS[m].split(" (")[0] for m in mats & set(NEW_RAID_MATS))))
            elif mats & set(MC_MATS) or (name in G.PHASE1_RAID_MADE and name not in ONY_MADE):
                out.append(("molten_core", "craft"))
            elif mats & set(ONY_MATS) or name in ONY_MADE:
                out.append(("onyxia", "craft"))
            elif name.startswith(G.LATER_PREFIXES):
                out.append(("later_raid", "craft"))
            elif cmats is None and ilvl(it) > Tm.CRAFTED_MAX_ILVL and iid not in Tm.VETTED_PRE:
                out.append(("later", f"craft, item level {ilvl(it)}, reagents unknown"))
            elif it.get("setName") in Tm.T05_SETS:
                out.append(("tier05", "craft"))
            elif recipe_capped(sp):
                out.append(("rep_unattainable", "craft, " + recipe_capped(sp)))
            else:
                out.append(("craft", prof))
        elif "rep" in s:
            fid = s["rep"].get("repFactionId")
            f, rank, src = standing(it, b)   # the client's or Classic's requirement before the database's (the audit's order)
            if fid in G.LATER_FACTIONS:
                out.append(("later", "reputation " + str(fid)))
            elif fid in BG_FACTIONS:
                out.append((bg_kind(BG_FACTIONS[fid], rank is not None and rank <= CLIENT_HONORED),
                            f"{BG_FACTIONS[fid]}, {RANKS.get(rank, 'standing unknown')} ({src})"))
            elif rep_capped(fid, rank):
                out.append(("rep_unattainable", rep_capped(fid, rank)))
            else:
                out.append(("rep_to_honored" if rank is not None and rank <= CLIENT_HONORED else "rep_above_honored",
                            f"reputation {fid}, {RANKS.get(rank, 'standing unknown')} ({src})"))
        elif "soldBy" in s:
            v = s["soldBy"]
            vn = v.get("npcName")
            f, rank, src = standing(it, b)
            if vn in EVENT_VENDORS:
                out.append(("event", EVENT_VENDORS[vn]))
            elif vn in BG_VENDORS:   # a quartermaster's item: Easy only when a source gives a standing up to Honored
                bg = BG_VENDORS[vn]
                out.append((bg_kind(bg, rank is not None and rank <= CLIENT_HONORED),
                            f"{bg}, {vn}, " + (f"{RANKS.get(rank, rank)} ({src})" if rank is not None else "standing unknown")))
            elif has_pvp or vn in HONOR_VENDORS:
                out.append(("pvp", vn))
            elif f in BG_FACTIONS and rank is not None:
                out.append((bg_kind(BG_FACTIONS[f], rank <= CLIENT_HONORED), f"{BG_FACTIONS[f]}, {RANKS.get(rank, rank)} ({src})"))
            elif f and rank is not None and rep_capped(f, rank):
                out.append(("rep_unattainable", rep_capped(f, rank) + f", vendor {vn}"))
            elif f and rank is not None:   # a reputation vendor's item: its standing from the client, Classic or the database
                out.append(("rep_to_honored" if rank <= CLIENT_HONORED else "rep_above_honored",
                            f"reputation {f}, {RANKS.get(rank, rank)} ({src}), vendor {vn}"))
            elif it.get("setName") in Tm.T05_SETS:
                out.append(("tier05", vn))
            elif vn in CURRENCY_VENDORS:
                out.append(("dungeon_currency", currency_text(iid, vn)))
            else:
                # (2026-11-24, the audit session's ruling 4) the database gives a vendor row no price, currency, standing or rank: until
                # the item's page on the live game's data is read (item-sources.json), its requirement is "not read"; True lists either way
                out.append(("vendor" if iid in ctx.get("added", {}) else "vendor_unread", vn))
        elif "pvp" in s:
            out.append(("pvp", "honor"))
    if rs_ and rs_.get("seen") and not any(k_ in ("new_raid", "onyxia") for k_, _ in out):   # (2026-12-11) a live raid's counted drop the
        out.append((rs_["kind"], f"{rs_['boss']}, seen: {rs_['count']}"))   # database files elsewhere (Eskhandar's Right Claw: Magmadar's)
    if not out:   # no source the database lists
        if name in G.RAID_QUEST:
            out.append(("onyxia", "quest reward (no source listed)"))
        elif name in G.PHASE1_QUEST:
            out.append(("molten_core", "quest reward (no source listed)"))
        elif iid in G.VENDOR_ITEMS:
            out.append(("vendor", "known vendor (gear_opt.VENDOR_ITEMS)"))
        else:
            if b.get("bind") == 2 and iid in ctx["world_loot"] and ilvl(it) <= G.SOURCELESS_MAX_ILVL:
                out.append(("auction", "binds when equipped; Classic's world creatures drop it"))
            if iid in Tm.VETTED_PRE and ilvl(it) <= G.SOURCELESS_MAX_ILVL:
                out.append(("vetted", "a launch or pre-raid preset"))
    # Easy's drop rule per run (2026-11-23b): every Easy-eligible source of a dungeon together, each creature once; under RUN_MIN a run,
    # a plain dungeon drop
    by_zone = {}
    for idx, inf in easy_src:
        by_zone.setdefault(inf["zone"], []).append((idx, inf))
    for z, srcs in by_zone.items():
        parts = {}
        for _, inf in srcs:
            for m, c, a in inf["parts"]:
                parts[m] = (max(c or 0.0, parts.get(m, (0.0, a))[0]), a)
        run = per_run([(m, c, a) for m, (c, a) in parts.items()])
        allp = [(m, c, a) for m, (c, a) in parts.items()]
        bar, how = Tm.RUN_MIN, ""
        lf = [f for f in (ctx.get("live") or {}).get(iid, []) if z in (f.get("zones") or [])]
        if len(parts) == 1 and len(lf) == 1 and (lf[0].get("outof") or 0) >= LIVE_MIN_KILLS and lf[0].get("count", -1) >= 0:
            # (2026-11-25) one creature with enough live kills: its live rate a kill, times its share of runs, at 8% a kill
            (m, (c, a)), = parts.items()
            lr = lf[0]["count"] / lf[0]["outof"]
            # (2026-11-30, the audit session) the bar is per run like every other boss drop's: LIVE_RUN_MIN * a had cancelled a one-in-six
            # boss's appearance out (the Ring of Law's Grips at 3.7% a run read Easy against a bar of 1.33%)
            run, bar = per_run([(m, lr, a)]), LIVE_RUN_MIN
            how = f"; live counts {lf[0]['count']}/{lf[0]['outof']} ({lr:.1%} a kill, Wowhead), Classic's table {c:.1%}"
        else:
            how = "; Classic's table" + (" (live counts too few)" if lf else "")
        for idx, inf in srcs:
            out[idx] = ("dungeon_drop_easy" if run >= bar - 1e-9 else "dungeon_drop",
                        f"{z}, {inf['who']}, {run_text(run, allp if len(allp) > 1 else inf['parts'])}{how}")
    if it.get("setName") in Tm.T05_SETS:   # a Tier 0.5 piece is Tier 0.5 whatever entry names it (the database gives some legs a pvp one)
        out = [("tier05", d) if k in ITEM_LISTS and ITEM_LISTS[k] and k not in ("onyxia", "new_raid") else (k, d) for k, d in out]
    out = raid_chain(out, iid, ctx)
    if iid in (ctx.get("nolive") or {}):   # (2026-11-25, ruling 1) no source on the live game's data: True BiS only, marked
        out = [x for x in out if x[0] in ("onyxia", "new_raid")] or [
            ("no_live_source", f"not yet seen on the live game (no source on Wowhead, read {ctx['nolive'][iid]})")]
    if iid in (ctx.get("honor_only") or ()):   # (2026-11-25, ruling 3) sold for honor, no rank and no standing on the live tooltip
        out = [("pvp_honor", "an honor purchase: no rank or standing on the live tooltip; honor price not read") if k == "pvp" else (k, d)
               for k, d in out]
    if (it.get("phase") or 1) >= 2:   # later content, but for True BiS's raids
        out = [x if x[0] in ("onyxia", "new_raid", "molten_core", "later_raid", "world_boss", "event") else ("later", "phase 2: " + x[0])
               for x in out] or [("later", "phase 2")]
    return out


def bracket_key(it):
    return (it.get("name"), it.get("type"), it.get("armorType"), it.get("handType"), it.get("weaponType"), it.get("quality"))


# (2026-12-01, the audit session's check) names left out of the rule: a top bracket needs a higher PvP rank than the bracket it would
# supersede (the client's ItemSparse RequiredPVPRank: First Sergeant's Mail Wristguards 16532 and Plate Bracers 18429 rank 9 against
# Forever's 272581 / 272580 at 0; Sergeant's Cloak 18461 rank 7 against 272451 at 0); deep-runs/bracket-check-1201.json
BRACKET_EXCLUDED = {"First Sergeant's Mail Wristguards", "First Sergeant's Plate Bracers", "Sergeant's Cloak"}


def higher_brackets(it, ctx):
    """The item's higher brackets (2026-12-01, the audit session's ruling: the battleground quartermasters sell one item in level brackets,
    Defiler's Lamellar Girdle at 28, 40, 48 and 58): the same bracket_key with a higher required level."""
    lv = it.get("reqLvl") or 0
    if it.get("name") in BRACKET_EXCLUDED:
        return []
    return [x for x in (ctx.get("brackets") or {}).get(bracket_key(it), []) if x["id"] != it["id"] and (x.get("reqLvl") or 0) > lv]


# (2026-12-11, the Delegator's ruling) the lists rank what a set is worth on every boss, and the simulator presses a use at every pull:
# an item worn for a use with a cooldown of 30 minutes or more is in no list (the pages name it in a note instead)
LONG_USE_MS = 30 * 60 * 1000


def long_use(it):
    """The longest use cooldown in ms of an item worn for that use (30 minutes or more; no stats but armor, no weapon damage), else 0."""
    cd = max([int((e.get("onUse") or {}).get("cooldownMs") or 0) for e in it.get("itemEffects") or []] or [0])
    if cd < LONG_USE_MS:
        return 0
    o = (it.get("scalingOptions") or {}).get("0") or {}
    if o.get("weaponDamageMax") or any(v for k, v in (o.get("stats") or {}).items() if str(k) != "27"):
        return 0
    return cd


# (2026-12-11) the user: "Alliance only, no friend uses Horde so it can be totally scraped". No list takes an item only the Horde can get
# (faction_of); no faction set is made (make_lists.SIDES). The 796 items of that day: deep-runs/r1211/horde-removal-1211.md.
ALLIANCE_ONLY = True


def lists_of(it, ctx):
    """The lists the item is in (a frozenset of "bis", "prebis", "dungeon"). A lower bracket of an item is in no list a higher bracket of
    it from the same source is in (2026-12-01, the audit session's ruling: same name, slot and source, a lower required level: superseded;
    a level-60 list holds the top bracket it can)."""
    q = it.get("quality", 0)
    if q < 2 or q >= 5 or it["id"] in ctx["G"].SUSPECT_ITEMS or long_use(it):
        return NONE
    if ALLIANCE_ONLY and faction_of(it, ctx) == "Horde":
        return NONE
    out, kinds = set(), set()
    for k, _ in item_kinds(it, ctx):
        out |= ITEM_LISTS[k]
        kinds.add(k)
    if out:   # a higher bracket supersedes only from the same source (a kind in common: the same quartermaster, the same craft)
        for h in higher_brackets(it, ctx):
            if kinds & {k for k, _ in item_kinds(h, ctx)}:
                out -= lists_of(h, ctx)
    return frozenset(out)


def in_list(it, lst, ctx):
    return lst in lists_of(it, ctx)


# Easy's enchant rule (2026-11-23b, item 4): the world-drop elementals (Essence of Air, Earth, Fire, Water, Undeath; Living Essence; Elemental
# Fire...) count as ordinary materials (the audit session's choice of "broad" or "strict"; Classic's extract has no per-creature rate)
EASY_ELEMENTALS = True
DISENCHANT = {10940, 11083, 11137, 11176, 16204, 10938, 10939, 10998, 11082, 11134, 11135, 11174, 11175, 16202, 16203,
              10978, 11084, 11138, 11139, 11177, 11178, 14343, 14344}
GATHERED = {(7, 5): "cloth", (7, 6): "leather", (7, 7): "metal and stone", (7, 9): "herb"}
# the gems a mining vein gives (the client files them "other", 7/11, beside raid and quest items): Malachite, Tigerseye, Shadowgem, Moss
# Agate, Lesser Moonstone, Jade, Citrine, Aquamarine, Star Ruby, Blue Sapphire, Huge Emerald, Large Opal, Azerothian Diamond (not the clams'
# pearls, not Blood of the Mountain)
MINED_GEMS = {774, 818, 1210, 1206, 1705, 1529, 3864, 7909, 7910, 12361, 12364, 12799, 12800}


def ordinary(iid, ctx, depth=0):
    """(True/False, why) for a reagent (easy_enchant): the client's item class (reagent-items.csv), Classic's vendors, the trainer's crafts."""
    c, q, n = ctx["reagent_items"].get(iid, (None, 0, str(iid)))
    if c == (7, 12) or iid in DISENCHANT:
        return (q < 4, f"{n} (disenchanting)" if q < 4 else f"{n} (an epic's disenchant)")
    if iid in ctx["vendor_items"]:
        return True, f"{n} (a vendor's)"
    if c in GATHERED or iid in MINED_GEMS:
        return True, f"{n} (gathered: {GATHERED.get(c, 'a mined gem')})"
    if c == (7, 10):
        return EASY_ELEMENTALS, f"{n} (an elemental, a world drop)"
    if depth == 0:
        for sp in ctx["makes"].get(iid, []):
            rs = ctx["craft_reagents"].get(sp) or ()
            if sp in ctx["taught"] and rs and all(ordinary(r, ctx, 1)[0] for r in rs):
                return True, f"{n} (a trainer craft from ordinary materials)"
    return False, f"{n} (no ordinary source)"


def craft_gaps(ctx):
    """[(item, name, [craft spells])] (2026-12-15, the Delegator's check after Q1): an enchant's reagent, or a reagent of the crafts that
    make one, that reads "no ordinary source" while the client lists a profession craft of it (bind_types.PROFESSION_CRAFTS) that the
    rule's craft table lacks: the table is missing data, as it was for Cerulean and Magenta Dye. A reagent whose crafts are in the table
    and still fail (a recipe item's craft, materials that are not ordinary: Frost Oil, Blackmouth Oil) is the rule's answer, not a gap.
    list_rule_tests.py fails on any."""
    crafted = {}
    for c in BT.profession_crafts():
        crafted.setdefault(c["creates"], []).append(c["spell"])
    if not crafted:   # without the extract the check would pass on nothing
        raise SystemExit(f"gear_lists.craft_gaps: no client profession crafts ({BT.PROFESSION_CRAFTS}); run bind_types.py --extract-profession-crafts")
    items = set()
    for rs in ctx["enchant_reagents"].values():
        for i in rs:
            items.add(i)
            for sp in ctx["makes"].get(i, []):
                items |= set(ctx["craft_reagents"].get(sp) or ())
    out = []
    for i in sorted(items):
        missing = [sp for sp in crafted.get(i, []) if sp not in ctx["craft_reagents"]]
        if missing and not ordinary(i, ctx)[0]:
            out.append((i, ctx["reagent_items"].get(i, (None, 0, str(i)))[2], missing))
    return out


def easy_enchant(e, ctx):
    """(True/False, why): Easy's enchant rule (2026-11-23b): a common recipe (a vendor with no reputation asked, a reputation's vendor at
    Honored or below by gear_lists.standing, a dungeon drop at 10% a run or more) and every reagent ordinary."""
    reag = ctx["enchant_reagents"].get((e["effectId"], int(e.get("itemId") or 0)))
    if reag is None:
        return False, "no reagent row"
    srcs = e.get("sources") or []
    f, r, _ = standing({"id": int(e.get("itemId") or 0), "sources": srcs}, ctx["bind"].get(int(e.get("itemId") or 0)) or {})
    if r is not None:
        rec = (r <= CLIENT_HONORED, f"a reputation's vendor at {RANKS.get(r, r)}")
    elif any("soldBy" in s for s in srcs):
        rec = (True, "a vendor's formula")
    else:
        rec, parts = (False, "no common recipe"), {}
        zones = ctx["zones"]
        for s in srcs:
            if "drop" in s and s["drop"].get("npcId") and zones.get(s["drop"].get("zoneId")) in ctx["T"].DUNGEONS:
                z, npc = zones.get(s["drop"]["zoneId"]), s["drop"]["npcId"]
                who = ctx["npcs"].get(npc) or "?"
                ch, _ = drop_chance(int(e.get("itemId") or 0), npc, z, ctx)
                if ch is not None:
                    parts.setdefault(z, {})[who] = (ch, ARENA_SHARE if who in ARENA_BOSSES else 1.0)
        for z, ps in parts.items():
            run = per_run([(m, c, a) for m, (c, a) in ps.items()])
            if run >= ctx["T"].RUN_MIN - 1e-9:
                rec = (True, f"a dungeon drop, {z}, {run:.1%} a run")
    if not rec[0]:
        return False, rec[1]
    mats = [ordinary(i, ctx) for i in reag]
    bad = [w for ok, w in mats if not ok]
    return (not bad), rec[1] + "; " + ("; ".join(bad) if bad else "ordinary materials")


def enchant_kinds(e, ctx):
    G, zones = ctx["G"], ctx["zones"]
    out = []
    if int(e.get("spellId") or 0) in ctx["taught"]:
        out.append(("taught", "trainer"))
    if not out and (e.get("phase") or 1) < 2:
        ok, why = easy_enchant(e, ctx)
        if ok:
            out.append(("easy_recipe", why))
    for s in e.get("sources") or []:
        if "drop" in s:
            d = s["drop"]
            z, npc = zones.get(d.get("zoneId")), d.get("npcId")
            if npc in G.WORLD_BOSSES or npc in G.EVENT_NPCS:
                out.append(("event", str(npc)))
            elif z == MC_ZONE:
                out.append(("molten_core", "drop"))
            elif z == ONY_ZONE:
                out.append(("onyxia", "drop"))
            elif z in NEW_RAIDS:
                out.append(("new_raid", z))
            elif z in LATER_RAIDS:
                out.append(("later", z))
            else:
                out.append(("drop", z or d.get("otherName") or "world"))
        elif "quest" in s:
            qn = s["quest"].get("name", "")
            zone = ctx["quests"].get(int(s["quest"].get("id") or 0), (0, 0, 0))[0]
            out.append(("later", "quest " + qn) if zone in ctx["T"].NO_QUEST_ZONES or qn.startswith(G.LATER_QUESTS) else ("quest", qn))
        elif "rep" in s:
            fid = s["rep"].get("repFactionId")
            out.append(("later", f"reputation {fid}") if fid in G.LATER_FACTIONS else ("rep", f"reputation {fid}"))
        elif "soldBy" in s:
            out.append(("vendor", s["soldBy"].get("npcName")))
        elif "crafted" in s:
            out.append(("craft", str(s["crafted"].get("profession") or "")))
    if not e.get("sources") and not out and (e.get("type"), e["effectId"]) in ctx["T"]._ENCH["vetted"]["prebis"]:
        out.append(("vetted", "a pre-raid preset"))
    if (e.get("phase") or 1) >= 2:
        out = [x if x[0] in ("onyxia", "molten_core", "event") else ("later", "phase 2: " + x[0]) for x in out] or [("later", "phase 2")]
    return out


def enchant_lists(e, ctx):
    out = set()
    for k, _ in enchant_kinds(e, ctx):
        out |= ENCHANT_LISTS[k]
    return frozenset(out)


# The rank titles of the honor system's gear (Classic's ranks 4-14 of each side; Forever's rank gear adds "Premier "): the database's
# PvP listing names no side and the client's race mask is -1 on Forever's, so the title is what says who can buy it (2026-11-23, the
# list test: Premier High Warlord's Blade had no Alliance alternative; its twin is Premier Grand Marshal's Longsword, the same stats).
RANK_SIDE = {"Grand Marshal": "Alliance", "Field Marshal": "Alliance", "Marshal": "Alliance", "Lieutenant Commander": "Alliance",
             "Commander": "Alliance", "Knight-Champion": "Alliance", "Knight-Captain": "Alliance", "Knight-Lieutenant": "Alliance",
             "Sergeant Major": "Alliance", "Master Sergeant": "Alliance",
             "High Warlord": "Horde", "Warlord": "Horde", "Lieutenant General": "Horde", "General": "Horde", "Champion": "Horde",
             "Centurion": "Horde", "Legionnaire": "Horde", "Blood Guard": "Horde", "Stone Guard": "Horde", "First Sergeant": "Horde",
             "Senior Sergeant": "Horde"}
RANK_TITLE = re.compile(r"^(?:Premier )?(" + "|".join(sorted(map(re.escape, RANK_SIDE), key=len, reverse=True)) + r")'s ")
# Rank 3 is "Sergeant" on both sides; its items differ by name (the audit session, 2026-11-23)
RANK_NAME_SIDE = {"Sergeant's Cape": "Alliance", "Sergeant's Cloak": "Horde"}


def faction_of(it, ctx):
    """"Alliance" or "Horde" for a one-faction item: the database's factionRestriction (1 Alliance, 2 Horde), else the client's race
    mask, else every source that names a side naming the same one (a quest's or a vendor's faction field, a reputation's factionId;
    a PvP listing and a reputation without a factionId name none and are passed over, so Outrider's Chain Leggings, sold by a Horde
    vendor and listed as PvP, is the Horde's; a drop or a craft makes the item anyone's), else, for rank gear (PvP listings only), the
    rank title in its name (RANK_SIDE) or "of the Alliance" / "of the Horde"; None otherwise (2026-11-23: until then a PvP listing or
    a reputation source made any item anyone's). Since 2026-12-11 the quests of item-sources.json count too: the database keeps one
    quest an item, and Wowhead names the other side's as well (Beastslayer's Trident, Skyfury Helm: page-audit S69)."""
    fr = it.get("factionRestriction")
    if fr in (1, 2):
        return "Alliance" if fr == 1 else "Horde"
    f = BT.race_faction((ctx["bind"].get(it["id"]) or {}).get("races"))
    if f:
        return f
    fs, srcs = set(), it.get("sources") or []
    for s in srcs:
        if "pvp" in s:
            continue
        if "rep" in s:
            if s["rep"].get("factionId") in (1, 2):
                fs.add(s["rep"]["factionId"])
            continue
        v = (s.get("quest") or s.get("soldBy") or {}).get("faction")
        if v not in (1, 2):
            return None
        fs.add(v)
    if fs and any("quest" in s for s in srcs):
        sides = {f.get("side") for f in (ctx.get("added_facts") or {}).get(it["id"], []) if f.get("kind") == "quest"}
        fs |= {1, 2} if 3 in sides else sides & {1, 2}
    if fs:
        return ("Alliance" if fs == {1} else "Horde") if len(fs) == 1 else None
    if srcs and all("pvp" in s for s in srcs):
        name = it.get("name", "")
        if name.removeprefix("Premier ") in RANK_NAME_SIDE:
            return RANK_NAME_SIDE[name.removeprefix("Premier ")]
        m = RANK_TITLE.match(name)
        if m:
            return RANK_SIDE[m.group(1)]
        for side in ("Alliance", "Horde"):
            if name.endswith(f"of the {side}"):
                return side
    return None


def _taken(items, slot, db, G):
    """What the set's other slots use up: each item's id (the set builder never wears one id twice: gear_opt.class_picker's greedy;
    the Easy Frost set wears the Alliance's and the Horde's quest rings, and each side's alternative had been the ring the other slot
    already held) and its unique-equipped keys (gear_opt.unique_keys: its id when unique, its limitCategory)."""
    out = set()
    for j, y in enumerate(items[:17]):
        if j != slot and y and y.get("id") in db:
            out |= {("id", y["id"])} | G.unique_keys(db[y["id"]])
    return out


def _uses(it, G):
    return {("id", it["id"])} | G.unique_keys(it)


def mirror_key(it):
    """What makes two items twins: slot type, hand, weapon or ranged type, armor type, speed, item level, damage and stats."""
    so = it.get("scalingOptions", {}).get("0", {})
    return (it.get("type"), it.get("handType"), it.get("weaponType"), it.get("rangedWeaponType"), it.get("armorType"), it.get("weaponSpeed"),
            so.get("ilvl"), so.get("weaponDamageMin"), so.get("weaponDamageMax"), tuple(sorted((so.get("stats") or {}).items())))


def mirrors(it, db, ctx, side):
    """`side`'s items with the same slot, type, speed, item level and stats as `it` (2026-11-23, the audit session's ruling: the client's
    other-faction field is empty for the rank weapons, and the fallback by the weights tied the Premier High Warlord's Blade, a 2.9
    sword, with the Premier Grand Marshal's Dirk, a 2.0 dagger of the same stats, and took the dagger: the Alliance swap read 942.9
    against the Horde set's 998.9)."""
    k = mirror_key(it)
    return [c for c in db.values() if c["id"] != it["id"] and faction_of(c, ctx) == side and mirror_key(c) == k]


def alternatives(cls, items, w, lst, db, ctx, G, fits):
    """The other faction's alternative for every one-faction item of a set (the reading (6)): the client's OppositeFactionItemID when
    that item is in the list, else its stat mirror on the other side (mirrors, 2026-11-23; a mismatch with the client's field is
    printed), else the best item by the set's weights `w` that fits the slot (`fits(item, slot, current item)`) and the
    other faction can use; not raced. Each side's set is built slot by slot, so an alternative never repeats a unique-equipped item
    (or a limit category) the set already wears, nor one an earlier slot's alternative took (2026-11-23, the list test: a ring's
    alternative was the signet the other ring slot held). [{slot, item, faction, for, how, alternative, alternative_value, value}]."""
    out = []
    for other in ("Horde", "Alliance"):
        f = "Alliance" if other == "Horde" else "Horde"
        work = [dict(x) if x else {} for x in items[:17]]
        for slot, x in enumerate(items[:17]):
            it = db.get((x or {}).get("id"))
            if not it or faction_of(it, ctx) != f:
                continue
            taken = _taken(work, slot, db, G)
            opp = (ctx["bind"].get(it["id"]) or {}).get("opposite")
            # (2026-11-23b) an honor-rank item's twin is an honor-rank item: it is in the rank variant's list, not the main one (Survival's
            # Premier High Warlord's Blade had found the best other item by the weights, a dagger, for its twin Premier Grand Marshal's Longsword)
            lsts = {lst, f"{lst}-rank"} if f"{lst}-rank" in lists_of(it, ctx) else {lst}
            in_lsts = lambda m: bool(lists_of(m, ctx) & lsts)   # noqa: E731
            mir = [m for m in mirrors(it, db, ctx, other) if in_lsts(m) and fits(m, slot, it) and not (_uses(m, G) & taken)]
            if opp and mir and opp not in {m["id"] for m in mir}:
                print(f"  gear_lists: {it.get('name')} ({it['id']}): the client's other-faction item is {opp}, its stat mirror "
                      f"{', '.join(m['name'] + ' (' + str(m['id']) + ')' for m in mir)}", flush=True)
            alt = db.get(opp) if opp and db.get(opp) and in_lsts(db[opp]) and not (_uses(db[opp], G) & taken) else None
            how = "the client's other-faction item" if alt else "the best other item by the weights"
            if not alt and mir:
                alt, how = mir[0], "the other side's item with the same stats"
            if not alt:
                best = None
                for cand in db.values():
                    if cand["id"] == it["id"] or cand.get("type") != it.get("type") or faction_of(cand, ctx) == f:
                        continue
                    if not fits(cand, slot, it) or _uses(cand, G) & taken:
                        continue
                    v = G.value(cand, w, slot)
                    if best is None or v > best[0]:
                        best = (v, cand)
                alt = best[1] if best else None
            if alt:
                work[slot] = dict(work[slot], id=alt["id"])
            out.append({"slot": slot, "item": it["id"], "name": it.get("name"), "faction": f, "for": other, "how": how,
                        "alternative": alt["id"] if alt else None, "alternative_name": alt.get("name") if alt else None,
                        "value": round(G.value(it, w, slot), 2), "alternative_value": round(G.value(alt, w, slot), 2) if alt else None})
    return sorted(out, key=lambda r: (r["slot"], r["for"]))


PVP_KINDS = {"pvp", "battleground", "battleground_easy", "pvp_honor"}
NEW_RAID_PAGE_NOTE = "from 2026-12-09 (made with a material from Hyjal Summit or The Barrow Deeps)"   # the audit session's wording


def admitting(it, lst, ctx):
    """The kinds that put the item in the list."""
    return {k for k, _ in item_kinds(it, ctx) if lst in ITEM_LISTS.get(k, NONE)}


def pvp_only(it, lst, ctx):
    a = admitting(it, lst, ctx)
    return bool(a) and a <= PVP_KINDS


def marks(items, lst, db, ctx):
    """{slot: {...}} the page marks a set's items with (the audit session, 2026-11-23): "pvp" for an item only PvP puts in the list (a
    rank or a battleground standing the player may not have yet), "profession" for a crafted-only item that binds when picked up (you
    must have the profession yourself)."""
    out = {}
    for slot, x in enumerate(items[:17]):
        it = db.get((x or {}).get("id"))
        if not it:
            continue
        m = {}
        if pvp_only(it, lst, ctx):
            m["pvp"] = True
        srcs = it.get("sources") or []
        if srcs and all("crafted" in s for s in srcs) and (ctx["bind"].get(it["id"]) or {}).get("bind") == 1:
            m["profession"] = ctx["professions"].get(int(srcs[0]["crafted"].get("profession") or 0), "the profession")
        if wear_skill.need(it["id"]):   # (2026-12-11, the Delegator's ruling) the client asks a profession to wear it: marked, still eligible
            m["profession"] = wear_skill.need(it["id"])[0]
        by_spell, by_item = ctx["client_reagents"]
        watch = sorted({WATCH_MATS[r] for sp in by_item.get(it["id"], []) for r in by_spell.get(sp, set()) if r in WATCH_MATS})
        if watch:
            m["watch"] = watch   # name it to the audit session before the push when a True Pre-BiS set takes it
        if any(k == "new_raid" and d.startswith("craft") for k, d in item_kinds(it, ctx)):
            m["raid_craft"] = NEW_RAID_PAGE_NOTE
        tc = type_conditioned(it)
        if tc:
            m["type_conditioned"] = tc
        if m:
            out[str(slot)] = m
    return out


# (2026-11-30, the step-2 pause; the audit session's ruling 5 of 2026-11-29) an item whose effect is conditioned on the target's creature
# type (the item's mobTypes): a named kind in the pool's data. A type-conditioned part never counts in a choice: (d2)'s page runs use, per
# entry, a target type on which no worn item's condition is on; the page line says the bonus is not counted.
MOB_TYPES = {1: "Beast", 2: "Demon", 3: "Dragonkin", 4: "Elemental", 5: "Giant", 6: "Humanoid", 7: "Mechanical", 8: "Undead"}


def type_conditioned(it):
    """{"types": [...], "text": the page line} for an item with a creature-type condition, else None."""
    t = [MOB_TYPES.get(int(x), str(x)) for x in (it.get("mobTypes") or [])]
    if not t:
        return None
    return {"types": t, "text": f"its bonus against {' and '.join(t)} is not counted in these numbers"}


def easy_violations(db, ctx):
    """Easy Pre-BiS items that ask more than Honored by any source (the client's, Classic's or the database's standing): the audit
    session's standing check (2026-11-23, 0 at 99ebe62a); gear_tiers.make and refit stop before an Easy set when it is not empty."""
    if "easy_violations" not in ctx:
        ctx["easy_violations"] = [(i, it.get("name"), RANKS.get(r, r), src) for i, it in db.items() if in_list(it, E, ctx)
                                  for _, r, src in [standing(it, ctx["bind"].get(i) or {})] if r is not None and r > CLIENT_HONORED]
    return ctx["easy_violations"]


def pvp_alternatives(cls, items, w, lst, db, ctx, G, fits):
    """For every item of a set that only PvP puts in the list: the best item of the same list by the set's weights `w` that fits the slot
    and that something else puts there (the audit session, 2026-11-23: a list leaning on rank gear the player cannot have yet needs a
    fallback); not raced. The set without PvP is built slot by slot, so an alternative never repeats a unique-equipped item (or a limit
    category) the set already wears or an earlier slot's alternative took (2026-11-23, the list test: Don Julio's Band's alternative was
    the Warden's Signet of Ferocity in the other ring slot, and both hands' was Heartseeker, which is unique).
    [{slot, item, name, alternative, alternative_name, value, alternative_value}]."""
    out = []
    work = [dict(x) if x else {} for x in items[:17]]
    for slot, x in enumerate(items[:17]):
        it = db.get((x or {}).get("id"))
        if not it or not pvp_only(it, lst, ctx):
            continue
        taken = _taken(work, slot, db, G)
        best = None
        for cand in db.values():
            if cand["id"] == it["id"] or cand.get("type") != it.get("type") or not fits(cand, slot, it) or pvp_only(cand, lst, ctx):
                continue
            if _uses(cand, G) & taken:
                continue
            v = G.value(cand, w, slot)
            if best is None or v > best[0]:
                best = (v, cand)
        alt = best[1] if best else None
        if alt:
            work[slot] = dict(work[slot], id=alt["id"])
        out.append({"slot": slot, "item": it["id"], "name": it.get("name"), "alternative": alt["id"] if alt else None,
                    "alternative_name": alt.get("name") if alt else None, "value": round(G.value(it, w, slot), 2),
                    "alternative_value": round(best[0], 2) if best else None})
    return out


def table(counts=None):
    """The rules as implemented (Markdown)."""
    mark = lambda ls, l: "in" if l in ls else "out"   # noqa: E731
    o = ["| Item source kind | True BiS | True Pre-BiS | Easy Pre-BiS | What | From |", "|---|---|---|---|---|---|"]
    o += [f"| {k} | {mark(ls, T)} | {mark(ls, P)} | {mark(ls, E)} | {what} | {src} |" for k, ls, what, src in ITEM_KINDS]
    o += ["", "| Enchant / modifier kind | True BiS | True Pre-BiS | Easy Pre-BiS | What | From |", "|---|---|---|---|---|---|"]
    o += [f"| {k} | {mark(ls, T)} | {mark(ls, P)} | {mark(ls, E)} | {what} | {src} |" for k, ls, what, src in ENCHANT_KINDS]
    for am in AMENDMENTS.get(RULES, []):
        o += ["", f"Amendment {am['date']} ({am['kind']}): {am['change']}; {am['sets']}. Why: {am['why']}."]
    if counts:
        o += ["", "Pool sizes (quality 2-4; items any class could wear): " + ", ".join(f"{LABEL[l]} {n}" for l, n in counts.items())]
    return "\n".join(o)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--counts", action="store_true", help="also load the database and count each list's items and kinds")
    a = ap.parse_args()
    counts = None
    if a.counts:
        import gear_tiers as GT
        repo = GT.R.repo_path(argparse.Namespace(repo=None))
        db, zones = GT.load_db(repo)[:2]
        ctx = context(GT.G, GT, zones, repo)
        counts = {l: sum(1 for it in db.values() if in_list(it, l, ctx)) for l in LISTS}
    if a.table:
        print(table(counts))


if __name__ == "__main__":
    main()
