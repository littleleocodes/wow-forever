"""GearCheck's list guide, layout version 2 (2026-12-10, the Delegator, for the user's "The GearCheck still has items that are missing
locations like Mage Fire Easy pre-bis"): every spec and list GearCheck carries, each item with where it comes from.

The layout is the one agreed with the Addons session on 2026-12-04 (its A-D shape: items, enchants, lists, vectors; plus world_boss,
chance_basis, second_none "not raced", second_no_auction, the Easy per-slot no-PvP line and an explicit nopvp_status per list), as in
the sample of that day (gearcheck-v2-sample-1204.json, Addons' test fixture), with the export's promises: "quality" (0-5) per item,
fallback = {items, name, why} beside second_none, per-item currency amounts on vendor sources, a quest's "done_in" place, the first
source always the one to go for (it carries page_text, the page's own words) and an item with no known source exported with sources [].

Read-only: the committed records (gear-links.json's lists, forever-gear-values.json's list block, item-sources.json's facts,
page-texts.json, the raced runner-ups under deep-runs/) and the pinned simulator's item database. Nothing is measured, raced or picked.
The lists are Values.lua's: a slot's items come from forever-gear-values.json's list block; a page row that disagrees is reported.
    python _reference/data/characters/addon_guide.py [--out FILE]     writes characters/addon/forever-gear-guide.json and prints the report
"""
import argparse
import collections
import json
import os
import pathlib
import re
import subprocess
import sys

DATA = pathlib.Path(__file__).resolve().parents[1]
ROOT = DATA.parents[1]
OUT = DATA / "characters" / "addon" / "forever-gear-guide.json"
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, encoding="utf-8", check=True).stdout


INPUTS = (DATA / "raidsim" / "gear-links.json", DATA / "characters" / "addon" / "forever-gear-values.json",
          DATA / "raidsim" / "item-sources.json", DATA / "raidsim" / "page-texts.json")


def uncommitted_inputs(status=None):
    """(2026-12-17, the Delegator) The export reads HEAD's records, so it must run after they are committed: the re-pin's lane ran it
    before step 4's commit and pushed the old pin's lists. Returns the inputs whose working copy differs from HEAD."""
    if status is None:
        status = git("status", "--porcelain", "--", *(p.relative_to(ROOT).as_posix() for p in INPUTS))
    return [ln[3:] for ln in status.splitlines() if ln.strip()]


def head(path):
    rel = pathlib.Path(path).resolve().relative_to(ROOT).as_posix()
    return json.loads(git("show", f"HEAD:{rel}"))


import gear_tables as GT  # noqa: E402

LINKS = head(DATA / "raidsim" / "gear-links.json")
GT.data = lambda: LINKS   # the committed lists
VALUES = head(DATA / "characters" / "addon" / "forever-gear-values.json")
V1 = VALUES["lists"]
SRC = head(DATA / "raidsim" / "item-sources.json")["items"]
PAGES = head(DATA / "raidsim" / "page-texts.json")["pages"]
DB = GT._items()
_DBFULL = json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"), encoding="utf-8"))
ZONE_NAME = {z["id"]: z["name"] for z in _DBFULL["zones"]}
NPC_ZONE = {n["id"]: n.get("zoneId") for n in _DBFULL["npcs"]}
NPC_NAME = {n["id"]: n.get("name") for n in _DBFULL["npcs"]}
FACTION = {f["id"]: f["name"] for f in _DBFULL.get("factions") or [] if "id" in f}
ENCH = {}
ENCH_ALL = collections.defaultdict(list)   # one effect id serves several slots (Minor Agility: a cloak, a bracer and a boot enchant)
for _e in _DBFULL["enchants"]:
    ENCH.setdefault(_e.get("effectId"), _e.get("name"))
    ENCH_ALL[_e.get("effectId")].append(_e)
SLOT_TYPE = {"head": 1, "neck": 2, "shoulders": 3, "back": 4, "chest": 5, "wrist": 6, "hands": 7, "waist": 8, "legs": 9, "feet": 10,
             "finger1": 11, "finger2": 11, "trinket1": 12, "trinket2": 12, "main_hand": 13, "off_hand": 13, "ranged": 14}


def ench_name(eid, slot, iid):
    """The enchant's name for this slot and item (the agreed rule: matched by slot plus id): the database row of the slot's item type;
    for a weapon slot the row whose enchant type fits the item (two-hand 1, shield 2, held in the off hand 5, else 0)."""
    rows = ENCH_ALL.get(eid) or []
    t = SLOT_TYPE[slot]
    cand = [e for e in rows if e.get("type") == t] or rows
    if t == 13 and len(cand) > 1:
        it = DB.get(iid) or {}
        want = 1 if it.get("handType") == 4 else 2 if it.get("weaponType") == 7 else 5 if it.get("weaponType") == 5 else 0
        cand = [e for e in cand if (e.get("enchantType") or 0) == want] or cand
    return cand[0].get("name") if cand else None
# a name the database gives two zone ids (Zul'Farrak 978 / 1176, The Shaper's Terrace 16667 / 16985): the one its creatures stand in
_npcs_in = collections.Counter(NPC_ZONE.values())
ZONE_ID = {}
for _z in sorted(_DBFULL["zones"], key=lambda z: (_npcs_in.get(z["id"], 0), "expansion" in z, -z["id"])):
    ZONE_ID[_z["name"]] = _z["id"]
# the 5-player dungeons, raids and battlegrounds by the names the database and the facts use (the database marks terrain, not instances)
INSTANCES = {"Stratholme", "Scholomance", "Blackrock Spire", "Blackrock Depths", "Dire Maul", "Blackmaw Hold", "The Shaper's Terrace",
             "Alcaz Prison", "Lower Blackrock Spire", "Upper Blackrock Spire", "Zul'Farrak", "Maraudon", "Sunken Temple",
             "The Temple of Atal'Hakkar", "Uldaman", "Scarlet Monastery", "Razorfen Downs", "Razorfen Kraul", "Gnomeregan",
             "Shadowfang Keep", "The Stockade", "Wailing Caverns", "Blackfathom Deeps", "The Deadmines", "Ragefire Chasm",
             "Onyxia's Lair", "Molten Core", "Blackwing Lair", "Zul'Gurub", "Ruins of Ahn'Qiraj", "Temple of Ahn'Qiraj", "Ahn'Qiraj",
             "Naxxramas", "The Barrow Deeps", "Hyjal Summit", "Alterac Valley", "Arathi Basin", "Warsong Gulch", "The Black Morass",
             "Old Hillsbrad Foothills", "Utgarde Keep", "Utgarde Pinnacle", "Vault of Chains", "Blackmaw Den", "Manor Mistmantle",
             "Vor'danar Prison", "The Hall of Thanes"}
# Classic's instance map ids (the cmangos dump's dungeon_quests.csv) as the database's zone ids
MAP_ZONE = {36: 1581, 33: 209, 34: 717, 43: 718, 47: 491, 48: 719, 70: 1337, 90: 721, 109: 1477, 129: 722, 189: 796, 209: 1176,
            229: 1583, 230: 1584, 249: 2159, 289: 2057, 329: 2017, 349: 2100, 389: 2437, 409: 2717, 429: 2557, 469: 2677, 509: 3429,
            531: 16076, 533: 3456, 309: 1977}
CURRENCY = {3469: "Tarnished Undermine Real", 1792: "Honor", 515: "Darkmoon Prize Ticket"}   # todo.py names 3469; the others are the client's
REP = {4: "Neutral", 5: "Friendly", 6: "Honored", 7: "Revered", 8: "Exalted"}
PROF = {1: "Alchemy", 2: "Blacksmithing", 3: "Enchanting", 4: "Engineering", 5: "Herbalism", 6: "Inscription", 7: "Jewelcrafting",
        8: "Leatherworking", 9: "Mining", 10: "Skinning", 11: "Tailoring"}
LIST = {"dungeon": "easy_prebis", "prebis": "true_prebis", "bis": "true_bis"}
SLOT_NAMES = {0: "head", 1: "neck", 2: "shoulders", 3: "back", 4: "chest", 5: "wrist", 6: "hands", 7: "waist", 8: "legs", 9: "feet",
              10: "finger1", 11: "finger2", 12: "trinket1", 13: "trinket2", 14: "main_hand", 15: "off_hand", 16: "ranged"}
