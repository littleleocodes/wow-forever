"""The raid pages' consumables section (2026-12-11 night; the user: "I want each class and spec's raid pages to have a consumable list so
you can get raid ready", the raid on 2026-12-12; the Delegator's accepted layout: consumables-fire-sample-1211.md, its decisions in
consumables-design-1211.md). Writes raidsim/consumables-section.json: {"made", "source", "prices", "pages": {key: {"file", "lines"}}}, the
Markdown each raid page prints in place of its old one-line "**Consumables:**" (raidsim/consumables_section.py places it).

Per page key (pick-table-1201.json's keys: damage and tank pages; plus the five healer pages):
  - the set: the entry's consumables in origin/main's specs.json (what the pages were made with); the healers: the Holy priest sample's set;
  - gains: r1211/cons-measure-<class>-<slug>-1211.json (remove-one, the page's pick in its True Pre-BiS main set as pushed, 12,000 fights,
    seeds 1 and 2), else consumable-removal-1124.json (3,000 fights, seed 1, labelled with its date), else "not measured yet"; the healers:
    heallab/heal-values.json (healing power per point for the page's build) times the item's stats; tanks: "to be grouped" until measured;
  - groups (the Delegator, 2026-12-11 17:52): Core 1% or more; Worth it 0.3-1%, or free; Marginal under 0.3%;
  - prices: r1211/cons-prices-1211.json (cons_prices_1211.py: the 72-hour median of the hourly cheapest listing, auctions and commodities),
    "cheaper right now" when the latest hour is more than a quarter under the median;
  - a night (the user, 2026-12-12: "assume that you will wipe multiple times and the raids could last longer. I would rather have too
    many consumables than not enough"; the figures are the Delegator's): 4 hours, 20 boss pulls, 10 of them wipes, one death a wipe;
    a time-limited buff a death removes is put back after it (flasks stay: the client's flask text, "This effect persists through
    death"; elixirs and food go: only flasks carry that line; weapon oils and stones: kept, Classic's rule, not checked in Forever,
    the Delegator's decision of 2026-12-12 09:33: the enchant sits on the item, not on the character); a
    clean night for the TIP's share: 3 hours, 10 pulls, no deaths;
  - sources: stage_e_texts_1208.how() with Alliance words, and the overrides below ("not confirmed" where no source has been read).
    python -u _reference/data/deep-runs/r1211/cons_section_1211.py [--prices]   (--prices re-reads the auction database first)"""
import argparse
import json
import math
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(HERE), str(DATA / "raidsim"), str(DATA), str(DATA / "deep-runs")]
import spec_modes as SM  # noqa: E402

OUT = DATA / "raidsim" / "consumables-section.json"
PRICES = HERE / "cons-prices-1211.json"
SIM = pathlib.Path(os.path.expanduser("~/.wow-forever-tools/wowsims-forever"))
DB = json.load(open(SIM / "assets" / "database" / "db.json", encoding="utf-8"))
CAT = {c["id"]: c for c in DB["consumables"]}
NIGHT_H, PULLS, WIPES = 4, 20, 10   # (2026-12-12) a night of wipes: 4 hours, 20 boss pulls, 10 of them wipes (one death each)
CLEAN_H, CLEAN_PULLS = 3, 10        # a clean night: the same bosses, no wipe, no death (the TIP's share)
# (2026-12-12, the Delegator) Blizzard's hotfix list of 2026-12-11: "All stat-increase Elixirs with a 30-minute duration have had their
# duration increased to 1 hour". The stat elixirs the sections show at 30 minutes (the simulator's spell data, made before the hotfix;
# Wowhead's Forever tooltips of Mongoose, Fire Power and Greater Mageblood still read 30 min on 2026-12-12). Not Juju Power, Gift of
# Arthas, oils, stones, poisons or food: the post names stat elixirs only.
HOTFIX_1H = {6373: "Elixir of Fire Power", 9264: "Elixir of Shadow Power", 13452: "Elixir of the Mongoose",
             21546: "Elixir of Holy Power", 250333: "Greater Cleric's Elixir", 250338: "Elixir of Sages",
             250341: "Greater Mageblood Elixir", 250343: "Elixir of Nature Power"}
NATURAL_FLASKS = ("The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, "
                  "less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. "
                  "One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression "
                  "tooltip was read on Wowhead (2026-12-12).")
WEAPON_FIELDS = ("mhImbueId", "ohImbueId", "mhWeaponImbueId", "ohWeaponImbueId")
STAT = {0: "Strength", 1: "Agility", 2: "Stamina", 3: "Intellect", 4: "healing", 5: "spell damage", 6: "Arcane damage", 7: "fire damage",
        8: "frost damage", 9: "holy damage", 10: "nature damage", 11: "shadow damage", 13: "Spirit", 14: "attack power",
        15: "ranged attack power", 17: "hit rating", 18: "crit rating", 22: "defense", 29: "health", 30: "maximum mana",
        31: "mana every 5 sec", 36: "Shadow resistance", 38: "armor"}

HEALERS = {"priest|Holy": "priest/raid/holy.md", "priest|Discipline": "priest/raid/discipline.md", "paladin|Holy": "paladin/raid/holy.md",
           "druid|Restoration": "druid/raid/restoration.md", "shaman|Restoration": "shaman/raid/restoration.md"}
HEAL_SET = {"flaskId": 13511, "potId": 13444, "foodId": 249870, "elixirIds": [250341, 250338, 250333], "extraIds": [8423], "mhImbueId": 20747}
HEAL_NAME = {"priest|Holy": "a Holy priest", "priest|Discipline": "a Discipline priest", "paladin|Holy": "a Holy paladin",
             "druid|Restoration": "a Restoration druid", "shaman|Restoration": "a Restoration shaman"}

