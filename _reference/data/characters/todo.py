"""The To-do tab, a DRAFT (2026-12-06; not wired into plan.py or the checklist until the user approves it).

The user, through the Delegator's interview of 2026-12-06 (their picks): a new "To-do" tab, the tab the page opens on at 60; "Next up" on
top (the best things to do this session), long goals below with a progress bar each; one short line a row, details on click; auto ticks
from the logout data and the bag snapshot, a checkbox or a number box for what the data cannot see; a "this week" strip, raid prep, the
skipped things folded with their reason, the checks we need from the player. Raid spec for the gear list: Fire. Gold: the mount first,
the cheap gear steps alongside. Tracks: reputations, battleground gear, the Tier 0.5 chain, gold-making crafts. Two or three dungeon runs
a day. The facts are the research of 2026-12-06 (_reference/data/deep-runs/arcea-endgame-research-1206.md), each with its source.

Writes, for the Delegator to read as a player:
  deep-runs/<name>-todo-draft-1206.html  a stand-alone page in the checklist's look (To-do, Gear at 60, Fight at 60)
  deep-runs/<name>-todo-draft-1206.txt   the item list as plain text, with each item's tick source and today's state
  deep-runs/<name>-todo-draft-1206.json  the same items as data

Usage: python _reference/data/characters/todo.py arcea
"""
import argparse
import datetime
import html
import json
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "raidsim"))
import ah_prices as AH   # noqa: E402
import bags   # noqa: E402

TODAY = datetime.date.today()   # past dates leave the strip and the Dated list
STAND = {"Hated": -42000, "Hostile": -6000, "Unfriendly": -3000, "Neutral": 0, "Friendly": 3000, "Honored": 9000, "Revered": 21000,
         "Exalted": 42000}   # raw reputation at the start of each standing (Blizzard's API: raw counts from Neutral's start)
G = 10000   # copper in a gold

# ----------------------------------------------------------------------------------------------------------------------------------
# Data the character's files give


def load(name, ctx=None):
    d = ROOT / "_characters" / name
    cfg = json.loads((d / "character.json").read_text(encoding="utf-8"))
    arm = {p: json.loads((d / "armory" / f"{p}.json").read_text(encoding="utf-8"))
           for p in ("profile", "equipment", "professions", "reputations", "quests-completed")}
    char = arm["profile"]["name"]
    own, where, when = {}, {}, None
    for f in bags.saved_files(cfg):
        snap = bags.snapshot(pathlib.Path(f).read_text(encoding="utf-8", errors="replace"), char)
        if snap:
            when = datetime.datetime.fromtimestamp(snap[0]).strftime("%Y-%m-%d %H:%M")
            for it in snap[1]:
                k = it["id"] or it["name"]
                own[k] = own.get(k, 0) + (it["count"] or 1)
                where.setdefault(k, set()).add(it.get("where") or "bags")
                if it["name"]:
                    own[it["name"]] = own.get(it["name"], 0) + (it["count"] or 1) if it["id"] else own[it["name"]]
    alts = {}   # (2026-12-09) the other characters' bags and bank, for what the user parks on a bank character
    for f in bags.saved_files(cfg):
        text = pathlib.Path(f).read_text(encoding="utf-8", errors="replace")
        for nm in bags.inventory_names(text):
            snap = None if nm == char else bags.snapshot(text, nm)
            if snap and (nm not in alts or snap[0] > alts[nm]["t"]):
                o = {}
                for it in snap[1]:
                    o[it["id"] or it["name"]] = o.get(it["id"] or it["name"], 0) + (it["count"] or 1)
                    if it["name"] and it["id"]:
                        o[it["name"]] = o.get(it["name"], 0) + (it["count"] or 1)
                alts[nm] = {"t": snap[0], "when": datetime.datetime.fromtimestamp(snap[0]).strftime("%Y-%m-%d %H:%M"), "own": o}
    rec = bags.record(cfg, char)
    worn = {it["item"]["id"]: it["name"] for it in arm["equipment"]["equipped_items"]}
    worn_slot = {it["slot"]["type"]: (it["item"]["id"], it["name"]) for it in arm["equipment"]["equipped_items"]}
    reps = {r["faction"]["name"]: r["standing"] for r in arm["reputations"]["reputations"]}
    done = {q["id"] for q in arm["quests-completed"]["quests"]}
    try:
        log = {q["id"] for q in json.loads((d / "armory" / "quests.json").read_text(encoding="utf-8")).get("in_progress", [])}
    except (OSError, ValueError, KeyError):
        log = set()
    skills, recipes = {}, set()
    for p in arm["professions"].get("primaries", []) + arm["professions"].get("secondaries", []):
        for t in p.get("tiers", []):
            skills[p["profession"]["name"]] = max(skills.get(p["profession"]["name"], 0), t.get("skill_points", 0))
            recipes |= {r["name"] for r in t.get("known_recipes", [])}
    fetched = (d / "armory" / "fetched.txt").read_text(encoding="utf-8").strip()
    head = (ctx or {}).get("head") or {}   # the planner's level and gold (plan.fresher: the add-ons' newer record, or your word)
    gold = head.get("gold") if head.get("gold") is not None else (rec or {}).get("money")
    gold_from = (f"the planner's figure, as of {head.get('seen') or head.get('fetched')}" if head.get("gold") is not None
                 else f"ForeverTape, {(rec or {}).get('when')}")
    return {"cfg": cfg, "dir": name, "name": char, "level": head.get("level") or arm["profile"]["level"], "own": own, "where": where, "bags_when": when, "alts": alts,
            "gold": gold, "gold_from": gold_from, "worn": worn, "worn_slot": worn_slot, "reps": reps,
            "done": done, "log": log, "skills": skills, "recipes": recipes, "fetched": fetched, "exp": exports(cfg, char),
            "snap": {"specializations": json.loads((d / "armory" / "specializations.json").read_text(encoding="utf-8"))},
            "logout": datetime.datetime.fromtimestamp(arm["profile"]["last_login_timestamp"] / 1000).strftime("%Y-%m-%d %H:%M")}


def export_dir(cfg):
    p = (cfg.get("ah") or {}).get("prices_csv")
    return pathlib.Path(p).parent if p else pathlib.Path("F:/wow-addons/data/exports")


def read_at(ts):
    """'2026-12-06 18:35', with the age when the reading is more than a day old (a stale number shows as stale)."""
    t = datetime.datetime.fromtimestamp(int(ts))
    age = (datetime.datetime.now() - t).total_seconds() / 86400
    return t.strftime("%Y-%m-%d %H:%M") + (f", {int(age)} day{'s' if int(age) != 1 else ''} old" if age >= 1 else "")