DROP_FACTS = ("dungeon_drop", "dungeon_drop_easy", "world_drop", "molten_core", "onyxia", "later_raid", "not_placed")
# the list kind (a row's first kind, the page's choice) -> the source kinds that lead
LEAD = {"dungeon_drop_easy": ("drop", "world_boss"), "dungeon_drop": ("drop", "world_boss"), "world_drop": ("drop", "world_boss"),
        "onyxia": ("drop", "world_boss"), "molten_core": ("drop", "world_boss"), "later_raid": ("drop", "world_boss"),
        "new_raid": ("drop", "world_boss"), "no_live_source": ("drop", "world_boss"),
        "quest": ("quest",), "quest_ubrs": ("quest",), "quest_traded": ("quest",), "tier05": ("chain",), "craft": ("craft",),
        "rep_to_honored": ("reputation", "vendor"), "rep_above_honored": ("reputation", "quest", "vendor"),
        "rep_unattainable": ("reputation", "vendor"), "battleground_easy": ("reputation", "vendor"), "battleground": ("reputation", "vendor"),
        "pvp": ("vendor",), "pvp_honor": ("vendor",), "vendor": ("vendor",), "vendor_unread": ("vendor",), "dungeon_currency": ("vendor",),
        "auction": ("auction",)}
REPORT = {"fallback_out": [], "done_in_gap": {}, "no_source": collections.defaultdict(set), "row_vs_values": [], "container": set(), "second_dropped": [],
          "not_in_db": collections.defaultdict(set), "auction_listed": set(),
          "side_conflict": {}, "dnd_dropped": set(), "raid_craft": set(), "ewn_copied": collections.Counter(), "ench_lost": [], "renamed": {},
          "carry_stale": [], "nothing_to_get_before": [], "nothing_to_get_after": [], "fallback_tpb": []}

# (2026-12-14, E-lite; the Delegator with Addons, who read GearCheck 0.11.0) a slot whose Best changed since the pushed pages has its 2nd
# and 3rd raced against another item (gear_tables.carry_stale, on while WOW_FOREVER_CARRY names the pushed gear links): no 2nd, 3rd or
# 2nd without the auction house is exported there, the slot says CARRY_SECOND (GearCheck shows the words as they are, grey, under the
# Second column, never counted or ranked). Until stage D's export.
CARRY_SECOND = "not measured yet"
GUIDE_REL = "_reference/data/characters/addon/forever-gear-guide.json"


def pushed_carry(raw=None):
    """Was the pushed export (origin/main's) made with the carry on? Its "carry" field (2026-12-14); an export made before the field: any
    second choice marked CARRY_SECOND. raw: the export's text (tests); None reads origin/main. No pushed export: False."""
    if raw is None:
        try:
            raw = git("show", f"origin/main:{GUIDE_REL}")
        except subprocess.CalledProcessError:
            return False
    g = json.loads(raw)
    if "carry" in g:
        return bool(g["carry"])
    return f'"second_none": "{CARRY_SECOND}"' in raw or f'"second_none":"{CARRY_SECOND}"' in raw


def carry_guard(pushed, on, off_ok):
    """(2026-12-14, the Delegator) Refuse to write an export with the carry off while the pushed one was made with it on: a run without
    WOW_FOREVER_CARRY had rewritten 1,979 second, third and fallback fields of the guide (the render step sets it). Ending the carry on
    purpose (the remakes measured every changed slot): WOW_FOREVER_CARRY_OFF=1."""
    if pushed and not on and not off_ok:
        raise SystemExit("FATAL: the pushed guide export was made with the carry on and WOW_FOREVER_CARRY is unset; set it as the render "
                         "step does (r1211/carry-1214/carry.json), or WOW_FOREVER_CARRY_OFF=1 to end the carry on purpose")


def place_key(zone_name):
    z = ZONE_ID.get(zone_name)
    if z is None:
        return None
    return f"{'instance' if zone_name in INSTANCES else 'zone'}:{z}"


def side_of(x):
    return {1: "alliance", 2: "horde"}.get(x)


def _csv(name):
    import csv
    for d in sorted((DATA / "raw").glob("*cmangos-classic-db*")):
        f = d / name
        if f.exists():
            return list(csv.DictReader(open(f, encoding="utf-8")))
    return []


_DQ = {int(r["quest"]): int(r["map"]) for r in _csv("dungeon_quests.csv")}
_QZ = {int(r["quest"]): int(r["zone_or_sort"]) for r in _csv("quests.csv") if r.get("zone_or_sort", "").lstrip("-").isdigit()}
_INAME = {int(r[k]): r.get("name") for r in _csv("item_names.csv") for k in ("item", "entry", "id") if k in r and r[k].isdigit()}


RAID_MATS_WORDS = GT.RAID_MATS_WORDS   # (2026-12-11) one helper for the pages and the guide: gear_tables._raid_mats_words
_QRACES = {int(r["quest"]): int(r["required_races"] or 0) for r in _csv("quests.csv") if r.get("required_races", "").isdigit()}
_QCLASS = {int(r["quest"]): int(r["required_classes"] or 0) for r in _csv("quests.csv") if r.get("required_classes", "").isdigit()}
for _r in _csv("quests.csv"):
    for _x in (_r.get("rewards", "") + ";" + _r.get("choices", "")).split(";"):
        if _x.isdigit():
            _QCLASS.setdefault(-int(_x), _QCLASS.get(int(_r["quest"]), 0))   # -item id: the class its rewarding quest asks for
CLASS_BITS = {1: "warrior", 2: "paladin", 4: "hunter", 8: "rogue", 16: "priest", 64: "shaman", 128: "mage", 256: "warlock", 1024: "druid"}


def open_to_all(qid, dbi):
    """A quest Wowhead marks one side's that both sides can do (the Delegator's read of 4d0a11c0, Royal Seal of Eldre'Thalas): the
    pinned database gives the quest no faction and Classic's race mask is every race (255; a class quest such as Frost Shock and You,
    a Horde-only quest in Classic because only the Horde had shamans; Forever has Dwarf shamans)."""
    dq = next((x["quest"] for x in dbi.get("sources") or [] if "quest" in x and x["quest"].get("id") == qid), None)
    return bool(dq) and not dq.get("faction") and _QRACES.get(qid) == 255


# (2026-12-11, the Addons session's read of bc0c04f5 through the Delegator) the battlegrounds' reputations by side, for the Classic
# faction ids the pinned database's faction list lacks (729, 730, 889, 890; gear_links.factions names them); the database's own rep
# sources carry their side (factionId 1 or 2: The League of Arathor, The Defilers, Theramore Expeditionary Force, Darkspear Raiders)
BG_FACTION_SIDE = {730: "alliance", 890: "alliance", 509: "alliance", 729: "horde", 889: "horde", 510: "horde"}


_GLB = {}


def _standing_faction(iid, dbi):
    """The faction id gear_lists.standing reads for an item (the pages' reputation words), for the side check."""
    if not _GLB:
        sys.path.insert(0, str(DATA / "raidsim"))
        import bind_types as BTm
        import gear_lists as GLm
        _GLB.update(gl=GLm, bind=BTm.load())
    return _GLB["gl"].standing(dbi, _GLB["bind"].get(iid) or {})[0]


# (2026-12-11, the Delegator's follow-up on 92d06c57) vendors the pinned database gives no side, by the Classic dump's faction template
# (cmangos ClassicDB creature_template.Faction, the client's FactionTemplate: FactionGroup 4 with EnemyGroup 2 is Horde and hostile
# to Alliance players, as Kelm Hargunth's 1515). Checked for every side-less vendor of the export: Primal Torntusk 14736, template
# 1494 (Revantusk Trolls); Gelvas Grimegate 14828 (1555) and Linken 8737 (35) are neutral; Pix Xizzix, Ironforge Guard, Kor'kron
# Elite and Bryanna Embreeze are Forever's own and not in the dump.
VENDOR_SIDE = {14736: "horde"}


def rep_side(fid, dbi=None):
    """A reputation's side: the database's rep source for it (factionId 1 / 2), else BG_FACTION_SIDE (the Classic battleground ids)."""
    for x in (dbi or {}).get("sources") or []:
        if "rep" in x and x["rep"].get("repFactionId") == fid and side_of(x["rep"].get("factionId")):
            return side_of(x["rep"]["factionId"])
    return BG_FACTION_SIDE.get(fid)