# What it does, where the catalogue's stats do not say it (procs, potions, runes, imbues)
DOES = {
    13444: "restores mana, once a pull", 12662: "restores mana (costs some health), once a pull", 20520: "restores mana (costs some health), once a pull",
    8008: "restores mana, once a pull", 7676: "restores energy, once a pull", 13442: "+60 Strength and rage, 20 sec, once a pull",
    250937: "+47 spell damage, 30 sec, once a pull", 250943: "+80 attack power, 30 sec, once a pull",
    12217: "breathes fire on your target now and then (a proc), 10 min", 3824: "a chance on hit to deal Shadow damage (a proc), 30 min",
    8928: "a chance on hit to deal Nature damage (Instant Poison), 30 min", 8985: "a chance on hit to poison the target (Deadly Poison), 30 min",
    13603: "+21 shadow damage on your weapon; your own stone", 13700: "+17 fire damage on your weapon; your own stone",
    13701: "+21 fire damage on your weapon; your own stone", 9088: "+10 Shadow resistance, and a chance to weaken attackers (a proc), 30 min",
    18284: "+25 Spirit, -5 Intellect, 15 min", 21151: "+15 Stamina, 15 min",
}
DURATION = {13442: None, 250937: None, 250943: None, 13444: None, 12662: None, 20520: None, 8008: None, 7676: None}
WEAPON = {"mhImbueId": "main hand", "ohImbueId": "off hand", "mhWeaponImbueId": "main hand", "ohWeaponImbueId": "off hand"}
FREE_CONJURED = {8008, 13603, 13700, 13701}
SUPPLY = "Honored with the Azeroth Commerce Authority"
HOW = {
    9264: ("Alchemy 250. Maria Lumere in Stormwind sells the recipe, one at a time (Wowhead Forever, read 2026-12-11)."),
    250937: f"Alchemy. The recipe needs {SUPPLY} and Merchant's Favor (not confirmed).",
    250943: f"Alchemy. The recipe needs {SUPPLY} and Merchant's Favor (not confirmed).",
    250343: f"Alchemy. The recipe needs {SUPPLY} and Merchant's Favor (not confirmed).",
    250341: ("Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the "
             "Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11)."),
    250338: ("Alchemy 275. The recipe is sold for Merchant's Favor with the Azeroth Commerce Authority; we assume it needs Honored "
             "(not confirmed)."),
    250333: ("Alchemy 195. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with "
             "the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11)."),
    249870: ("Cooking 250, from 1 Morning Glory Dew and 2 Mountain Silversage. The recipe drops from Deadwind Ogre Mages in Deadwind Pass "
             "(Wowhead Forever, read 2026-12-11)."),
    20747: "Enchanting.", 20750: "Enchanting.", 12404: "Blacksmithing.", 12643: "Blacksmithing.", 3824: "Alchemy.",
    8928: "Rogues make it (Poisons).", 8985: "Rogues make it (Poisons).", 8008: "Your own spell, Conjure Mana Ruby. Conjure it before the raid and again after each use.",
    13603: "Conjure it before the raid.", 13700: "Conjure it before the raid.", 13701: "Conjure it before the raid.",
    13511: "Alchemy. The recipe drops from Grand Crusader Dathrohan in Stratholme, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.",
    13512: "Alchemy. The recipe comes from Scholomance, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.",
    13510: "Alchemy. The recipe drops from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.",
    8423: "A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.",
    8412: "A Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok). It binds when picked up.",
    8410: "A Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages). It binds when picked up.",
    12451: "Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.",
    12460: "Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.",
    12662: ("It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked "
            "in Forever)."),
    21151: "Fished; the auction house.",
    250069: "Cooking. The recipe drops in Mount Hyjal.",
}
BOP = {8423, 8412, 8410, 12451, 12460, 12662}
# not in the model: [(name, id or None, when, price word when not on the auction house)]
NOT_MODEL_ALL = [
    ("Greater Fire Protection Potion", 13457, "Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown.", None),
    ("Major Healing Potion", 13446, "when a pull goes wrong. It shares the potion cooldown.", None),
    ("Free Action Potion", 5634, "against stuns and roots", None),
    ("Heavy Runecloth Bandage", 14530, "between pulls", None),
]
NOT_MODEL_DPS = [("Limited Invulnerability Potion", 3387, "to drop a boss's attention", None)]
NOT_MODEL_TANK = []   # (2026-12-12) Greater Stoneshield and the Phalanx were raced in tank value: no longer "not in the model"
NOT_MODEL_HEAL = [("Major Mender's Potion", 250949, "+88 healing for 30 sec when the raid takes heavy damage. It shares the potion "
                   "cooldown.", None)]
REAGENTS = {
    "mage": [("Arcane Powder", 17020, "Arcane Brilliance for the raid", "reagent vendors"),
             ("Light Feather", 17056, "Slow Fall", "reagent vendors")],
    "priest": [("Sacred Candle", 17029, "Prayer of Fortitude, Prayer of Spirit and Prayer of Shadow Protection. In Forever each one buffs "
                "the whole raid for 1 hour, and a death removes it, so a night of wipes takes about 14 candles a prayer (one an hour, and one after each wipe).", "about 10 silver at reagent vendors (Classic's price)")],
    "druid": [("Wild Thornroot", 17026, "Gift of the Wild", "reagent vendors")],
    "paladin": [("Symbol of Kings", 21177, "the Greater Blessings", "reagent vendors")],
    "shaman": [("Ankh", 17030, "Reincarnation", "reagent vendors")],
    "rogue": [("Flash Powder", 5140, "Vanish", "reagent vendors")],
}
CASTER_OR = "Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts)"


def origin(rel):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"origin/main:{rel}"], capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


