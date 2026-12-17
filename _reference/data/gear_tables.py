"""Markdown for the gear-tier sets with links (2026-10-03, user request: a way to see the actual pre-BiS and BiS items).

Reads raidsim/gear-links.json (written by raidsim/gear_links.py: every item and enchant with its Wowhead Forever link and source, and
share links that open each tier x setting character in the community simulator's live web UI). Used by render_modes.py (raid pages)
and raidsim/ml_builds.py --rank (_reference/dps-rankings.md). Without the file the callers fall back to plain item names.
"""
import collections
import functools
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
LINKS = HERE / "raidsim" / "gear-links.json"
TIER_NAME = {"dungeon": "Quests and dungeons", "prebis": "Pre-BiS", "bis": "Raid BiS"}   # (2026-11-18: the third tier; "Phase 1 BiS" before)
TIERS = ("dungeon", "prebis", "bis")
RANK_ADDS = 0.002   # (2026-11-24) an "if you have the rank" variant prints its table only this far ahead on both seeds (gear_tiers.CLOSE_CALL)


@functools.lru_cache(maxsize=None)
def data():
    try:
        return json.load(open(LINKS, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def spec(cls, spec_name, role=None):
    """A spec's sets; `role` "tank" or "heal" for the support sets (2026-10-15: the druid's bear shares the Feral Combat page)."""
    return (data().get("specs") or {}).get(f"{cls}|{spec_name}" + (f"|{role}" if role else ""))


def sim_link(cls, spec_name, key):
    """The simulator share link of a tier x setting ("bis-raid", "prebis-dummy" ...), or None."""
    return ((spec(cls, spec_name) or {}).get("sim") or {}).get(key)


@functools.lru_cache(maxsize=None)
def _currency_vendors():
    """{vendor: (currency, place, prices)} from gear_lists (CURRENCY_VENDORS, CURRENCY_PRICES: Pix Xizzix's Sells list, checked again
    against Wowhead Forever's npc page on 2026-12-14, deep-runs/r1211/currency_check_1214.py)."""
    sys.path.insert(0, str(HERE / "raidsim"))
    import gear_lists as GLm
    return {vn: (cur, where.split(" in ", 1)[1] if " in " in where else "", GLm.CURRENCY_PRICES)
            for vn, (cur, where, _how) in GLm.CURRENCY_VENDORS.items()}


def currency_words(iid, text):
    """(2026-12-14, the user through the Delegator: "It's said they are sold for gold but they all cost a different currency", then "Show
    the amount of reals needed for those items") a currency vendor's item reads "Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals",
    whatever words the record kept ("sold by Pix Xizzix", "Pix Xizzix, for Tarnished Undermine Reals"). A currency amount, not a gold
    price: the pages' no-prices rule is for gold and the auction house. Said once: words already in this form stay."""
    if not text:
        return text
    for vn, (cur, place, prices) in _currency_vendors().items():
        if vn not in text:
            continue
        n = prices.get(iid)
        new = f"{vn}, {place}, " + (f"{n} {cur}" if n else f"for {cur} (the amount not read)")
        text = re.sub(rf"(?:sold by )?{re.escape(vn)}(?!, {re.escape(place)}, )(?:, for {re.escape(cur)})?", new, text)
    return text


def cell(row):
    """One item: its Wowhead link, where it comes from, its enchant."""
    out = f"[{row['name']}]({row['url']})"
    if row.get("source"):
        # (2026-12-14, the Delegator's read of _reference/dps-rankings.md: "Eye of the Beast ... or quest: For The Horde! (Horde)") the
        # Alliance's own words here too (ONE_SIDE), as the raid pages' tables read them
        out += f" · *{currency_words(row.get('id'), side_words(row['source'], ONE_SIDE))}*"
    e = row.get("enchant")
    if e:
        out += "<br>+ " + ench_text(e)
    return out


def ench_text(e, needs=False):
    """An enchant cell: its link (and what it needs); a tie (gear_links.enchant_ties, the audit session's ruling of 2026-11-24) as
    "A or B (a tie in the simulator[; clause])", the measured leader first."""
    s = (f"[{e['name']}]({e['url']})" if e.get("url") else e["name"]) + (f" ({e['needs']})" if needs and e.get("needs") else "")
    t = e.get("tie")
    if not t:
        return s
    o = f"[{t['name']}]({t['url']})" if t.get("url") else t["name"]
    a, b = (o, s) if t.get("other_leads") else (s, o)
    return f"{a} or {b} (a tie in the simulator" + (f"; {t['clause']}" if t.get("clause") else "") + ")"


def table(cls, spec_name, role=None):
    """Markdown lines: a Slot | Quests and dungeons | Pre-BiS | Raid BiS table of the spec's sets, every item linked; [] without links."""
    s = spec(cls, spec_name, role)
    if not s or not s.get("gear"):
        return []
    tiers = [t for t in TIERS if t in s["gear"]]
    keyed = {}
    order = []
    for t in tiers:
        seen = {}
        for row in s["gear"][t]:
            n = seen.get(row["slot"], 0)
            seen[row["slot"]] = n + 1
            k = (row["slot"], n)
            if k not in keyed:
                keyed[k] = {}
                order.append(k)
            keyed[k][t] = row
    o = ["| Slot | " + " | ".join(TIER_NAME[t] for t in tiers) + " |", "|---" * (len(tiers) + 1) + "|"]
    for k in order:
        o.append(f"| {k[0]} | " + " | ".join(cell(keyed[k][t]) if t in keyed[k] else "-" for t in tiers) + " |")
    return o


ONYXIA = "Onyxia's Lair"


def raid_gear(s):
    """{tier: {raid: [item and enchant names]}} of a spec's sets, from gear_links.py's raid tags."""
    out = {}
    for t, rows in (s.get("gear") or {}).items():
        for row in rows or []:
            for name, raid in ((row.get("name"), row.get("raid")), ((row.get("enchant") or {}).get("name"), (row.get("enchant") or {}).get("raid"))):
                if raid:
                    out.setdefault(t, {}).setdefault(raid, []).append(name)
    return out


def raid_note(cls, spec_name, role=None):
    """One line under a gear table whose sets hold raid gear (2026-11-22, the user first-hand to the audit session: "Molten Core is not in
    Forever right now. No raid is. And the only raids coming are the 3 you mentioned": The Barrow Deeps, Hyjal Summit and Onyxia's Lair,
    2026-12-09). Each column's Molten Core and Onyxia's Lair items and enchants (a pre-raid caster set's Enchant Weapon - Spell Power is
    a Molten Core formula), from gear_links.py's raid tags; [] when the sets hold none."""
    found = raid_gear(spec(cls, spec_name, role) or {})
    if not found:
        return []
    cols = []
    for t in TIERS:
        for raid in ("Molten Core", ONYXIA):
            if (found.get(t) or {}).get(raid):
                cols.append(f"{TIER_NAME[t]}: {', '.join(dict.fromkeys(found[t][raid]))} ({raid})")
    mc = any("Molten Core" in v for v in found.values())
    if not mc:   # (2026-12-11) Onyxia's Lair is open since 2026-12-09
        return []
    head = "Molten Core is not in Forever."
    return [f"*{head} These sets still count raid gear ({'; '.join(cols)}). The gear lists are being made again.*", ""]


def any_mc(cls, spec_names):
    """True when a set of any of the specs holds Molten Core gear (the class raid index's note)."""
    return any("Molten Core" in v for n in spec_names for v in raid_gear(spec(cls, n) or {}).values())


def sim_line(cls, spec_name, raid_first=True, role=None):
    """'Open in the simulator' links for every tier, or ''."""
    s = spec(cls, spec_name, role)
    if not s or not s.get("sim"):
        return ""
    parts = []
    for t in TIERS:
        # the full raid only: the player pages show no training-dummy setting since 2026-10-04 (user decision: raid and leveling only)
        links = [f"[{lab}]({s['sim'][f'{t}-{st}']})" for st, lab in (("raid", "full raid"),) if s["sim"].get(f"{t}-{st}")]
        if links:
            parts.append(f"{(LIST_NAME if s.get('lists') else TIER_NAME)[t]}: " + " · ".join(links))
    return ("**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, "
            "rotation, consumables and buffs we simulate): " + "; ".join(parts) + ".") if parts else ""


# ------------------------------------------------------------------------------------------------ the three lists (2026-11-23)
# The user, 2026-11-22: "True BiS": "all obtainable items like PvP rewards, raids, dungeons, 0.5 quest chain, etc."; "True Pre-BiS":
# "everything that doesn't include raids"; "Easy Pre-BiS": "things just like dungeons and quests and doesn't include recipes and using the
# AH". The audit session's page spec of 2026-11-23: each list under its name with its definition; a set with one-faction items shown as
# the Alliance and Horde sets; each item's source in a player's words, PvP marked; the no-PvP set for the True lists; the hit against
# the caps, the set bonuses, the currency; each list's DPS on the same fights and the gap from Easy to True Pre-BiS; the footer.
LIST_ORDER = ("dungeon", "prebis", "bis")
LIST_NAME = {"dungeon": "Easy Pre-BiS", "prebis": "True Pre-BiS", "bis": "True BiS"}
LIST_DEF = {"dungeon": "dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in "
                       "twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and "
                       "ordinary materials",
            # (2026-12-01, the user's word through the audit session: the summoned Abyssal lords count as raids, like world bosses)
            "prebis": "everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus "
                      "count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; "
                      "honor-rank gear in its own line below the set",
            # (2026-12-11, the user: "I don't think they are killable yet"; the Delegator's read)
            "bis": "True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has "
                   "counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we "
                   "know. Chances come from the first days' kills and will move"}
KIND_WORDS = {"dungeon_drop_easy": "dungeon", "dungeon_drop": "dungeon", "world_drop": "world drop", "quest": "quest", "quest_ubrs": "quest",
              "quest_traded": "quest (its turn-in comes from the auction house)",
              "tier05": "Tier 0.5 chain", "craft": "crafted", "rep_to_honored": "reputation (Honored or below)",
              "rep_above_honored": "reputation (Revered or Exalted)", "battleground_easy": "battleground (Honored or below)",
              "battleground": "battleground (Revered or Exalted)", "pvp": "honor rank", "vendor": "vendor",
              "dungeon_currency": "Pix Xizzix, for Tarnished Undermine Reals", "auction": "auction house", "vetted": "no listed source",
              "onyxia": "Onyxia's Lair", "new_raid": "a raid",
              "vendor_unread": "vendor (its price or requirement not read yet)",
              "rep_unattainable": "reputation not obtainable yet (not seen on the live game)",
              "no_live_source": "not yet seen on the live game", "pvp_honor": "honor (no rank)"}
RAID_KINDS = {"onyxia", "new_raid", "molten_core", "later_raid", "rep_unattainable", "no_live_source"}   # the item kinds only True BiS takes (gear_lists.ITEM_KINDS)
HIT_NAME = {"melee_main_hand": "melee (main hand)", "melee_off_hand": "melee (off hand)", "ranged": "ranged", "spell": "spells"}


def has_lists(cls, spec_name, role=None):
    """True when the spec's sets were made under the lists (gear-links.json carries them)."""
    return bool((spec(cls, spec_name, role) or {}).get("lists"))


@functools.lru_cache(maxsize=None)
def _live():
    """(2026-12-01, the audit session's read, finding 2) raidsim/item-sources.json's facts (Wowhead Forever's pages, read live), the
    auction cache's usual prices (characters/cache/market-110.json: [hourly windows listed, median cheapest price in copper]) and Classic's
    binding (the cmangos dump's item_bonding.csv: 1 = binds when picked up)."""
    src = json.load(open(HERE / "raidsim" / "item-sources.json", encoding="utf-8")).get("items") or {}
    mp = HERE / "characters" / "cache" / "market-110.json"
    m = json.load(open(mp, encoding="utf-8")) if mp.exists() else {"items": {}, "windows": 0}
    price = {}
    for k, v in (m.get("items") or {}).items():
        i = k.split(":")[0]
        if i.isdigit() and (int(i) not in price or v[0] > price[int(i)][0]):
            price[int(i)] = v
    bop = set()
    import csv
    for f in sorted((HERE / "raw").glob("*cmangos-classic-db*/item_bonding.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if r.get("bonding") == "1":
                bop.add(int(r["item"]))
    return src, price, m.get("windows") or 0, bop


def _gold(copper):
    g = copper / 10000
    if g >= 100:
        return f"about {round(g, -1 if g < 1000 else -2):,.0f} gold"
    if g >= 1:
        return f"about {g:.0f} gold"
    return f"about {copper / 100:.0f} silver"


DROP_KINDS = ("dungeon_drop_easy", "dungeon_drop", "world_drop")
# the Silithus wind stones' summoned bosses (Classic's Abyssal Council: the four Lords and the four Dukes)
LORDS = {15203, 15204, 15205, 15305}
DUKES = {15206, 15207, 15208, 15220}
SUMMONED = LORDS | DUKES
# (2026-12-01, the audit session's ruling: Wowhead's "Forever" counts include Classic's) creatures that are no Forever source: the Gates of
# Ahn'Qiraj war's bosses (Lieutenant General Nokhor, the Colossi: they spawn only in that event, and Forever has no Ahn'Qiraj), and any
# creature whose only zones are raids Forever lacks
NOT_A_SOURCE = {15818, 15740, 15741, 15742}
ABSENT_ZONES = {"Molten Core", "Blackwing Lair", "Ahn'Qiraj", "Ruins of Ahn'Qiraj", "Temple of Ahn'Qiraj", "Zul'Gurub", "Naxxramas"}


def _facts(rec):
    """A record's drop facts that can be a Forever source."""
    return [f for f in rec.get("facts") or [] if f.get("kind") in DROP_KINDS and f.get("npc") not in NOT_A_SOURCE
            and not (f.get("zones") and set(f["zones"]) <= ABSENT_ZONES)]
# a chest's place and how it is opened, where its name alone does not say (the Classic dump's gameobject loot, dungeon_loot.csv)
CHEST_WORDS = {"Gordok Tribute": "the Gordok Tribute chest, Dire Maul North (a tribute run)",
               "Chest of The Seven": "the Chest of the Seven, Blackrock Depths"}


@functools.lru_cache(maxsize=None)
def _chests():
    """{item: [(chest name, map id, chance)]} from the Classic dump's gameobject loot (dungeon_loot.csv's object rows)."""
    import csv
    out = {}
    maps = {}
    for f in sorted((HERE / "raw").glob("*cmangos-classic-db*/instances.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            maps[str(r.get("map") or r.get("id"))] = r.get("name") or r.get("zone")
    for f in sorted((HERE / "raw").glob("*cmangos-classic-db*/dungeon_loot.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if r["source"] == "object" and r.get("chance"):
                out.setdefault(int(r["item"]), []).append((r["name"], maps.get(r["map"]), float(r["chance"])))
    return out


def _price_words(pr, windows):
    """The auction cache's usual price in words: listed in a fifth of the hourly windows or more, "about N gold"; listed less often, the
    median cheapest listing is an asking price ("asking about N gold (rarely sold)"); under 5% or never, "rarely listed"."""
    if not pr or not windows or pr[0] < 0.05 * windows:
        return "rarely listed"
    return _gold(pr[1]) if pr[0] >= 0.2 * windows else f"asking {_gold(pr[1])} (rarely sold)"


def _creature_words(f):
    place = ", ".join(f.get("zones") or [])
    pct = 100 * f["chance"]
    chance = f"about {pct:.0f}%" if pct >= 10 else f"about {pct:.1f}%"
    if f.get("npc") in LORDS:   # (the audit session's wording) Wowhead's counts there include Classic's
        return (f"{f.get('name')}, {place} (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind "
                f"Stone; a group fight), {chance} a kill by Classic's counts")
    if f.get("npc") in DUKES:
        return (f"{f.get('name')}, {place} (a summoned Abyssal duke: wear the Twilight Trappings and the Medallion of Station at a Wind "
                f"Stone; about five players), {chance} a kill by Classic's counts")
    if f.get("kind") == "world_drop" and f.get("classification") == 3:
        return f"{f.get('name')}, {place} (a world boss), {chance} a kill by Classic's counts"
    return f"{f.get('name')}, {place}, {chance} a {'run' if f.get('kind') != 'world_drop' else 'kill'}"


def live_words(row):
    """The From words of a drop from item-sources.json's facts: a drop of 1% or more with its boss, place and chance ("Pusillin, Dire
    Maul, about 21% a run"); a world drop or a drop under about 1% as an auction-house buy with its usual price ("world drop: the auction
    house, about 5,000 gold"; "rarely listed" when the auction history holds it in under 5% of its hourly windows), or, binding when picked
    up, "rare drop from <place>'s creatures". None when the row's list kind is no drop or the item has no record."""
    kinds = [k for k in row.get("kinds") or [] if k in KIND_WORDS]
    if not kinds:
        return None
    src, price, windows, bop = _live()
    rec = src.get(str(row.get("id")))
    if not rec:
        return None
    if kinds[0] in ("quest", "quest_ubrs") and not (row.get("source") or "").startswith("quest: "):
        # (2026-12-01) a quest reward the database names no quest for: the live record's quest, its zone and side
        qs = [f for f in rec.get("facts") or [] if f.get("kind") == "quest" and f.get("name")]
        if qs:
            names = list(dict.fromkeys(f["name"] for f in qs))
            zone = next((f["zone"] for f in qs if f.get("zone")), None)
            sides = {f.get("side") for f in qs}
            side = "" if len(names) > 1 or sides >= {1, 2} or 3 in sides else {1: " (Alliance)", 2: " (Horde)"}.get(next(iter(sides)), "")
            if ONE_SIDE and len(names) > 1:   # (2026-12-14) the Alliance's own quest when each side has its own
                names = list(dict.fromkeys(f["name"] for f in qs if f.get("side") in (1, 3, None))) or names
            if ONE_SIDE:
                side = ""
            return "quest: " + " or ".join(names) + (f", {zone}" if zone else "") + side
        return None
    if kinds[0] == "auction":   # (2026-12-01) an item only the auction house sells: its usual price
        f = next((f for f in rec.get("facts") or [] if f.get("kind") == "auction" and f.get("price_copper")), None)
        pr = price.get(row.get("id"))
        if pr and windows and pr[0] >= 0.05 * windows:
            return f"auction house, {_price_words(pr, windows)}"
        return f"auction house, {_gold(f['price_copper'])}" if (f or {}).get("price_copper") else "auction house, rarely listed"
    if kinds[0] not in DROP_KINDS:
        return None
    drops = _facts(rec)
    if row.get("list") in ("prebis", "dungeon"):   # (2026-12-11, the Delegator's finding 1) an alternative in a Pre-BiS table
        drops = [f for f in drops if f.get("npc") not in LORDS and f.get("npc") not in DUKES
                 and not (f.get("kind") == "world_drop" and f.get("classification") == 3)]
    # a named creature at 1% or more on 50 kills or more (a 1-in-4 sample is no chance: Teebu's from Colossus of Regal)
    named = [f for f in drops if f.get("name") and (f.get("chance") or 0) >= 0.01 and ((f.get("outof") or 0) >= 50 or f.get("outof") is None)]
    if named:   # a named creature at 1% or more, whatever its kind (the Abyssal lords had read "rare drop from Silithus's creatures")
        top = max(named, key=lambda x: x.get("chance") or 0)
        # (2026-12-09, the second read, item 41) several creatures of one dungeon drop it (Sublime Wristguards: Guard Slip'kik 5.9% and
        # Guard Mol'dar 3.5% a kill in Dire Maul): the page had named the best one alone, so 5.9% read as under the list's "about one run
        # in twelve" line, which counts every creature of the dungeon that drops it. The others are named with their own chance; no
        # chance is combined here (trash creatures die several times a run: the Wildspawn satyrs' five kinds)
        same = [f for f in named if f is not top and f.get("kind") == "dungeon_drop" and f.get("zones") == top.get("zones")
                and f.get("npc") not in LORDS and f.get("npc") not in DUKES]
        if top.get("kind") == "dungeon_drop" and same:
            same.sort(key=lambda x: -(x.get("chance") or 0))
            pc = lambda f: f"{100 * f['chance']:.0f}%" if f["chance"] >= 0.1 else f"{100 * f['chance']:.1f}%"   # noqa: E731
            if len(same) <= 2:
                tail = "; " + " and ".join(f"{f['name']} ({pc(f)})" for f in same) + " drop" + ("s" if len(same) == 1 else "") + " it too"
            else:
                tail = f"; {len(same)} other creatures there drop it too ({pc(same[-1])}-{pc(same[0])} a kill)"
            return _creature_words(top) + tail
        return _creature_words(top)
    ch = _chests().get(row.get("id"))
    if ch and any(f.get("chance") is None for f in drops):   # a fact with no chance: a chest, a tribute, an event
        name, place, c = max(ch, key=lambda x: x[2])
        where = CHEST_WORDS.get(name) or f"the {name}" + (f", {place}" if place else "")
        return f"{where}, about {100 * c:.0f}%"
    if row.get("id") in bop:
        f = max(drops, key=lambda x: x.get("outof") or 0) if drops else {}
        return f"rare drop from {', '.join(f.get('zones') or ['its zone'])}'s creatures" if f else None
    return f"world drop: the auction house, {_price_words(price.get(row.get('id')), windows)}"


@functools.lru_cache(maxsize=None)
def _races():
    """The raced alternatives by list and slot: the auction items' pass (deep-runs/auction-race-1201.json: an adopted item against the
    slot's previous items, both seeds) and the one-slot pool pass (deep-runs/slot-pass-1127.json: every candidate of a slot with its gain
    against the shown set). The pass measures in four steps, each on fewer candidates: the pre-screen (1,000 fights on seed 1, every
    candidate), the screen (3,000), the race (12,000 on seed 1), and seed 2 (12,000) for those 0.2% or more ahead. Each candidate keeps
    its best measurement, both seeds' mean before seed 1 before the screen before the pre-screen (2026-12-11, the Delegator's F1), from
    the last round that measured it (a later round measures against the set as the earlier one left it): slot[(list, slot)][item] =
    (gain, evidence, pre-screen gain)."""
    D = HERE / "deep-runs"
    auc, slot = {}, {}
    f = D / "auction-race-1201.json"
    for k, v in (json.load(open(f, encoding="utf-8")).items() if f.exists() else []):
        if isinstance(v, dict) and v.get("adopted") and v.get("row"):
            r = v["row"]
            g = [v["race"][f"seed{x}"]["gain"] for x in (1, 2) if f"seed{x}" in (v.get("race") or {})]
            if g:
                auc[(r["list"], int(r["item"]))] = ([x for x in r.get("against") or [] if x], sum(g) / len(g))
    f = D / "slot-pass-1127.json"
    for k, v in (json.load(open(f, encoding="utf-8")).items() if f.exists() else []):
        if not isinstance(v, dict) or "|" not in k:
            continue
        lst = "|".join(k.split("|")[-3:])
        for rd in v.get("rounds") or []:
            got = {}
            for lvl in ("pre", "screen", "seed1"):
                for c, gain in (rd.get(lvl) or {}).items():
                    if c.count("@") != 1 or not c.split("@")[0].isdigit():   # pair moves ("a+b") are not one slot's candidate
                        continue
                    got[c] = (gain, EVIDENCE[("pre", "screen", "seed1").index(lvl)], got.get(c, (None, None, gain))[2])
            for c, g2 in (rd.get("seed2") or {}).items():
                if c in got and got[c][1] == "seed 1":
                    got[c] = ((got[c][0] + g2) / 2, "both seeds", got[c][2])
            for c, x in got.items():
                iid, sl = c.split("@")
                slot.setdefault((lst, int(sl)), {})[int(iid)] = x
    return auc, slot


EVIDENCE = ("pre-screen", "screen", "seed 1", "both seeds")   # the one-slot pass's measurements, weakest first
SAME = 0.0025   # (2026-12-11, the Delegator's F1) two alternatives closer than this are about the same
COUNT = collections.Counter()   # the render's own counts for the report (reordered rows, evidence of the 2nd and 3rd)
FINDINGS = []   # list findings: an alternative level with or ahead of the item shown


def _db():
    if str(HERE) not in sys.path:
        sys.path.append(str(HERE))
    import d_blocks
    return d_blocks


@functools.lru_cache(maxsize=None)
def _d_rec():
    return _db().load()


def _d_slot(ctx, row):
    """(2026-12-14, stage D) D's record of the row's slot, when D raced the block against the set on disk now and the slot still shows
    the item D raced against; else None."""
    if not ctx:
        return None
    d_blocks = _db()
    role = ctx[4] if len(ctx) > 4 else None
    r = d_blocks.current(d_blocks.key_of(ctx[0], ctx[1], ctx[2], role), rec=_d_rec())
    sl = ((r or {}).get("slots") or {}).get(str(row.get("index")))
    return sl if sl and sl.get("shown") == row.get("id") else None


@functools.lru_cache(maxsize=None)
def _forced():
    f = HERE / "deep-runs" / "m1125" / "forced-slot-1201.json"
    return json.load(open(f, encoding="utf-8")) if f.exists() else {}


@functools.lru_cache(maxsize=None)
def _forced_heal():
    f = HERE / "deep-runs" / "m1125" / "forced-heal-1201.json"
    return json.load(open(f, encoding="utf-8")) if f.exists() else {}


@functools.lru_cache(maxsize=None)
def _alt_races():
    f = HERE / "deep-runs" / "m1125" / "alt-race-1201.json"
    return json.load(open(f, encoding="utf-8")) if f.exists() else {}


def _ah_buy(iid):
    """True for an item a player buys on the auction house: auction-only, or a world drop or a sub-1% drop that does not bind."""
    src, price, windows, bop = _live()
    rec = src.get(str(iid)) or {}
    ks = set(rec.get("kinds") or [])
    if not ks or iid in bop:
        return False
    if ks <= {"auction", "world_drop"} or (ks == {"container"} and price.get(iid)):   # (2026-12-11) Maiden's Circle: source_words
        return True
    named = [f for f in _facts(rec) if (f.get("chance") or 0) >= 0.01 and ((f.get("outof") or 0) >= 50 or f.get("outof") is None)]
    return not named and bool(ks & set(DROP_KINDS))


def _ah_copper(iid):
    src, price, windows, bop = _live()
    pr = price.get(iid)
    if pr:
        return pr[1]
    f = next((f for f in (src.get(str(iid)) or {}).get("facts") or [] if f.get("kind") == "auction" and f.get("price_copper")), None)
    return (f or {}).get("price_copper")


@functools.lru_cache(maxsize=None)
def _pvp_item(iid):
    """An item the simulator's database sells only for PvP: an honor or rank source, or a battleground quartermaster."""
    srcs = (_items().get(iid) or {}).get("sources") or []
    # (2026-12-09, the Delegator's second read: Theramore Gloves, a Darkspear Islands reputation reward, had been the no-PvP set's
    # fallback) the list maker's own battleground vendors and reputations count too
    sys.path.insert(0, str(HERE / "raidsim"))
    import gear_lists as GLm
    return any("pvp" in x or (x.get("soldBy") or {}).get("npcName") in set(BG_SIDE) | set(GLm.BG_VENDORS) | set(GLm.HONOR_VENDORS)
               or (x.get("rep") or {}).get("repFactionId") in GLm.BG_FACTIONS for x in srcs)


@functools.lru_cache(maxsize=None)
def _pvp_ids():
    return frozenset(i for i in _items() if _pvp_item(i))


@functools.lru_cache(maxsize=None)
def _side_ids(side):
    """Items only `side` ("Alliance" or "Horde") can have: the database's factionRestriction (1 Alliance, 2 Horde) or a reputation source
    of that side (rep factionId 1 / 2), as gear_lists.faction_of reads them first."""
    n = 1 if side == "Alliance" else 2
    return frozenset(i for i, it in _items().items() if it.get("factionRestriction") == n
                     or any((s.get("rep") or {}).get("factionId") == n for s in it.get("sources") or []))


@functools.lru_cache(maxsize=None)
def _rules():
    """raidsim/gear_tiers.py, gear_lists.py, their database, zones and the lists' context, and gear_links' database, loaded once: the
    lists' own rules as they stand now, for the alternatives (2026-12-11, the Delegator's finding 1)."""
    import argparse
    if str(HERE / "raidsim") not in sys.path:
        sys.path.insert(0, str(HERE / "raidsim"))
    argv, sys.argv = sys.argv, sys.argv[:1]
    try:
        import gear_tiers as Tm   # its own copy of the simulator's run.py (render_modes has the fight lab's on the path first)
        import gear_lists as GLm
        import gear_links as GLk
    finally:
        sys.argv = argv
    R = Tm.R
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = Tm.load_db(repo)
    return Tm, GLm, db, zones, repo, Tm.rules_ctx(zones, repo), GLk.DB(pathlib.Path(repo))


def key_parts(key):
    """(list, side, no-PvP) of a list key ("prebis-alliance", "bis-nopvp", "dungeon"): list "bis", "prebis" or "dungeon"."""
    parts = str(key).split("-")
    return (parts[0] if parts[0] in ("bis", "prebis", "dungeon") else "prebis",
            next((s for s in ("alliance", "horde") if s in parts), None), "nopvp" in parts)


@functools.lru_cache(maxsize=None)
def why_out(key, iid):
    """None when the item may stand in the list `key` by the lists' rules as they stand now (gear_tiers.pool_of's test: gear_lists'
    kinds for the list, the no-PvP rule, the side), else the rule that keeps it out. The one-slot pass of 2026-11-27 predates rules
    made since (summoned Abyssal lords count as raids, 2026-12-01; the reputations not reachable yet), so its candidates are tested
    here, an alternative as a set's own item would be."""
    Tm, GLm, db, zones, repo, ctx, _ = _rules()
    it = db.get(iid)
    if not it:
        return "not in the pinned item database"
    lst, side, nopvp = key_parts(key)
    if GLm.unavailable(it, ctx):   # (2026-12-11) the Abyssal lords' items, in no list as an alternative until a kill shows
        return "not obtainable yet (the Abyssal lords)"
    if not GLm.in_list(it, lst, ctx):
        kinds = [k for k, _ in GLm.item_kinds(it, ctx)]
        if any(lst in GLm.ITEM_LISTS.get(k, ()) for k in kinds):   # its kinds admit it, a higher bracket of it from the same source wins
            return f"not in {GLm.LABEL[lst]} (a lower bracket: the list holds the higher one from the same source)"
        return f"not in {GLm.LABEL[lst]} ({', '.join(dict.fromkeys(kinds)) or 'no source the rules know'})"
    if nopvp and GLm.pvp_only(it, lst, ctx):
        return "only PvP puts it in the list (a no-PvP table)"
    if side and GLm.faction_of(it, ctx) not in (None, side.capitalize()):
        return "the other side's item"
    if side and item_side(iid) not in (None, side):
        return "the other side's item (its quest or vendor)"
    return None


@functools.lru_cache(maxsize=None)
def unavailable(iid):
    """{"why", "asof"} for an item that can't be had in the game yet, as far as we know (gear_lists.unavailable), else None."""
    _, GLm, db, _, _, ctx, _ = _rules()
    return GLm.unavailable(db[iid], ctx) if iid in db else None


@functools.lru_cache(maxsize=None)
def bop_craft(iid):
    """The profession only whose crafters wear the item: a craft that binds when picked up (gear_lists.marks' rule), or (2026-12-11,
    the Delegator's ruling on the Arcanite Dragonling) an item the client asks the profession for to wear (wear_skill.py); else None."""
    _, _, db, _, _, ctx, _ = _rules()
    import wear_skill
    if wear_skill.need(iid):
        return wear_skill.need(iid)[0]
    it = db.get(iid) or {}
    srcs = it.get("sources") or []
    if srcs and all("crafted" in s for s in srcs) and (ctx["bind"].get(iid) or {}).get("bind") == 1:
        return ctx["professions"].get(int(srcs[0]["crafted"].get("profession") or 0), "the profession")
    return None


def prof_words(iid, prof):
    """What the mark "you need ..." says: "Engineering 300 to wear it" for an item the client asks the skill for, else the profession."""
    _rules()
    import wear_skill
    return wear_skill.words(iid) or prof


@functools.lru_cache(maxsize=None)
def alt_row(iid, key):
    """A row for an alternative, made as gear_links makes a set's rows (its source for the table's side, its standing) with the
    item's kinds, those that put it in this list first: its words lead with the way the list admits it (a world drop the list takes
    through the auction house reads as one, not as its world boss). `list` tells live_words to leave raid-class creatures out of a
    Pre-BiS list's words."""
    Tm, GLm, db, zones, repo, ctx, gdb = _rules()
    it = gdb.items.get(iid) or {}
    lst, side, _ = key_parts(key)
    adm = GLm.admitting(db[iid], lst, ctx) if iid in db else set()
    kinds = [k for k, _ in GLm.item_kinds(db[iid], ctx)] if iid in db else []
    kinds = list(dict.fromkeys([k for k in kinds if k in adm] + kinds))
    row = {"id": iid, "name": it.get("name"), "kinds": kinds, "source": gdb.source(it, side.capitalize() if side else None),
           "list": lst}
    st = gdb.standing(it, both=side is None)
    if st:
        row["standing"] = st
    if iid in db and GLm.pvp_only(db[iid], lst, ctx):
        row["marks"] = {"pvp": True}
    if bop_craft(iid):   # (2026-12-11, page-audit S70) as the Best column marks them
        row.setdefault("marks", {})["profession"] = bop_craft(iid)
    return row


def ranked_alts(ctx, row, non_ah=False, exclude=(), n=2, elig=True, side=None):
    """The raced alternatives for a row's slot in its list, best first, at most `n`: [{"id", "name", "url", "less", "evidence"}], `less`
    the fraction below the item shown (a tank's: tank value), `evidence` the measurement it rests on. The first comes from the first
    record that holds the row's slot, in this order: a forced pass (the slot's winner against its raced runner-up: damage on both seeds
    in the page setting, healers capacity on 1,000 seeds), the exact alternative race, the auction race (the slot's previous items, when
    the auction item was adopted), the one-slot pass. The rest come from the same forced pass, else from the one-slot pass, ranked by
    each item's best measurement there (2026-12-11, the Delegator's F1); a weaker measurement moves ahead of a stronger one only when
    it reads SAME or more better. `non_ah`: no auction buy. Never the set's own items, a PvP reward in a no-PvP table or the other
    side's item in one side's table."""
    if not ctx:
        return []
    cls, spec, key = ctx[:3]
    tank = len(ctx) > 4 and ctx[4] == "tank"
    if str(key).endswith("nopvp"):   # (2026-12-09, the Delegator's read F33: the no-PvP set's runner-up had been a PvP reward)
        exclude = set(exclude) | _pvp_ids()
    own_key = next((s for s in ("horde", "alliance") if s in str(key).split("-")), None)
    rkey = f"{key}-{side}" if side and not own_key else str(key)   # the key the rules are asked with: `side` (2026-12-11) for one
    side = own_key or side                                         # faction's alternatives in a shared table
    prof = (row.get("marks") or {}).get("profession") or bop_craft(row.get("id"))   # (2026-12-11, page-audit S70) a "without Blacksmithing" row offers no smith's-only craft
    if side:   # (2026-12-09, the Delegator's second read: a Horde table offered Theramore Gloves, an Alliance reward) one side's table
        exclude = set(exclude) | _side_ids("Alliance" if side == "horde" else "Horde")
    src = _live()[0]
    db = _items()

    def name(i):
        return (db.get(i) or {}).get("name") or (src.get(str(i)) or {}).get("name") or f"item {i}"

    def alt(i, less, ev, nm=None):
        return {"id": i, "name": nm or name(i), "url": f"https://www.wowhead.com/forever/item={i}" if i else None, "less": less,
                "evidence": ev}
    out = []

    def ok(i):   # (2026-12-11) an item the pinned database lists (the guide export drops the others too), of this table's side, and
        # (the Delegator's finding 1) one the list's own rules admit now; `elig` False for the report's before-and-after only
        if elig:   # the simulator's raw database (the pages' links and names) and the rules' database (gear_opt's) both list it
            # (2026-12-14, the Delegator: Helm of Latent Power, a Horde quest's reward, had read as the Elemental/Enhancement page's
            # third head) never an item whose only ways are the other side's: the table's side, else the pages' one side (ONE_SIDE)
            return i in db and why_out(rkey, i) is None and not (prof and bop_craft(i)) and not other_side_only(i, side or ONE_SIDE)
        return i in db and not (side and item_side(i) not in (None, side))
    # (2026-12-14, stage D) D's own pass first: the block's 2nd and 3rd raced against the set as shown, while its set is unchanged
    # (d_blocks.current). A slot D raced shows only D's candidates (none when the list's rules admit none); a held one (ahead of the
    # Best on both seeds: stop 2) is never shown above it
    ds = _d_slot(ctx, row)
    if ds is not None:
        own = set(ctx[3] if len(ctx) > 3 else ())
        for r in ds.get("ranked") or []:
            i = r.get("item")
            if r.get("held") or i in exclude or i in own or i == row.get("id") or (non_ah and _ah_buy(i)) or not ok(i):
                continue
            out.append(alt(i, r["less"], r["evidence"], r.get("name")))
            if len(out) >= n:
                break
        COUNT["d-record slots"] += 1
        return out[:n]
    # (2026-12-10, the Delegator's F2/F3) a tank (ctx's fifth element "tank") reads only its own one-slot pass, "tank|<class>|<list>"
    # (tank value): the bear shares the cat's spec name, and every other record under "druid|Feral Combat" is the cat's DPS
    fr = None if tank else _forced().get(f"{cls}|{spec}|{key}|{row.get('index')}")
    fh = None if tank or fr else _forced_heal().get(f"{cls}|{spec}|{key}")
    if fr and fr.get("winner") == row.get("id") and fr.get("runner_up") and fr["runner_up"] not in exclude and ok(fr["runner_up"]):
        out.append(alt(fr["runner_up"], fr["runner_up_less"], "both seeds", fr.get("runner_up_name")))
        w = sum(fr.get("winner_gains_vs_shown") or [0, 0]) / 2
        s1, s2 = fr.get("seed1") or {}, fr.get("seed2") or {}
        more = sorted((w - (s1[c] + s2[c]) / 2, int(c.split("@")[0])) for c in s1 if c in s2 and c.split("@")[0].isdigit())
        own = set(ctx[3] if len(ctx) > 3 else ())
        out += [alt(i, less, "both seeds") for less, i in more if i not in exclude and i not in own and i != row.get("id") and i != fr["runner_up"]
                and not (non_ah and _ah_buy(i)) and ok(i)][:n - 1]
        return out[:n]
    if fh and fh.get("winner") == row.get("id") and fh.get("runner_up") and fh["runner_up"] not in exclude and ok(fh["runner_up"]):
        return [alt(fh["runner_up"], fh["runner_up_less"], "healer capacity", fh.get("runner_up_name"))]
    ar = None if tank else _alt_races().get(f"{cls}|{spec}|{key}|{row.get('index')}")
    if ar and ar.get("alt") and ar.get("item") == row.get("id") and ar["alt"] not in exclude and ok(ar["alt"]):   # the exact race (deep-runs/alt_race_1201.py), before any screen
        out.append(alt(ar["alt"], ar["less"], "both seeds", ar.get("alt_name")))
    exclude = set(exclude) | set(ctx[3] if len(ctx) > 3 else ())   # the set's own items: never the item already in the other ring slot
    lst = f"tank|{cls}|{key.split('-')[0]}" if tank else f"{cls}|{spec}|{key.split('-')[0]}"
    auc, slot = _races()
    a = None if tank or out else auc.get((lst, row.get("id")))
    if a and a[0]:
        ids = [next((int(i) for i, r in src.items() if r.get("name") == nm), None) for nm in a[0]]
        if not (non_ah and any(i and _ah_buy(i) for i in ids)) and not any(i in exclude for i in ids if i) and (
                not elig or all(i is None or ok(i) for i in ids)):   # (2026-12-11) the previous items, tested like the rest
            out.append({"id": ids[0] if len(ids) == 1 else None, "ids": ids, "name": " + ".join(a[0]), "url": None, "less": abs(a[1]),
                        "evidence": "both seeds"})
    cands = slot.get((lst, row.get("index"))) or {}
    taken = {x.get("id") for x in out}
    pool = [(iid, g) for iid, g in cands.items() if iid != row.get("id") and iid not in exclude and iid not in taken
            and not (non_ah and _ah_buy(iid))]
    rank = {e: k for k, e in enumerate(EVIDENCE)}

    def better(x, y):   # x before y: the higher gain, unless y rests on a stronger measurement and x leads it by less than SAME
        (_, gx), (_, gy) = x, y
        if rank[gx[1]] < rank[gy[1]]:
            return gx[0] - gy[0] >= SAME
        if rank[gx[1]] > rank[gy[1]]:
            return gx[0] > gy[0] - SAME
        return gx[0] > gy[0]
    ordered = []
    for c in sorted(pool, key=lambda x: -x[1][0]):
        k = 0
        while k < len(ordered) and not better(c, ordered[k]):
            k += 1
        ordered.insert(k, c)
    if pool and not out and n > 1 and elig:   # (the report: page rows only, not the guide export) the row whose 2nd moved against the pre-screen's order, raced_alt's before 2026-12-11
        old = max(pool, key=lambda x: x[1][2] if x[1][2] is not None else -9)[0]
        if ordered[0][0] != old:
            COUNT["reordered"] += 1
            FINDINGS.append(("reordered", f"{cls}|{spec}|{key}|{row.get('slot')}: 2nd {name(ordered[0][0])} ({ordered[0][1][1]}) "
                             f"for the pre-screen's {name(old)}"))
    for i, g in ordered:
        if len(out) >= n:
            break
        if ok(i):
            out.append(alt(i, -g[0], g[1]))
    return out[:n]


def raced_alt(ctx, row, non_ah=False, exclude=(), side=None):
    """(name, url, fraction less) of the first of ranked_alts, or None (the guide export's and the one-table layout's runner-up)."""
    r = ranked_alts(ctx, row, non_ah=non_ah, exclude=exclude, n=1, side=side)
    return (r[0]["name"], r[0]["url"], r[0]["less"]) if r else None


@functools.lru_cache(maxsize=None)
def _items():
    import os
    d = json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"), encoding="utf-8"))
    return {x["id"]: x for x in d["items"]}


@functools.lru_cache(maxsize=None)
def _raid_rows():
    p = HERE / "raidsim" / "raid-sources.json"
    return {int(k): v for k, v in json.load(open(p, encoding="utf-8")).get("items", {}).items() if v.get("seen")} if p.exists() else {}


def raid_words(row):
    """(2026-12-11) A live raid's item, from raidsim/raid-sources.json: a Tier 1 piece's whole road (its token, the boss, the turn-in), else
    "Onyxia, Onyxia's Lair, about 8% a kill" by Wowhead Forever's counts. None for a row whose list kind is no raid's."""
    if not {"new_raid", "onyxia"} & set(row.get("kinds") or []):
        return None
    r = _raid_rows().get(row.get("id"))
    if not r:
        return None
    if r.get("words"):
        return r["words"]
    c, k = (int(x) for x in re.match(r"(\d+) of (\d+)", r["count"]).groups())
    if k < 50:   # a small sample is a count, no chance
        return f"{r['boss']}, {r['raid']}, seen in {c} of {k} kills"
    pct = 100 * c / k
    return f"{r['boss']}, {r['raid']}, " + (f"about {pct:.0f}% a kill" if pct >= 9.5 else f"about {pct:.1f}% a kill")


def source_words(row):
    """Where an item comes from, in a player's words: the list kind first (dungeon, quest, crafted, reputation, battleground, honor rank,
    auction house ...), then the database's detail (the boss and dungeon, the quest, the profession, the vendor). A drop reads from
    item-sources.json's facts first (live_words, 2026-12-01)."""
    return currency_words(row.get("id"), _source_words(row))


def _source_words(row):
    rw = raid_words(row)
    if rw:
        return rw
    lw = live_words(row)
    if lw:
        return lw
    kinds = [k for k in row.get("kinds") or [] if k in KIND_WORDS]
    kind = KIND_WORDS[kinds[0]] if kinds else ""
    if kinds and row.get("standing") and kinds[0] in ("rep_to_honored", "rep_above_honored", "battleground_easy", "battleground"):
        kind = ("reputation" if kinds[0].startswith("rep") else "battleground") + f" ({row['standing']})"   # the faction and standing
    detail = row.get("source") or ""
    if kinds and kinds[0] == "new_raid" and detail and " " not in detail.strip():
        # (page-audit S62, 2026-12-11) a craft from the new raids' materials: the profession and the raids, not a date a player cannot
        # act on (the guide export's words, characters/addon_guide.py)
        return f"crafted, {detail} ({RAID_MATS_WORDS})"
    if detail.startswith("sold by ") and detail[8:] in kind:   # "Pix Xizzix, for Tarnished Undermine Reals" says the vendor once
        detail = ""
    if detail.endswith(" reputation") and kind.startswith("reputation ("):
        detail = ""
    if detail.startswith("quest: ") and kind == "quest":
        return "quest: " + detail[7:]
    out = ", ".join(x for x in (kind, detail) if x)
    if not out and "container" in (row.get("kinds") or []):
        # (2026-12-11) Maiden's Circle: Wowhead places it only in the Abyssal quests' reward bags, and the user's realm lists it daily
        pr, windows = _live()[1].get(row.get("id")), _live()[2]
        if pr and windows:
            out = "auction house, " + (_price_words(pr, windows) if pr[0] >= 0.05 * windows else "rarely listed")
    return out or "-"


# battleground factions and their quartermasters by side (2026-12-09, the Delegator's read F31: a Horde table's row had read "Stormpike Guard,
# Exalted, sold by Grunnda Wolfheart" and "Silverwing Sentinels, Exalted, sold by Kelm Hargunth": the record keeps one side's faction)
BG_SIDE = {"Stormpike Guard": "alliance", "Silverwing Sentinels": "alliance", "The League of Arathor": "alliance",
           "Frostwolf Clan": "horde", "Warsong Outriders": "horde", "The Defilers": "horde",
           "Gaelden Hammersmith": "alliance", "Thanthaldis Snowgleam": "alliance", "Illiyana Moonblaze": "alliance",
           "Grunnda Wolfheart": "horde", "Jekyll Flandring": "horde", "Kelm Hargunth": "horde"}
BG_TWIN = {"Stormpike Guard": "Frostwolf Clan", "Silverwing Sentinels": "Warsong Outriders", "The League of Arathor": "The Defilers",
           "Gaelden Hammersmith": "Grunnda Wolfheart", "Thanthaldis Snowgleam": "Jekyll Flandring", "Illiyana Moonblaze": "Kelm Hargunth"}
BG_TWIN.update({v: k for k, v in list(BG_TWIN.items())})


# (2026-12-14, the Delegator's cleanup brief, item 2; the user's rule of 2026-12-11: "Alliance only, no friend uses Horde so it can be
# totally scraped") every table is the Alliance's: a shared table reads the Alliance's words, sources, quests and alternatives, and no row
# names the Horde (page_lint's "faction" rule fails a page that does)
ONE_SIDE = "alliance"
EITHER = re.compile(r"(?:(sold by|quest:) )?([^()|<>]+?) \(Alliance\) or (?:(?:sold by|quest:) )?([^()|<>]+?) \(Horde\)")


def one_side_words(text, side):
    """"X (Alliance) or Y (Horde)" (a vendor, a quest, a reputation) as the one side's own: "X" for the Alliance, "Y" for the Horde."""
    if not text or side not in ("alliance", "horde"):
        return text
    return EITHER.sub(lambda m: ((m.group(1) + " ") if m.group(1) else "") + (m.group(2) if side == "alliance" else m.group(3)), text)


def side_words(text, side):
    """A battleground source in a faction's table names that faction's reputation and quartermaster; in a shared table (side None) a
    row whose faction and quartermaster are of different sides names both sides."""
    m = re.match(r"battleground \((.+?) \(Alliance\) or (.+?) \(Horde\), ([A-Za-z]+)\)(.*)$", text)
    if m and side in ("alliance", "horde"):
        fac = m.group(1) if side == "alliance" else m.group(2)
        rest = m.group(4)
        v = re.search(r"sold by (.+?) \(Alliance\) or sold by (.+?) \(Horde\)", rest)
        if v:
            rest = rest[:v.start()] + "sold by " + (v.group(1) if side == "alliance" else v.group(2)) + rest[v.end():]
        text = f"battleground ({fac}, {m.group(3)}){rest}"
    text = one_side_words(text, side)
    names = sorted(BG_SIDE, key=len, reverse=True)
    found = [n for n in names if n in text]
    if not found:
        return text
    if side in ("alliance", "horde"):
        for n in found:
            if BG_SIDE[n] != side and n in BG_TWIN:
                text = text.replace(n, BG_TWIN[n])
        return text
    sides = {BG_SIDE[n] for n in found}
    m = re.match(r"battleground \(([^(),]+), ([A-Za-z]+)\), sold by ([^,|]+?)\s*$", text)
    if len(sides) > 1 and m and m.group(1) in BG_TWIN and m.group(3) in BG_TWIN:
        a, h = (m.group(1), BG_TWIN[m.group(1)]) if BG_SIDE[m.group(1)] == "alliance" else (BG_TWIN[m.group(1)], m.group(1))
        va, vh = (m.group(3), BG_TWIN[m.group(3)]) if BG_SIDE[m.group(3)] == "alliance" else (BG_TWIN[m.group(3)], m.group(3))
        return f"battleground ({a} (Alliance) or {h} (Horde), {m.group(2)}), sold by {va} (Alliance) or sold by {vh} (Horde)"
    return text


def _alt_text(alt):
    name, url, less = alt
    # a candidate level with or ahead of the shown item on the pass's screen reads "about as good" (inside its noise: the item stays
    # because the confirmation kept it)
    return (f"[{name}]({url})" if url else name) + (f", about {less:.1%} less" if less >= 0.0005 else ", about as good")


# (2026-12-09, the second read, item 40) Easy Pre-BiS's one necklace enchant from an easy formula (a vendor's formula, ordinary materials)
# is Healing Power: +11 healing and +4 spell damage. The casters, Retribution, Protection paladins and Enhancement gain by its spell
# damage. On the Easy lists of the warrior, the rogue and the melee hunter it is worth 0.02% (Arms 800.59 / 800.44, Combat 938.42 / 938.22,
# Beast-Survival 907.32 / 907.11 DPS with and without it, seed 1, the same on seed 2; 3,000 fights, a full raid): some spell-damage effect
# of the simulated character, not traced.
PHYSICAL_NECK = {"warrior", "rogue", "hunter"}
PHYSICAL_NECK_NOTE = "worth 0.02% for this spec in the simulator: an optional purchase"


# (2026-12-11, the Delegator's decision on the user's "2nd best / 3rd best" question) the list tables' layout, one switch: "B" Slot | Best |
# 2nd best | 3rd best, each item's source and enchant under it; "A" Slot | Best | From | Enchant | 2nd best | 3rd best; "one" the
# four-column table of 2026-11-23 to 2026-12-10 (Slot | Item | From | Enchant, the raced runner-up in a hard row's note)
LIST_LAYOUT = "B"
# "sold by" and "quest:" said once in an either-faction line (page-audit S62; the guide export's words since 2026-12-10)
ONCE = re.compile(r"(sold by|quest:) ([^()]+?) \((Alliance|Horde)\) or \1 ")


def say_once(s):
    return ONCE.sub(r"\1 \2 (\3) or ", s) if s else s


def _raid_mats_words():
    """The raid materials' words from gear_lists.NEW_RAID_MATS (the record that makes these crafts True BiS items): the raids each
    material comes from ("raid materials: Hyjal Summit and The Barrow Deeps"); the opening date when the record names no raid."""
    import ast
    src = (HERE / "raidsim" / "gear_lists.py").read_text(encoding="utf-8")
    m = re.search(r"^NEW_RAID_MATS = (\{.*?\})$", src, re.M)
    mats = ast.literal_eval(m.group(1)) if m else {}
    raids = sorted({r for v in mats.values() for r in re.findall(r"from (.+?) items", v)})
    if not raids:
        return "materials from the raids opened 2026-12-09"
    # the raid's own name, The Barrow Deeps (the guide's words since 2026-12-10; the record says "Hyjal Summit and Barrow Deeps")
    return "raid materials: " + " and ".join(raids).replace("and Barrow Deeps", "and The Barrow Deeps")


RAID_MATS_WORDS = _raid_mats_words()


@functools.lru_cache(maxsize=None)
def _row_by_id():
    """Every list row of every spec by item id, a shared table's row before a faction table's (whose words name one side)."""
    out = {}
    specs = data().get("specs") or {}
    for k in sorted(specs):
        for lk in sorted(specs[k].get("lists") or {}, key=lambda x: ("-" in x, x)):
            for r in specs[k]["lists"][lk]["rows"]:
                out.setdefault(r["id"], r)
    return out


@functools.lru_cache(maxsize=None)
def _side_quests(iid):
    """(the Alliance's quest, the Horde's) for a reward each faction has its own quest for, by item-sources.json; else None."""
    qs = [f for f in (_live()[0].get(str(iid)) or {}).get("facts") or [] if f.get("kind") == "quest" and f.get("name")]
    if {f.get("side") for f in qs} != {1, 2}:
        return None
    a, h = (next(f["name"] for f in qs if f.get("side") == s) for s in (1, 2))
    return None if a == h else (a, h)


def quest_words(words, iid, side):
    """(2026-12-11, page-audit S69) the database keeps one quest an item: the faction's own quest in its words (Beastslayer's Trident is
    Mapping the Way Forward for the Alliance, The Dark Crystal for the Horde), both in a shared table."""
    ah = _side_quests(iid) if iid and (words or "").startswith("quest: ") else None
    if not ah:
        return words
    had = [q for q in ah if q in words]
    if len(had) != 1:
        return words
    own = {"alliance": ah[0], "horde": ah[1]}.get(side)
    return words.replace(had[0], own or f"{ah[0]} (Alliance) or {ah[1]} (Horde)")


def own_side(iid, words=""):
    """"alliance" or "horde" for an item only one side can have, else None: the database's restriction or a reputation of one side
    (_side_ids), else a battleground source whose quartermaster is one side's alone (page-audit S66: vendor_rep.csv keeps both
    reputations for every Warsong Gulch quartermaster item, so Legionnaire's Band read as either side's, "sold by Kelm Hargunth")."""
    if iid in _side_ids("Alliance"):
        return "alliance"
    if iid in _side_ids("Horde"):
        return "horde"
    v = re.search(r"sold by ([^,(|]+?)\s*(?:,|$)", words or "")
    if (words or "").startswith("battleground") and v and " or sold by " not in words and v.group(1) in BG_SIDE:
        return BG_SIDE[v.group(1)]
    return None


def side_tag(iid, words, side):
    """(words, tag) for an item in a table: a shared table's one-side item reads that side's words and says "(Horde only)"."""
    own = None if side else item_side(iid) if iid else own_side(iid, words)
    if own:
        return side_words(words, own), f" *({own.capitalize()} only)*"
    return words, ""


def _guide():
    """characters/addon_guide.py, loaded once (its sources, sides and words for an item no list shows)."""
    if str(HERE / "characters") not in sys.path:
        sys.path.insert(0, str(HERE / "characters"))
    argv, sys.argv = sys.argv, sys.argv[:1]
    try:
        import addon_guide as AG
    finally:
        sys.argv = argv
    return AG


@functools.lru_cache(maxsize=None)
def _guide_rec(iid):
    AG = _guide()
    if iid not in AG.ITEMS:
        AG.item_rec(iid, where=None)
    r = AG.ITEMS[iid]
    AG.faction_words(r)
    return r


@functools.lru_cache(maxsize=None)
@functools.lru_cache(maxsize=None)
def _side_reads():
    """raidsim/side-reads.json: sides read on Wowhead Forever's quest pages where item-sources.json's facts are wrong (2026-12-14)."""
    p = HERE / "raidsim" / "side-reads.json"
    return (json.load(open(p, encoding="utf-8")).get("items") or {}) if p.exists() else {}


def other_side_only(iid, side=ONE_SIDE):
    """(2026-12-14) True when every way to the item is the other side's: item_side, or Wowhead Forever's facts (raidsim/item-sources.json)
    all for the other faction (side 1 Alliance, 2 Horde; 3 and none are both)."""
    other = "horde" if side == "alliance" else "alliance"
    read = (_side_reads().get(str(iid)) or {}).get("side")   # a side read on the quest's own page wins over the facts
    if read:
        return read == other
    if item_side(iid) == other:
        return True
    facts = (_live()[0].get(str(iid)) or {}).get("facts") or []
    code = 2 if other == "horde" else 1
    return bool(facts) and all(f.get("side") == code for f in facts)


def item_side(iid):
    """"alliance" or "horde" for an item only one side can have: the database's restriction, a lone quartermaster in the page's own
    words, else the guide export's side (a quest or vendor of one side: Deep Woodlands Cloak, a Horde quest's reward the database marks
    for neither side, had been offered in Alliance tables); None for both sides."""
    row = _row_by_id().get(iid)
    own = own_side(iid, source_words(row) if row else "")
    if own:
        return own
    return (_guide_rec(iid).get("needs") or {}).get("side") or None


def alt_words(iid, side=None, key=None):
    """Where an alternative comes from, in a player's words: the page's own words when some list shows the item (side_words for a
    faction table, "sold by" said once), else the guide export's first source that side can use (characters/addon_guide.py); in a
    shared table a one-side item says so."""
    if not iid:
        return ""
    own = None if side else item_side(iid)
    tag = f" ({own.capitalize()} only)" if own else ""
    if key is not None and iid in _rules()[2]:   # (2026-12-11, the Delegator's finding 4) the page's words, made for this list and side
        w = source_words(alt_row(iid, str(key)))
        if w and w != "-":
            return say_once(quest_words(side_words(w, side or own), iid, side or own)) + tag
    row = _row_by_id().get(iid)
    if row:
        return say_once(side_words(source_words(row), side or own)) + tag
    r = _guide_rec(iid)
    want = side or own
    s = next((x for x in r.get("sources") or [] if x.get("side") in (None, want)), None) if want else (r.get("sources") or [None])[0]
    return say_once(currency_words(iid, (s or {}).get("page_text") or (s or {}).get("text") or "source not in the records")) + tag


def _why_alt(h):
    """A hard row's reason in the 2nd best cell: what a player is without when they take the 2nd."""
    w = h["why"]
    if w.startswith("needs "):
        return "without " + w[6:]
    if w.startswith("a raid reward"):
        return "without the raids"
    if "auction house" in w:
        return "without the auction house"
    return w


def _sets_on(sets_on):
    """{set name: [bonus piece counts on]} from a list's sets_on ("Shadowcraft Armor (2pc)")."""
    on = collections.defaultdict(list)
    for x in sets_on or []:
        m = re.match(r"(.+) \((\d)pc\)$", x)
        if m:
            on[m.group(1)].append(int(m.group(2)))
    return on


def _loses(row, alt_id, rows, on):
    """" (loses the <set> 3-piece bonus)" when the swap takes a counted set piece out and the count falls under a bonus that is on."""
    db = _items()
    sn = (db.get(row.get("id")) or {}).get("setName")
    if not sn or not alt_id or (db.get(alt_id) or {}).get("setName") == sn or sn not in on:
        return ""
    have = sum(1 for r in rows if (db.get(r.get("id")) or {}).get("setName") == sn)
    lost = sorted(k for k in on[sn] if k > have - 1)
    return f" (loses {'' if sn.startswith('The ') else 'the '}{sn} {', '.join(f'{k}-piece' for k in lost)} bonus)" if lost else ""


UNSIM_BEST = 0.01   # (2026-12-11, the Delegator) an item whose effect the simulator does not play may be the Best when its stats alone come this close


@functools.lru_cache(maxsize=None)
def _unsimulated():
    """The item ids whose effect the simulator leaves out (raidsim/effects-inventory.json's skipped_matters, gear_links.skipped_ids)."""
    p = HERE / "raidsim" / "effects-inventory.json"
    d = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    return frozenset(x["id"] for v in d.get("lists", {}).values() for c in v.get("classes", {}).values() for x in c.get("skipped_matters") or [])


def _unsim_tag(a):
    """The words after an alternative whose effect the simulator does not play; within UNSIM_BEST of the Best it may be the Best."""
    if a.get("id") not in _unsimulated():
        return ""
    return " *(on its stats alone: its effect is not simulated" + ("; it may be the best)*" if a["less"] <= UNSIM_BEST else ")*")


def _alt_cell(a, side, unit, row, rows, on, why="", first=None, where="", key=None, tags=None):
    """One alternative's cell: the reason (a hard row's), the item (its name told apart from another item of the same name in the row,
    **PvP** when only PvP puts it in the list), how much less, the set bonus it loses, where it comes from."""
    nm = a["name"] + (f" ({tags[a['id']]})" if tags and a.get("id") in tags else "")
    mk = (alt_row(a["id"], str(key)).get("marks") or {}) if key is not None and a.get("id") else {}
    pvp = (" **PvP**" if mk.get("pvp") else "") + (f" *(you need {prof_words(a.get('id'), mk['profession'])})*" if mk.get("profession") else "")
    link = (f"[{nm}]({a['url']})" if a.get("url") else nm) + pvp
    if first is not None and abs(a["less"] - first["less"]) < SAME:
        num = "about the same as the 2nd"
    elif a["less"] < 0.0005:
        num = "about the same"
        FINDINGS.append(("level", f"{where}: {a['name']} reads {-a['less']:+.2%} against the item shown ({a['evidence']})",
                         -a["less"], a["evidence"]))
    else:
        num = f"about {a['less']:.1%} less{unit}"
    w = alt_words(a.get("id") or next((i for i in a.get("ids") or [] if i), None), side, key)
    return f"{f'*{why}:* ' if why else ''}{link}, {num}{_unsim_tag(a)}{_loses(row, a.get('id'), rows, on)}" + (f"<br>{w}" if w else "")


def _url_id(url):
    return int(re.sub(r"\D", "", (url or "").rsplit("=", 1)[-1]) or 0) or None


def _alt_cells(k, alts, per, side, unit, row, rows, on, why, where, key, tags):
    """The 2nd (k 0) or 3rd (k 1) best's cell: one item for both factions, else (`per`, 2026-12-11) each faction's own."""
    one = lambda al, s: _alt_cell(al[k], s, unit, row, rows, on, "" if per else why, first=al[0] if k else None, where=where,   # noqa: E731
                                  key=key, tags=tags) if len(al) > k else "not raced"
    if not per:
        return one(alts, side)
    pre = f"*{why}:* " if why else ""
    ca, ch = (one(per[s], s) for s in ("alliance", "horde"))
    if ca == ch:
        return pre + ca
    COUNT[f"{'3rd' if k else '2nd'} per faction"] += 1
    return f"{pre}**Alliance:** {ca}<br>**Horde:** {ch}"


def list_rows(rows, ctx=None, sets_on=None, slot_notes=None):
    """A list set's table in LIST_LAYOUT's layout. PvP items and profession-bound crafts are marked. `ctx` (class, spec, list key, the
    set's items, role) gives the raced alternatives (ranked_alts): the 2nd and 3rd best of a slot, each one slot swapped against the set
    as listed; a hard row (an item most players cannot simply get) keeps its requirement in the Best cell and its 2nd best names what a
    player is without; a costly auction buy (100 gold or more) gets the best alternatives that are no auction buy. `sets_on`: the
    list's set bonuses on, to say which a swap loses. `slot_notes`: {(slot, n): words} after a row's Best item (set_break_notes)."""
    if LIST_LAYOUT == "one":
        if carry_on():
            raise SystemExit("gear_tables: the carry (WOW_FOREVER_CARRY) is written for layout B only")
        return list_rows_one(rows, ctx)
    side = next((s for s in ("alliance", "horde") if ctx and len(ctx) > 2 and s in str(ctx[2]).split("-")), None) or ONE_SIDE
    role = ctx[4] if ctx and len(ctx) > 4 else None
    unit = " tank value" if role == "tank" else " capacity" if role == "heal" else ""
    on = _sets_on(sets_on)
    o = (["| Slot | Best | 2nd best | 3rd best |", "|---|---|---|---|"] if LIST_LAYOUT == "B" else
         ["| Slot | Best | From | Enchant | 2nd best | 3rd best |", "|---|---|---|---|---|---|"])
    seen = collections.Counter()
    for row in rows:
        nkey = (row["slot"], seen[row["slot"]])
        seen[row["slot"]] += 1
        m = dict(row.get("marks") or {})
        if not m.get("profession") and bop_craft(row.get("id")):   # (2026-12-11) a set made before the database knew the craft (Idol of the Dream)
            m["profession"] = bop_craft(row["id"])
        tags = (" **PvP**" if m.get("pvp") else "") + (f" *(you need {prof_words(row.get('id'), m['profession'])})*" if m.get("profession") else "") \
            + (" *(effect not simulated)*" if row.get("effect_not_simulated") else "") \
            + (f" *({slot_notes[nkey]})*" if slot_notes and nkey in slot_notes else "")
        h = dict(row["hard"]) if row.get("hard") else None
        sw = say_once(side_words(quest_words(source_words(row), row.get("id"), side), side or (ctx[2].split("-")[1] if ctx and "-" in str(ctx[2]) else None)))
        if not row.get("faction_alt"):   # (page-audit S66) a shared table's one-side item
            sw, st = side_tag(row.get("id"), sw, side)
            tags += st
        if h and h.get("why") == "an epic only the auction house sells (a world drop)" and not sw.startswith(("world drop: the auction",
                                                                                                                  "auction house")):
            h["why"] = ("a summoned Abyssal lord's drop: a group fight" if "Abyssal lord" in sw else
                        "a world boss's drop" if "(a world boss)" in sw else "a drop that binds")
        un = unavailable(row.get("id"))   # (2026-12-11) a set's own lord item: marked, its 2nd best is the one to use; no swap
        costly = not h and _ah_buy(row.get("id")) and (_ah_copper(row.get("id")) or 0) >= 1000000
        nah = bool(costly or (h and "auction house" in h.get("why", "")))
        stale = carry_stale(ctx, row)   # (2026-12-12) the Best changed since the alternatives were raced: none shown
        alts = [] if stale else ranked_alts(ctx, row, non_ah=nah, n=12)
        # (2026-12-11) past the two columns: items whose effect is not simulated and whose stats alone come within UNSIM_BEST of the Best
        maybe = [x for x in alts[2:] if x.get("id") in _unsimulated() and x["less"] <= UNSIM_BEST]
        alts = alts[:2]
        fa = row.get("faction_alt")
        per = None   # (2026-12-11) a shared table whose 2nd or 3rd best only one faction can have: each faction's own
        if ctx and not side and not stale and any(x.get("id") and item_side(x["id"]) for x in alts):
            # a faction's own copy of the row's item (faction_alt) is its Best, never its alternative
            per = {s: ranked_alts(ctx, row, non_ah=nah, side=s,
                                  exclude=((_url_id(fa["url"]),) if fa and fa.get("for", "").lower() == s else ()))
                   for s in ("alliance", "horde")}
        if ctx and REPORT_CHANGES and not stale:   # (2026-12-11, the Delegator's finding 1) what the lists' rules of today change in the two cells
            before = ranked_alts(ctx, row, non_ah=nah, elig=False)
            for k_, lab in ((0, "2nd"), (1, "3rd")):
                b_ = before[k_]["id"] if len(before) > k_ else None
                a_ = alts[k_]["id"] if len(alts) > k_ else None
                if b_ == a_:
                    continue
                cause = (why_out(str(ctx[2]), b_) if b_ else None) or "moved up: an item ahead of it went out"
                CHANGES.append((lab, cause, f"{ctx[0]}|{ctx[1]}|{ctx[2]}|{row['slot']}: {before[k_]['name'] if len(before) > k_ else '-'} -> "
                                + (alts[k_]["name"] if len(alts) > k_ else "not raced")))
        ids = [row.get("id")] + [x.get("id") for x in alts] + [x.get("id") for v in (per or {}).values() for x in v]
        names = collections.defaultdict(set)
        for i_ in ids:
            if i_:
                names[(_items().get(i_) or {}).get("name")].add(i_)
        ntags = {}
        for nm_, s_ in names.items():   # (the Delegator's finding 2) two items of one name in a row: the guide export's suffixes
            if len(s_) > 1:
                ntags.update(name_tags(sorted(s_)))
        if h and not un and not (m.get("profession") and h["why"].startswith("needs ")):   # the profession tag says it already
            tags += f" *({h['why']})*"
        why = "" if un else _why_alt(h) if h else "without the auction house" if costly else ""
        fb = bool(h and h.get("fallback") and _fallback_ok(h, ctx, row)) if not alts and not stale else False
        if un:
            tags += " *(not obtainable yet, as far as we know" + (": use the 2nd best" if alts or fb else "") + ")*"
        if fa and not ONE_SIDE:   # a one-faction item in a set shown as one set: the other side's item (its twin when the stats are the same)
            if fa.get("twin") and fa.get("name") == row.get("name"):
                tags += f" ({fa['faction']}; {fa['for']}: [its own copy]({fa['url']}), the same name and stats)"
            else:
                tags += f" ({fa['faction']}; {fa['for']}: [{fa['name']}]({fa['url']}){', the same stats' if fa.get('twin') else ''})"
        e = row.get("enchant")
        ench = ench_text(e, needs=True) if e else "-"
        if e and e.get("name") == "Enchant Necklace - Healing Power" and ctx and ctx[0] in PHYSICAL_NECK:
            ench += " *(" + PHYSICAL_NECK_NOTE + ")*"
        where = f"{ctx[0]}|{ctx[1]}|{ctx[2]}|{row['slot']}" if ctx else row["slot"]
        if alts:
            c2 = _alt_cells(0, alts, per, side, unit, row, rows, on, why, where, ctx[2] if ctx else None, ntags)
            COUNT[f"2nd {alts[0]['evidence']}"] += 1
        elif fb:
            fid = int(re.sub(r"\D", "", (h.get("fallback_url") or "").rsplit("=", 1)[-1]) or 0) or None
            w = alt_words(fid, side, ctx[2] if ctx else None) if fid else ""
            c2 = (f"*{why}:* " if why else "") + f"[{h['fallback']}]({h['fallback_url']}), not raced" + (f"<br>{w}" if w else "")
            COUNT["2nd not raced (a fallback named)"] += 1
        elif stale:
            c2 = NOT_AGAIN
            COUNT["2nd not measured again yet"] += 1
        else:
            c2 = "not raced"
            COUNT["2nd not raced"] += 1
        if len(alts) > 1:
            c3 = _alt_cells(1, alts, per, side, unit, row, rows, on, "", where, ctx[2] if ctx else None, ntags)
            COUNT[f"3rd {alts[1]['evidence']}"] += 1
            if abs(alts[1]["less"] - alts[0]["less"]) < SAME:
                COUNT["3rd about the same as the 2nd"] += 1
        elif stale:
            c3 = NOT_AGAIN
            COUNT["3rd not measured again yet"] += 1
        else:
            c3 = "not raced"
            COUNT["3rd not raced"] += 1
        for x in maybe:
            own_ = item_side(x["id"]) if not side else None
            c3 += (f"<br>*May be the best:* [{x['name']}]({x['url']}){f' ({own_.capitalize()} only)' if own_ else ''}, about {max(x['less'], 0):.1%} less{unit} on its stats "
                   "alone (its effect is not simulated)")
            COUNT["may be the best, effect not simulated"] += 1
        best = f"[{row['name']}" + (f" ({ntags[row['id']]})" if row.get("id") in ntags else "") + f"]({row['url']}){tags}"
        if LIST_LAYOUT == "B":
            o.append(f"| {row['slot']} | {best}<br>{sw}" + (f"<br>Enchant: {ench}" if ench != "-" else "") + f" | {c2} | {c3} |")
        else:
            o.append(f"| {row['slot']} | {best} | {sw} | {ench} | {c2} | {c3} |")
    return o


REPORT_CHANGES = False   # the report script's switch: list each 2nd and 3rd cell the lists' rules of today change, with the cause
CHANGES = []

# (2026-12-12, the Delegator's interim export) The 2nd and 3rd choices were raced against the pushed sets. Until they are raced
# against the new sets, a page made from the new sets keeps them only in a slot whose Best item is the pushed page's own; a slot
# whose Best changed reads NOT_AGAIN. WOW_FOREVER_CARRY names a JSON file {"pushed_links": the pushed raidsim/gear-links.json,
# relative to the repository or absolute}; without it nothing changes (the GearCheck guide export never sets it).
NOT_AGAIN = "not measured again yet"
CARRY_NOTE = ("The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item "
              "changed since, they read \"" + NOT_AGAIN + "\".")
CONS_MARK = "measured in the earlier set"   # the consumables gains of a page whose True Pre-BiS set changed since they were measured


@functools.lru_cache(maxsize=None)
def _carry():
    import os
    f = os.environ.get("WOW_FOREVER_CARRY")
    if not f:
        return None
    c = json.load(open(f, encoding="utf-8"))
    pl = pathlib.Path(c["pushed_links"])
    if not pl.is_absolute():
        pl = HERE.parent.parent / pl
    return {"specs": json.load(open(pl, encoding="utf-8")).get("specs") or {}}


def _pushed_rows(spec_key, key):
    """The pushed page's rows of a list, {slot index: item id}: the list's own key, else its base list (the one-slot pass's key)."""
    L = ((_carry() or {}).get("specs", {}).get(spec_key) or {}).get("lists") or {}
    x = L.get(key) or L.get(str(key).split("-")[0]) or {}
    return {r.get("index"): r.get("id") for r in x.get("rows") or []}


def carry_stale(ctx, row):
    """True when the carry is on and the row's Best item is not the pushed page's item for the same slot (its alternatives were
    raced against another item); False when the carry is off, the slot is unchanged, or stage D raced the slot against this set."""
    if not _carry() or not ctx or _d_slot(ctx, row) is not None:
        return False
    role = ctx[4] if len(ctx) > 4 else None
    sk = f"{ctx[0]}|{ctx[1]}" + (f"|{role}" if role else "")
    return _pushed_rows(sk, ctx[2]).get(row.get("index")) != row.get("id")


def carry_on():
    return bool(_carry())


def cons_stale(page_key):
    """(the consumables section's mark) True when the carry is on and the page's True Pre-BiS set, where its consumables gains were
    measured, differs from the pushed page's. `page_key`: consumables-section.json's key ("class|spec", "class|spec (tank)", or a
    healer page's "class|spec")."""
    if not _carry():
        return False
    tank = page_key.endswith(" (tank)")
    base = page_key[:-len(" (tank)")] if tank else page_key
    cur = data().get("specs") or {}
    sk = base + "|tank" if tank else base if base in cur else base + "|heal"
    now = {r.get("index"): r.get("id") for r in (((cur.get(sk) or {}).get("lists") or {}).get("prebis") or {}).get("rows") or []}
    return bool(now) and now != _pushed_rows(sk, "prebis")


def _fallback_ok(h, ctx, row=None):
    """A hard row's named fallback, when the list's rules of today admit it (the Delegator's finding 1); counted when they do not."""
    fid = _url_id(h.get("fallback_url"))
    if not ctx or not fid:
        return True
    prof = ((row or {}).get("marks") or {}).get("profession") or bop_craft((row or {}).get("id"))
    w = why_out(str(ctx[2]), fid) or (f"it needs {bop_craft(fid)} too" if prof and bop_craft(fid) else None)
    if w:
        COUNT[f"fallback out: {w}"] += 1
        CHANGES.append(("fallback", w, f"{ctx[0]}|{ctx[1]}|{ctx[2]}: {h['fallback']}"))
    return not w


def name_tags(ids):
    """{id: suffix} telling apart items of one name (the guide export's rule, characters/addon_guide.disambiguate): the required
    level when it separates them, else the class the rewarding quest asks for, else the side, else the item id."""
    db = _items()
    lv = {i: (db.get(i) or {}).get("reqLvl") for i in ids}
    if all(lv.values()) and len(set(lv.values())) == len(ids):
        return {i: f"level {lv[i]}" for i in ids}
    AG = _guide()
    cl = {i: AG.CLASS_BITS.get(AG._QCLASS.get(-i, 0)) for i in ids}
    if all(cl.values()) and len(set(cl.values())) == len(ids):
        return cl
    sd = {i: item_side(i) for i in ids}
    if all(sd.values()) and len(set(sd.values())) == len(ids):
        return {i: v.capitalize() for i, v in sd.items()}
    return {i: f"item {i}" for i in ids}


ALT_NOTE = ("2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on "
            "2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 "
            "or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined "
            "gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell "
            "says which.")


def list_rows_one(rows, ctx=None):
    """A list set's table: Slot | Item | From | Enchant; PvP items and profession-bound crafts marked. `ctx` (class, spec, list key): the
    raced runner-ups (2026-12-01, the audit session's read, findings 10 and 11): a hard row's "otherwise" is the raced runner-up with its
    gap wherever a race exists ("not raced" only where none does), and an auction buy of 100 gold or more gets the best raced item of the
    slot that is no auction buy."""
    o = ["| Slot | Item | From | Enchant |", "|---|---|---|---|"]
    for row in rows:
        m = row.get("marks") or {}
        tags = (" **PvP**" if m.get("pvp") else "") + (f" *(you need {prof_words(row.get('id'), m['profession'])})*" if m.get("profession") else "") \
            + (" *(effect not simulated)*" if row.get("effect_not_simulated") else "")
        h = dict(row["hard"]) if row.get("hard") else None
        sw = side_words(quest_words(source_words(row), row.get("id"), ONE_SIDE),
                        (ctx[2].split("-")[1] if ctx and len(ctx) > 2 and "-" in str(ctx[2]) else None) or ONE_SIDE)
        if h and h.get("why") == "an epic only the auction house sells (a world drop)" and not sw.startswith(("world drop: the auction",
                                                                                                                  "auction house")):
            # (2026-12-01, finding 9) a bound boss drop is no auction buy: the Abyssal lords' rings and necklaces
            h["why"] = ("a summoned Abyssal lord's drop: a group fight" if "Abyssal lord" in sw else
                        "a world boss's drop" if "(a world boss)" in sw else "a drop that binds")
        ra = raced_alt(ctx, row, non_ah=bool(h and "auction house" in h.get("why", "")))
        if h:   # (2026-11-23b, rule 3) an item most players cannot simply get: why, and the next-best item (raced where a race exists)
            alt = (f"; otherwise {_alt_text(ra)}" if ra else
                   f"; otherwise [{h['fallback']}]({h['fallback_url']}), not raced" if h.get("fallback") else "")
            if m.get("profession") and h["why"].startswith("needs "):   # one tag: the profession tag above already names the need
                pw = prof_words(row.get("id"), m["profession"])
                tags = tags.replace(f" *(you need {pw})*", f" *(you need {pw}{alt})*")
            else:
                tags += f" *({h['why']}{alt})*"
        if not h and _ah_buy(row.get("id")) and (_ah_copper(row.get("id")) or 0) >= 1000000:
            # (finding 11) a costly auction buy (100 gold or more) with no hard note: the best raced item of the slot that is no auction buy
            ra2 = raced_alt(ctx, row, non_ah=True)
            tags += f" *(otherwise {_alt_text(ra2)})*" if ra2 else " *(no raced alternative in the records)*"
        fa = row.get("faction_alt")
        if fa and not ONE_SIDE:   # a one-faction item in a set shown as one set: the other side's item (its twin when the stats are the same)
            if fa.get("twin") and fa.get("name") == row.get("name"):   # (2026-12-09, the second read, item 56: one name on both sides)
                tags += f" ({fa['faction']}; {fa['for']}: [its own copy]({fa['url']}), the same name and stats)"
            else:
                tags += f" ({fa['faction']}; {fa['for']}: [{fa['name']}]({fa['url']}){', the same stats' if fa.get('twin') else ''})"
        e = row.get("enchant")
        ench = ench_text(e, needs=True) if e else "-"
        if e and e.get("name") == "Enchant Necklace - Healing Power" and ctx and ctx[0] in PHYSICAL_NECK:
            ench += " *(" + PHYSICAL_NECK_NOTE + ")*"
        o.append(f"| {row['slot']} | [{row['name']}]({row['url']}){tags} | {sw} | {ench} |")
    return o


def list_facts(x):
    """The lines under a list's table: hit against the caps, the set bonuses on, the bonuses not simulated, the currency."""
    o = []
    hit = x.get("hit") or {}
    used = {u["hit"]: u for u in hit.get("used") or []}
    if used:
        parts = []
        mh, oh = used.get("melee_main_hand"), used.get("melee_off_hand")
        if mh and oh and mh["value"] == oh["value"]:
            parts.append(f"melee {mh['value']:g}% (both hands; useful up to {mh['cap']:g}% for a dual wielder's swings)")
        else:
            parts += [f"{HIT_NAME[k]} {used[k]['value']:g}% of {used[k]['cap']:g}%" for k in ("melee_main_hand", "melee_off_hand") if k in used]
        parts += [f"{HIT_NAME[k]} {used[k]['value']:g}% (cap {used[k]['cap']:g}%)" for k in ("ranged", "spell") if k in used]
        line = "Hit: " + "; ".join(parts)
        if hit.get("flags"):
            line += ". Past every cap this build uses: some of this hit is wasted"
        o.append(line + ".")
    if x.get("sets_on"):
        o.append("Set bonuses on: " + ", ".join(x["sets_on"]) + ".")
    for u in x.get("unsimulated") or []:
        for b in u.get("reached") or []:
            text = b["text"] if "$" not in (b.get("text") or "$") else "an effect the simulator does not play"
            o.append(f"Set bonus not simulated: {u['set']} ({b['pieces']} pieces): {text}")
    cc = x.get("currency_cost")
    if cc:
        tot = cc.get("total", cc) if isinstance(cc, dict) else cc
        o.append("Currency: " + (", ".join(f"{v} {k}" for k, v in tot.items()) if isinstance(tot, dict) else str(tot)) + ".")
    return [f"*{line}*" for line in o]


PAIRS = {10: (10, 11), 11: (10, 11), 12: (12, 13), 13: (12, 13)}   # rings and trinkets: compared as pairs, order-blind


def shown_tables(L, t):
    """[(label, key)] of the tables the page shows for list t: each faction's set when the best set holds one-faction items, else the
    list's own set (label "")."""
    sides = [k for k in (f"{t}-alliance", f"{t}-horde") if k in L]
    if (L[t].get("faction_alternatives") or L[t].get("one_faction")) and sides:
        return [(k.split("-")[1].capitalize(), k) for k in sides]
    return [("", t)]


def nopvp_shown(L, t):
    """Whether the page shows list t's without-PvP table (the list holds a PvP reward and the record has the set)."""
    return t != "dungeon" and f"{t}-nopvp" in L and any((r.get("marks") or {}).get("pvp") for r in L[t]["rows"])


def lord_item(row):
    """(2026-12-01, the boss rule) True when a row's item comes only from a summoned Abyssal lord or duke (raid-class since the user's
    word): its live facts name such a creature and no other usable source. The record blocks' stored kinds predate the rule."""
    src = _live()[0]
    rec = src.get(str(row.get("id"))) or {}
    facts = _facts(rec)
    if not facts or not any(f.get("npc") in SUMMONED for f in facts):
        return False
    return all(f.get("npc") in SUMMONED for f in facts) and set(rec.get("kinds") or []) <= {"world_drop"}


def raid_row(row):
    return bool(set(row.get("kinds") or []) & RAID_KINDS) or lord_item(row)


def set_break_notes(L, k):
    """(2026-12-15, the Delegator's read of mage/raid/fire.md: True Pre-BiS's Sorcerer's Crown, Easy's and True BiS's Spellweaver's Turban)
    {(slot, n): note} for a True BiS table k: a slot whose True Pre-BiS item is a piece of a set with a bonus on there that True BiS does
    not keep, and whose True BiS item is no raid item (one the True Pre-BiS list could have taken): the piece won only with that bonus.
    Render only; the records say it already (the set's sets_on, each row's kinds)."""
    pk = "pre" + k
    if pk not in L:
        pk = "prebis"
    if pk not in L or k not in L:
        return {}
    db = _items()
    pre_on, bis_on = _sets_on(L[pk].get("sets_on")), _sets_on(L[k].get("sets_on"))

    def keyed(rows):
        n, out = collections.Counter(), {}
        for r in rows or []:
            out[(r["slot"], n[r["slot"]])] = r
            n[r["slot"]] += 1
        return out
    pre, bis, notes = keyed(L[pk].get("rows")), keyed(L[k].get("rows")), {}
    for key, b in bis.items():
        a = pre.get(key)
        if not a or a.get("id") == b.get("id") or raid_row(b):
            continue
        sn = (db.get(a.get("id")) or {}).get("setName")
        if not sn or (db.get(b.get("id")) or {}).get("setName") == sn:
            continue
        lost = sorted(set(pre_on.get(sn) or []) - set(bis_on.get(sn) or []))
        if lost:
            the = "" if sn.startswith("The ") else "the "
            notes[key] = (f"True Pre-BiS's {a['name']} wins only with {the}{sn} {max(lost)}-piece bonus; "
                          "True BiS doesn't keep it")
    return notes


def beyond_raid(L, k, label):
    """(2026-11-24, the audit session's read, blocker 2) The True BiS header says the list differs from True Pre-BiS only where a raid
    item wins; for one shown True BiS table (`k`: the main set, a faction's set or the without-PvP set) the rest of the sentence when that
    does not hold against the True Pre-BiS table the page shows beside it (same faction or the without-PvP table when shown, else the
    list's shown tables), rings and trinkets order-blind; None when it holds."""
    if label == "without PvP rewards" and nopvp_shown(L, "prebis"):
        pres = [("without PvP rewards", "prebis-nopvp")]
    else:
        st = shown_tables(L, "prebis") if "prebis" in L else []
        pres = [p for p in st if p[0] == label] or [p for p in st if p[0] == ""] or st
    x, parts, why = L[k], [], None
    for plab, pk in pres:
        pre = {r["index"]: r for r in L[pk]["rows"]}
        other = [r for r in x["rows"] if not raid_row(r)
                 and r["id"] not in {(pre.get(j) or {}).get("id") for j in PAIRS.get(r["index"], (r["index"],))}]
        if not other:
            continue
        lost = [b for b in (L[pk].get("sets_on") or []) if b not in (x.get("sets_on") or [])]
        raid = [r["slot"] for r in x["rows"] if raid_row(r)
                and r["id"] not in {(pre.get(j) or {}).get("id") for j in PAIRS.get(r["index"], (r["index"],))}]
        why = (f"the raid item{'s' if len(raid) > 1 else ''} ({', '.join(raid)}) break{'' if len(raid) > 1 else 's'} True Pre-BiS's "
               + ", ".join(lost) + ", so the set is chosen again around them") if lost and raid else (
               f"the True BiS make chose {'it' if len(other) == 1 else 'them'} with its raid items in the set")
        ref = "" if plab in (label, "") else (" without PvP rewards" if plab == "without PvP rewards" else f"'s {plab} set")
        parts.append(f" differs from True Pre-BiS{ref} outside the raid slots, in " + ", ".join(f"{r['slot']} ({r['name']})" for r in other)
                     + f": {why}.")
    return " It also".join(parts) if parts else None


@functools.lru_cache(maxsize=None)
def _page_tiers():
    f = HERE / "raidsim" / "page-tiers.json"
    return (json.load(open(f, encoding="utf-8")).get("rows") or {}) if f.exists() else {}


def page_tiers(cls, spec_name, role=None):
    """{dungeon|prebis|bis: {dps, ...}} of a damage pick from raidsim/page-tiers.json (page_tiers.py), or None; role "tank": the tank
    pick's row ({value, ...}: tank value against the page record's reference; 2026-12-04, one simulator per page, the tanks too)."""
    return (_page_tiers().get(f"{cls}|{spec_name}" + (" (tank)" if role == "tank" else "")) or {}).get("tiers")


def lord_diff(L, k, label):
    """(2026-12-01) the slots of a shown True BiS table that hold a summoned lord's item True Pre-BiS lacks, in words: "Neck (Wavefront
    Necklace, a summoned Abyssal lord's drop)"."""
    st = shown_tables(L, "prebis") if "prebis" in L else []
    pres = [p for p in st if p[0] == label] or [p for p in st if p[0] == ""] or st
    pre_ids = {r["id"] for _, pk in pres for r in L[pk]["rows"]}
    return ", ".join(f"{r['slot']} ({r['name']}, a summoned Abyssal lord's drop)" for r in L[k]["rows"] if lord_item(r) and r["id"] not in pre_ids)


def lists_section(cls, spec_name, role=None, lacks=None):
    """Markdown lines of a spec's three lists (see the block comment above), or [] when its sets predate the lists. `lacks`: the line a
    tank's or healer's page carries about the rules its maker does not apply yet."""
    s = spec(cls, spec_name, role) or {}
    L = s.get("lists") or {}
    if not L:
        return []
    o = []
    d = {t: L[t]["dps"] for t in LIST_ORDER if t in L and L[t].get("dps")}
    pt = page_tiers(cls, spec_name, role) if role in (None, "tank") else None
    tank = role == "tank"
    if tank:   # (2026-12-04) the tank lists' own numbers were never measured on the current simulator: only page_tiers' are shown
        d = {t: pt[t]["value"] for t in LIST_ORDER if (pt.get(t) or {}).get("value")} if pt else {}
    elif pt:   # (2026-12-01, the audit session's read, finding 1) the one measurement in the page setting; True Pre-BiS is the page number
        d = {t: pt[t]["dps"] for t in LIST_ORDER if (pt.get(t) or {}).get("dps")}
    if d:
        parts = []
        for t in LIST_ORDER:
            if t in d:
                gap = f" ({d[t] / d['dungeon'] - 1:+.1%} over Easy Pre-BiS)" if t != "dungeon" and "dungeon" in d else ""
                # (2026-12-09, the Delegator's read D29) a later list that reads lower than the one before it on both seeds, by less than
                # the 0.5% the pages count as a tie, says so, so a player does not read True BiS as losing to True Pre-BiS
                prev = LIST_ORDER[LIST_ORDER.index(t) - 1] if LIST_ORDER.index(t) else None
                # (the second read, items 14 and 47) every such case says so, a tank's too, beyond the tie as well
                if prev in d and d[t] < d[prev]:
                    rel = [(pt[t].get(k) or 0) / (pt[prev].get(k) or 1) - 1 for k in ("seed1", "seed2")] if pt and not tank else []
                    tie = bool(rel) and all(-0.005 < x <= 0 for x in rel)
                    gap += (f", {1 - d[t] / d[prev]:.1%} below {LIST_NAME[prev]}" + (": inside the 0.5% the pages count as a tie" if tie else "")
                            # (2026-12-14) every list is made on the current pin (stage A and B, 9774cb963): the old reason, sets
                            # chosen on 03b1a2c, no longer holds; each list's set is chosen by its own list's rules
                            + " (each set is chosen by its own list's rules; this is the one measurement of both in the page setting)")
                parts.append(f"{LIST_NAME[t]} {d[t]:.2f}{gap}" if tank else f"{LIST_NAME[t]} {d[t]:.0f}{gap}")
        o += ["**This build in each list's set** (" + ("tank value against the page's reference build, the page setting, 10,000 fights "
              "on two seeds; True Pre-BiS is the page's tank value" if tank else "the page setting, 10,000 fights on two seeds; "
              "True Pre-BiS is the number at the top of the page" if pt else "full raid, the same fights, two seeds") + "): "
              + "; ".join(parts) + ".", ""]
    if carry_on():   # (2026-12-12, the Delegator's interim export)
        o += [f"*{CARRY_NOTE}*", ""]
    for t in LIST_ORDER:
        if t not in L:
            continue
        x = L[t]
        o += [f"#### {LIST_NAME[t]}", "", f"*{LIST_DEF[t]}.* Average item level {x.get('ilvl', '-')}.", ""]
        shown = shown_tables(L, t)
        if t == "bis" and shown == [("", t)]:   # (2026-11-24, the audit session's ruling 3) where the header's sentence does not hold, say so
            lords = lord_diff(L, t, "")
            if lords:
                o[-2] += " It differs from True Pre-BiS in " + lords + "."
            d_ = beyond_raid(L, t, "")
            if d_:
                o[-2] += (" Here it also" if lords else " Here it") + d_   # ("also": the lords' sentence before it)
        if shown != [("", t)]:
            o += ["This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.", ""]
            for lab, k in shown:
                head = f"**{lab}**" + (f" ({L[k]['dps']:.0f})" if L[k].get("dps") else "")
                d_ = beyond_raid(L, k, lab) if t == "bis" else None
                ld_ = lord_diff(L, k, lab) if t == "bis" else ""
                o += [head, ""] + ([f"It differs from True Pre-BiS in {ld_}.", ""] if ld_ else []) + ([f"This set{' also' if ld_ else ''}{d_}", ""] if d_ else []) + list_rows(L[k]["rows"], (cls, spec_name, k, frozenset(r_["id"] for r_ in L[k]["rows"]), role), L[k].get("sets_on"), set_break_notes(L, k) if t == "bis" else None) + [""] + list_facts(L[k]) + [""]
        else:
            o += list_rows(x["rows"], (cls, spec_name, t, frozenset(r_["id"] for r_ in x["rows"]), role), x.get("sets_on"), set_break_notes(L, t) if t == "bis" else None) + [""] + list_facts(x) + [""]
        rv = x.get("rank_variant")
        rd = (rv or {}).get("dps") or {}
        rg = [rd[sd]["rank"] / rd[sd]["main"] - 1 for sd in rd if (rd[sd] or {}).get("main")]
        if rv and rv.get("slots") and not (len(rg) >= 2 and all(v >= RANK_ADDS for v in rg)):
            # (2026-11-24, the audit session's ruling) a variant not 0.2% ahead on both seeds prints no table, only this line; the
            # record keeps it with its numbers
            o += ["If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).", ""]
        elif rv and rv.get("slots"):   # (2026-11-23b) honor-rank gear: a short variant under the list, never in its set
            parts = []
            for y in rv["slots"]:
                if ONE_SIDE:   # (2026-12-14) one side shown: the Alliance's rank item for the slot, no other side's entry
                    y = dict(y)
                    if (y.get("faction") or "").lower() not in ("", ONE_SIDE) and y.get("twin_name"):
                        y.update(name=y["twin_name"], url=y["twin_url"])
                    y.pop("twin_name", None)
                # (2026-12-09, the Delegator's read F32: the other side's entry is its best item for the slot with rank gear allowed, no
                # rank twin; when that is the set's own item it read "Alliance: Felstriker ... in place of Felstriker")
                if y.get("twin_name") and y.get("twin_name") == y.get("main_name"):
                    twin = f" ({y['faction']} only; {y['twin_for']}: keep [{y['twin_name']}]({y['twin_url']}))"
                elif y.get("twin_name") and not _pvp_item(int(re.sub(r"\D", "", y["twin_url"].rsplit("=", 1)[-1]) or 0)):
                    # (2026-12-09, the Delegator's second read of F32) the other side has no rank item for the slot (a daggers rogue's
                    # Horde off hand: Heartseeker): say so, so it does not read as rank gear
                    twin = f" ({y['faction']} only; {y['twin_for']}: no rank item for this slot, so [{y['twin_name']}]({y['twin_url']}))"
                elif y.get("twin_name"):
                    twin = f" ({y['faction']} only; {y['twin_for']}: [{y['twin_name']}]({y['twin_url']}))"
                else:
                    twin = ""
                was = f" in place of [{y['main_name']}]({y['main_url']})" if y.get("main_name") else ""
                parts.append(f"{y['slot']}: [{y['name']}]({y['url']}){twin}{was}")
            g = rv.get("gain")
            o += ["**If you have the honor rank** (rank gear is not in the set above; with it allowed"
                  + (f", {g:+.1%} DPS on the same fights" if g is not None else "")
                  + (f", measured on {rv['date']} with the simulator of that date" if rv.get("date") else "") + "): " + "; ".join(parts) + ".", ""]
        nk = f"{t}-nopvp"
        if nopvp_shown(L, t):
            d_ = beyond_raid(L, nk, "without PvP rewards") if t == "bis" else None
            ld_ = lord_diff(L, nk, "without PvP rewards") if t == "bis" else ""
            o += [f"**{LIST_NAME[t]} without PvP rewards** (the set most players can wear now):", ""] + (
                [f"It differs from True Pre-BiS in {ld_}.", ""] if ld_ else []) + ([f"This set{' also' if ld_ else ''}{d_}", ""] if d_ else [])
            o += list_rows(L[nk]["rows"], (cls, spec_name, nk, frozenset(r_["id"] for r_ in L[nk]["rows"]), role), L[nk].get("sets_on"), set_break_notes(L, nk) if t == "bis" else None) + [""] + list_facts(L[nk]) + [""]
    foot = []
    # (2026-11-24, the audit session's page read item 4: no page says work is in progress that is not) the budgets as made, and this
    # page's own close calls by count; the second pass at the full budgets has not run
    fp = [k for k in L if (L[k].get("budget") or "default") == "first-pass"]
    cc = [k for k in L if L[k].get("close_call")]
    if fp:
        foot.append(f"{len(fp)} of the {len(L)} sets here {'was' if len(fp) == 1 else 'were'} chosen at the first-pass budgets (1,000 fights "
                    "a candidate, 6,000 to confirm)" + ("; the rest at the full budgets (3,000 and 12,000)." if len(fp) < len(L) else "."))
    if cc:
        # (2026-12-01, the audit session's read, finding 4) the second pass at the full budgets ran (2026-11-24 to 11-27; every set is at
        # the full budgets now), so the sentence says what a close call is, not that a pass is to come
        # (2026-12-09, the second read, item 54) "of them" with no set named before it when no first-pass line precedes
        foot.append(f"{len(cc)} of the {len(L)} sets here {'is a close call' if len(cc) == 1 else 'are close calls'}: when made, the "
                    "chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.")
    ns = sorted({r["name"] for k in L for r in L[k]["rows"] if r.get("effect_not_simulated")})
    if ns:
        foot.append("Effects not simulated (the item counts for its stats only): " + ", ".join(ns) + ".")
    if LIST_LAYOUT != "one":   # (2026-12-11, the Delegator's F1) what the 2nd and 3rd best columns rest on, once a page
        foot.append(ALT_NOTE)
    if lacks:
        foot.append(lacks)
    if foot:
        o += ["*" + " ".join(foot) + "*", ""]
    return o