def exported_side(iid, srcs, report=False):
    """The side an item belongs to, read on the sources it is exported with (the Delegator's rule of 2026-12-11, second read): the
    database's faction restriction wins (a source of the other side is reported); else the side every source gives (a vendor's, a
    quest's, a reputation's; a quest open to every race has none); a source with no side (a drop, a craft, the auction house, a
    chain) makes the item both sides'. With `report`, a reputation record naming the other side's battleground faction is listed."""
    dbi = DB.get(iid) or {}
    sides = [s.get("side") or (rep_side(s.get("faction_id"), dbi) if s.get("kind") == "reputation" else None) for s in srcs]
    fr = side_of(dbi.get("factionRestriction"))
    if fr:
        if report and any(x and x != fr for x in sides):
            REPORT["side_conflict"][iid] = f"{dbi.get('name')}: the database restricts it to the {fr}; a source is the other side's"
        return fr
    if not sides or None in sides or len(set(sides)) != 1:
        return None
    side = sides[0]
    if report:
        f = _standing_faction(iid, dbi)
        if f in BG_FACTION_SIDE and BG_FACTION_SIDE[f] != side:
            REPORT["side_conflict"][iid] = f"{dbi.get('name')}: every source is the {side}'s; the reputation record names faction {f}"
    return side


_MARKET = None


def listed(iid):
    """The user's realm lists the item in the auction cache's hourly windows (characters/cache/market-110.json: [windows, price])."""
    global _MARKET
    if _MARKET is None:
        mp = DATA / "characters" / "cache" / "market-110.json"
        _MARKET = json.load(open(mp, encoding="utf-8")).get("items", {}) if mp.exists() else {}
    w = _MARKET.get(f"{iid}:") or _MARKET.get(str(iid))
    return bool(w and w[0] > 0)


def done_in(f):
    """Where a quest is done: the fact's zone, else Classic's dungeon the quest belongs to (dungeon_quests.csv), else Classic's quest zone
    (quests.csv, a zone and not a sort); None when no committed record says (reported)."""
    if f.get("zone"):
        return f["zone"]
    q = f.get("quest")
    if q in _DQ and MAP_ZONE.get(_DQ[q]) in ZONE_NAME:
        return ZONE_NAME[MAP_ZONE[_DQ[q]]]
    if _QZ.get(q, 0) > 0 and _QZ[q] in ZONE_NAME:
        return ZONE_NAME[_QZ[q]]
    REPORT["done_in_gap"][q] = f.get("name")
    return None


def item_name(i):
    return (DB.get(i) or {}).get("name") or (SRC.get(str(i)) or {}).get("name") or _INAME.get(i)


def plural(name, n):
    """A currency's name for n of it: the client's names are singular (Tarnished Undermine Real); an item name stays as it is."""
    return name + "s" if n != 1 and name in CURRENCY.values() and name != "Honor" else name


def money(copper):
    """A vendor's price as the game shows it: 4g 84s, 25s, 7c (exact; the auction house's rounded words are another thing)."""
    g, rest = divmod(int(copper or 0), 10000)
    si, co = divmod(rest, 100)
    return " ".join(f"{n}{u}" for n, u in ((g, "g"), (si, "s"), (co, "c")) if n)


def part_words(p):
    if p["kind"] == "copper":
        return money(p["amount"])
    w = f"{p['amount']} {plural(p['currency'], p['amount']) if p.get('currency') else ('item ' if p['kind'] == 'item' else 'currency ') + str(p.get('id'))}"
    ic = p.get("item_cost")
    return w + (f" ({ic['amount']} {plural(ic['currency'], ic['amount'])})" if ic else "")


def cost_words(c):
    """Every part of one price: "100 Tarnished Undermine Reals and 4g 84s"."""
    return " and ".join(w for w in (part_words(p) for p in (c.get("parts") or [c])) if w)


def cost_of(c):
    """One vendor price, [copper, [[currency, n]], [[item, n]]] in the facts: the per-item amounts."""
    parts = []
    for cid, n in (c[1] if len(c) > 1 else []) or []:
        parts.append({"kind": "currency", "id": cid, "currency": CURRENCY.get(cid), "amount": n})
    for iid, n in (c[2] if len(c) > 2 else []) or []:
        part = {"kind": "item", "id": iid, "currency": item_name(iid), "amount": n}
        # an item traded in (Channeler's Ring for a Blessed Band of Light): that item's own currency price, when one vendor sells it
        own = [cc for f in (SRC.get(str(iid)) or {}).get("facts") or [] if f.get("kind") == "vendor" for cc in f.get("cost") or []
               if len(cc) > 1 and cc[1]]
        if len(own) == 1 and len(own[0][1]) == 1 and own[0][1][0][0] in CURRENCY:
            cid, m = own[0][1][0]
            part["item_cost"] = {"kind": "currency", "id": cid, "currency": CURRENCY[cid], "amount": m}
        parts.append(part)
    if c and c[0]:
        parts.append({"kind": "copper", "currency": "copper", "amount": c[0]})
    if not parts:
        return None
    out = {k: v for k, v in parts[0].items() if v is not None}
    if len(parts) > 1:
        out["parts"] = [{k: v for k, v in p.items() if v is not None} for p in parts]
    return out


def currency_price(iid, vendor, npc=None):
    """(2026-12-14, the user through the Delegator: "Show the amount of reals needed for those items") the cost of an item a vendor sells
    for something other than gold, in the facts' shape {kind currency|item, id, currency, amount}: raidsim/vendor-costs.json (Wowhead
    Forever's Sells lists read 2026-12-14: Pix Xizzix, Dala Fairmaw, Jang), else gear_lists' CURRENCY_PRICES for a currency vendor;
    None for a gold vendor or an amount not read."""
    v = VENDOR_COSTS.get(str(npc)) or next((x for x in VENDOR_COSTS.values() if x["name"] == vendor), None)
    if v and v["items"].get(str(iid)):
        return dict(v["items"][str(iid)][0])
    cv = GT._currency_vendors().get(vendor)
    n = cv[2].get(iid) if cv else None
    if not n:
        return None
    cid = next((k for k, v in CURRENCY.items() if plural(v, 2) == cv[0]), None)
    return {"kind": "currency", "id": cid, "currency": CURRENCY.get(cid, cv[0]), "amount": n}


VENDOR_COSTS = json.load(open(pathlib.Path(__file__).resolve().parent.parent / "raidsim" / "vendor-costs.json",
                              encoding="utf-8"))["vendors"]


SPOILS = {20601, 20602}   # Sack of Spoils, Chest of Spoils: the rewards for the Abyssal dukes' signets and the lords' scepters