def alliance(s):
    """Alliance words (the user, 2026-12-11: "Alliance only"): the Horde alternative and the "(Alliance)" tag go."""
    s = re.sub(r" or (?:the )?[A-Z][^;,()]*? \(Horde\)", "", s)
    s = re.sub(r"\s*\(Alliance\)", "", s)
    if "Horde" in s:
        raise SystemExit(f"a Horde word is left: {s}")
    return s


def name(i):
    return (CAT.get(i) or {}).get("name") or str(i)


def buff_ms(i):
    b = ((CAT.get(i) or {}).get("itemEffects") or [{}])[0].get("buffId")
    return SPELL_MS.get(b)


SPELL_MS = {}


def load_spells():
    txt = (SIM / "sim/core/spelldata/spells_auto_gen.go").read_text(encoding="utf-8")
    for m in re.finditer(r'\{ID: (\d+), Name: "[^"]*",[^\n]*?DurationMs: (-?\d+)', txt):
        SPELL_MS[int(m.group(1))] = int(m.group(2))


def duration_min(i):
    if i in HOTFIX_1H:
        return 60
    c = CAT.get(i) or {}
    t = c.get("type")
    if t == 3 and i not in (12217,):
        return 15   # Well Fed
    if t in (6, 13):
        return 30
    ms = buff_ms(i)
    return ms // 60000 if ms and ms > 60000 else None


# (2026-12-14, the user first-hand in the Delegator's window: "wizard oil does stay on") an oil stays on the weapon through a death, checked
# in game. A stone is the same mechanism by the client's data (SpellEffect 54, a temporary enchant on the item, as every oil); a poison is
# not (Effect 360). STONE_CHECKED says whether the pages call a stone checked too (the Delegator's word on the shared mechanism).
STONE_CHECKED = False   # (the Delegator, 2026-12-14) stones read "kept (same item enchant as oils; not checked in game)"


def weapon_kind(name):
    n = (name or "").lower()
    return "oil" if "oil" in n else "stone" if "stone" in n else "poison" if "poison" in n else "other"


def kept_on_death(field):
    """A flask stays through death (Forever's client text for every flask: "This effect persists through death"); elixirs and food go
    (only the flasks carry that line); a weapon oil or stone is counted as kept (Classic's rule, not checked in Forever: the Delegator,
    2026-12-12 09:33, "a temporary weapon enchant sits on the item, not on the character as a buff")."""
    return field == "flaskId" or field in WEAPON_FIELDS


def per_night(i, field, hours=None, pulls=None, deaths=None):
    """The count for a night: one a pull for potions, runes, gems and the like; else enough for the hours, plus one after each death
    for a buff a death removes. The defaults are the night of wipes (NIGHT_H, PULLS, WIPES)."""
    hours, pulls, deaths = NIGHT_H if hours is None else hours, PULLS if pulls is None else pulls, WIPES if deaths is None else deaths
    c = CAT.get(i) or {}
    if field in ("potId", "conjuredId") or c.get("type") in (1, 12):
        return pulls
    d = duration_min(i)
    return math.ceil(hours * 60 / d) + (0 if kept_on_death(field) else deaths) if d else None


def clean_share(rows):
    """The share of the night's bought items a clean night (CLEAN_H hours, CLEAN_PULLS pulls, no death) uses."""
    big = small = 0
    for r in rows:
        if r.get("gem") or r["free"] or not r["n"]:
            continue
        big += r["n"]
        small += per_night(r["id"], r["f"], CLEAN_H, CLEAN_PULLS, 0) or 0
    return small / big if big else None


def dur_text(m):
    if not m:
        return ""
    return f"{m // 60} hours" if m >= 120 else ("1 hour" if m == 60 else f"{m} min")


def does(i, field):
    if i in DOES:
        return DOES[i]
    c = CAT.get(i) or {}
    st = [(j, v) for j, v in enumerate(c.get("stats") or []) if v]
    te = c.get("temporaryEnchant") or {}
    tst = [(j, v) for j, v in enumerate(te.get("stats") or []) if v]
    parts = []
    for j, v in (tst or st):
        if j == 4 and any(k == 5 for k, _ in (tst or st)) and dict(tst or st).get(5) == v:
            continue   # healing equal to spell damage: one figure
        w = STAT.get(j, f"stat {j}")
        parts.append(f"{'+' if v > 0 else '-'}{abs(v):,} {w}")
    if c.get("pseudoStats") and len(c["pseudoStats"]) > 14 and c["pseudoStats"][14]:
        parts.insert(0, f"+{c['pseudoStats'][14]:g}% crit")
    if c.get("groupKey") == "290/0" and not any("crit" in p for p in parts):
        parts.insert(0, "+2% crit")
    if te.get("weaponDamage"):
        parts.append(f"+{te['weaponDamage']:g} weapon damage")
    text = ", ".join(parts) or "see its tooltip"
    if c.get("type") == 3:
        text += " (Well Fed)"
    if tst and field not in WEAPON:
        text += " on your weapon"
    d = duration_min(i)
    return f"{text}, {dur_text(d)}" if d else text


def gold(c, digits=2):
    if c is None:
        return None
    if c >= 10000:
        return f"{c / 10000:.{digits}f} g"
    if c >= 100:
        return f"{c / 100:.0f} s"
    return f"{c:.0f} c"


def money(c):
    """Money in words, for running text (the audit session, 2026-12-01: "12 s" read as seconds)."""
    if c >= 10000:
        return f"{c / 10000:.2f} gold"
    if c >= 100:
        return f"{c / 100:.0f} silver"
    return f"{c:.0f} copper"


def pct(g):
    if g is None:
        return None
    if abs(g) < 0.0005:
        return "about 0"
    return f"{'+' if g > 0 else '-'}{abs(g) * 100:.1f}%"