def exports(cfg, char):
    """ForeverTape 0.12.0's exports (2026-12-06; the user's "auto where possible"): currencies.csv (a row per currency, even at 0, and a
    rank_points row) and cooldowns.csv (profession cooldowns: matched by spell id; the profession column read "?" in 0.12.0). A missing
    file or row gives nothing, and the rows fall back to the number box: never a failed run."""
    import csv
    out = {"cur": {}, "cur_name": {}, "rank": None, "cd": {}}
    d = export_dir(cfg)
    rows = []
    try:
        with open(d / "currencies.csv", encoding="utf-8", newline="") as f:
            rows = [r for r in csv.DictReader(f) if r.get("character") == char]
    except (OSError, ValueError, KeyError):
        pass
    try:
        import bags
        saved, rec = bags.currency_rows(cfg, char), bags.record(cfg, char)
    except (OSError, ValueError):
        saved, rec = [], None
    for r in pick_currency_rows(rows, saved, (rec or {}).get("t")):
        if r.get("kind") == "rank_points":
            out["rank"] = r
        elif r.get("currency_id"):
            out["cur"][int(r["currency_id"])] = r
            out["cur_name"][(r.get("name") or "").lower()] = r
    try:
        with open(d / "cooldowns.csv", encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r.get("character") == char and r.get("spell_id"):
                    out["cd"][int(r["spell_id"])] = r
    except (OSError, ValueError, KeyError):
        pass
    return out


STALE_AFTER = 60   # seconds a currency reading may trail the bags record before it reads as possibly out of date


def pick_currency_rows(export_rows, saved_rows, bags_t=None):
    """The newest stamped currency record (2026-12-15, the Delegator: the refresh at 22:04 printed 910 Merchant's Favor read at 19:10 from
    currencies.csv, which the add-on side's exporter had not rewritten yet, while ForeverTape's saved file held 55 read at 22:03): the
    export's rows or the saved file's (bags.currency_rows), whichever set carries the later read_at; the export wins a tie. Each row
    gets "stale" when its reading is more than STALE_AFTER seconds older than the bags record (`bags_t`, bags.record's t)."""
    def newest(rows):
        return max((num(r.get("read_at")) or 0 for r in rows), default=0)
    rows = saved_rows if newest(saved_rows) > newest(export_rows) else export_rows
    out = []
    for r in rows:
        r = dict(r)
        ra = num(r.get("read_at"))
        r["stale"] = bool(bags_t and ra and ra < int(bags_t) - STALE_AFTER)
        r["bags_t"] = bags_t
        out.append(r)
    return out


def cur_read(r):
    """A currency row's read time for a page, said to be possibly out of date when it trails the bags record (pick_currency_rows)."""
    if not r or num(r.get("read_at")) is None:
        return "read time unknown"
    txt = read_at(r["read_at"])
    if r.get("stale") and r.get("bags_t"):
        txt += (", older than your bags read at " + datetime.datetime.fromtimestamp(int(r["bags_t"])).strftime("%H:%M")
                + ": may be out of date")
    return txt


def currency(C, cid, name):
    """The export's row for a currency: by id, the name as fallback."""
    e = C.get("exp") or {}
    return (e.get("cur") or {}).get(cid) or (e.get("cur_name") or {}).get(name.lower())


def num(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None


def cooldown(C, spell):
    """(ready_at as a datetime or None for ready, read time text) from the cooldowns export, or None."""
    r = ((C.get("exp") or {}).get("cd") or {}).get(spell)
    if not r or num(r.get("ready_at")) is None or num(r.get("read_at")) is None:
        return None
    ra = num(r["ready_at"])
    when = None if ra == 0 or ra <= datetime.datetime.now().timestamp() else datetime.datetime.fromtimestamp(ra)
    return when, read_at(r["read_at"])


def raw_rep(st):
    return STAND.get(st["name"], 0) + st["value"]


# ----------------------------------------------------------------------------------------------------------------------------------
# Ticks: each item says what ticks it; check() returns (state, source text). state: True, False, or a (have, need) pair


# The Keys rows' chains, in order: (quest id, the step as the row names it). The "Next:" line is the first step the armory has not seen done,
# from the same check that makes the count (the Delegator, 2026-12-08: the text had stayed on steps done since). Names and NPCs are
# Classic's quest data (raw/2026-11-09-cmangos-classic-db-c33f90b8e: quests, quest_geo, spawns), not checked in Forever.
CHAINS = {
    "onyxia": [(4182, "Dragonkin Menace"), (4183, "The True Masters"), (4184, "The True Masters"), (4185, "The True Masters"),
               (4186, "The True Masters"), (4223, "The True Masters"), (4224, "The True Masters"), (4241, "Marshal Windsor"),
               (4242, "Abandoned Hope"), (4264, "A Crumpled Up Note"), (4282, "A Shred of Hope"), (4322, "Jail Break!"),
               (6402, "Stormwind Rendezvous (Squire Rowe, outside Stormwind)"), (6403, "The Great Masquerade"),
               (6501, "The Dragon's Eye: Highlord Bolvar's Fragment of the Dragon's Eye to Haleh, in Mazthoril, Winterspring (54.5, 51.2)"),
               (6502, "Drakefire Amulet: the Blood of the Black Dragon Champion from General Drakkisath in Upper Blackrock Spire, back "
                      "to Haleh, who gives the amulet")],
    "seal": [(4742, "Seal of Ascension (Vaelan, Lower Blackrock Spire: the three gems and the unadorned seal)"),
             (4743, "Seal of Ascension (Emberstrife forges it)")],
    "scholo": [(5092, "Clear the Way"), (5097, "All Along the Watchtowers (Western Plaguelands)"), (5533, "Scholomance"),
               (5537, "Skeletal Fragments (15, from the open-world skeletons of Western Plaguelands, most around Andorhal; 80% a kill in "
                       "Classic's data; to Alchemist Arbington at Chillwind Camp)"),
               (5538, "Mold Rhymes With... (Krinkle Goodsteel, Tanaris)"), (5801, "Fire Plume Forged"), (5803, "Araj's Scarab"),
               (5505, "The Key to Scholomance")],
    "eye": [(5001, "Bijou's Belongings (Lower Blackrock Spire)"), (5002, "Message to Maxwell"), (5081, "Maxwell's Mission"),
            (5089, "General Drakkisath's Command (drops from Overlord Wyrmthalak)"),
            (5102, "General Drakkisath's Demise (Upper Blackrock Spire): Eye of the Beast")],
}


ONYXIA_KEY = [i for i, _ in CHAINS["onyxia"]]


def chain_next(C, key, after=2):
    """'Next: X (in your log), then Y, then Z.' from the armory's done quests and quest log; '' when the chain is done."""
    left = [(i, t) for i, t in CHAINS[key] if i not in C["done"]]
    if not left:
        return ""
    names = [t + (" (in your quest log)" if i in C.get("log", set()) else "") for i, t in left[:1 + after]]
    return "Next: " + ", then ".join(names) + (f", then {len(left) - 1 - after} more." if len(left) > 1 + after else ".")


def held(C, item, name):
    """'The 3 Mooncloth in your bank' from the bags-and-bank export, not fixed text (the Delegator, 2026-12-08: a craft made a third)."""
    n = C["own"].get(item, 0)
    places = C.get("where", {}).get(item) or set()
    at = "your bank" if places == {"bank"} else "your bags" if places == {"bags"} else "your bags and bank"
    return n, f"{n} {name} in {at}"


def check(t, C):
    k = t["kind"]
    if k == "quest":
        ids = t["ids"]
        got = [i for i in ids if i in C["done"]]
        if t.get("any"):
            return bool(got), f"quest done (armory, logout {C['logout']})"
        return ((len(got), len(ids)) if len(ids) > 1 else bool(got)), f"quests done (armory, logout {C['logout']})"
    if k == "item":
        for i in t["ids"]:
            if i in C["worn"]:
                return True, f"worn (armory, logout {C['logout']})"
            if C["own"].get(i) or C["own"].get(t.get("name")):
                return True, f"in your bags or bank (ForeverTape, {C['bags_when']})"
        return False, f"not worn (armory) nor in your bags or bank (ForeverTape, {C['bags_when']})"
    if k == "count":
        n = sum(C["own"].get(i, 0) for i in t["ids"])
        return (n, t["need"]), f"in your bags and bank (ForeverTape, {C['bags_when']})"
    if k == "recipe":
        return t["name"] in C["recipes"], f"recipes you know (armory, logout {C['logout']})"
    if k == "skill":
        return (C["skills"].get(t["prof"], 0), t["need"]), f"{t['prof']} skill (armory, logout {C['logout']})"
    if k == "rep":
        st = C["reps"].get(t["faction"])
        have = raw_rep(st) if st else 0
        return (max(0, have), STAND[t["standing"]]), (f"{t['faction']}: {st['name']} {st['value']}/{st['max']} (armory, logout "
                                                    f"{C['logout']})" if st else f"{t['faction']}: not met yet (armory)")
    if k == "gold":
        return (int(C["gold"] or 0) // G, int(t["need"]) // G), f"gold ({C['gold_from']})"
    if k == "level":
        return C["level"] >= t["need"], f"level {C['level']} (armory)"
    if k == "training":
        return (not t["need"]), (f"your spellbook (ForeverTape, {t['book']})" if t.get("book") else "the trainer's list for your level")
    if k == "manual":
        return None, "you tick it on the page (it lives in this browser)"
    if k == "number":
        ex = t.get("export")
        r = currency(C, ex["id"], ex["name"]) if ex else None
        if r and num(r.get("quantity")) is not None and num(r.get("read_at")) is not None:
            q, rd = num(r["quantity"]), cur_read(r)
            t["_exp"] = (q, rd)
            return (q, t["need"]), (f"ForeverTape's currency export: {q:,}, read {rd} (a number you type in the box overrides it, and "
                                    "the row shows both)")
        return None, "you type the number on the page (it lives in this browser)"
    if k == "cooldown":
        cd = cooldown(C, t["spell"])
        if not cd:
            return None, "?"
        when, rd = cd
        return ("ready now" if when is None else f"ready {when.strftime('%a %Y-%m-%d %H:%M')}"), \
            f"ForeverTape's cooldown export (spell {t['spell']}), read {rd}"
    return None, "?"


def done_of(state):
    if state is True:
        return True
    if isinstance(state, tuple):
        return state[0] >= state[1]
    return False


# ----------------------------------------------------------------------------------------------------------------------------------
# Fire's gear (the raid page's lists, Alliance) and his worn items, valued with Fire's True Pre-BiS weights (a linear stat estimate:
# set bonuses and on-use effects not counted; it ranks items in a slot, it is not DPS)

SLOTS = ["Head", "Neck", "Shoulders", "Back", "Chest", "Wrist", "Hands", "Waist", "Legs", "Feet", "Finger", "Finger", "Trinket", "Trinket",
         "Main hand", "Off hand", "Ranged/relic"]
ARMORY_SLOT = {"Head": ["HEAD"], "Neck": ["NECK"], "Shoulders": ["SHOULDER"], "Back": ["BACK"], "Chest": ["CHEST"], "Wrist": ["WRIST"],
               "Hands": ["HANDS"], "Waist": ["WAIST"], "Legs": ["LEGS"], "Feet": ["FEET"], "Finger": ["FINGER_1", "FINGER_2"],
               "Trinket": ["TRINKET_1", "TRINKET_2"], "Main hand": ["MAIN_HAND"], "Off hand": ["OFF_HAND"], "Ranged/relic": ["RANGED"]}
SIM_SLOT = {"Head": 0, "Neck": 1, "Shoulders": 2, "Back": 3, "Chest": 4, "Wrist": 5, "Hands": 6, "Waist": 7, "Legs": 8, "Feet": 9,
            "Finger": 10, "Trinket": 12, "Main hand": 13, "Off hand": 14, "Ranged/relic": 15}
# A second choice per slot where the two lists agree or the user's gold order puts the list's piece late (hand-picked from the
# research's per-slot ranking, Fire's weights; each source as the lists give it)
SECOND = {"Head": (22267, "Spellweaver's Turban", "General Drakkisath, Upper Blackrock Spire, about 22% a run",
                   "as good as the Crown for Fire on the weights, and it skips the Crown's 88.89g"),
          "Shoulders": (19595, "Mantle of the Timbermaw", "crafted, Tailoring (Timbermaw Hold Revered for the pattern)",
                        "above Sorcerer's Mantle on the weights (no set bonus counted); its materials cost about 338g"),
          "Chest": (280057, "Robes of Dark Summons", "Impaan the Imprisoner, Blackmaw Hold, about 33% a run",
                    "0.6% less DPS than Robe of the Archmage (the raid page's own comparison)"),
          "Waist": (272410, "Magician's Cord", "Pix Xizzix, 100 Tarnished Undermine Reals",
                    "the belt to wear until Belt of the Archmage (pattern about 200g, materials about 590g) is in the gold plan"),
          "Hands": (13253, "Hands of Power", "Quartermaster Zigris, Lower Blackrock Spire, about 10% a run", "the Easy list's gloves"),
          "Main hand": (13964, "Witchblade", "Darkmaster Gandling, Scholomance, about 13% a run",
                        "until Sageblade (about 700g on the auction house) is in the gold plan"),
          "Off hand": (18316, "Obsidian Bauble", "Pusillin, Dire Maul East, about 21% a run",
                       "until Tome of Fiery Arcana (Stormpike Guard Exalted)"),
          "Wrist": (18497, "Sublime Wristguards", "the guards in Dire Maul North, about 6% a run", "the Easy list's bracers"),
          "Legs": (13170, "Skyshroud Leggings", "Highlord Omokk, Lower Blackrock Spire, about 15% a run",
                   "above the Postmaster's Trousers on the weights (the Postmaster set bonus is not counted)"),
          "Feet": (22231, "Kayser's Boots of Precision", "War Master Voone, Lower Blackrock Spire, about 15% a run",
                   "nearly the Sorcerer's Sandals on the weights"),
          "Back": (11623, "Spritecaster Cape", "Houndmaster Grebmar, Blackrock Depths, about 26% a run", "the Easy list's cloak"),
          "Neck": (22403, "Nacreous Shell Necklace", "Cannon Master Willey, Stratholme, about 20% a run", "both lists' necklace")}


def fire_lists():
    """{list: [(slot, id, name, from)]} from the Fire raid page's tables (Alliance rows), and the set files' item ids."""
    page = (ROOT / "mage" / "raid" / "fire.md").read_text(encoding="utf-8")
    sets = {"Easy Pre-BiS": "mage-fire-dungeon", "True Pre-BiS": "mage-fire-prebis"}   # (2026-12-14: the faction removal, 4542bc4a, made
    #                                                                                     the Alliance set the main; items unchanged)
    rows = {}
    for m in re.finditer(r"^\| (Head|Neck|Shoulders|Back|Chest|Wrist|Hands|Waist|Legs|Feet|Finger|Trinket|Main hand|Off hand|Ranged/relic) "
                         r"\| \[([^\]]+)\]\(https://www\.wowhead\.com/forever/item=(\d+)\)([^|]*)\| ([^|]+) \|", page, re.M):
        rows.setdefault(int(m.group(3)), (m.group(1), m.group(2), m.group(5).strip()))
    out = {}
    for lst, f in sets.items():
        d = json.loads((HERE.parent / "raidsim" / "gear_sets" / "forever" / "tiers" / f"{f}.gear.json").read_text(encoding="utf-8"))
        out[lst] = []
        for i, x in enumerate(d["items"][:17]):
            slot, nm, frm = rows.get(x["id"], (SLOTS[i], f"item {x['id']}", "?"))
            out[lst].append((SLOTS[i], x["id"], nm, frm))
    return out


SIMPLE = {"INTELLECT": "StatIntellect", "SPIRIT": "StatSpirit", "SPELL_POWER": "StatSpellDamage",
          "BONUS_STAT_FIRE_DAMAGE_DONE": "StatFireDamage", "BONUS_STAT_ARCANE_DAMAGE_DONE": "StatArcaneDamage"}


def fix_suffixes(C, val):
    """A worn item with a random suffix ("Durable Pants of Frozen Wrath") is valued from the armory's own stats: the database's base item
    lacks the suffix. Only unambiguous stats are counted (Intellect, Spirit, spell power, Fire and Arcane damage); Frost damage counts
    nothing for Fire."""
    w = json.loads((HERE.parent / "raidsim" / "ml" / "mage-fire.json").read_text(encoding="utf-8"))["gear"]["prebis"]["weights"]
    eq = json.loads((ROOT / "_characters" / C["dir"] / "armory" / "equipment.json").read_text(encoding="utf-8"))
    for it in eq["equipped_items"]:
        if re.search(r" of (the )?[A-Z][a-z]+( [A-Z][a-z]+)?$", it["name"]) and it["item"]["id"] in val:
            v = sum(w.get(SIMPLE.get(x["type"]["type"]), 0) * x["value"] for x in it.get("stats", []))
            val[it["item"]["id"]] = round(max(v, val[it["item"]["id"]]), 1)


def values(ids):
    """{item id: Fire value} with the gear tools' linear estimate (gear_tiers' own gear_opt copy loads the database: the rule of
    2026-11-20)."""
    import argparse as _a
    import gear_tiers as GT
    repo = GT.R.repo_path(_a.Namespace(repo=None))
    db = GT.load_db(repo)[0]
    w = json.loads((HERE.parent / "raidsim" / "ml" / "mage-fire.json").read_text(encoding="utf-8"))["gear"]["prebis"]["weights"]
    out = {}
    for i, slot in ids:
        it = db.get(i) or db.get(str(i))
        if it:
            out[i] = round(GT.G.value(it, w, SIM_SLOT[slot]), 1)
    return out


# ----------------------------------------------------------------------------------------------------------------------------------
# Dungeon runs: what one run gives him at once (Fire's wanted drops not owned, with their chances; Reals; key and attunement steps;
# Argent Dawn reputation). Drop chances from the raid page's lists (Wowhead's live counts or Classic's table); Reals a clear from
# Method's table (a player report); Argent Dawn about 450-500 a Stratholme or Scholomance clear (a boost-seller guide).

RUNS = [
    {"name": "Stratholme, main gate (live side)", "short": "Stratholme live", "reals": 8, "ad": True, "group": 5,
     "drops": [(22403, "Nacreous Shell Necklace", "Neck", 0.20), (18720, "Shroud of the Nathrezim", "Shoulders", 0.17),
               (13389, "The Postmaster's Trousers", "Legs", 0.17), (13391, "The Postmaster's Treads", "Feet", 0.14),
               (13392, "The Postmaster's Seal", "Finger", 0.18)],
     "steps": [], "note": "the Postmaster needs his postbox keys (Classic); Balnazzar's Star of Mystaria is the second neck"},
    {"name": "Scholomance", "short": "Scholomance", "reals": 13, "ad": True, "group": 5, "needs": "skeleton key",
     "drops": [(13964, "Witchblade", "Main hand", 0.13), (13938, "Bonecreeper Stylus", "Ranged/relic", 0.13)],
     "steps": [], "note": "Darkmaster Gandling: Witchblade and Bonecreeper share his roll"},
    {"name": "Lower Blackrock Spire", "short": "LBRS", "reals": 10, "ad": False, "group": 5,
     "drops": [(13213, "Smolderweb's Eye", "Trinket", 0.24), (13253, "Hands of Power", "Hands", 0.10),
               (13170, "Skyshroud Leggings", "Legs", 0.15), (22231, "Kayser's Boots of Precision", "Feet", 0.15)],
     "steps": ["Seal of Ascension: the three gems (Omokk, Voone, Wyrmthalak) and the unadorned seal",
               "General Drakkisath's Command (Wyrmthalak) for Eye of the Beast"], "note": ""},
    {"name": "Upper Blackrock Spire (10 players)", "short": "UBRS", "reals": 6, "ad": False, "group": 10, "needs": "Seal of Ascension",
     "drops": [(22267, "Spellweaver's Turban", "Head", 0.22), (12589, "Dustfeather Sash", "Waist", 0.17)],
     "steps": ["Blood of the Black Dragon Champion (Drakkisath): Drakefire Amulet, Onyxia", "General Drakkisath's Demise: Eye of the Beast",
               "Lord Valthalak (the Tier 0.5 chain)"], "note": "a 10-player group"},
    {"name": "Blackrock Depths", "short": "BRD", "reals": 2, "ad": False, "group": 5,
     "drops": [(11623, "Spritecaster Cape", "Back", 0.26)], "steps": [], "note": "you have finished its Onyxia steps"},
    {"name": "Dire Maul East", "short": "DM East", "reals": 5, "ad": False, "group": 5,
     "drops": [(18316, "Obsidian Bauble", "Off hand", 0.21)], "steps": [], "note": "Pusillin; the Crescent Key for West and North (Classic)"},
    {"name": "Dire Maul North (Tribute)", "short": "DM North", "reals": 3, "ad": False, "group": 5, "needs": "Crescent Key (Classic)",
     "drops": [(18497, "Sublime Wristguards", "Wrist", 0.059)], "steps": [], "note": "the Tribute buff works in dungeons, not raids"},
    {"name": "Blackmaw Hold (new, Azshara)", "short": "Blackmaw Hold", "reals": 7, "ad": False, "group": 5,
     "drops": [(280057, "Robes of Dark Summons", "Chest", 0.33)], "steps": [], "note": "the best chest until your Robe of the Archmage"},
    {"name": "Stratholme, service gate (undead side)", "short": "Stratholme undead", "reals": 7, "ad": True, "group": 5,
     "drops": [(13345, "Seal of Rivendare", "Finger", 0.14)], "steps": [], "note": "Magister's pieces (Dungeon Set 1) drop here and in "
                                                                                     "Scholomance: the Tier 0.5 chain's input"},
]


def rank_runs(C, val, worn_val):
    """Each run's expected Fire upgrade a run (sum over its wanted drops he lacks of chance x the gain over what he wears in that slot),
    its Reals and its steps; ranked by upgrade, then Reals. A run he cannot enter yet (a key he lacks) ranks behind."""
    out = []
    for r in RUNS:
        gain, lacking = 0.0, []
        for i, nm, slot, p in r["drops"]:
            if i in C["worn"] or C["own"].get(i) or C["own"].get(nm):
                continue
            g = max(0.0, (val.get(i) or 0) - worn_val.get(slot, 0))
            if g > 0:
                gain += p * g
                lacking.append(f"{nm} {p:.0%}")
        locked = r.get("needs") and not have_key(C, r["needs"])
        score = gain + 0.4 * r["reals"] + (3 if r["ad"] else 0) + 4 * len(r["steps"])
        out.append({**r, "gain": round(gain, 1), "lacking": lacking, "locked": bool(locked), "score": round(score, 1)})
    out.sort(key=lambda r: (r["locked"], -r["score"]))
    return out


def have_key(C, what):
    if what == "skeleton key":
        return 5505 in C["done"] or bool(C["own"].get(13704))
    if what == "Seal of Ascension":
        return 4743 in C["done"] or bool(C["own"].get(12344))
    return True   # Classic's keys we cannot see (Crescent Key): treated as open


# ----------------------------------------------------------------------------------------------------------------------------------
# The items (hand-kept for this draft from the research; the build into plan.py makes the data side generic)


def plain_coins(c):
    g, sv = int(c) // G, int(c) // 100 % 100
    return f"{g:,}g" + (f" {sv}s" if sv else "")


MOONCLOTH = 18560   # the Mooncloth craft's spell (the cooldowns export's spell_id)



# ----------------------------------------------------------------------------------------------------------------------------------
# The Azeroth Commerce Authority row (2026-12-09, the Delegator's draft with its edits; Blizzard's hotfix post, section 2026-12-08:
# writs are one-time quests, two new one-time quests from Marcy Baker). Counts from ForeverTape's bags and bank, prices from the
# add-on's prices.csv at every refresh.
_AH = {}


def ah(C):
    """{item name: (cheapest copper, as_of, typical copper)} from the add-on's prices.csv (the auction house's cheapest unit now)."""
    if "p" not in _AH:
        import csv
        _AH["p"] = {}
        f = (C["cfg"].get("ah") or {}).get("prices_csv")
        try:
            for r in csv.DictReader(open(f, encoding="utf-8")):
                c = num(r.get("cheapest"))
                if c:
                    _AH["p"][r["name"]] = (c, num(r.get("as_of")), num(r.get("typical")))
        except (OSError, TypeError, ValueError):
            pass
    return _AH["p"]


def coins(c):
    g, sv, cp = int(c) // G, int(c) // 100 % 100, int(c) % 100
    if g:
        return f"{g}g" + (f" {sv}s" if sv else "")
    return f"{sv}s" if sv else f"{cp}c"


def ah_coins(C, name, n=1):
    v = ah(C).get(name)
    return coins(v[0] * n) if v else None


# (the Delegator, 2026-12-09: bundle lists from a fan site, forevergoldcraft.com/waylaid-crates; any one bundle fills a crate)
CRATE_BUNDLES = {
    "Artisan Curiosities": [(20, "Dream Dust"), (4, "Greater Nether Essence"), (6, "Small Brilliant Shard"), (2, "Large Brilliant Shard")],
    "Artisan Fabrics": [(8, "Bolt of Runecloth"), (2, "Cured Thick Hide")],
    "Artisan Ingots": [(2, "Dark Iron Bar"), (10, "Truesilver Bar"), (20, "Thorium Bar")],
    "Artisan Textiles": [(40, "Runecloth"), (20, "Thick Leather"), (20, "Rugged Leather")],
    "Artisan Ore": [(10, "Truesilver Ore"), (20, "Thorium Ore"), (20, "Dark Iron Ore")],
    "Artisan Parts": [(5, "Thorium Widget"), (5, "Truesilver Transformer"), (2, "Thorium Tube")],
    "Earthly Artisan Herbs": [(10, "Golden Sansam"), (20, "Sungrass"), (10, "Blindweed"), (10, "Ghost Mushroom"), (10, "Gromsblood")],
    "Earthly Expert Herbs": [(20, "Liferoot"), (10, "Fadeleaf"), (10, "Goldthorn"), (10, "Khadgar's Whisker")],
    "Flowering Expert Herbs": [(10, "Wintersbite"), (10, "Firebloom"), (20, "Purple Lotus"), (10, "Arthas' Tears")],
    "Expert Curiosities": [(20, "Vision Dust"), (4, "Greater Mystic Essence"), (6, "Small Radiant Shard"), (2, "Large Radiant Shard")],
    "Expert Ingots": [(20, "Mithril Bar"), (15, "Steel Bar"), (10, "Gold Bar")],
    "Expert Ore": [(10, "Gold Ore"), (20, "Mithril Ore")],
    "Expert Parts": [(8, "Iron Strut"), (5, "Mithril Tube"), (12, "Unstable Trigger"), (5, "Mithril Casing")],
    "Expert Textiles": [(40, "Mageweave Cloth"), (20, "Heavy Leather")],
    "Journeyman Curiosities": [(20, "Soul Dust"), (4, "Greater Astral Essence"), (6, "Small Glowing Shard"), (2, "Large Glowing Shard")],
    "Journeyman Herbs": [(10, "Stranglekelp"), (10, "Bruiseweed"), (10, "Wild Steelbloom"), (10, "Grave Moss"), (10, "Kingsblood")],
    "Journeyman Ore": [(10, "Silver Ore"), (20, "Iron Ore")],
    "Journeyman Textiles": [(20, "Wool Cloth"), (40, "Silk Cloth"), (20, "Medium Leather")],
    "Apprentice Curiosities": [(20, "Strange Dust"), (4, "Greater Magic Essence"), (6, "Small Glimmering Shard"), (2, "Large Glimmering Shard")],
}
CRATE_TIERS = ("Artisan", "Expert", "Journeyman", "Apprentice")
PROF_KEEP = re.compile(r"Dust|Essence|Shard|cloth|Bolt of", re.I)
WRIT_RE = re.compile(r"^Craftsman'?s Writ\s*[-:\u2013]\s*(.+)$")


def aca_row(C, add):
    """The Commerce row: standing, what Arcea holds, the two one-time quests, the writs priced by the item each needs, and a fold-out
    with the cheapest fill per crate held (a bundle Arcea already holds whole is used first)."""
    own, when = C["own"], C["bags_when"]

    def held(o):
        return any(isinstance(k, str) and (k.startswith("Waylaid Crate: ") or WRIT_RE.match(k) or (k.startswith("Sealed ") and "Writ" in k))
                   for k, v in o.items() if v)
    holder = None   # (2026-12-09, the user: "Moved them all back to Pepitoz, I'm going to work on leveling my professions first")
    if not held(own):
        holder = next((n for n, a in sorted((C.get("alts") or {}).items(), key=lambda kv: -kv[1]["t"]) if held(a["own"])), None)
        if holder:
            own, when = C["alts"][holder]["own"], C["alts"][holder]["when"]
    who = holder or "you"
    crates = {k[len("Waylaid Crate: "):]: v for k, v in own.items() if isinstance(k, str) and k.startswith("Waylaid Crate: ")}
    writs = {}
    wname = {}
    for k, v in own.items():
        m = WRIT_RE.match(k) if isinstance(k, str) else None
        if m:
            writs[m.group(1).strip()] = v
            wname[m.group(1).strip()] = k
    sealed = sum(v for k, v in own.items() if isinstance(k, str) and k.startswith("Sealed ") and "Writ" in k)
    st = C["reps"].get("Azeroth Commerce Authority")
    fr = currency(C, 3402, "Merchant's Favor")
    fav = num(fr.get("quantity")) if fr else None
    nc, nw = sum(crates.values()), sum(writs.values())
    state = (f"{st['name']} {st['value']:,}/{st['max']:,} (your logout {C['logout']})" if st else "standing not in the armory") + (
        f" and {fav} Merchant's Favor (ForeverTape, {cur_read(fr)})." if fav is not None else ".")
    if nc or nw or sealed:
        tiers = ", ".join(f"{t} {n}" for t in CRATE_TIERS for n in [sum(v for k, v in crates.items() if t in k)] if n)
        held_ = ([f"{nc} Waylaid Crates" + (f" ({tiers})" if tiers else "")] if nc else []) + ([f"{nw} Craftsman's Writs"] if nw else []) + (
            [f"{sealed} sealed writs"] if sealed else [])
        state += (f" Held on {holder}" if holder else " In your bags and bank") + f" ({when}, ForeverTape): " + ", ".join(held_[:-1]) + (
            " and " if len(held_) > 1 else "") + held_[-1] + "."
        if holder:
            state += (f" None on {C['name']}: they are parked on {holder} while you level your professions first (2026-12-09), so this "
                      f"row is off the Next-up list; the steps and the fold-out below price {holder}'s.")
    else:
        state += f" No crates or writs in Arcea's bags or bank at {when} (ForeverTape)."
    need = None
    if st:
        r = raw_rep(st)
        need = max(0, STAND["Honored"] - r)
    lines = [state,
             "1. Stock and hand in 3 Waylaid Crates: You're Hired! (Marcy Baker; Shipping Label is done) gives 3,000 reputation, 25 Favor "
             "and a Sealed Journeyman Writ.",
             "2. Fulfil 3 writs: Special Deliveries (Marcy Baker) gives 4,000 reputation, 30 Favor and a sealed writ of your choice."]
    if writs:
        priced = sorted(((ah(C).get(w, (None,))[0], w, n) for w, n in writs.items()), key=lambda x: (x[0] is None, x[0] or 0))
        lines.append(("Your" if not holder else f"{holder}'s") + " writs by the auction price of the item each needs (cheapest first; prices.csv): " + "; ".join(
            f"{w}" + (f" x{n}" if n > 1 else "") + f" {coins(c) if c else 'no price'}" for c, w, n in priced)
            + ". The cheapest three for step 2: " + ", ".join(w for _, w, _ in priced[:3]) + " (buy the items on the auction house).")
        for c, w, n in priced:
            if n > 1:   # (the Delegator, 2026-12-09: a spare is sold as the writ, so the writ item's own row prices it)
                wr = ah(C).get(wname[w])
                lines.append(f"You hold the {w} writ {n} times; whether a one-time writ can be done twice is not known (likely not): a "
                             + (f"spare {wname[w]} lists at about {coins(wr[0])} on the auction house now"
                                + (f" (typical {coins(wr[2])})" if wr[2] else "") + "." if wr else
                                f"spare {wname[w]} has no auction listing in prices.csv now."))
    lines.append("Each of the two quests gives one sealed writ.")
    if need is not None:
        lines.append("Together about 7,500 reputation with three writs' own (175-300 each): " + (
            f"{need:,} more is Honored, so this reaches it." if need and need <= 7525 else
            f"{need:,} more is Honored." if need else "you are Honored already."))
    lines.append("Not known: the reputation and Favor a stocked crate gives (no source; a fan site guesses), and the formulas' Favor "
                 "prices at Honored (240 each is a boost seller's number).")
    fold = []
    total = 0
    for k in sorted(crates, key=lambda k: (next((i for i, t in enumerate(CRATE_TIERS) if t in k), 9), k)):
        opts = []
        for n, item in CRATE_BUNDLES.get(k, []):
            have = 0 if PROF_KEEP.search(item) else own.get(item, 0)   # (2026-12-09) materials the Enchanting and Tailoring rows will use
            pr = ah(C).get(item, (None,))[0]
            opts.append((0 if have >= n * crates[k] else (pr * n if pr else None), n, item, have))   # (whole bundles for every crate of the kind)
        known = [o for o in opts if o[0] is not None]
        if not known:
            fold.append(f"{k} x{crates[k]}: no bundle priced")
            continue
        best = min(known, key=lambda o: o[0])
        uses_own = best[0] == 0
        cost = 0 if uses_own else best[0] * crates[k]
        total += cost
        fold.append(f"{k} x{crates[k]}: {best[1]} {best[2]}" + (f" ({'you hold' if not holder else holder + ' holds'} {best[3]})" if uses_own else f", {coins(best[0])} a crate")
                    + " (or: " + "; ".join(f"{n} {it}" + (f" {coins(c)}" if c else "") for c, n, it, _ in opts if it != best[2]) + ")")
    if crates:
        fold.append(f"About {coins(total)} for all {nc} at today's cheapest units (prices.csv; a large buy climbs past the cheapest unit).")
    else:
        fold.append(f"No Waylaid Crates in Arcea's bags or bank at {when} (ForeverTape).")
    fold.append("Dust, essences, shards and cloth are priced from the auction house even when held: the Enchanting and Tailoring rows "
                "plan to use them.")
    fold.append("Bundle lists from a fan site (forevergoldcraft.com/waylaid-crates): one bundle fills a crate; read the crate's tooltip "
                "before buying. Favor per turn-in on that site (the site's, not ours): Apprentice 5, Journeyman 10, Expert 15, green "
                "crates double, Artisan not recorded.")
    add("Reputations", "Azeroth Commerce Authority: Honored (You're Hired!, then Special Deliveries)",
        {"kind": "rep", "faction": "Azeroth Commerce Authority", "standing": "Honored"}, lines, tier="clear",
        fold=("Cheapest fill per crate", fold))

def items(C, lists, val, ctx=None):
    ctx = ctx or {}
    gp = ctx.get("gold") or {}
    mount = gp.get("mount") or 1080 * G   # the planner's own figure (plan.MOUNTS, the Honored discount applied), else the draft's
    msrc = gp.get("mount_source") or "a beta-era guide's prices (Method, 2026-10-21); check the riding trainer"
    E = []

    def add(track, title, tick, detail, tier="clear", at60=False, when=None, src=None, progress_label=None, id_=None, fold=None):
        state, how = check(tick, C)
        E.append({"id": id_ or re.sub(r"[^a-z0-9]+", "-", (track + " " + title).lower())[:60], "track": track, "title": title,
                  "tick": tick, "state": state, "done": done_of(state), "how": how, "detail": [x for x in detail if x], "tier": tier, "at60": at60,
                  "when": when, "src": src, "label": progress_label, "fold": fold})

    # -- Gold: the mount first (the user's order)
    add("Gold", "Epic mount: Journeyman Riding and a swift mechanostrider", {"kind": "gold", "need": mount},
        [f"About {plain_coins(mount)}: 1,000g riding and 200g for the mount, 10% off both at Honored with your city's faction "
         "(the planner's figure, the same as the Gear & gold tab's).",
         f"Source: {msrc}; no Blizzard figure found.",
         "The order you chose: the mount first; the robe, your own enchants and the Reals items still happen alongside; the belt, "
         "Tier 0.5 from the vendor and the weapon wait until after the mount."], at60=True)
    # -- Keys and attunements
    add("Keys and attunements", "Onyxia: the Drakefire Amulet", {"kind": "quest", "ids": ONYXIA_KEY},
        [chain_next(C, "onyxia"),
         "Haleh's place and the chain are Classic's (not checked in Forever). Upper Blackrock Spire's door: in Classic one group "
         "member's Seal of Ascension opens it for the group; no Forever source found, so get your own if you can.",
         "The amulet only has to be in your bags (Blizzard's raid overview). Onyxia's Lair opens 2026-12-09, 40 players."],
        progress_label="steps done")
    add("Keys and attunements", "Seal of Ascension (Upper Blackrock Spire)", {"kind": "quest", "ids": [i for i, _ in CHAINS["seal"]]},
        [chain_next(C, "seal"), "Vaelan in Lower Blackrock Spire: the three gems from Highlord Omokk, War Master Voone and Overlord Wyrmthalak, and the "
         "unadorned seal from the spire's trash; then Emberstrife forges it (Classic's chain; Method's Forever guide, 2026-11-30).",
         "Upper Blackrock Spire is a 10-player instance in Forever (Warcraft Tavern)."], progress_label="steps done")
    add("Keys and attunements", "Scholomance: the Skeleton Key", {"kind": "quest", "ids": [i for i, _ in CHAINS["scholo"]]},
        [chain_next(C, "scholo", after=4),
         "Classic's Alliance chain; Warcraft Tavern says Forever's Scholomance is \"based on Classic\": not checked in game.",
         "Scholomance holds Fire's Witchblade and Bonecreeper Stylus, and 13 Reals a clear."], progress_label="steps done")
    add("Keys and attunements", "Eye of the Beast (trinket, 7% spell hit for 20 s)", {"kind": "quest", "ids": [i for i, _ in CHAINS["eye"]]},
        [chain_next(C, "eye", after=4), "In both Fire lists."],
        progress_label="steps done")
    # -- Reals
    rr = currency(C, 3469, "Tarnished Undermine Real")   # the client's name is singular
    rq, rcap = (num(rr.get("quantity")), num(rr.get("cap"))) if rr else (None, None)
    if rq is not None:
        left = max(0, 275 - rq)
        pace = (f"You have {rq} of 275 (read {cur_read(rr)}): {left} to go. At about 30 a day (two or three runs at 8-13 Reals a "
                f"clear) that is about {math.ceil(left / 30)} days: about {math.ceil(left / 13)} Scholomance clears (13 a clear) or "
                f"{math.ceil(left / 8)} on Stratholme's live side (8)." if left else f"You have {rq} (read {cur_read(rr)}): enough for all three.")
    else:
        pace = "Type what your currency tab shows: the add-on's export has no Reals row yet."
    cap = rcap or 165
    capline = (f"You can carry {cap} (the client's own currency record, ForeverTape's export; the beta guides said 165 too, a Wowhead "
               f"tooltip 250): Reals past {cap} are lost, so spend before you reach it. At 60, buy the cloak (75) first."
               + (f" You are {cap - rq} short of the cap now." if rq is not None and rq < cap else "")
               if rcap else "You can carry 165 (the beta guides; the client's record will say once the export has the row): spend before 165.")
    add("Reals (Pix Xizzix, Booty Bay)", "Tarnished Undermine Reals for Arcanoweave Cloak, Channeler's Ring and Weakness Analyzer",
        {"kind": "number", "need": 275, "export": {"id": 3469, "name": "Tarnished Undermine Real"}},
        ["75 + 75 + 125 = 275 Reals; the cloak first (the most value a Real), then the ring, then the trinket.",
         pace,
         "About one Real from each level-55+ boss, once a day per boss (a player report on Method, 2026-12-01); some bosses give 3. "
         "The items need level 60, the Reals do not: every boss you kill now counts.",
         capline,
         "Channeler's Ring: Pix sells it as an exchange of a Blessed Band of Light (75 Reals), and Blizzard's note of 2026-11-13 says that "
         "exchange stands first on his list \"until raids open\". You hold no Blessed Band. Check his window at 60."],
        at60=True, id_="reals-count")
    for iid, nm, cost in ((272411, "Arcanoweave Cloak", 75), (272406, "Channeler's Ring", 75), (272438, "Weakness Analyzer", 125)):
        add("Reals (Pix Xizzix, Booty Bay)", f"{nm} ({cost} Reals)", {"kind": "item", "ids": [iid], "name": nm},
            [f"True Pre-BiS for Fire. {cost} Reals."], at60=True)
    # -- Professions
    profs = {pp["name"]: pp for pp in ctx.get("professions") or []}   # (2026-12-09) the page's own paths, not hand-kept figures

    def prof_line(name):
        pp = profs.get(name)
        if not pp or not pp.get("steps"):
            return f"No recipe you know or can learn on the way gives {name} points now: see the trainer (your page's {name} table)."
        lrn = pp.get("learn") or []
        t = (f"About {AH.money(pp['total'])} to reach {pp['stop']}" + (", learning on the way " + ", ".join(
            x["name"] for x in lrn) if lrn else " with the recipes you know") + f" (your page's {name} table).")
        if pp.get("known_only"):
            k = pp["known_only"]
            t += f" With only the recipes you know: about {AH.money(k['total'])} to reach {k['stop']}."
        return t + " The skills to learn a recipe are Classic's: the trainer's window shows what it offers at your skill."
    add("Professions", "Enchanting to 300", {"kind": "skill", "prof": "Enchanting", "need": 300},
        [prof_line("Enchanting"),
         "Opens your own Fire enchants: Bracer - Greater Spellpower, Off-Hand - Wisdom, Necklace - Spell Power."])
    add("Professions", "Tailoring to 300", {"kind": "skill", "prof": "Tailoring", "need": 300},
        [prof_line("Tailoring"),
         "Robe of the Archmage needs about 290-300 (the client's yellow is 310).",
         "Mooncloth is not a way up: one craft every 4 days (its 95-hour cooldown in the client's data)."])
    add("Professions", "Pattern: Robe of the Archmage (then make it)", {"kind": "recipe", "name": "Robe of the Archmage"},
        ["About 30g on the auction house (29-32g today, your auction data). Materials about 115g: 12 Bolt of Runecloth, 8 each of Essence "
         "of Fire, Air, Earth and Water, 2 Rune Thread, 10 Viridian Dye.",
         "Binds when picked up: only a tailor mage wears it. True Pre-BiS chest for Fire, 0.6% ahead of Robes of Dark Summons."])
    add("Professions", "Robe of the Archmage", {"kind": "item", "ids": [14152], "name": "Robe of the Archmage"},
        ["Made with your Tailoring; enchant it with your own Chest enchant."], at60=False)
    add("Professions", "Cooking to 225 (stat food)", {"kind": "skill", "prof": "Cooking", "need": 225},
        ["About 5g with the recipes you know (your page). Raid food (Lobster Stew, Runn Tum Tuber Surprise) costs pennies at the "
         "auction house, so this is for questing food and the journey."], tier="worth")
    add("Professions", "First Aid to 300", {"kind": "skill", "prof": "First Aid", "need": 300},
        ["Runecloth Bandage x65 from your own Runecloth, about 3g; Heavy Runecloth Bandage at the trainer (Classic)."], tier="worth")
    # -- Your own enchants (recipes)
    for nm, fav, st, mats in (("Enchant Bracer - Greater Spellpower", 240, "Honored", "about 17g of materials"),
                              ("Enchant Off-Hand - Wisdom", 240, "Honored", "about 27g of materials"),
                              ("Enchant Necklace - Spell Power", 120, "Friendly", "about 25g; you hold the shards and essences")):
        add("Your own enchants", nm, {"kind": "recipe", "name": nm},
            [f"Azeroth Commerce Authority at {st}, {fav} Merchant's Favor (Alynsia, Three Corners, Redridge; boost-seller and guide sites, "
             f"not checked). {mats}.", "Skill 300 for the bracer and off-hand; 210 for the necklace."])
    # -- Reputations (three tiers)
    aca_row(C, add)
    fr = currency(C, 3402, "Merchant's Favor")
    add("Reputations", "Merchant's Favor for the three formulas", {"kind": "number", "need": 600,
                                                                   "export": {"id": 3402, "name": "Merchant's Favor"}},
        ["240 + 240 + 120 = 600 Favor (guide sites' prices). " + (
            f"The export shows {num(fr['quantity'])}, read {cur_read(fr)}; type in the box only to correct it."
            if fr and num(fr.get("quantity")) is not None else "Type what your currency tab shows: the add-on's export has no Favor row yet.")],
        tier="clear", id_="favor-count")
    add("Reputations", "Argent Dawn: Honored (the Tier 0.5 chain)", {"kind": "rep", "faction": "Argent Dawn", "standing": "Honored"},
        ["Stratholme and Scholomance clears give about 450-500 a run (a boost-seller guide), so your Reals runs raise it too.",
         "Scourgestones: 20 Minion's, 10 Invader's or 1 Corruptor's for 25 and a Valor Token, with the Argent Dawn Commission worn "
         "(you hold 9 Minion's, 1 Invader's and the Commission, in the bank).",
         "A seller page says the Tier 0.5 chain's brazier needs Honored."], tier="clear")
    add("Reputations", "Timbermaw Hold: Revered (Mantle of the Timbermaw)", {"kind": "rep", "faction": "Timbermaw Hold", "standing": "Revered"},
        ["Worth it if you like it: Fire's best shoulders on the weights (no set bonus counted), and it sells (about 382g, materials 338g).",
         "Quests (Classic and new), feathers and beads 5 for 50, new Legashi Horns or Blackmaw Pouches 5 for 100 (a boost-seller guide)."],
        tier="worth")
    add("Reputations", "Barkskin Burrow: Honored (satchel, reagent bag pattern)", {"kind": "rep", "faction": "Barkskin Burrow", "standing": "Honored"},
        ["Worth it if you like it: Mount Hyjal (55-60), 19 quests give 5,600 from Hostile, then Beads for Brerufa (8 beads for 150).",
         "Honored: Barkskin Satchel (18 slots), Pattern: Mooncloth Reagent Bag, Formula: Enchant Gloves - Lotus Claw. Revered: Wisepaw "
         "Totem, a 66 spell power staff (a boost-seller guide; the standings are read from tooltips, unconfirmed)."], tier="worth")
    add("Reputations", "Thorium Brotherhood: Revered (Mighty Intellect)", {"kind": "rep", "faction": "Thorium Brotherhood", "standing": "Revered"},
        ["Not now: Fire's weapon enchant on the lists is Revelation, not Mighty Intellect. Dark Iron Residue (you hold 49), then Dark "
         "Iron Ore 10 for 50."], tier="not")
    # -- Battleground gear (the user's yes for this list)
    add("Battleground gear", "League of Arathor: Honored (Highlander's Cloth Girdle)", {"kind": "rep", "faction": "The League of Arathor",
                                                                                     "standing": "Honored"},
        ["Fire's Easy Pre-BiS belt. About 190 wins to Exalted (a boost-seller guide); Arathi Basin's week is 2026-12-15 to 12-22.",
         "League Exalted also sells the Ironbark Staff (88 spell power, 2% crit): the best value on the weights for a two-hander."],
        tier="worth")
    add("Battleground gear", "Stormpike Guard: Exalted (Tome of Fiery Arcana)", {"kind": "rep", "faction": "Stormpike Guard",
                                                                                "standing": "Exalted"},
        ["Fire's True Pre-BiS off hand. Since the rework of 2026-11-25 a match gives 900-1,200 (a boost-seller guide): about 35-50 "
         "matches. Alterac Valley's quests need level 58 (Blizzard)."], tier="worth", at60=True)
    add("Battleground gear", "Theramore Expeditionary Force (Darkspear Islands)", {"kind": "rep", "faction": "Theramore Expeditionary Force",
                                                                                 "standing": "Honored"},
        ["The Darkspear Islands week is 2026-12-08 to 12-15. Honored: a +16 Int cloak; Revered: Clever Expeditionary's Spellblade "
         "(72 spell power); Exalted: epic shoulders and gloves (a boost-seller guide). Not on our lists (not checked by the simulator)."],
        tier="worth", at60=True)
    # -- Tier 0.5
    add("Tier 0.5 (Sorcerer's Regalia)", "Six Sorcerer's pieces in Fire's True Pre-BiS list", {"kind": "count",
                                                                                         "ids": [226935, 226936, 226929, 226930, 226933, 226931],
                                                                                         "need": 6},
        ["Two ways: the quest chain from level 58 (it consumes your Magister's pieces, Dungeon Set 1, and has many steps: Valthalak, the "
         "Three Kings of Flame, ectoplasm, the Ysida rescue) or Deliana in Ironforge for gold: head 88.89g, legs, boots and gloves 50g, "
         "shoulders 25g, bracers about 25g, about 290g for the six. Whether Deliana sells them before the quests is not confirmed.",
         "Players report the set bonuses do not work (Blizzard's forums, 2026-11-14 to 11-18); the simulator plays them.",
         "After the mount (your order)."], tier="worth", at60=True, progress_label="pieces")
    # -- Gold-making crafts
    mc = cooldown(C, MOONCLOTH)
    add("Gold-making crafts", "Mooncloth on its cooldown (one every 4 days)",
        {"kind": "cooldown", "spell": MOONCLOTH} if mc else {"kind": "manual"},
        ["Felcloth x2 (about 1.60g) makes one Mooncloth, about 57g after the auction house's cut (409 sold a day on Insights, which "
         "runs high). 95 hours between crafts (the client's data).",
         (("Ready now" if mc[0] is None else f"Ready {mc[0].strftime('%a %Y-%m-%d %H:%M')}") + f" (ForeverTape's cooldown export, read "
          f"{mc[1]}; a craft since then is not in it until the next export)." if mc else
          "Tick it when you have made it: the add-on's cooldown export has no Mooncloth row yet.")],
        tier="clear", id_="mooncloth-cooldown")
    add("Gold-making crafts", f"The {held(C, 14342, 'Mooncloth')[1]}: keep until the raids open, then sell", {"kind": "manual"},
        ["Keep for now: the mount needs about 870g more and 120g does not buy it before 2026-12-09 either way, while the raids' crafted "
         "tier needs Mooncloth (9 for a tailor's four pieces, a guide's figure), so the price may rise from 12-09. Sell if it has not "
         "by 12-12. Belt of the Archmage takes 8 and waits until after the mount (your order)."], tier="clear",
        when="sell from 2026-12-09", id_="mooncloth-bank")
    add("Gold-making crafts", "Sell your spare formulas and materials", {"kind": "manual"},
        ["Formula: Enchant Bracer - Greater Agility (bank), the three Formula: Enchant Boots - Greater Stamina (the Enchanting path does not "
         "use them), Formula: Smoking Heart of the Mountain if you will not make it; Large Radiant Shards, Greater Astral Essence and the "
         "dusts you will not use."],
        tier="worth", id_="sell-spares")
    add("Gold-making crafts", "Felcloth Bag and Mooncloth Reagent Bag (later)", {"kind": "manual"},
        ["Small margins (about 5g and 7g over materials at today's prices); the reagent bag's pattern is Barkskin Burrow's. Belt of the "
         "Archmage (+143g) and Gloves of Spell Mastery (+133g) earn more but each takes 8 Mooncloth."], tier="worth", id_="bags-later")
    # -- Raid prep (from 2026-12-09)
    sp2 = C["cfg"].get("spec2") or {}
    if sp2:   # (2026-12-07: dual spec approved; the Fire spec is set up now, at 59, in the README's order)
        import own_keys as OWNK
        g2 = OWNK.split_groups(C["cfg"], C.get("snap"))[1]
        want2 = OWNK.spec2_want(C["cfg"])
        fire_ok = bool(g2) and g2[1] == sum(want2.values()) and all(g2[2].get(n, 0) == k for n, k in want2.items())
        add("Raid prep", "Fire spec: bars and macros (the talents match)" if fire_ok else "Set up the Fire spec: talents, bars, macros",
            {"kind": "manual"},
            ([f"Blizzard's data show the Fire spec's {g2[1]} points exactly as the build ({sp2['split']}); the bars and macros are left."]
             if fire_ok else
             [f"Spec 2, {sp2['name']}: {sp2['split']} (the Fire raid page's pick). At {C['level']}: the 50 points in the order on the Fight "
              f"tab and in the README (each row opens in time); at 60 the 51st point, {sp2['point_60']}."]) + [
             "Before the first switch: a screenshot of each bar and of the Keybindings screen. Kami-Labs reports keybinds lost the first "
             "time the second spec is activated (a Forever bug since 2026-11-08; macros stay).",
             "Then bind the Fire bars as the Fight tab's table says (ten keys change, each keeping its job) and make the Fire macros.",
             "Checks, one line each: " + " ".join(f"({i}) {c}" for i, c in enumerate(sp2.get("setup_checks") or [], 1))],
            id_="setup-fire")
        ch = (C["cfg"].get("talent_order") or {}).get("changed") or []
        if ch:
            c = ch[-1]
            add("Now", f"Respec spec 1 at the trainer: {c['from'][0]} {c['from'][1]} out, {c['to'][0]} {c['to'][1]} in",
                {"kind": "manual"},
                [f"Your pick ({c['date']}): the community's Frost PvP builds take {c['to'][0]}, none takes {c['from'][0]}. The reset "
                 "clears the Frost spec; spend the 50 points again as the README's Talents section lists them. The price: a check "
                 "(from 1g, rising each time, guide sites).",
                 "The fight lab: questing kills take about 5% longer at 59 and 60, all from mana (more drinking); the gain is Cone of "
                 "Cold (C) in PvP and packs, which it does not measure."], id_="respec-frost-icoc")
        tr0 = (ctx.get("training") or [{}])[0]
        fire = [(L, n, r, c) for L, n, r, c in tr0.get("optional_rows") or [] if n in set(sp2.get("fire_spells") or [])]
        add("Raid prep", "Train Fire's ranks" + (f" ({plain_coins(sum(x[3] for x in fire))})" if fire else ""), {"kind": "manual"},
            ([("Your spellbook lacks: " + ", ".join(f"{n} (rank {r})" if r else n for L, n, r, c in fire) + ".") if fire else
              "Your spellbook holds every Fire rank up to your level."] if tr0.get("optional_rows") is not None else
             ["No spellbook export: buy the Fire ranks you lack (Fireball, Scorch, Flamestrike, Pyroblast, Arcane Blast)."]) +
            ["At 60: Fireball 11, Pyroblast 8 and Arcane Blast 5. Pyroblast and Arcane Blast come at rank 1 with the talents; their "
             "higher ranks are trainer buys."], id_="train-fire")
    else:
        add("Raid prep", "Respec to Fire for raids (and the dual-spec price)", {"kind": "manual"},
            ["Your choice: Fire for raids. Your questing and PvP build can stay as a second spec if dual spec is affordable.",
             "Respec from 1g, rising each time (guide sites); dual spec (\"Secondary Talents\") from level 40 at the class trainer, 50g or "
             "unannounced. Nothing changes in your leveling build before 60."], at60=True, id_="respec-fire")
    add("Raid prep", "Consumables to stock for a raid night", {"kind": "manual"},
        ["Flask of Supreme Power (about 30g), Greater Arcane Elixir (1.5g), Elixir of Fire Power, Major Mana Potion (1.5g) x2, Wizard Oil "
         "(your own Enchanting: Illusion Dust x3, Firebloom x2), Lobster Stew or Runn Tum Tuber Surprise; Fire Protection Potion "
         f"({ah_coins(C, 'Fire Protection Potion') or '1.2g'}) for Onyxia. (The Fire raid page's list; prices from your auction data.)"],
        at60=True, id_="consumables")
    add("Raid prep", "Fire resistance for Onyxia", {"kind": "manual"},
        ["Blizzard advises fire resistance for Onyxia's Lair. No amount is given; potions first, gear only if the raid asks for it."],
        at60=True, tier="worth", id_="fire-resistance")
    add("Raid prep", "Weekly lockouts", {"kind": "manual"},
        ["Barrow Deeps (10), Hyjal Summit (20), Onyxia's Lair (40): one week each; North America resets Tuesday 07:00 PST "
         "(Warcraft Tavern, quoting the podcast). Barrow Deeps' last three bosses need the Watchers' brooch."], at60=True, id_="lockouts")
    # -- Small things now
    tr = (ctx.get("training") or [None])[0]
    if tr is not None:   # the Town tab's Train step (plan.owed_training): what your spellbook lacks at your level
        need = tr.get("need") or []
        add("Now", ("Train " + ", ".join(need) + f" ({plain_coins(tr.get('cost') or 0)})") if need else "Training: nothing owed at your level",
            {"kind": "training", "need": need, "book": tr.get("book")},
            ["The Town tab's Train step: the trainer's ranks at your level or below that your spellbook lacks."], tier="clear",
            id_="train-now")

    E.sort(key=lambda e: next((i for i, t in enumerate(ORDER) if e["track"] == t or e["track"].startswith(t + " ")), len(ORDER)))   # stable: rows keep their order
    return E


# The goal blocks' order on the page (the Delegator's review of 2026-12-06)
ORDER = ["Now", "Gold", "Keys and attunements", "Reals", "Professions", "Your own enchants", "Reputations", "Tier 0.5",
         "Battleground gear", "Gold-making crafts", "Raid prep"]


SKIPPED = [
    ("The Watchers (Barrow Deeps door, Brilliance rings)", "no reputation source before the raids; the only known one is a rare statuette"),
    ("Guardians of Hyjal (crafted tier patterns)", "650 from quests, no repeatable known; the recipes need raid essence from 2026-12-09"),
    ("Cenarion Circle", "its repeatable text hand-in is \"intentionally unavailable\" (a Blizzard hotfix excerpt, 2026-11-25); nothing "
                        "on Fire's lists"),
    ("Powderfuse, Kirin Tor, Brotherhood of the Horse, Steamwheedle, Nightclaw, High Order", "leveling items or cosmetics only"),
    ("Wintersaber Trainers", "a 1,125g mount after 200-250 hours of turn-ins (a boost-seller guide)"),
    ("Brilliant Wizard Oil", "Zandalar Tribe Honored, which nobody can reach without Zul'Gurub; Wizard Oil is yours to make"),
    ("Enchant Weapon - Spell Power, Gloves - Fire Power", "Molten Core and Ahn'Qiraj formulas, not in Forever"),
    ("Formula: Enchant Weapon - Crusader (about 300g)", "a melee enchant to sell as a service, not yours to wear"),
    ("Gloves of Spell Mastery", "Fire's True gloves are the Sorcerer's; the pattern is cheap (about 40g) but each pair takes 8 Mooncloth"),
    ("Shaper's Terrace", "nothing on Fire's lists (6 Reals a clear)"),
    ("World bosses", "no source says any is live"),
]

CHECKS = [
    "Riding trainer at 60: the price of Journeyman Riding and the swift mechanostrider, with your Honored discount.",
    "Currency tab: how many Tarnished Undermine Reals and how much Merchant's Favor you have.",
    "Deliana (Ironforge): are the Sorcerer's pieces buyable now, or greyed behind the quests?",
    "Class trainer: the talent reset price (spec 1's Improved Cone of Cold swap).",
    "Alynsia (Three Corners, Redridge): what the Honored formulas cost in Merchant's Favor.",
    "Pix Xizzix at 60: is Channeler's Ring sold for Reals, or only as an exchange of a Blessed Band of Light?",
    "Tailoring trainer: which Runecloth patterns from 250 up you can learn.",
]

WEEK = [("2026-12-07", "2026-12-14", "Darkmoon Faire in Mulgore (card decks cannot be made yet: Blizzard, 2026-12-04)"),
        ("2026-12-08", "2026-12-15", "Darkspear Islands battleground week (Theramore Expeditionary Force)"),
        ("2026-12-09", None, "Raids open: Barrow Deeps, Hyjal Summit, Onyxia's Lair; the Blessed Band exchange's \"until raids open\""),
        ("2026-12-15", "2026-12-22", "Arathi Basin week (League of Arathor)"),
        ("2026-12-15", "2027-01-02", "Winter Veil")]


# ----------------------------------------------------------------------------------------------------------------------------------
# Next up: the top three things for a session of two or three runs (re-ranked on each refresh as items tick)


def dated(C):
    """The time-critical items for Next up, with their dates (the Delegator's point 4)."""
    band = bool(C["own"].get(272407) or C["own"].get("Blessed Band of Light"))
    ony, _ = check({"kind": "quest", "ids": ONYXIA_KEY}, C)
    mc_n, mc_text = held(C, 14342, "Mooncloth")
    out = [{"title": "Blessed Band of Light to Channeler's Ring: until the raids open (2026-12-09)", "until": "2026-12-08",
            "why": ("you hold a Blessed Band: trade it at Pix Xizzix before 12-09" if band else
                    "you hold no Blessed Band (ForeverTape): nothing to exchange; the ring stays 75 Reals' worth after 12-09 if Pix "
                    "sells it outright (a check below)")},
           {"title": "Darkmoon Faire in Mulgore, 12-07 to 12-14", "until": "2026-12-14", "why": "the buffs and tickets; card decks cannot be made yet (Blizzard, 12-04)"},
           {"title": "Darkspear Islands week, 12-08 to 12-15", "until": "2026-12-15", "why": "Theramore Expeditionary Force reputation; you reach 60 for it"},
           {"title": "Raids open 2026-12-09", "until": "2026-12-09", "why": f"Onyxia needs the Drakefire Amulet ({ony[0]} of {ony[1]} steps done); Mooncloth may rise then"},
           {"title": "Mooncloth: craft when its 95-hour cooldown is up" + (f"; keep the {mc_text} until 12-09" if mc_n else ""),
            "until": "2026-12-12",
            "why": "120g does not buy the mount before the raids either way; the raids' crafted tier needs Mooncloth (a guide's figure); "
                   "sell from 12-09, or by 12-12 if the price has not moved (our judgment)"}]
    return [x for x in out if x["until"] >= TODAY.isoformat()]


def week():
    """The this-week strip: an entry stays while its last day (or its one day) is today or later."""
    return [(a, b, t) for a, b, t in WEEK if (b or a) >= TODAY.isoformat()]


def next_up(C, E, runs):
    out = []
    usable = [r for r in runs if not r["locked"]][:3]
    for r in usable[:3]:
        why = []
        if r["lacking"]:
            why.append("Fire drops you lack: " + ", ".join(r["lacking"]))
        why.append(f"about {r['reals']} Reals a clear")
        if r["ad"]:
            why.append("Argent Dawn reputation")
        why += r["steps"]
        out.append({"title": f"Run {r['name']}" + (" as Fire" if C["cfg"].get("spec2") else ""), "why": "; ".join(why)})
    holds = any(isinstance(k, str) and (k.startswith("Waylaid Crate: ") or WRIT_RE.match(k)) for k in C["own"])
    if holds and any(e["track"] == "Reputations" and "Commerce" in e["title"] and not e["done"] for e in E):
        out.append({"title": "Turn in the writs and crates you hold at Three Corners (Redridge)",
                    "why": "each writ is a one-time quest since 2026-12-08 (175-300 reputation); about 1,000 short of Friendly at "
                           "the last armory read"})
    if not done_of(check({"kind": "quest", "ids": [6402]}, C)[0]):
        out.append({"title": "Stormwind Rendezvous (Onyxia), on your next Stormwind visit",
                    "why": "Jail Break! is done: the next step is outside Stormwind's gates"})
    mc = cooldown(C, MOONCLOTH)   # the craft when it is ready, or due before the end of the next play day (tomorrow)
    due = datetime.datetime.combine(TODAY + datetime.timedelta(days=2), datetime.time())
    if mc and (mc[0] is None or mc[0] < due):
        out.insert(0 if mc[0] is None else min(len(out), 3),
                   {"title": "Make Mooncloth" + (" (ready now)" if mc[0] is None else f" ({mc[0].strftime('%a %H:%M')})"),
                    "why": f"2 Felcloth, about 57g after the cut; ForeverTape's cooldown export, read {mc[1]}"})
    return out[:5]


# ----------------------------------------------------------------------------------------------------------------------------------
# Rendering


def esc(t):
    return html.escape(str(t), quote=True)


def bar(have, need):
    pct = 0 if not need else min(100, round(100 * have / need))
    return (f'<div class="meter" role="img" aria-label="{pct}% done"><span style="width:{pct}%"></span></div>', pct)


def state_text(e):
    s = e["state"]
    if s is True:
        return "done"
    if s is False:
        return "not yet"
    if isinstance(s, tuple):
        return f"{s[0]:,}/{s[1]:,}"
    if isinstance(s, str):
        return s
    return "you tick it"


# The To-do tab's own styles, scoped to its panel and the two level-60 parts (the checklist's .num and .tag are taken)
CSS = """
#todo .todo-row { border-top: 1px solid var(--line); padding: 6px 0; }
#todo .todo-row:first-of-type { border-top: 0; }
#todo .todo-row summary { list-style: none; cursor: pointer; display: flex; gap: 10px; align-items: baseline; }
#todo .todo-row summary::-webkit-details-marker { display: none; }
#todo .todo-row .t { flex: 1; min-width: 0; }
#todo .todo-row .st { font-size: .85rem; color: var(--muted); white-space: nowrap; font-variant-numeric: tabular-nums; }
#todo .todo-row.done .t { text-decoration: line-through; color: var(--muted); }
#todo .todo-row .d { margin: 6px 0 4px 26px; font-size: .92rem; }
#todo .todo-row .d p { margin: 4px 0; }
#todo .todo-row .tick { font-size: .8rem; color: var(--why); }
#todo .todo-row .st.conflict { color: var(--accent); white-space: normal; text-align: right; max-width: 22em; }
#todo .tg { font: 600 .72rem var(--display); text-transform: uppercase; letter-spacing: .08em; padding: 0 5px; border-radius: 4px;
  border: 1px solid var(--line); color: var(--muted); white-space: nowrap; }
#todo .tg.clear { color: var(--tick); border-color: var(--tick); }
#todo .tg.at60 { color: var(--accent); border-color: var(--accent); }
#todo .week { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0 16px; }
#todo .week .w { background: var(--panel); border: 1px solid var(--line); border-radius: 8px; padding: 6px 10px; font-size: .88rem; }
#todo .week .w b { font-family: var(--display); font-size: 1rem; }
#todo .next ol { margin: 6px 0 0 18px; padding: 0; }
#todo .next li { margin: 6px 0; }
#todo .next .nwhy { display: block; color: var(--muted); font-size: .88rem; }
#todo .goals { display: grid; gap: 14px; }
#todo input.qty { width: 5.5em; font: inherit; padding: 1px 4px; }
#todo .cdmark { display: inline-block; width: 1.2em; text-align: center; color: var(--muted); }
#todo .manual { display: inline-flex; gap: 6px; align-items: center; }
#todo .lvnote { margin: 4px 0 10px; }
.at60part { margin-top: 18px; }
.at60part table.gear td, .at60part table.gear th, #todo table.gear td, #todo table.gear th { padding: 3px 8px; vertical-align: top; }
"""

ENABLED = {"arcea": "fire"}   # characters with a To-do tab (2026-12-06, the user's yes through the Delegator: Arcea, Fire for raids)
STORE = "todo:"               # localStorage key prefix: one key per character, never per refresh, so a refresh keeps your boxes


def row_html(e, C):
    cls = "todo-row" + (" done" if e["done"] else "")
    k = e["tick"]["kind"]
    if k == "manual":
        ctl = f'<input type="checkbox" class="man" data-k="{esc(e["id"])}" aria-label="done">'
    elif k == "number":
        ex = e["tick"].get("_exp")
        xa = f' data-export="{ex[0]}" data-read="{esc(ex[1])}"' if ex else ""
        ctl = (f'<span class="manual"><input type="number" class="qty" min="0" data-k="{esc(e["id"])}"{xa} '
               f'aria-label="how many you have{" (the export shows " + str(ex[0]) + ")" if ex else ""}"'
               f'{" placeholder=" + chr(34) + str(ex[0]) + chr(34) if ex else ""}>'
               f'<span class="small muted">/ {e["tick"]["need"]}</span></span>')
    elif k == "cooldown":   # read from the add-on's export: nothing to tick, the row says when it is ready
        ctl = '<span class="cdmark" aria-hidden="true">&#9201;</span>'
    else:   # ticked from the data; a box you tick before the data show it stays ticked, and the row says so (never flipped silently)
        ctl = (f'<input type="checkbox" class="man auto" data-k="{esc(e["id"])}" data-auto="{1 if e["done"] else 0}" '
               f'data-src="{esc(e["how"])}" aria-label="done"' + (" checked disabled" if e["done"] else "") + ">")
    tags = ""
    if e["tier"] == "clear":
        tags += '<span class="tg clear">clear win</span> '
    elif e["tier"] == "worth":
        tags += '<span class="tg">worth it if you like it</span> '
    if e["at60"] and C["level"] < 60:
        tags += '<span class="tg at60">at 60</span> '
    if e.get("when"):
        tags += f'<span class="tg">{esc(e["when"])}</span> '
    meter = bar(*e["state"])[0] if isinstance(e["state"], tuple) and not e["done"] else ""
    det = "".join(f"<p>{esc(p)}</p>" for p in e["detail"])
    if e.get("fold"):   # (2026-12-09) a fold-out inside the row: (summary, [lines])
        det += (f'<details class="fold"><summary>&#9656; {esc(e["fold"][0])}</summary><ul class="small">'
                + "".join(f"<li>{esc(x)}</li>" for x in e["fold"][1]) + "</ul></details>")
    return (f'<details class="{cls}"><summary>{ctl}<span class="t">{esc(e["title"])} {tags}</span>'
            f'<span class="st">{esc(state_text(e))}</span></summary><div class="d">{meter}{det}'
            f'<p class="tick">Ticks from: {esc(e["how"])}</p></div></details>')


def track_rank(tr):
    return next((i for i, t in enumerate(ORDER) if tr == t or tr.startswith(t + " ")), len(ORDER))


def exp_note(C):
    e = C.get("exp") or {}
    parts = []
    r = next(iter((e.get("cur") or {}).values()), None)
    if r and num(r.get("read_at")):
        parts.append(f"currencies read {cur_read(r)}")
    r = next(iter((e.get("cd") or {}).values()), None)
    if r and num(r.get("read_at")):
        parts.append(f"cooldowns read {read_at(r['read_at'])}")
    return f", and ForeverTape's exports ({'; '.join(parts)})" if parts else ""


def panel_html(C, E, runs):
    tracks = sorted(dict.fromkeys(e["track"] for e in E), key=track_rank)
    wk = "".join(f'<div class="w"><b>{esc(a[5:])}{" to " + esc(b[5:]) if b else ""}</b> {esc(t)}</div>' for a, b, t in week())
    li = lambda x: f'<li><strong>{esc(x["title"])}</strong><span class="nwhy">{esc(x["why"])}</span></li>'
    nu, dt = next_up(C, E, runs), dated(C)
    goals = []
    for tr in tracks:
        es = [e for e in E if e["track"] == tr and e["tier"] != "not"]
        if es:
            nd = sum(1 for e in es if e["done"])
            goals.append(f'<section class="card" data-block="{esc(tr)}"><h3><span class="where">{nd} of {len(es)} done</span>{esc(tr)}</h3>'
                         + "".join(row_html(e, C) for e in es) + "</section>")
    runs_rows = "".join(
        f"<tr><td>{esc(r['name'])}{' <span class=tg>' + esc('needs ' + r['needs']) + '</span>' if r['locked'] else ''}</td>"
        f"<td class='n'>{r['score']}</td><td class='n'>{r['gain']}</td><td>{esc(', '.join(r['lacking']) or '-')}</td><td class='n'>{r['reals']}</td>"
        f"<td>{'yes' if r['ad'] else '-'}</td><td>{esc('; '.join(r['steps']) or '-')}</td></tr>" for r in runs)
    skipped = "".join(f"<li><strong>{esc(a)}</strong>: {esc(b)}</li>" for a, b in SKIPPED) + \
        "".join(f"<li><strong>{esc(e['title'])}</strong>: {esc(e['detail'][0].removeprefix('Not now: '))}</li>" for e in E if e["tier"] == "not")
    have_cur = currency(C, 3469, "Tarnished Undermine Real") and currency(C, 3402, "Merchant's Favor")
    checks = "".join(f"<li>{esc(c)}</li>" for c in CHECKS if not (have_cur and c.startswith("Currency tab:")))   # the export answers it
    lv = (f"Level {C['level']}: rows marked “at 60” wait for 60; from 60 the page opens on this tab." if C["level"] < 60 else "")
    return f"""<h2>To-do</h2>
  <p class="small muted lvnote">{esc(lv)} Ticks come from your last logout ({esc(C['logout'])}) and your bags ({esc(C['bags_when'])}){esc(exp_note(C))}.
  A box you tick before the data show it stays ticked, and the row says the data do not show it yet. Boxes and numbers you type stay in
  this browser across refreshes.</p>
  <div class="week">{wk}</div>
  <section class="card next"><h3><span class="where">This session</span>Next up</h3><ol>{''.join(li(x) for x in nu)}</ol>
  {'<h4>Dated</h4><ul>' + ''.join(li(x) for x in dt) + '</ul>' if dt else ''}
  <p class="small muted">Re-ranked at every refresh: a run ranks by the Fire drops you still lack (their chance times the gain over what
  you wear), its Reals, Argent Dawn reputation and the key or attunement steps in it. Two or three runs a day (your answer).</p></section>
  <h2>Goals</h2>
  <div class="goals">{''.join(goals)}</div>
  <section class="card"><h3><span class="where">Ranked</span>Dungeon runs for Fire</h3>
  <div class="tablewrap"><table class="gear small"><thead><tr><th>Run</th><th class="n">Score</th><th class="n">Upgrade a run</th><th>Fire drops you lack</th>
  <th class="n">Reals</th><th>Argent Dawn</th><th>Steps in it</th></tr></thead><tbody>{runs_rows}</tbody></table></div>
  <p class="small muted">Score: the upgrade a run, plus 0.4 a Real, 3 for Argent Dawn reputation and 4 for each key or attunement step
  (our weighting, fixed; each part is in its column); a run you cannot enter yet ranks last. "Upgrade a run": each wanted drop's chance
  times its gain over what you wear, in Fire's stat-weight units (a linear estimate, set bonuses and on-use effects not counted).
  Chances: the raid page's (Wowhead's live counts or Classic's table). Reals a clear: a player report on Method (2026-12-01). Argent
  Dawn: about 450-500 a clear (a boost-seller guide).</p></section>
  <details class="card"><summary><strong>Not now</strong> (folded, with the reason)</summary><ul class="small">{skipped}</ul></details>
  <section class="card"><h3><span class="where">From you</span>Checks we need</h3><ol class="small">{checks}</ol></section>"""


def gear_part(C, lists, val, ctx):
    grows, seen_slot = [], {}
    for (slot, ei, en, ef), (_, ti, tn, tf) in zip(lists["Easy Pre-BiS"], lists["True Pre-BiS"]):
        n = seen_slot.get(slot, 0)
        seen_slot[slot] = n + 1
        aslot = ARMORY_SLOT[slot][min(n, len(ARMORY_SLOT[slot]) - 1)]
        wid, wname = C["worn_slot"].get(aslot, (None, "-"))
        sec = SECOND.get(slot) if n == 0 else None
        have = lambda i, nm: " &#10003;" if (i in C["worn"] or C["own"].get(i) or C["own"].get(nm)) else ""
        sec_html = (f'{esc(sec[1])} <span class="small muted">{val.get(sec[0], "")}</span><br><span class="small muted">{esc(sec[2])}; '
                    f'{esc(sec[3])}</span>' if sec and sec[0] not in (ei, ti) else "-")
        grows.append(f"<tr><td>{esc(slot)}</td><td>{esc(wname)} <span class='small muted'>{val.get(wid, '')}</span></td>"
                     f"<td>{esc(en)}{have(ei, en)} <span class='small muted'>{val.get(ei, '')}</span><br><span class='small muted'>{esc(ef)}</span></td>"
                     f"<td>{esc(tn)}{have(ti, tn)} <span class='small muted'>{val.get(ti, '')}</span><br><span class='small muted'>{esc(tf)}</span></td>"
                     f"<td>{sec_html}</td></tr>")
    gp = (ctx or {}).get("gold") or {}
    mount = plain_coins(gp.get("mount") or 1080 * G)
    return f"""<section class="card at60part"><h3><span class="where">At 60: Fire, Alliance</span>Pre-BiS by slot</h3>
  <div class="tablewrap"><table class="gear small"><thead><tr><th>Slot</th><th>You wear</th><th>Easy Pre-BiS</th><th>True Pre-BiS</th>
  <th>Second choice</th></tr></thead><tbody>{''.join(grows)}</tbody></table></div>
  <p class="small muted">The small numbers: Fire's True Pre-BiS stat weights times the item's stats (a linear estimate that ranks items in a
  slot; not DPS: trinket on-use effects and set bonuses read as 0, so both trinkets you wear show 0). Lists: the Fire raid page (full
  raid, the community simulator). &#10003; = you own it. Gold: the epic mount first (about {esc(mount)}, {esc(gp.get('mount_source') or 'an estimate')}),
  then Belt of the Archmage, Tier 0.5 from the vendor, Sageblade.</p>{('<p class="small muted">' + esc(C["cfg"]["spec2"]["gear_note"]) + '</p>') if (C["cfg"].get("spec2") or {}).get("gear_note") else ""}</section>"""


def fight_part(C):
    """The Fight tab's second spec (character.json spec2, 2026-12-07: Fire for raids and dungeons): rotation, keys, macros, dungeons."""
    x = C["cfg"].get("spec2")
    if not x:
        return ""
    keys = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td><strong>{esc(c)}</strong></td><td>{esc(d)}</td></tr>" for a, b, c, d in x.get("keys") or [])
    mac = "".join(f'<div class="macro"><h4><span class="kbd">{esc(m["key"])}</span> {esc(m["name"])}</h4><pre>{esc(chr(10).join(m["lines"]))}</pre>'
                  f'<p class="small muted">{esc(m.get("note", ""))}</p></div>' for m in x.get("macros") or [])
    order = "".join(f"<li>{esc(o)}</li>" for o in x.get("order_59") or []) if C["level"] < 60 else ""
    return f"""<section class="card at60part"><h3><span class="where">Spec 2</span>{esc(x['name'])}: {esc(x['split'])}</h3>
  {('<h4>Talents at ' + str(C['level']) + ': 50 points in this order</h4><ol class="small">' + order + '</ol><p class="small">At 60, the 51st point: '
    + esc(x['point_60']) + '.</p>') if order else ''}
  <h4>In a raid</h4><ul class="small">{"".join(f"<li>{esc(r)}</li>" for r in x.get("rotation") or [])}</ul>
  <h4>In a five-player dungeon</h4><ul class="small">{"".join(f"<li>{esc(r)}</li>" for r in x.get("dungeons") or [])}</ul>
  <h4>Your Fire bars: the same keys, ten change</h4>
  <div class="tablewrap"><table class="gear small"><thead><tr><th>Key</th><th>PvP and solo (Frost)</th><th>Fire</th><th>Why</th></tr></thead>
  <tbody>{keys}</tbody></table></div>
  <p class="small"><strong>The same in both:</strong> {esc(x.get('keys_same', ''))}</p>
  <p class="small muted">{esc(x.get('keys_note', ''))}</p>
  <details class="keynotes"><summary>Fire macros (new; untested in game)</summary>{mac}</details></section>"""


SCRIPT = """(function () {
  var main = document.querySelector("main"), key = "%s" + (main && main.dataset.char || ""), state = {};
  try { state = JSON.parse(localStorage.getItem(key) || "{}"); } catch (e) { state = {}; }
  document.querySelectorAll("#todo input.man, #todo input.qty").forEach(function (b) {
    var k = b.getAttribute("data-k");
    if (b.getAttribute("data-auto") === "1") { return; }   // the data show it done: nothing to tick
    if (b.type === "checkbox") { b.checked = !!state[k]; } else if (state[k] != null) { b.value = state[k]; }
    b.addEventListener("click", function (e) { e.stopPropagation(); });
    function mark() {
      if (b.classList.contains("qty") && b.hasAttribute("data-export")) {   // your number against the add-on's export: both shown
        var r = b.closest("details"), s = r.querySelector(".st"), x = b.getAttribute("data-export");
        if (!s.getAttribute("data-was")) s.setAttribute("data-was", s.textContent);
        if (b.value !== "" && Number(b.value) !== Number(x)) {
          s.textContent = "you typed " + b.value + "; the export (read " + b.getAttribute("data-read") + ") shows " + x;
          s.classList.add("conflict");
        } else { s.textContent = s.getAttribute("data-was"); s.classList.remove("conflict"); }
        return;
      }
      if (!b.classList.contains("auto")) return;
      var row = b.closest("details"), st = row.querySelector(".st");
      if (!st.getAttribute("data-was")) st.setAttribute("data-was", st.textContent);
      if (b.checked) {
        st.textContent = "you ticked it; the data (" + b.getAttribute("data-src") + ") do not show it yet";
        st.classList.add("conflict");
      } else { st.textContent = st.getAttribute("data-was"); st.classList.remove("conflict"); }
    }
    mark();
    b.addEventListener("change", function () {
      state[k] = b.type === "checkbox" ? b.checked : b.value;
      try { localStorage.setItem(key, JSON.stringify(state)); } catch (e) {}
      mark();
    });
  });
})();""" % STORE


KINDS = {"quest", "item", "count", "recipe", "skill", "rep", "gold", "level", "manual", "number", "training", "cooldown"}


def check_page(C, E, runs):
    """The page check (the Delegator's build notes, 2026-12-06): no empty block, every row says what ticks it, no past date in the strip
    or the Dated list, ids unique (your boxes are stored under them)."""
    out = []
    ids = [e["id"] for e in E]
    out += [f"duplicate row id {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for e in E:
        if e["tick"]["kind"] not in KINDS:
            out.append(f"{e['title']}: unknown tick kind {e['tick']['kind']}")
        if not e["how"] or e["how"] == "?":
            out.append(f"{e['title']}: nothing says what ticks it")
        if e["tick"]["kind"] not in ("manual", "number") and e["state"] is None:
            out.append(f"{e['title']}: an auto row the data cannot tick")
    for tr in dict.fromkeys(e["track"] for e in E):
        if not [e for e in E if e["track"] == tr and e["tier"] != "not"]:
            if any(e["track"] == tr for e in E if e["tier"] != "not"):
                out.append(f"empty block {tr}")
    for tr in ORDER:
        if not any(track_rank(e["track"]) == ORDER.index(tr) and e["tier"] != "not" for e in E):
            out.append(f"no rows in the {tr} block")
    t = TODAY.isoformat()
    out += [f"past date in the strip: {a} {x}" for a, b, x in week() if (b or a) < t]
    out += [f"past date in Dated: {x['title']}" for x in dated(C) if x["until"] < t]
    if not next_up(C, E, runs):
        out.append("Next up is empty")
    if not week():
        out.append("the this-week strip is empty (add the coming weeks to WEEK)")
    return out


def build(name, ctx=None):
    """The To-do tab and the two level-60 parts for the checklist (checklist.render), or None for a character without one."""
    if name not in ENABLED:
        return None
    C = load(name, ctx)
    lists = fire_lists()
    ids = {(i, slot) for lst in lists.values() for slot, i, _, _ in lst}
    ids |= {(s_[0], slot) for slot, s_ in SECOND.items()}
    ids |= {(i, slot) for r in RUNS for i, _, slot, _ in r["drops"]}
    for slot, aslots in ARMORY_SLOT.items():
        for asl in aslots:
            if asl in C["worn_slot"]:
                ids.add((C["worn_slot"][asl][0], slot))
    val = values(sorted(ids))
    fix_suffixes(C, val)
    worn_val = {}
    for slot, aslots in ARMORY_SLOT.items():
        vs = [val.get(C["worn_slot"][x][0], 0) for x in aslots if x in C["worn_slot"]]
        worn_val[slot] = min(vs) if vs else 0   # two rings or trinkets: a new one replaces the weaker
    E = items(C, lists, val, ctx)
    runs = rank_runs(C, val, worn_val)
    return {"panel": panel_html(C, E, runs), "gear": gear_part(C, lists, val, ctx), "fight": fight_part(C), "css": CSS,
            "script": SCRIPT, "char": name, "default": "todo" if C["level"] >= 60 else "town",
            "problems": check_page(C, E, runs), "keys": [e["id"] for e in E], "next_up": next_up(C, E, runs),
            "items": E, "runs": runs, "level": C["level"]}


def main():
    ap = argparse.ArgumentParser(description="Print the To-do tab's check and its Next up (the page is written by plan.py)")
    ap.add_argument("name")
    a = ap.parse_args()
    T = build(a.name)
    if T is None:
        sys.exit(f"{a.name} has no To-do tab (todo.ENABLED)")
    print("NEXT UP")
    for i, x in enumerate(T["next_up"]):
        print(f"{i + 1}. {x['title']} ({x['why']})")
    print("\nCHECK:", "; ".join(T["problems"]) or "clean")
    sys.exit(1 if T["problems"] else 0)


if __name__ == "__main__":
    main()