def sources(iid, row):
    """Ordered sources: the kind the page leads with first (the row's list kind, then the creature or quest its words name), the rest
    after it; nothing invented."""
    rec = SRC.get(str(iid)) or {}
    facts = rec.get("facts") or []
    kinds = list(row.get("kinds") or rec.get("kinds") or [])
    dbi = DB.get(iid) or {}
    first = GT.source_words(row) if row.get("kinds") else "-"
    if first.startswith(("auction house", "world drop: the auction")):   # the user: no auction prices in the window
        first = "auction house" if first.startswith("auction") else "world drop: the auction house"
    out = []
    for f in sorted((f for f in GT._facts(rec)), key=lambda x: -(x.get("chance") or 0)):
        if not f.get("name"):
            continue
        f = {**f, "zones": [x for x in f.get("zones") or [] if x]}   # a fact may list an unnamed zone (None)
        z = (f.get("zones") or [None])[0]
        wb = f.get("npc") in GT.SUMMONED or (f.get("kind") == "world_drop" and f.get("classification") == 3)
        basis = ("Classic's counts" if wb else
                 "Forever's live counts (Wowhead Forever)" if "Forever's own" in str(f.get("counts", "")) or f.get("outof") else
                 "Classic's table")
        s = {"kind": "world_boss" if wb else "drop", "key": place_key(z) or f"zone:{NPC_ZONE.get(f.get('npc'))}", "group": z,
             "text": GT._creature_words(f) if f.get("chance") else f"{f['name']}, {z}", "npc_id": f.get("npc"), "npc_name": f["name"]}
        if f.get("chance") is not None:
            s["chance"] = round(f["chance"], 4)
            s["chance_basis"] = basis
        out.append(s)
    for f in facts:
        k = f.get("kind")
        if k in ("quest", "rep_above_honored") and f.get("quest"):
            z = done_in(f)
            s = {"kind": "quest", "key": (place_key(z) if z else None) or "quest", "group": z or "Quests", "text": f"quest: {f['name']}",
                 "quest_id": f.get("quest"), "quest_name": f.get("name"), "done_in": z}
            qs = side_of(f.get("side")) or next((side_of(x["quest"].get("faction")) for x in dbi.get("sources") or []
                                                 if "quest" in x and x["quest"].get("id") == f.get("quest")), None)
            if qs and not open_to_all(f.get("quest"), dbi):   # (2026-12-11) the fact's side, else the database's for the same quest
                s["side"] = qs
            out.append(s)
        elif k == "vendor":
            z = (f.get("zones") or [None])[0]
            s = {"kind": "vendor", "key": f"vendor:{f.get('npc')}", "group": f.get("name"), "text": f"sold by {f.get('name')}",
                 "npc_id": f.get("npc"), "npc_name": f.get("name"), "zone": z}
            costs = [c for c in (cost_of(c) for c in f.get("cost") or []) if c]
            vc = currency_price(iid, f.get("name"), f.get("npc"))   # (2026-12-14) the vendor's read list: its price first, the fact's
            if vc and not any(c.get("kind") == vc["kind"] and c.get("id") == vc["id"] for c in costs):   # rows stay as options
                costs.insert(0, vc)
            # (2026-12-14) the currency price leads an exchange (Channeler's Ring: 75 Reals, or a Blessed Band of Light), as Pix's list does
            costs.sort(key=lambda c: any(p["kind"] == "item" for p in c.get("parts") or [c]))
            if costs:
                s["cost"] = costs[0]
                if len(costs) > 1:
                    s["cost_options"] = costs
                cur = costs[0].get("currency") if costs[0]["kind"] != "copper" else None
                if cur:
                    s["group"] = f"{f.get('name')}: for {plural(cur, 2)}"
                s["text"] += ", " + cost_words(costs[0])
            vs = next((side_of(x["soldBy"].get("faction")) for x in dbi.get("sources") or []
                       if "soldBy" in x and x["soldBy"].get("npcId") == f.get("npc")), None)
            vs = vs or VENDOR_SIDE.get(f.get("npc"))
            if vs:   # (2026-12-11) the vendor's side, from the database's own soldBy row for this vendor, else VENDOR_SIDE
                s["side"] = vs
            out.append(s)
        elif k == "battleground_easy":
            out.append({"kind": "reputation", "key": f"faction:{f.get('faction')}", "group": f.get("faction_name"),
                        "text": f"{f.get('faction_name')}, {f.get('standing')}", "faction_id": f.get("faction"),
                        "faction_name": f.get("faction_name"), "standing": f.get("standing")})
            if rep_side(f.get("faction"), dbi):
                out[-1]["side"] = rep_side(f.get("faction"), dbi)
        elif k == "container" and f.get("item") in SPOILS and listed(iid):
            pass   # (2026-12-11) the Abyssal quests' reward bags, which no player can get yet: the auction house is the way (Maiden's Circle)
        elif k == "container":
            REPORT["container"].add(iid)
            out.append({"kind": "container", "key": f"container:{f.get('item')}", "group": f.get("name"),
                        "text": f"from {f.get('name')}", "container_id": f.get("item"), "container_name": f.get("name")})
        elif k == "craft_recipe_not_found" and str(f.get("name") or "").endswith(" DND"):
            # (2026-12-11) a "Do Not Display" spell (Conjure Stormpike Rank 6 Insignia DND) is the server's, no way to get the item
            REPORT["dnd_dropped"].add((iid, f.get("name")))
        elif k == "craft_recipe_not_found":
            out.append({"kind": "craft", "key": "craft:unknown", "group": "Crafted", "text": f"crafted ({f.get('name')})",
                        "recipe_spell_id": f.get("spell"), "note": "the recipe's profession is not in the records"})
        elif k == "auction":
            out.append({"kind": "auction", "key": "auction", "group": "Auction house", "text": "auction house"})
    vendors = {s.get("npc_id") for s in out if s["kind"] == "vendor"}
    quests = {s.get("quest_id") for s in out if s["kind"] == "quest"}
    for src in dbi.get("sources") or []:
        if "soldBy" in src and src["soldBy"].get("npcId") not in vendors:
            v = src["soldBy"]
            s = {"kind": "vendor", "key": f"vendor:{v.get('npcId')}", "group": v.get("npcName"), "text": f"sold by {v.get('npcName')}",
                 "npc_id": v.get("npcId"), "npc_name": v.get("npcName"), "zone": ZONE_NAME.get(v.get("zoneId"))}
            if side_of(v.get("faction")) or VENDOR_SIDE.get(v.get("npcId")):
                s["side"] = side_of(v.get("faction")) or VENDOR_SIDE[v["npcId"]]
            cc = currency_price(iid, v.get("npcName"), v.get("npcId"))
            if cc:   # (2026-12-14) a currency vendor on the database's row: its amount, as the item-sources facts carry it
                s["cost"] = cc
                if cc["kind"] == "currency":   # the same heading as a fact's currency vendor (one "Pix Xizzix" group in GearCheck)
                    s["group"] = f"{v.get('npcName')}: for {plural(cc['currency'], 2)}"
                s["text"] += ", " + cost_words(cc)
                REPORT.setdefault("currency_from_table", []).append(iid)
            out.append(s)
        elif "quest" in src and src["quest"].get("id") not in quests:
            q = src["quest"]
            z = ZONE_NAME.get(q.get("zoneId")) or done_in({"quest": q.get("id"), "name": q.get("name")})
            s = {"kind": "quest", "key": (place_key(z) if z else None) or "quest", "group": z or "Quests", "text": f"quest: {q.get('name')}",
                 "quest_id": q.get("id"), "quest_name": q.get("name"), "done_in": z}
            if side_of(q.get("faction")):
                s["side"] = side_of(q["faction"])
            out.append(s)
        elif "drop" in src and not any(s["kind"] in ("drop", "world_boss") for s in out):
            dr = src["drop"]
            z = ZONE_NAME.get(dr.get("zoneId")) or ZONE_NAME.get(NPC_ZONE.get(dr.get("npcId")))
            nm = NPC_NAME.get(dr.get("npcId"))
            out.append({"kind": "drop", "key": (place_key(z) if z else None) or "world_drop", "group": z,
                        "text": ", ".join(x for x in (nm, z) if x), "npc_id": dr.get("npcId"), "npc_name": nm,
                        "chance_basis": "none: no drop facts yet"})
        elif "crafted" in src:
            c = src["crafted"]
            p = PROF.get(c.get("profession"), str(c.get("profession")))
            out = [s for s in out if not (s["kind"] == "craft" and s.get("recipe_spell_id") == c.get("spellId"))]
            out.append({"kind": "craft", "key": f"craft:{p.lower()}", "group": f"Crafted: {p}", "text": f"crafted, {p}",
                        "profession": p, "recipe_spell_id": c.get("spellId"), "binds": "on pickup" if dbi.get("requiredProfession") else None})
        elif "rep" in src:
            r = src["rep"]
            out.append({"kind": "reputation", "key": f"faction:{r.get('repFactionId')}", "group": FACTION.get(r.get("repFactionId")),
                        "text": f"{FACTION.get(r.get('repFactionId'))}, {REP.get(r.get('repLevel'), r.get('repLevel'))}",
                        "faction_id": r.get("repFactionId"), "faction_name": FACTION.get(r.get("repFactionId")),
                        "standing": REP.get(r.get("repLevel"), r.get("repLevel")), "side": side_of(r.get("factionId"))})
    if "tier05" in kinds:
        out.insert(0, {"kind": "chain", "key": "chain:tier-0.5", "group": "Tier 0.5 chain", "text": first})
    if not out and listed(iid):
        # (the Delegator's read of d69838d6: the nine unsourced second choices are all listed on the user's realm; measured in the
        # add-on's API history to 2026-12-10, and the market cache agrees) where it drops is not known: an auction-house buy
        out.append({"kind": "auction", "key": "auction", "group": "Auction house", "text": "auction house", "page_text": "auction house",
                    "basis": "listed on the user's realm auction house, 2026-11 to 2026-12-10 (API history)"})
        REPORT["auction_listed"].add(iid)
    # (2026-12-14, E-lite) a live raid's drop (raidsim/raid-sources.json, the records the pages word by GT.raid_words): True BiS has
    # held them since stage B, and item-sources.json has no fact for them, so the export had given them no source at all
    rr = GT._raid_rows().get(iid)
    if rr and not any(s["kind"] in ("drop", "world_boss") for s in out):
        s = {"kind": "drop", "key": place_key(rr["raid"]) or f"zone:{rr['raid']}", "group": rr["raid"],
             "text": GT.raid_words({"id": iid, "kinds": ["new_raid"]}) or f"{rr['boss']}, {rr['raid']}",
             "npc_id": rr.get("npc"), "npc_name": rr.get("boss"), "chance_basis": "Forever's live counts (Wowhead Forever)"}
        m = re.match(r"(\d+) of (\d+)", rr.get("count") or "")
        if m and int(m.group(2)) >= 50:
            s["chance"] = round(int(m.group(1)) / int(m.group(2)), 4)
        out.append(s)
        REPORT.setdefault("raid_drops", []).append(iid)
    if ("auction" in kinds or first.startswith(("auction house", "world drop: the auction"))) and not any(s["kind"] == "auction" for s in out):
        out.append({"kind": "auction", "key": "auction", "group": "Auction house", "text": "auction house (a world drop)"})
    # a one-faction item's words name its own side's faction and quartermaster (the page's faction tables do the same)
    own = exported_side(iid, out)
    if own and first != "-":
        first = GT.side_words(first, own)
    # the one to go for first: the page's kind, then a source its words name (the creature, the quest, the vendor), then by order above
    lead = LEAD.get(kinds[0], ()) if kinds else ()
    if first.startswith(("auction house", "world drop: the auction")):
        lead = ("auction",)

    def rank(s):
        named = any(s.get(k) and str(s[k]) in first for k in ("npc_name", "quest_name", "faction_name", "container_name"))
        return (0 if s["kind"] in lead else 1, 0 if named else 1)
    out.sort(key=rank)
    # (the Delegator, 2026-12-10, from the Addons reader: it prints the words only) a quest's place and a vendor's per-item price go
    # into the words: text, and the first source's page_text
    for s in out:
        if s["kind"] == "quest" and s.get("done_in") and s["done_in"] not in s["text"]:
            s["text"] += f", {s['done_in']}"
    if out:
        s0 = out[0]
        pt = first if first != "-" else s0["text"]
        c = s0.get("cost") or {}
        if s0["kind"] == "vendor" and pt.strip() == "vendor":
            # (the Delegator's read of d69838d6) the page's bare "vendor": the vendor's name and the standing it asks for
            need = next((x["rep"] for x in dbi.get("sources") or [] if "rep" in x), None)
            pt = f"sold by {s0['npc_name']}" + (f" ({FACTION.get(need['repFactionId'])}, {REP.get(need['repLevel'])})" if need else "")
        if s0["kind"] == "vendor" and c:
            for part in c.get("parts") or [c]:
                if part["kind"] == "currency" and part.get("currency"):
                    many = plural(part["currency"], 2)
                    w = f"{part['amount']} {plural(part['currency'], part['amount'])}"
                    if w not in pt:
                        pt = pt.replace(many, w, 1) if many in pt else f"{pt}, {w}"
                elif part["kind"] == "item" and part.get("currency"):
                    w = part_words(part)
                    ic = part.get("item_cost")
                    many = plural(ic["currency"], 2) if ic else None
                    if w not in pt:
                        pt = pt.replace(f"for {many}", f"for {w}", 1) if many and f"for {many}" in pt else f"{pt}, {w}"
                elif part["kind"] == "copper":
                    w = money(part["amount"])
                    if w and w not in pt:
                        pt = f"{pt}, {w}"
        if s0["kind"] == "quest" and s0.get("done_in") and s0["done_in"] not in pt:
            pt += f", {s0['done_in']}"
        qsides = {q.get("side") for q in out if q["kind"] == "quest"}
        if s0["kind"] == "quest" and s0.get("side") and (own == s0["side"] or qsides == {s0["side"]})                 and "(Alliance)" not in pt and "(Horde)" not in pt:
            pt += f" ({s0['side'].capitalize()})"   # a one-faction quest reward: its side, as the faction tables say it
        s0["page_text"] = pt
    # (the Delegator's read of ed717232) a craft from the new raids' materials: a player cannot act on "a raid of 2026-12-09"
    if kinds and kinds[0] == "new_raid":
        for s in out:
            if s["kind"] == "craft" and s.get("profession"):
                words = f"crafted, {s['profession']} ({RAID_MATS_WORDS})"
                s["text"] = words
                if "page_text" in s and s["page_text"].startswith(GT.KIND_WORDS["new_raid"]):
                    s["page_text"] = words
                    REPORT["raid_craft"].add(iid)
    for s in out:   # "sold by" and "quest:" said once in an either-faction line
        for k in ("text", "page_text"):
            if k in s:
                s[k] = ONCE.sub(r"\1 \2 (\3) or ", s[k])
    return [{k: v for k, v in s.items() if v is not None} for s in out]