def flat(cons):
    out = []
    for f in ("flaskId", "elixirIds", "foodId", "potId", "conjuredId", "extraIds", "mhImbueId", "ohImbueId", "mhWeaponImbueId", "ohWeaponImbueId"):
        v = cons.get(f)
        for i in (v if isinstance(v, list) else ([v] if v else [])):
            out.append((f, i))
    return out


def row_key(f, i):
    return f"-{f}:{i}" if f in ("elixirIds", "extraIds") else f"-{f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prices", action="store_true")
    a = ap.parse_args()
    load_spells()
    T = json.load(open(HERE.parent / "m1208" / "pick-table-1201.json", encoding="utf-8"))["table"]
    specs = json.loads(origin("_reference/data/raidsim/specs.json"))
    nov = json.load(open(HERE.parent / "consumable-removal-1124.json", encoding="utf-8"))
    heal = json.load(open(DATA / "heallab" / "heal-values.json", encoding="utf-8"))
    texts = json.loads(origin("_reference/data/raidsim/page-texts.json"))["pages"]
    import stage_e_texts_1208 as E
    pages = {}
    sets = {}
    for k, r in T.items():
        cls = k.split("|")[0]
        sets[k] = ("tank" if k.endswith("(tank)") else "dps", r["pick"]["entry"], specs[cls][r["pick"]["entry"]].get("consumables") or {})
    for k in HEALERS:
        sets[k] = ("heal", None, HEAL_SET)
    ids = sorted({i for _, _, c in sets.values() for _, i in flat(c)}
                 | {x[1] for x in NOT_MODEL_ALL + NOT_MODEL_DPS + NOT_MODEL_TANK + NOT_MODEL_HEAL if x[1]}
                 | {x[1] for v in REAGENTS.values() for x in v} | {277500, 277501, 277502, 20520, 18284, 18269, 13447})
    if a.prices or not PRICES.exists():
        import cons_prices_1211 as CP
        PRICES.write_text(json.dumps(CP.recent(ids, 72), indent=1) + "\n", encoding="utf-8")
    P = json.load(open(PRICES, encoding="utf-8"))
    missing = [i for i in ids if str(i) not in P["items"]]
    if missing:
        raise SystemExit(f"prices lack {missing}: run with --prices")
    to = P["to"].replace("T", " ")

    def price(i):
        v = P["items"].get(str(i)) or {}
        return v.get("median"), v.get("latest"), v.get("five_weeks")

    for k, (role, ename, cons) in sets.items():
        cls, spec = k.split("|")
        base_spec = spec.replace(" (tank)", "")
        meas = HERE / f"cons-measure-{cls}-{SM.slug(base_spec)}-1211.json"
        if role == "tank":   # the tank-value mode (cons_tank_queue_1211.py): gains in the raid-tank profile's value
            meas = HERE / f"cons-measure-{cls}-{SM.slug(base_spec)}-tank-1211.json"
        M = json.load(open(meas, encoding="utf-8")) if meas.exists() and role in ("dps", "tank") else None
        nv = next((v for kk, v in nov.items() if kk.startswith(f"{cls}/{ename}/")), None) if role == "dps" else None
        hv = (heal["specs"].get(k) or {}).get("values") if role == "heal" else None
        rows = []
        for f, i in flat(cons):
            g, src = None, None
            if M and row_key(f, i) in M["rows"]:
                gg = M["rows"][row_key(f, i)]["gain"]
                g, src = sum(gg.values()) / len(gg), "today"
            elif nv and (nv["rows"].get(f) or {}).get("value") == i:
                g, src = nv["rows"][f]["worth"], "2026-11-24"
            hp = None
            if hv:
                c = CAT.get(i) or {}
                st = dict((j, v) for j, v in enumerate(c.get("stats") or []) if v)
                st.update((j, v) for j, v in enumerate((c.get("temporaryEnchant") or {}).get("stats") or []) if v)
                key = {4: "healing", 3: "intellect", 13: "spirit", 31: "mp5"}
                if st and all(j in key for j in st):
                    hp = sum(v * hv[key[j]]["healing_eq"] for j, v in st.items())
            gem = cls == "mage" and f == "conjuredId" and i == 12662
            if gem:   # a mage's own gem in the rune's place: the simulator uses every gem a mage has in every run (sim/mage/mana_gems.go)
                i = 8008
            med, late, five = price(i)
            n = per_night(i, f)
            free = i in FREE_CONJURED
            rows.append({"f": f, "id": i, "name": "Mana Ruby (your own gem)" if gem else (f"{name(i)} ({WEAPON[f]})" if f in WEAPON else name(i)), "base": name(i), "does": does(i, f), "gain": g, "src": src,
                         "hp": hp, "price": med, "latest": late, "five": five, "n": n, "free": free, "bop": i in BOP, "gem": gem,
                         "cost": None if free or med is None or n is None else med * n})
        pages[k] = {"rows": rows, "role": role, "cls": cls, "spec": spec, "entry": ename, "measured": M, "nov": bool(nv),
                    "or_line": CASTER_OR in ((texts.get(k) or {}).get("consumables") or ""), "how": {r["id"]: alliance(HOW.get(r["id"]) or
                                                                                                    _how(E, r["id"])) for r in rows}}
    out = {"made": "2026-12-11", "source": "deep-runs/r1211/cons_section_1211.py", "prices": {"to": to, "hours": P["hours"]}, "pages": {}}
    for k, pg in pages.items():
        out["pages"][k] = {"file": page_file(k), "lines": render(k, pg, to, price)}
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("written", OUT, len(out["pages"]), "pages")


def _how(E, i):
    h = E.how(i)
    if not h:
        return "where it comes from is not confirmed yet."
    for a, b in (("made by alchemists", "Alchemy"), ("made by cooks", "Cooking"), ("made by enchanters", "Enchanting"),
                 ("made by blacksmiths", "Blacksmithing"), ("made by tailors", "Tailoring"), ("made by leatherworkers", "Leatherworking"),
                 ("made by engineers", "Engineering"), ("crafted", "Crafted")):
        if h.startswith(a):
            h = b + h[len(a):]
    h = h[0].upper() + h[1:]
    return h if h.endswith(".") else h + "."


def page_file(k):
    if k in HEALERS:
        return HEALERS[k]
    cls, spec = k.split("|")
    spec = spec.replace(" (tank)", "")
    h = SM.HYBRID_NAMES.get((cls, spec))
    return f"{cls}/raid/{h[1] if h else SM.slug(spec)}.md"


def stoneshield_line(M, rows):
    """(The Delegator, 2026-12-12) a tank's raced Greater Stoneshield result, visible under its Core table; the set is not changed."""
    for kk, v in M["rows"].items():
        if kk.startswith("Greater Stoneshield Potion for"):
            g = sum(v["gain"].values()) / len(v["gain"])
            pot = next((r["base"] for r in rows if r["f"] == "potId"), "its potion")
            return [f"Raced in the potion's place: Greater Stoneshield Potion, {pct(g)} tank value (much less damage taken, less threat). "
                    f"The page's set still drinks {pot}; bring Stoneshield for hard-hitting bosses. It takes the potion's place on those pulls, so "
                    f"the night's {PULLS} potions can be any mix of the two.", ""]
    return []


def health_only(i):
    """An item whose only stats are health or Stamina (the catalogue's stats 29 and 2): tank value (threat and damage taken) does not
    count health, so its remove-one reads 0 whatever it is worth to a tank (Flask of the Titans, 2026-12-12)."""
    st = {j for j, v in enumerate((CAT.get(i) or {}).get("stats") or []) if v}
    return bool(st) and st <= {2, 29}


def group_of(r, role):
    if role == "tank" and health_only(r["id"]):
        return "Health"
    if role == "dps" and health_only(r["id"]) and r["gain"] is not None and abs(r["gain"]) < 0.001:
        return "Health"
    if role not in ("dps", "tank") or r["gain"] is None:
        return None
    if r["gain"] >= 0.01:
        return "Core"
    if r["gain"] >= 0.003 or r["free"]:
        return "Worth it"
    return "Marginal"


def price_cell(r):
    if r["free"]:
        return "free"
    if r["price"] is not None:
        return gold(r["price"])
    if r["bop"]:
        return "turn-in" if r["id"] in (8423, 8412, 8410, 12451, 12460) else "drop"
    return "not listed (72 h)"


def cost_cell(r):
    if r["free"] or (r["bop"] and r["price"] is None):
        return "free"
    return gold(r["cost"]) if r["cost"] is not None else "—"


# The user, 2026-12-11 23:50: "Keeping the price total feels pointless because prices will constantly change and our GitHub won't stay
# updated quick enough". No totals, no Night cost column, no "cheaper right now" and no pre-raid prices; the per-item Price column is a
# switch, off until the user decides (the Delegator, 23:51). Words that do not age stay: free, turn-in, drop, "cheap on the auction house".
SHOW_PRICES = False
NUM_WORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}