ONCE = re.compile(r"(sold by|quest:) ([^()]+?) \((Alliance|Horde)\) or \1 ")


# (2026-12-11, the Addons session's view comparison on edc5a211; the Delegator's decision) a faction's either-faction words
PAIR = re.compile(r"(\s?)((?:sold by |quest: )?)([^(),:\s][^(),:]*?) \(Alliance\) or ([^(),:]+?) \(Horde\)")
PRICE = re.compile(r"(\d+g(?: \d+s)?(?: \d+c)?|\d+s(?: \d+c)?|\d+c)$")


def one_side(words, side):
    """Either-faction words in one faction's own: "X (Alliance) or Y (Horde)" keeps the side's part, with its "sold by" or "quest:"."""
    return PAIR.sub(lambda m: m.group(1) + m.group(2) + (m.group(3) if side == "alliance" else m.group(4)), words)


def faction_words(r):
    """For each faction, the first source it can use (no side, or its own) carries page_text in that faction's own words, complete:
    the battleground or reputation and standing, that side's vendor or quest, the place, the price. A source both factions use keeps
    the either-faction words. Returns the number of sources whose words changed."""
    srcs = r["sources"]
    if not srcs:
        return 0
    base = srcs[0].get("page_text") or srcs[0]["text"]
    rep = (r.get("needs") or {}).get("reputation")
    changed = 0
    only = (r.get("needs") or {}).get("side")
    for side in ("alliance", "horde"):
        sf = next((x for x in srcs if x.get("side") in (None, side)), None)
        if sf is None or (only and only != side):   # a faction that cannot get the item reads nothing
            continue
        if sf.get("side") is None:
            w = sf.get("page_text") or sf["text"]
        else:
            w = one_side(sf.get("page_text") or base, side)
            name = sf.get("npc_name") or sf.get("quest_name") or ""
            others = {o.get("npc_name") or o.get("quest_name") for o in srcs if o.get("side") not in (None, side)} - {name, None}
            if name and (name not in w or any(o in w for o in others)):   # not this side's, or still naming the other side's
                lead = re.split(r"\b(?:sold by|quest:) ", w, maxsplit=1)[0]
                w = (lead if lead != w else "") + sf["text"]
            for o in srcs:   # the other side's quest place is not this side's
                if o is not sf and o.get("side") not in (None, side) and o.get("done_in") and o["done_in"] != sf.get("done_in"):
                    w = w.replace(f", {o['done_in']}", "")
            if sf.get("done_in") and sf["done_in"] not in w:
                w += f", {sf['done_in']}"
            if sf["kind"] == "vendor":
                own = PRICE.search(sf["text"])
                had = PRICE.search(w)
                if own and had and own.group(1) != had.group(1):
                    w = w[:had.start()] + own.group(1)
                elif own and not had:
                    w += f", {own.group(1)}"
        if rep and rep.get("standing") and rep["standing"] not in w:
            if f"{rep['name']} reputation" in w:
                w = w.replace(f"{rep['name']} reputation", f"{rep['name']} reputation, {rep['standing']}", 1)
            elif rep["name"] in w:
                w = w.replace(rep["name"], f"{rep['name']} ({rep['standing']})", 1)
            else:
                w = f"reputation ({rep['name']}, {rep['standing']}), {w}"
        if sf.get("page_text") != w:
            sf["page_text"] = w
            changed += 1
    return changed


ITEMS, ENCHANTS = {}, {}
ROW_BY_ID = {}
for _k in sorted(LINKS["specs"]):   # a shared list's row before a faction table's (whose words name one side)
    for _lk in sorted(LINKS["specs"][_k].get("lists") or {}, key=lambda k: ("-" in k, k)):
        for _r in LINKS["specs"][_k]["lists"][_lk]["rows"]:
            ROW_BY_ID.setdefault(_r["id"], _r)