def render(k, pg, to, price):
    cls, spec, role, rows = pg["cls"], pg["spec"], pg["role"], pg["rows"]
    tank = role == "tank"
    H = "##"
    o = [f"{H} Consumables: raid ready" + (" (tanking)" if tank and cls == "druid" else ""), ""]
    who = HEAL_NAME.get(k) or (("a bear tank" if cls == "druid" else f"a Protection {cls}") if tank else spec)
    M = pg["measured"]
    for r in rows:
        r["group"] = group_of(r, role)
    core = [r for r in rows if r["group"] == "Core"]
    fl = next((r for r in rows if r["f"] == "flaskId"), None)
    if role in ("dps", "tank") and core:
        head = (f"**The {NUM_WORD.get(len(core), len(core))} core items give most of the gain" if len(core) > 1
                else f"**{core[0]['name']} gives most of the gain")
        if fl and fl["gain"] and fl["gain"] >= 0.01:
            head += f"; the flask alone is worth about {fl['gain'] * 100:.0f}%" + (" of tank value.**" if tank else ".**")
        else:
            head += ".**"
    elif role == "heal":
        head = "**The items our healer lab can value, most healing power first.**"
    elif tank and M:
        head = f"**The full set for {who}; no single item is worth 1% of tank value.**"
    else:
        head = f"**The full set for {who}. Its gains as tank value (threat and damage taken) are still to be measured.**"
    tip = [head]
    conj = next((r for r in rows if r["f"] == "conjuredId"), None)
    per_pull = ("" if not conj else " and one mana gem" if conj.get("gem") else " and one rune" if conj["id"] in (12662, 20520)
                else f" and one {conj['base']}")
    has_pot = any(r["f"] == "potId" for r in rows)
    tip.append(f"Our assumption for a raid night is {NIGHT_H} hours and {PULLS} boss pulls, {WIPES} of them wipes, with every buff kept "
               "up and put back after each death" + ((", and one potion" + per_pull + " each pull") if has_pot else
                                                      (f",{per_pull} each pull" if per_pull else "")) + ".")
    sh = clean_share(rows)
    if sh:
        tip.append(f"The counts are sized so you do not run out on a night of wipes; a clean night ({CLEAN_H} hours, {CLEAN_PULLS} pulls, "
                   f"no deaths) uses about {round(sh * 20) * 5}% of them.")
    if role == "dps" and M:
        tip.append(f"The gains were measured on {M['date']} in this page's True Pre-BiS set, {M['fights']:,} fights on two seeds.")
    elif tank and M:
        tip.append(f"The gains are tank value (threat and damage taken, weighted evenly), measured on {M['date']} in this page's True "
                   f"Pre-BiS tank set, {M['fights']:,} fights on two seeds.")
    elif role == "heal":
        tip.append("The values come from our healer lab's stat values for this build in its True Pre-BiS set (2026-12-01).")
    if SHOW_PRICES:
        tip.append(f"Prices are the median of the hourly cheapest listing on one realm's Alliance auction house over the 72 hours to {to}.")
    o += ["> [!TIP]"] + [f"> {x}" for x in tip] + [""]
    if role == "heal":
        o += ["For a healer, \"Gain (model)\" is the item's stats valued in healing power by our healer lab's stat values for this build in "
              "its True Pre-BiS set (2026-12-01). A proc, a crit bonus, maximum mana and a potion's mana are \"not measured\" until the lab "
              "plays the item itself. Once the lab measures each item's remove-one capacity, the rows split into Core, Worth it and "
              "Marginal, as on the damage pages.", ""]
    if tank and not M:
        o += ["For a tank, the gains are to be measured as tank value (threat and damage taken), so the rows are not grouped yet.", ""]
    cols = "| Item | What it does | Gain (model) |" + (" Price |" if SHOW_PRICES else "") + " Per night |"
    sep = "|---|---|---|" + ("---|" if SHOW_PRICES else "") + "---|"

    def gain_cell(r):
        if role == "heal":
            if r["hp"]:
                return f"about {r['hp']:.0f} healing power"
            if r["id"] == 13511:
                return "not measured (maximum mana is no stat in the lab)"
            if r["id"] == 13444:
                return "not measured (the lab drinks it in every run)"
            return "not measured"
        if r.get("gem"):
            return "in every run (the model always uses your gems)"
        if r.get("group") == "Health":
            return "health (not in tank value)" if tank else "health (not in the damage model)"
        if r["gain"] is None:
            return "not measured yet"
        s = pct(r["gain"])
        return s if r["src"] == "today" else f"{s} (measured {r['src']})"

    def table(rs):
        t = [cols, sep]
        for r in rs:
            n = "conjured" if r.get("gem") else (r["n"] if r["n"] else "—")
            t.append(f"| {r['name']} | {r['does']} | {gain_cell(r)} |" + (f" {price_cell(r)} |" if SHOW_PRICES else "") + f" {n} |")
        return t

    stacked = [False]

    def where(rs, title="Where they come from"):
        w = [f"<details>", f"<summary>{title}</summary>", ""]
        for r in rs:
            w.append(f"- **{r['name']}**: {pg['how'][r['id']]}")
            if r["id"] == 13452 and pg["or_line"]:
                w.append("  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.")
            if r["id"] == 20750 and cls == "mage":
                w += scroll_lines(M, price)
            w += unfit_lines(pg, r)
            if r["f"] in ("mhWeaponImbueId", "ohWeaponImbueId") and not stacked[0]:
                other = "mhImbueId" if r["f"] == "mhWeaponImbueId" else "ohImbueId"
                if any(x["f"] == other for x in rows):
                    both = sum(any(x["f"] == a for x in rows) and any(x["f"] == b for x in rows)
                               for a, b in (("mhImbueId", "mhWeaponImbueId"), ("ohImbueId", "ohWeaponImbueId")))
                    w.append("  Forever lets a stone or oil and a poison, firestone or scroll sit on one weapon together (the official "
                             f"simulator models both), so {'each hand' if both == 2 else 'this hand'} carries both.")
                    stacked[0] = True
            if r["f"] == "conjuredId":
                w += rune_lines(M, r, price)
        w += ["", "</details>", ""]
        return w

    note = None
    if tank and M:
        note = ("Each gain is the tank value you lose without the item, all the others on: threat and damage taken, weighted evenly. "
                "The gains do not add up.")
    elif role == "dps" and M:
        note = "Each gain is what you lose without the item, all the others on. The gains do not add up."
    elif role == "dps":
        note = "Each gain is what you lose without the item, all the others on. The gains do not add up."
    if role == "dps" or (tank and M):
        for gname in ("Core", "Worth it", "Marginal", "Health"):
            rs = sorted([r for r in rows if r["group"] == gname], key=lambda r: -(r["gain"] or 0))
            if not rs:
                continue
            o += [f"### {gname}", ""] + table(rs) + [""]
            if note:
                o += [note, ""]
                note = None
            if gname == "Health" and tank:
                o += ["Tank value counts threat and damage taken, not health, so these read no gain in the model. Health is what carries "
                      "you through a spike the healers have not caught up with: keep them for the hard pulls.", ""]
            elif gname == "Health":
                o += ["The damage model does not count health, so these read about 0. They are in this page's set for survival; "
                      "they are optional.", ""]
            if gname == "Core" and tank and M:
                o += stoneshield_line(M, rows)
            o += where(rs)
        rest = [r for r in rows if r["group"] is None]
        if rest:
            o += ["### Not measured yet", ""] + table(rest) + [""] + where(rest)
    else:
        rs = sorted(rows, key=lambda r: -(r["hp"] or 0))
        o += ["### The set (to be grouped)", ""] + table(rs) + [""]
        if role == "heal":
            o += ["The stats' values are measured with the whole set on, so the gains do not add up.", ""]
        o += where(rs)
    o += ["### Shopping list for one raid night", ""]
    grouped = role == "dps" or (tank and M)
    main_g = ("Core", "Worth it", "Health") if tank else ("Core", "Worth it")
    opt_g = ("Marginal",) if tank else ("Marginal", "Health")
    by_gain = sorted(rows, key=lambda r: -(r["gain"] or 0))
    if grouped:
        main = [r for g in main_g + (None,) for r in by_gain if r["group"] == g]
        opt = [r for g in opt_g for r in by_gain if r["group"] == g]
    else:
        main, opt = sorted(rows, key=lambda r: -(r["hp"] or 0)), []

    def shop(rs, seen):
        out = []
        for r in rs:
            if r["id"] in seen:
                continue
            n = sum(x["n"] or 0 for x in rows if x["id"] == r["id"])
            seen.add(r["id"])
            nm_ = r["base"]
            if r.get("gem"):
                out.append("- [ ] Mana Ruby, conjured before the raid")
            elif r["free"]:
                out.append(f"- [ ] {nm_} ({pg['how'][r['id']].rstrip('.').lower()})")
            elif r["bop"] and r["price"] is None and r["id"] != 12662:
                out.append(f"- [ ] {n} × {nm_} (turn-in)")
            else:
                out.append(f"- [ ] {n} × {nm_}" if n else f"- [ ] {nm_}")
        return out

    seen = set()
    o += shop(main, seen)
    if tank and M and any(kk.startswith("Greater Stoneshield Potion for") for kk in M["rows"]):
        o.append("- [ ] Greater Stoneshield Potion for hard-hitting bosses (shares the potion cooldown)")
    o.append("")
    if opt:
        o += ["Optional (marginal or about 0 in the model):", ""] + shop(opt, seen) + [""]
    nm = NOT_MODEL_ALL + (NOT_MODEL_TANK if tank else NOT_MODEL_HEAL if role == "heal" else NOT_MODEL_DPS) + REAGENTS.get(cls, [])
    o += ["<details>", "<summary>Not in the model: raiders carry these too</summary>", "",
          "| Item | When you use it |" + (" Price |" if SHOW_PRICES else ""), "|---|---|" + ("---|" if SHOW_PRICES else "")]
    for nme, i, when, word in nm:
        med = price(i)[0] if i else None
        o.append(f"| {nme} | {when} |" + (f" {gold(med) if med else (word or 'not listed (72 h)')} |" if SHOW_PRICES else ""))
    o += ["", "Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which "
          "protection potions they call for.", "", NATURAL_FLASKS, "", "</details>", ""]
    o += chosen(pg, M, to, rows)
    return o