def item_rec(iid, row=None, where=None):
    if iid in ITEMS:
        return
    rec = SRC.get(str(iid)) or {}
    # an item met first as a second choice: a page row of it elsewhere carries the page's words (its standing, its battleground)
    row = row or ROW_BY_ID.get(iid) or {"id": iid, "kinds": rec.get("kinds") or [], "source": ""}
    dbi = DB.get(iid) or {}
    m = row.get("marks") or {}
    needs = {}
    prof = m.get("profession") or GT.bop_craft(iid) or PROF.get(dbi.get("requiredProfession"))
    if prof:   # (2026-12-11, page-audit S70) a craft that binds when picked up, an alternative's too
        needs["profession"] = prof
    for s in dbi.get("sources") or []:
        if "rep" in s:
            needs["reputation"] = {"faction_id": s["rep"]["repFactionId"], "name": FACTION.get(s["rep"]["repFactionId"]),
                                   "standing": REP.get(s["rep"]["repLevel"])}

    r = {"name": item_name(iid) or row.get("name"), "quality": dbi.get("quality"),
         "pvp": bool(m.get("pvp")) or any("pvp" in s for s in dbi.get("sources") or []), "sources": sources(iid, row)}
    if iid not in DB and where:
        REPORT["not_in_db"][iid].add(where)
    if not isinstance(r["quality"], int):
        REPORT.setdefault("no_quality", set()).add(iid)
        r["quality"] = None
    own = exported_side(iid, r["sources"], report=True)
    if own:   # (the Delegator's reads of 4d0a11c0 and 096c5dc6) every exported source is one side's, or the database restricts it
        needs["side"] = own
        needs["side_text"] = f"{own.capitalize()} only"
    if needs:
        r["needs"] = needs
    if GT.unavailable(iid):   # (2026-12-11, agreed with the Addons session: {"why": a clause, "asof"}) a first pick no player can get yet
        r["unavailable"] = dict(GT.unavailable(iid))
    h = row.get("hard") or {}
    ITEMS[iid] = r
    if not r["sources"] and where:
        REPORT["no_source"][iid].add(where)


def alt_item(iid, key, where):
    """An alternative's item record: its page row's words when a list shows it, else a row made for this list (gear_tables.alt_row:
    the kinds that admit it first, its source and standing; 2026-12-11, the Delegator's finding 4: "sold by Pix Xizzix" had had no
    currency). A Pre-BiS alternative is remembered for the raid-class check of the report."""
    if key.split("-")[0] in ("prebis", "dungeon"):
        PRE_ALTS.setdefault(iid, set()).add(where)
    if iid in ITEMS or iid in ROW_BY_ID or iid not in DB:
        item_rec(iid, where=where)
        return
    item_rec(iid, dict(GT.alt_row(iid, str(key))), where)


PRE_ALTS = {}


def alt_id(alt):
    if not alt:
        return None
    name, url, less = alt
    if url:
        return [int(url.rsplit("=", 1)[1])], less
    ids = [next((int(i) for i, r in SRC.items() if r.get("name") == n), None) for n in name.split(" + ")]
    return ids, less


def by_name(name, url=None):
    if url and "item=" in url:
        return int(re.search(r"item=(\d+)", url).group(1))
    hits = [i for i, x in DB.items() if x.get("name") == name]
    return hits[0] if len(hits) == 1 else next((int(i) for i, r in SRC.items() if r.get("name") == name), None)


def tpb_first(ctx, index):
    """(id, name) of the slot's first choice in the spec's True Pre-BiS list (the current gear links), else None."""
    sk = f"{ctx[0]}|{ctx[1]}" + (f"|{ctx[4]}" if len(ctx) > 4 and ctx[4] else "")
    rows = ((((LINKS.get("specs") or {}).get(sk) or {}).get("lists") or {}).get("prebis") or {}).get("rows") or []
    r = next((r for r in rows if r.get("index") == index), None)
    return (r["id"], r.get("name")) if r and r.get("id") else None


def slot_records(cls, spec, key, rows, v1slots, where, twins=(), role=None, side=None):
    """`side` (2026-12-11): the records of a list both factions share with the alternatives that faction can get."""
    out = {}
    ctx = (cls, spec, key, frozenset(r["id"] for r in rows) | frozenset(twins), role)
    for row in rows:
        i = row["index"]
        pairs = v1slots.get(str(i))
        if pairs is None:
            pairs = [[row["id"], (row.get("enchant") or {}).get("effect")]]
        elif row["id"] not in [p[0] for p in pairs]:
            REPORT["row_vs_values"].append(f"{where} {SLOT_NAMES[i]}: the page row holds {row['id']} ({row.get('name')}), "
                                           f"forever-gear-values.json {[p[0] for p in pairs]}")
        items = list(dict.fromkeys(p[0] for p in pairs))
        shown = (row.get("enchant") or {}).get("effect")
        sl = SLOT_NAMES[i]
        if shown is None and any(p[1] is None for p in pairs):
            # the page shows no enchant and "no enchant" ties the best: the other ties are enchants worth nothing here (a cloak
            # enchant for a mage); kept aside, not shown as choices
            rec = {"items": items, "enchants": []}
            zero = list(dict.fromkeys(p[1] for p in pairs if p[1] is not None))
            if zero:
                rec["enchants_worth_nothing"] = zero
        else:
            enchs = ([shown] if shown else []) + [p[1] for p in pairs if p[1] is not None and p[1] != shown]
            rec = {"items": items, "enchants": list(dict.fromkeys(enchs))}
            if any(p[1] is None for p in pairs) and enchs:
                rec["enchant_optional"] = True
        rec["enchant_names"] = [ench_name(e, sl, items[0]) for e in rec["enchants"]]
        for iid in items:
            item_rec(iid, row if iid == row["id"] else None, where)
        for e, en in zip(rec["enchants"], rec["enchant_names"]):
            ee = row.get("enchant") or {}
            if ee.get("effect") == e and ee.get("name"):
                en = ee["name"]
                rec["enchant_names"][rec["enchants"].index(e)] = en
            x = ENCHANTS.setdefault(e, {"name": en})
            x.setdefault("slots", {})[sl] = en
            if ee.get("effect") == e and ee.get("needs"):
                x["needs"] = ee["needs"]
        h = row.get("hard")
        un = GT.unavailable(row.get("id"))   # (2026-12-11) a lord item is no auction buy (the stored reason): what it lacks is a kill
        ahb = bool(h and "auction house" in h.get("why", "")) and not un
        # (2026-12-11, the Delegator's read of 6c0f8289) the pages' own ranking (gear_tables.ranked_alts: each item's best measurement,
        # today's list rules for every alternative), the 2nd and the 3rd
        stale = GT.carry_stale(ctx, row)
        if stale:
            REPORT["carry_stale"].append(f"{where} {sl}")
        alts = [] if stale else GT.ranked_alts(ctx, row, non_ah=ahb, n=2, side=side)
        ra = alt_id((alts[0]["name"], alts[0]["url"], alts[0]["less"])) if alts else None
        if alts and not alts[0].get("url") and alts[0].get("ids"):
            ra = (alts[0]["ids"], alts[0]["less"])
        if ra and all(ra[0]) and not all(x in DB for x in ra[0]):
            # a raced runner-up the pinned database no longer lists (re-pin of 2026-12-10): not offered in the window, kept aside
            rec["second_dropped"] = {"items": ra[0], "gap_pct": max(0.0, round(100 * ra[1], 2)),
                                     "why": f"not in the pinned item database ({str(LINKS.get('commit'))[:9]})"}
            REPORT["second_dropped"].append(f"{where} {sl}: {ra[0]}")
            ra = None
        if ra and all(ra[0]):
            rec["second"] = {"items": ra[0], "gap_pct": max(0.0, round(100 * ra[1], 2)), "evidence": alts[0]["evidence"]}
            if role == "tank":   # (2026-12-10) a tank's gap is tank value, the tank pages' measure, not damage
                rec["second"]["gap_basis"] = "tank value"
            if un:
                rec["second"]["why"] = un["why"]
            elif h:
                rec["second"]["why"] = "without " + h["why"][6:] if h["why"].startswith("needs ") else h["why"]
            for x in ra[0]:
                alt_item(x, key, where)
            if len(alts) > 1 and alts[1].get("id") in DB:   # the 3rd, in the 2nd's shape (no reason: the reason is the 2nd's)
                rec["third"] = {"items": [alts[1]["id"]], "gap_pct": max(0.0, round(100 * alts[1]["less"], 2)),
                                "evidence": alts[1]["evidence"]}
                if role == "tank":
                    rec["third"]["gap_basis"] = "tank value"
                alt_item(alts[1]["id"], key, where)
        else:
            rec["second_none"] = CARRY_SECOND if stale else "not raced"
            fid = by_name(h["fallback"], h.get("fallback_url")) if h and h.get("fallback") else None
            fo = GT.why_out(f"{key}-{side}" if side and side not in key.split("-") else str(key), fid) if fid else None
            mp = (row.get("marks") or {}).get("profession") or GT.bop_craft(row.get("id"))
            if not fo and fid and mp and GT.bop_craft(fid):
                fo = f"it needs {GT.bop_craft(fid)} too"
            if fo:   # (2026-12-11) a fallback today's list rules keep out is not offered
                REPORT["fallback_out"].append(f"{where} {sl}: {h['fallback']} ({fo})")
            elif h and h.get("fallback"):
                rec["fallback"] = {"items": [fid] if fid else [], "name": h["fallback"], "why": un["why"] if un else h["why"]}
                if fid:
                    alt_item(fid, key, where)
        if stale and (un or GT.unavailable(row.get("id"))) and "third" not in rec and "fallback" not in rec:
            # (2026-12-14, Addons' gap) a changed first pick that can't be had, with no 2nd, 3rd or fallback, would point at nothing to
            # get: the fallback is the same slot's True Pre-BiS first choice, in the fallback's own shape (Window.lua 323-327)
            REPORT["nothing_to_get_before"].append(f"{where} {sl}")
            tp = tpb_first(ctx, row.get("index"))
            if tp and tp[0] != row.get("id"):
                rec["fallback"] = {"items": [tp[0]], "name": tp[1],
                                   "why": (un or GT.unavailable(row.get("id")))["why"] + "; the True Pre-BiS choice for this slot"}
                alt_item(tp[0], key, where)
                REPORT["fallback_tpb"].append(f"{where} {sl}: {tp[1]}")
            else:
                REPORT["nothing_to_get_after"].append(f"{where} {sl}")
        if GT._ah_buy(row.get("id")) and not stale:
            r2 = alt_id(GT.raced_alt(ctx, row, non_ah=True, side=side))
            if r2 and all(r2[0]) and not all(x in DB for x in r2[0]):
                REPORT["second_dropped"].append(f"{where} {sl} (no auction): {r2[0]}")
                r2 = None
            if r2 and all(r2[0]):
                rec["second_no_auction"] = {"items": r2[0], "gap_pct": max(0.0, round(100 * r2[1], 2))}
                if role == "tank":
                    rec["second_no_auction"]["gap_basis"] = "tank value"
                for x in r2[0]:
                    alt_item(x, key, where)
        out[SLOT_NAMES[i]] = rec
    return out