def unfit_lines(pg, r):
    """A candidate that needs a weapon the page's set does not hold: a line with the condition, not a row (the Delegator, 2026-12-11)."""
    if r["f"] not in WEAPON or r["id"] not in (12404, 12643, 3824):
        return []
    f = HERE / "cons-cand" / f"{pg['cls']}-{SM.slug(pg['spec'].replace(' (tank)', ''))}-unfit.json"
    if not f.exists():
        return []
    out = []
    for u in json.loads(f.read_text(encoding="utf-8")):
        if u.get("own") or u.get("field") != r["f"]:
            continue
        kind = "a blade (sword, axe, dagger or polearm)" if u["item"] == 12404 else "a blunt weapon (mace or staff)"
        out.append(f"  {name(u['item'])} instead, if your {WEAPON[r['f']]} weapon is {kind}: it does not fit this set's "
                   f"{u['why'].replace('does not fit ', '')}. Not raced.")
    return out


SCROLLS = {"Greater Flame": 277500, "Greater Frost": 277501, "Precision": 277502}


def scroll_lines(M, price):
    """The mage imbue scrolls: staves only, beside Wizard Oil (cons_queue_1211.py races each; the page's set or the official Fire preset's
    staff in it)."""
    if not M:
        return []
    best = None
    for kk, v in M["rows"].items():
        for nm, sid in SCROLLS.items():
            if v["kind"] == "candidate" and f"Scroll of Imbue {nm}" in kk or kk == "staff + Greater Flame scroll + Wizard Oil" and nm == "Greater Flame":
                g = sum(v["gain"].values()) / len(v["gain"])
                lo = min(v["gain"].values())
                if best is None or g > best[2]:
                    best = (nm, sid, g, lo, kk.startswith("staff"))
    if not best:
        return []
    nm, sid, g, lo, swap = best
    med = price(sid)[0]
    if SHOW_PRICES:
        cost = f"; about {money(med)} on the auction house." if med else "; not listed on the auction house in the last 72 hours."
    else:
        # the scrolls' source (Wowhead Forever, read 2026-12-11: item 277500 is contained in Bundle of Scrolls 277651, made by the mage
        # spell Study 1302508 from a Light Feather 17056; the Delegator's wording, 2026-12-12)
        cost = ("; mages make them (Study, from a Light Feather; they come out of a Bundle of Scrolls), or on the auction house."
                if med else "; mages make them (Study, from a Light Feather; they come out of a Bundle of Scrolls).")
    if swap:
        verdict = ("a tie with the page's set" if abs(g) < 0.005 else "behind the page's set" if g < 0 else "ahead of the page's set")
        return [f"  Scroll of Imbue {nm} works on a staff only; with a staff it goes beside Wizard Oil, never in its place "
                f"({pct(g)} in the model with the Elemental Mage Staff (Spellblasting) in place of this set's weapons: {verdict}){cost}"]
    if lo >= 0.002:
        return [f"  Scroll of Imbue {nm} goes on your staff beside Wizard Oil: {pct(g)} in the model; it is not in the set above yet{cost}"]
    return [f"  Scroll of Imbue {nm} goes on a staff beside Wizard Oil: {pct(g)} in the model, too little to count{cost}"]


RACED_LABEL = {"Mana Ruby for the Demonic Rune": "the Demonic Rune taken away, your gems kept (the model uses a mage's gems in every run)",
               "Dark Rune for the Demonic Rune": "Dark Rune for the Demonic Rune"}


def rune_lines(M, r, price):
    """The fold under the conjured row. A mage: the runes in the gem's place, about 0 (they share its cooldown, category 1153 in the
    client's item data; the Delegator's wording, 2026-12-11). Everyone else keeps the Demonic Rune, with Dark Rune named as the one you can
    buy (the same cooldown)."""
    if r.get("gem"):
        return ["  Demonic Rune or Dark Rune in its place: about 0 in the model; they share its cooldown, so buying or farming runes gains a "
                "mage nothing."]
    if r["id"] != 12662:
        return []
    med = price(20520)[0]
    cost = (f" (about {money(med)} on the auction house)" if med else "") if SHOW_PRICES else (" on the auction house" if med else "")
    return [f"  Dark Rune is the one you can buy{cost}: it does the same and shares the Demonic Rune's cooldown, so carry one of them."]