def notes(x):
    return [ln.strip("*") for ln in GT.list_facts(x)]


def split_name(name):
    """forever-gear-values.json's spec name -> (spec, role): "Protection (tank)", "Holy (heal)"."""
    m = re.match(r"^(.*) \((tank|heal)\)$", name)
    return (m.group(1), m.group(2)) if m else (name, None)


ALT_FIELDS = ("second", "third", "second_no_auction", "fallback")


def own_choices(base, full):
    """The base slot's record with one faction's choices: the pick and its enchants stay the base's, the choices are `full`'s."""
    alt = ALT_FIELDS + ("second_none", "second_dropped")
    return {**{k: v for k, v in base.items() if k not in alt}, **{k: v for k, v in full.items() if k in alt}}


def lists_for(cls, name):
    spec, role = split_name(name)
    s = GT.spec(cls, spec, role) or {}
    L = s.get("lists") or {}
    e = V1[cls][name]
    out = {"entry": e.get("entry"), "build": e.get("build")}
    for t, key in LIST.items():
        if t not in L:
            continue
        where = f"{cls}|{name}|{key}"
        v1base = e.get(key) or {}
        twins = {fa.get(k) for fa in L[t].get("faction_alternatives") or [] for k in ("item", "alternative")} - {None}
        base = slot_records(cls, spec, t, L[t]["rows"], v1base, where, twins, role)
        blk = {"slots": base, "notes": notes(L[t])}
        for side in ("alliance", "horde"):
            k = f"{t}-{side}"
            # (2026-12-11, the Delegator) a slot whose 2nd, 3rd or no-auction choice only the other faction can have carries this
            # faction's own choices, as a slot whose pick differs does
            other = {sl for sl, r in base.items() if any(GT.item_side(i) not in (None, side) for f in ALT_FIELDS for i in (r.get(f) or {}).get("items") or [])}
            if k in L and (e.get("sides") or {}).get(side, {}).get(key):
                full = slot_records(cls, spec, k, L[k]["rows"], {**v1base, **e["sides"][side][key]}, f"{where}|{side}", twins, role)
                diff = {sl: r if r["items"] != base.get(sl, {}).get("items") else own_choices(base[sl], r) for sl, r in full.items()
                        if r["items"] != base.get(sl, {}).get("items") or sl in other}
            elif other:
                full = slot_records(cls, spec, t, L[t]["rows"], v1base, f"{where}|{side}", twins, role, side=side)
                diff = {sl: own_choices(base[sl], r) for sl, r in full.items() if sl in other}
            else:
                diff = {}
            REPORT["side_alts"] = REPORT.get("side_alts") or []
            REPORT["side_alts"] += [f"{where}|{side}|{sl}" for sl in diff if diff[sl]["items"] == base.get(sl, {}).get("items")]
            if diff:
                blk.setdefault("sides", {})[side] = diff
        pvp_rows = [r for k in [t, f"{t}-alliance", f"{t}-horde"] if k in L for r in L[k]["rows"] if (r.get("marks") or {}).get("pvp")]
        if not pvp_rows:
            blk["nopvp_status"] = "same"
        elif t != "dungeon" and f"{t}-nopvp" in L and (e.get("nopvp") or {}).get(key):
            full = slot_records(cls, spec, f"{t}-nopvp", L[f"{t}-nopvp"]["rows"], {**v1base, **e["nopvp"][key]}, f"{where}|nopvp", (), role)
            blk["nopvp_status"] = "block"
            blk["nopvp"] = {sl: r for sl, r in full.items() if r["items"] != base.get(sl, {}).get("items")}
        elif t == "dungeon" and role is None:
            # the page's own committed line (page-texts.json "waist", stage E of 2026-12-04, from deep-runs/easy-waist-1130.json)
            pt = PAGES.get(f"{cls}|{spec}", {}).get("waist") or ""
            m = re.search(r"or (.+?) without PvP, about ([\d.]+)% less", pt)
            nid = next((int(i) for i, r in SRC.items() if m and r.get("name") == m.group(1)), None) if m else None
            if nid:
                blk["nopvp_status"] = "per_slot"
                blk["nopvp_slots"] = {"waist": {"items": [nid], "gap_pct": float(m.group(2)), "text": pt}}
                item_rec(nid, where=where)
            else:
                blk["nopvp_status"] = "not_made"
        else:
            blk["nopvp_status"] = "not_made"
        # (the Delegator's read of 4d0a11c0) a faction or no-PvP slot with no enchant shown: the base slot's rule ("no enchant needed",
        # the zero-value ties); the values file's side and no-PvP pairs carry no tie list of their own
        recs = [(f"{where}|{sd}", r, base.get(sl)) for sd, b in (blk.get("sides") or {}).items() for sl, r in b.items()] + \
               [(f"{where}|nopvp", r, base.get(sl)) for sl, r in (blk.get("nopvp") or {}).items()] + \
               [(f"{where}|nopvp_slots", r, base.get(sl)) for sl, r in (blk.get("nopvp_slots") or {}).items()]
        for w, r, b in recs:
            r.setdefault("enchants", [])
            r.setdefault("enchant_names", [])
            if r["enchants"] or not b:
                continue
            if "enchants_worth_nothing" in b:
                r["enchants_worth_nothing"] = list(b["enchants_worth_nothing"])
                REPORT["ewn_copied"][w.split("|")[-1] if w.split("|")[-1] in ("nopvp", "nopvp_slots") else "side"] += 1
            elif b.get("enchants"):
                REPORT["ench_lost"].append(f"{w}: the base slot shows {b['enchant_names']}, this record none")
        out[key] = blk
    return out


def disambiguate():
    """(the Delegator's read of 4d0a11c0) two item ids with one name (the level-48 and level-58 Highlander's Cloth Girdle) get a short
    suffix from the database: the required level when it separates them, else the class the rewarding quest asks for, else the side."""
    by = collections.defaultdict(list)
    for i, r in ITEMS.items():
        by[r["name"]].append(i)
    for name, ids in by.items():
        if len(ids) < 2 or not name:
            continue
        tags = GT.name_tags(sorted(ids))   # (2026-12-11) the pages' helper, the same rule
        for i in ids:
            ITEMS[i]["name"] = f"{name} ({tags[i]})"
            REPORT["renamed"][i] = ITEMS[i]["name"]


def resolve(lst, side, nopvp):
    """The reader's rule: base, then the side's slots, then (with the no-PvP box) the list's nopvp answer by its status."""
    slots = {k: v["items"][0] for k, v in lst["slots"].items()}
    for k, v in (lst.get("sides") or {}).get(side, {}).items():
        slots[k] = v["items"][0]
    if nopvp:
        st = lst.get("nopvp_status", "not_made")
        if st == "block":
            for k, v in lst["nopvp"].items():
                slots[k] = v["items"][0]
        elif st == "per_slot":
            for k, v in lst["nopvp_slots"].items():
                slots[k] = v["items"][0]
    return slots


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args()
    if uncommitted_inputs():
        raise SystemExit("FATAL: commit these records first, the export reads HEAD's: " + ", ".join(uncommitted_inputs()))
    carry_guard(pushed_carry(), GT.carry_on(), os.environ.get("WOW_FOREVER_CARRY_OFF") == "1")
    tree, vec = {}, []
    for cls in V1:
        for name in V1[cls]:
            tree.setdefault(cls, {})[name] = lists_for(cls, name)
    for cls in tree:
        for name in tree[cls]:
            for key, lst in tree[cls][name].items():
                if not isinstance(lst, dict):
                    continue
                for side in ("alliance", "horde"):
                    for nopvp in (False, True):
                        vec.append({"class": cls, "spec": name, "list": key, "faction": side, "nopvp": nopvp,
                                    "status": lst.get("nopvp_status"), "expect": resolve(lst, side, nopvp)})
    REPORT["faction_words"] = sum(faction_words(r) for r in ITEMS.values())
    disambiguate()
    commit = git("rev-parse", "--short=8", "HEAD").strip()
    out = {"version": 2, "sample": False, "made": __import__("datetime").date.today().isoformat(), "commit": commit,
           "pin": LINKS.get("commit"), "values_made": VALUES.get("made"),
           "carry": GT.carry_on(),
           "note": ("GearCheck's list guide, layout version 2 (agreed with the Addons session 2026-12-04; the sample's field names). Made "
                    f"from committed records at {commit}: the lists of forever-gear-values.json (Values.lua's), the pages' rows "
                    "(gear-links.json), item-sources.json's facts and the pinned simulator's item database; nothing re-measured. Sources "
                    "lead with the one to go for (page_text: the page's words). An item no record places has sources []. Keys: "
                    "instance:/zone:<the database's zone id>, vendor:<npc id>, craft:<profession>, faction:<id>, chain:<name>, "
                    "container:<item id>, auction. Vendor cost: the first price part, all parts under 'parts' (currency, item or copper)."),
           "items": {str(k): v for k, v in sorted(ITEMS.items())},
           "enchants": {str(k): v for k, v in sorted(ENCHANTS.items(), key=lambda x: x[0] or 0)},
           "lists": tree, "vectors": vec}
    import addon_privacy
    addon_privacy.check(out, pathlib.Path(a.out).name)
    if REPORT["nothing_to_get_after"]:   # (2026-12-14) fatal before anything is written
        raise SystemExit("FATAL: changed first picks that can't be had ship with nothing to get: " + "; ".join(REPORT["nothing_to_get_after"]))
    bare = [f"{i} {r['name']}" for i, r in ITEMS.items() if not r["sources"]]
    if bare:   # (2026-12-14) an item GearCheck names with no way to get it: 91 raid drops had shipped so in the first E-lite export
        raise SystemExit(f"FATAL: {len(bare)} items with no source: " + "; ".join(bare[:20]))
    pathlib.Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    # the report
    kinds = collections.Counter(s["kind"] for r in ITEMS.values() for s in r["sources"][:1])
    allk = collections.Counter(s["kind"] for r in ITEMS.values() for s in r["sources"])
    print(a.out, f"{len(ITEMS)} items, {len(ENCHANTS)} enchants, {sum(len(v) for v in tree.values())} specs, {len(vec)} vectors")
    print("first source kind per item:", dict(kinds.most_common()), "| no source:", sum(1 for r in ITEMS.values() if not r["sources"]))
    print("every source kind:", dict(allk.most_common()))
    st = collections.Counter(); nm = []
    nr = collections.Counter()
    for cls in tree:
        for name in tree[cls]:
            for key, lst in tree[cls][name].items():
                if isinstance(lst, dict):
                    st[lst["nopvp_status"]] += 1
                    if lst["nopvp_status"] == "not_made":
                        nm.append(f"{cls}|{name}|{key}")
                    for blk in [lst["slots"], *(lst.get("sides") or {}).values(), lst.get("nopvp") or {}]:
                        for r in blk.values():
                            nr["not raced" if r.get("second_none") else "raced"] += 1
    print("nopvp status:", dict(st)); print("not_made:", nm)
    print("second choices:", dict(nr))
    print("no source:"); [print(" ", i, ITEMS[i]["name"], sorted(w)) for i, w in sorted(REPORT["no_source"].items())]
    print("container sources:", sorted(REPORT["container"]))
    print("raid-material crafts reworded:", len(REPORT["raid_craft"]), "|", RAID_MATS_WORDS, "|", sorted(ITEMS[i]["name"] for i in REPORT["raid_craft"]))
    print("sources whose words were made a faction's own:", REPORT.get("faction_words"))
    print("sources dropped as no way to get the item (DND spells):", sorted(REPORT["dnd_dropped"]))
    print("side conflicts (a mark against a source or a reputation record):", len(REPORT["side_conflict"]))
    [print(" ", v) for v in REPORT["side_conflict"].values()]
    print("enchants_worth_nothing copied from the base slot:", dict(REPORT["ewn_copied"]), "| faction/no-PvP records with no enchant where the base shows one:", len(REPORT["ench_lost"]))
    [print(" ", x) for x in REPORT["ench_lost"][:20]]
    print("names made distinct:", len(REPORT["renamed"]), sorted(REPORT["renamed"].values()))
    one = [(i, r["name"], r["needs"]["side"]) for i, r in ITEMS.items() if (r.get("needs") or {}).get("side_text")]
    print("items marked one side's only:", len(one))
    print("rows resolving to the other side's item (list findings):")
    for v in vec:
        for sl, i in v["expect"].items():
            sd = (ITEMS[i].get("needs") or {}).get("side")
            if sd and sd != v["faction"]:
                print(f"  {v['class']}|{v['spec']}|{v['list']}|{sl}|{v['faction']}|nopvp={v['nopvp']}: {ITEMS[i]['name']} ({sd} only)")
    print("unsourced items given the auction house (listed on the realm):", sorted(REPORT["auction_listed"]))
    vend = [s for r in ITEMS.values() for s in r["sources"] if s["kind"] == "vendor"]
    print("vendor sources:", len(vend), "| with a copper part in the words:", sum(1 for s in vend for p in (s.get("cost") or {}).get("parts") or [s.get("cost") or {}] if p.get("kind") == "copper"),
          "| first-source page_text 'vendor':", sum(1 for r in ITEMS.values() if r["sources"] and r["sources"][0].get("page_text", "").strip() == "vendor"))
    print("items with no quality in the database:", sorted(REPORT.get("no_quality", ())))
    print("items not in the pinned database:", {i: sorted(w) for i, w in REPORT["not_in_db"].items()})
    print("raced runner-ups not offered (not in the pinned database):"); [print(" ", x) for x in REPORT["second_dropped"]]
    names = {(c, n) for c in tree for n in tree[c]}
    print("spec names equal the values file's list block:", names == {(c, n) for c in V1 for n in V1[c]}, len(names))
    print("quests with no done_in:", REPORT["done_in_gap"])
    print("page rows against forever-gear-values.json:", len(REPORT["row_vs_values"])); [print(" ", x) for x in REPORT["row_vs_values"]]
    print(f"carry: {'on' if GT.carry_on() else 'off'}; slots whose Best changed ({CARRY_SECOND!r}):", len(REPORT["carry_stale"]))
    print("changed first picks that can't be had, with nothing to get: before", len(REPORT["nothing_to_get_before"]),
          "after", len(REPORT["nothing_to_get_after"])); [print(" ", x) for x in REPORT["fallback_tpb"]]


if __name__ == "__main__":
    main()