def chosen(pg, M, to, rows):
    o = ["<details>", "<summary>How this was chosen</summary>", ""]
    if pg["role"] == "dps":
        o.append("- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, "
                 "two seeds, in the consumable pass of 2026-11-29/30.")
        if M:
            o.append(f"- **The gains.** Measured {M['date']}: this page's build in its True Pre-BiS set, the page setting (full raid, "
                     f"180 s fights), {M['fights']:,} fights on seeds 1 and 2, each item taken away in turn.")
            cands = [(kk, v) for kk, v in M["rows"].items() if v["kind"] == "candidate"]
            if cands:
                o.append("- **Raced against the set, not in it:**")
                for kk, v in cands:
                    gg = list(v["gain"].values())
                    lab = RACED_LABEL.get(kk, kk) if pg["cls"] == "mage" else kk
                    o.append(f"  - {lab}: " + " / ".join(pct(x) for x in gg) + " (seeds 1 / 2)")
        elif pg["nov"]:
            o.append("- **The gains.** Remove-one figures of 2026-11-24 (3,000 fights, seed 1), in the gear set of that date. Today's "
                     "measurement in this page's set follows.")
    elif pg["role"] == "tank":
        o.append("- **What was raced.** Each item was raced for its spot on tank value (threat and damage taken) in the consumable pass of "
                 "2026-11-29/30. A change that gives up a survival stat for threat is a pair, and the page keeps the survival item.")
        if M:
            o.append(f"- **The gains.** Measured {M['date']}: this page's build in its True Pre-BiS tank set, the page setting (full raid, "
                     f"180 s fights, in front of the boss), {M['fights']:,} fights on seeds 1 and 2, each item taken away in turn. Tank "
                     "value weighs threat per second and damage taken per second evenly (the raid-tank profile).")
            cands = [(kk, v) for kk, v in M["rows"].items() if v["kind"] == "candidate"]
            if cands:
                o.append("- **Raced against the set, not in it:**")
                for kk, v in cands:
                    o.append(f"  - {kk}: " + " / ".join(pct(x) for x in v["gain"].values()) + " (seeds 1 / 2)")
    else:
        o.append("- **How healers are measured.** Healers are not in the community's simulator. Our healer lab keeps a five-player "
                 "group alive for five minutes, and a build's capacity is the damage it can heal through.")
    ids = {r["id"] for r in rows}
    zg = ([n for n, ok in (("Brilliant Wizard Oil", 20750 in ids or 20749 in ids), ("Brilliant Mana Oil", bool(ids & {20747, 20748}) or pg["role"] == "heal"),
                           ("Mageblood Elixir", 250341 in ids)) if ok])
    o.append("- **What was left out, and why.**")
    if zg:
        o.append(f"  - {' and '.join([', '.join(zg[:-1]), zg[-1]] if len(zg) > 1 else zg)} "
                 f"need{'s' if len(zg) == 1 else ''} the Zandalar Tribe, which Forever does not have yet.")
    o.append("  - Explosives are an engineer's item, and never part of a page number.")
    hot = [r["name"] for r in rows if r["id"] in HOTFIX_1H]
    o.append("- **Durations.** From the simulator's spell data for Forever."
             + (f" {', '.join(hot)}: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted "
                "30 minutes; Wowhead's tooltip not yet updated)." if hot else ""))
    per_h = [f"{60 / duration_min(r['id']):g} {r['name']}" for r in rows
             if duration_min(r["id"]) and r["f"] not in ("potId", "conjuredId") and not r["free"]]
    pulls = [r["name"] for r in rows if r["f"] in ("potId", "conjuredId")]
    o += ["- **Your own raid night.**", f"  - Per hour of raiding: {', '.join(per_h)}."]
    if pulls:
        o.append(f"  - Per boss pull: 1 each of {', '.join(pulls)}." if len(pulls) > 1 else f"  - Per boss pull: 1 {pulls[0]}.")
    lost = [r["name"] for r in rows if duration_min(r["id"]) and r["f"] not in ("potId", "conjuredId") and not r["free"]
            and not kept_on_death(r["f"])]
    if lost:
        o.append(f"  - Per death, to put back: 1 each of {', '.join(lost)}." if len(lost) > 1 else f"  - Per death, to put back: 1 {lost[0]}.")
    kinds = {weapon_kind(r["name"]) for r in rows if r["f"] in WEAPON_FIELDS}
    checked = [k for k in ("oil", "stone") if k in kinds and (k == "oil" or STONE_CHECKED)]
    same = ["stone"] if "stone" in kinds and not STONE_CHECKED else []   # (the Delegator, 2026-12-14: as proposed)
    unchecked = sorted(kinds - set(checked) - set(same))
    names = {"oil": "weapon oil", "stone": "sharpening stone or weightstone", "poison": "poison", "other": "weapon coating"}
    weapon = ""
    if checked:
        weapon += f" A {' or '.join(names[k] for k in checked)} stays on the weapon through a death (checked in game)."
    if same:
        weapon += (" A sharpening stone or weightstone is counted as kept through a death (the same item enchant as an oil; not checked "
                   "in game).")
    if unchecked:
        weapon += (f" A {' or '.join(names[k] for k in unchecked)} is counted as kept through death (Classic's rule; not checked in "
                   "Forever). If yours is gone after a death, add one per death.")
    o.append("  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay)."
             + weapon)
    o += ["", "</details>", ""]
    return o


if __name__ == "__main__":
    main()
