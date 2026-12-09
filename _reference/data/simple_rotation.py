"""Plain-language rotations for the player pages (2026-09-29, user request: "simple to understand as just the class, no racials or
item usage, noob friendly").

The simulator's rotation (its APL, translated by render_sim_presets.py into lines such as "If time left on Corruption <= cast time of
Corruption: cast Corruption") is exact but hard to read. `simplify(cls, lines)` turns the lines a build actually casts into a short
list a new player can follow:

- only the class's own spells and talents stay (the beta spellbook and the talent trees): potions, runes, mana gems, engineering
  explosives, trinkets, racials and "use every other cooldown" go;
- conditions become plain words: keep a damage-over-time spell or a buff up, use a proc when it lights up, below 20% health, with
  enough mana or rage, at N combo points or stacks (rounded the way the condition works: "4.218 or more stacks" is 5), while another
  spell is on cooldown, until the last seconds of the fight; swing-timer and cooldown-timing conditions are dropped;
- a spell appears again further down only when its earlier lines were conditional (Pyroblast at 3 stacks below Pyroblast with 2 stacks
  about to run out; Devouring Plague alone below Inner Focus + Devouring Plague) and the later line is not a stricter copy;
- lines cast only in the last seconds of a fight (Searing Pain, Shadowburn, the Frost mage's Fire Blast) go to `late`, seal twisting
  and other advanced tricks to `extras`; the list stops at LIMIT lines.

2026-10-09 (the rotation-guide review of every class): decimal thresholds, mana, rage, energy, combo-point ceilings, fight-time windows
(Death Wish "in the last 45 seconds", not at the pull), Maelstrom Weapon's 4.218 stacks (5), Mongoose Bite after *you* dodge, Cold
Blood before the finisher (it spends no combo points), seal twisting, the filler only for a spell without a cooldown.

The exact list stays on the research pages (research/raid/rotation.md). Nothing here changes a simulation.
"""
import functools
import json
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
LIMIT = 8
FIGHT = 180   # raidsim/run.py FIGHT: every page number is a 3-minute fight (a window that opens later than this never happens)


@functools.lru_cache(maxsize=None)
def class_spells(cls):
    """Every spell of the class's beta spellbook and every talent name: what a player of the class presses."""
    names = set()
    book = json.load(open(HERE / "forever-spells" / f"{cls}.json", encoding="utf-8"))
    for tab in book["tabs"]:
        names.update(sp["name"] for sp in tab["spells"])
    for tr in json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8"))["trees"]:
        names.update(t["name"] for t in tr["talents"])
    return names


@functools.lru_cache(maxsize=None)
def talent_names(cls):
    return {t["name"] for tr in json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8"))["trees"] for t in tr["talents"]}


# buffs a player keeps on themselves (the rest of the "keep up" spells are debuffs on the target)
SELF = ("Seal of ", " Aura", " Shout", " Form", " Stance", "Shadowform", "Slice and Dice", "Inner Fire", "Demon Armor", "Demon Skin", "Mage Armor",
        "Ice Armor", "Frost Armor", "Molten Armor", "Lightning Shield", "Water Shield", "Aspect of", "Blessing of", "Righteous Fury",
        "Bone Shield", "Trueshot", "Moonkin", "Omen", "Nature's Grasp", "Thorns", "Mark of the Wild", "Arcane Intellect", "Power Word: Fortitude",
        # weapon imbues are kept on the weapon, not pressed as a filler (2026-11-08 full page read S3: "Rockbiter Weapon is your filler")
        "Rockbiter Weapon", "Flametongue Weapon", "Frostbrand Weapon", "Windfury Weapon")
# emergency buttons on long cooldowns: never a step of "press the first one that is ready" (2026-11-08 full page read S5: the Protection
# paladin's list had Lay on Hands as step 5); the Advanced list says when
EMERGENCY = {"Lay on Hands": "when you are about to die: a full heal on a long cooldown that empties your mana",
             "Divine Shield": "when you are about to die: a few seconds of immunity on a long cooldown",
             "Shield Wall": "when a hit could kill you: much less damage taken for a few seconds, on a long cooldown",
             "Last Stand": "when your health drops low: extra health for a few seconds, on a long cooldown",
             "Ice Block": "when you are about to die: a few seconds of immunity on a long cooldown",
             "Blessing of Protection": "on someone about to die to physical hits"}
# race-only spells in the priest's spellbook: the pages are race-neutral. Forever gives each race two (priest/README.md, "Racial priest
# spells"); 2026-10-15 page audit B12: the Forever-only ones were missing, and the Smite page listed the Undead's Dark Sacrifice
RACIAL = {"Desperate Prayer", "Touch of Weakness", "Hex of Weakness", "Elune's Grace", "Starshards", "Feedback", "Shadowguard",
          "Divine Grace", "Chastise", "Confounding Flash", "Contingency Plan", "Dark Sacrifice"}


@functools.lru_cache(maxsize=None)
def other_class_spells(cls):
    """Spells of every other class (a condition on one of them, a rogue's Expose Armor for a warrior, is fine tuning)."""
    others = set()
    for f in (HERE / "forever-spells").glob("*.json"):
        if f.stem != cls:
            others |= class_spells(f.stem)
    return others - class_spells(cls)


def is_self(spell):
    return any(k in spell for k in SELF)


@functools.lru_cache(maxsize=None)
def cooldowns(cls):
    """{spell: True when any rank of it has a cooldown} from the beta spellbook."""
    out = {}
    for tab in json.load(open(HERE / "forever-spells" / f"{cls}.json", encoding="utf-8"))["tabs"]:
        for sp in tab["spells"]:
            out[sp["name"]] = out.get(sp["name"], False) or any((r.get("cooldown") or "").strip() for r in sp.get("ranks", []))
    return out


@functools.lru_cache(maxsize=None)
def cooldown_seconds(cls):
    """{spell: its longest cooldown in seconds} from the beta spellbook ("3 min cooldown" -> 180)."""
    out = {}
    for tab in json.load(open(HERE / "forever-spells" / f"{cls}.json", encoding="utf-8"))["tabs"]:
        for sp in tab["spells"]:
            for r in sp.get("ranks", []):
                m = re.match(r"([\d.]+) (sec|min|hr)", (r.get("cooldown") or "").strip())
                if m:
                    s = float(m.group(1)) * {"sec": 1, "min": 60, "hr": 3600}[m.group(2)]
                    out[sp["name"]] = max(out.get(sp["name"], 0), s)
    return out


def _n(x):
    """A number as the page shows it: 7.5 -> "7.5", 3.0 -> "3"."""
    return f"{float(x):g}"


def _sec(x):
    """Seconds as the page shows them: one decimal (Fury's Hamstring gate, 1.125 -> "1.1"; 2026-11-20, the audit session)."""
    return f"{round(float(x), 1):g}"


def _count(op, x):
    """The whole count (stacks, combo points) a comparison needs: "≥ 4.218" is 5 or more, "> 2" is 3 or more, "≤ 3.5" is 3 or fewer."""
    x = float(x)
    if op == "≥":
        return math.ceil(x - 1e-9)
    if op == ">":
        return math.floor(x + 1e-9) + 1
    if op == "≤":
        return math.floor(x + 1e-9)
    if op == "<":
        return math.ceil(x - 1e-9) - 1
    return round(x)


def _unwrap(c):
    c = c.strip()
    while c.startswith("(") and c.endswith(")") and c.count("(") == c.count(")"):
        c = c[1:-1].strip()
    return c


EITHER = "⁘"   # marks an either-or group's text (the word "or" alone cannot: "4 or more combo points")
DROP = re.compile(r"time to the next auto attack|time until .* is ready (?:<|≤|≥|=)|number of targets = 1|number of targets (?:<|≤)|can be cast|"
                  r"the global cooldown|is known|current cost|excess cat energy|^false$|^true$|mana \+|internal cooldown|energy (?:<|≤)")


TECH_NAMED = re.compile(r"guard|realism|range\b|delay|^has |^use |assigned|eureka|racial", re.I)
# racial buffs (2026-11-21, the audit session's A4: the Wrack page's Siphon Life read "when Blood Fury is not active", an orc racial; the
# pages assume no racials): a condition on one never holds when it asks for the buff, and always holds when it asks for its absence
RACIAL_AURAS = {"Blood Fury", "Berserking", "Stoneform", "Will of the Forsaken", "Shadowmeld", "Perception", "Escape Artist",
                "War Stomp", "Cannibalize", "Arcane Torrent", "Mana Tap", "Gift of the Naaru", "Every Man for Himself"}


def _clause(c, spell, ok):
    """One condition clause -> (kind, plain text) or None to drop it. Kinds: keep, stack, when, until."""
    c = _unwrap(c)
    ors = _split_top(c, " or ")
    if len(ors) > 1:   # an either-or group: every part a player can see, joined with "or"
        raw = [_clause(p, spell, ok) for p in ors]
        if any(g and g[0] == "true" for g in raw):   # a part that always holds: so does the group
            return ("true", None)
        raw = [g for g in raw if not (g and g[0] == "false")]   # a part that never holds drops out
        if not raw:
            return ("false", None)
        # 2026-11-21 (the audit session's A2): a part the page cannot word is not dropped from an either-or, since the rest alone is a
        # stricter rule than the rotation's (Frostfire's Scorch had read "fewer than 4 stacks", where the rule only blocks a second
        # Scorch while one is being cast): the line says its timing is in the guide
        hidden = [g for g in raw if g is None or g[0] == "drop"]
        if hidden and len(hidden) == len(raw):   # nothing of it can be worded (a swing-timing guard): fine tuning, left out
            return None
        if hidden:
            return ("named", "")
        got = raw
        whens = list(dict.fromkeys(v for k, v in got if k == "when"))
        if len(whens) > 1:
            return ("when", EITHER + " or ".join(w.replace(EITHER, "") for w in whens))   # marked: _parse says "either" beside other conditions
        if whens:
            return ("when", whens[0])
        return next((g for g in got if g[0] in ("keep", "stack", "named")), None)
    if len(_cond_parts(c)) > 1:   # a group inside an either-or part: all of it or nothing
        got = [_clause(p, spell, ok) for p in _cond_parts(c)]
        if any(g and g[0] == "false" for g in got):
            return ("false", None)
        got = [g for g in got if not (g and g[0] == "true")]
        if not got:
            return ("true", None)
        if got and all(g and g[0] == "when" for g in got):
            return ("when", " and ".join(g[1] for g in got))
        if any(g and g[0] == "named" for g in got):
            return ("named", "")
        return None
    # "Cold Snap while Cone of Cold is at least 7 seconds from ready" (2026-11-20: the official simulator's Frost list; the page read a bare
    # "Cold Snap", since DROP takes every "time until ... is ready ≥" clause)
    m = re.match(r"time until (.+?) is ready ≥ ([\d.]+)s?$", c)
    if m and float(m.group(2)) >= 1:
        return ("when", f"**{m.group(1)}** is at least {_sec(m.group(2))} second{"s" if _sec(m.group(2)) != "1" else ""} from ready")
    m = re.fullmatch(r"(not )?(.+?) is (?:up|on the target|active)", c)
    if m and m.group(2) in RACIAL_AURAS:
        return ("true", None) if m.group(1) else ("false", None)
    # an aura the page cannot name (an item's or an enchant's buff: the Demonology list's Shadow Bolt on Revelation, spell 1323392): the line
    # needs gear the page does not assume, so it never fires there (2026-11-21, the audit session's A5)
    m = re.fullmatch(r"(not )?spell \d+ is (?:up|on the target)", c)
    if m:   # an aura no data names: a line that needs it is left out; its absence is not worded
        return None if m.group(1) else ("false", None)
    m = re.fullmatch(r"(not )?(.+?) is (?:up|on the target)", c)
    if m and m.group(2) in GEAR_MISSING:   # a buff of gear the page's set does not have (Revelation, a weapon enchant)
        return ("true", None) if m.group(1) else ("false", None)
    if DROP.search(c):
        return ("drop", None)
    m = re.fullmatch(r"(not )?“(.+?)”", c.strip())   # a named condition of the official simulator's rotations (2026-11-11:
    if m and CONST_NAMED.get(m.group(2)) is not None:              # a switch: always or never
        v = CONST_NAMED[m.group(2)] != bool(m.group(1))
        return ("true", None) if v else ("false", None)
    if m:                                                        # Feral's "Rip due", "Midfight Bite is worthwhile")
        if TECH_NAMED.search(m.group(2)):   # a timing guard or a setting (Retribution's "WF guard", "Judge realism protection";
            return None                     # a rogue's "Use Ambush Opener"): dropped like the swing timers it stands for
        return ("named", m.group(2))
    m = re.match(r"time until (.+?) is ready > 0s?$", c)
    if m and m.group(1) in LACKING:
        return ("true", None)
    if m:
        return ("when", f"{m.group(1)} is on cooldown")
    m = re.fullmatch(r"(not )?(.+?) is ready", c)   # (2026-11-21, B10: Subtlety's Preparation, once Vanish is on cooldown)
    if m and m.group(2) != spell and m.group(2) in LACKING:
        return ("true", None) if m.group(1) else ("false", None)
    if m and m.group(2) != spell:
        return ("when", f"{m.group(2)} is on cooldown" if m.group(1) else f"{m.group(2)} is ready")
    m = re.fullmatch(r"(not )?(.+?) is being cast", c)
    if m:
        return ("when", f"you are not already casting {m.group(2)}" if m.group(1) else f"you are casting {m.group(2)}")
    m = re.fullmatch(r"ticks of (.+?) channeled (≥|>) ([\d.]+)", c)
    if m:
        n = _count(m.group(2), m.group(3))
        return ("when", f"{n} tick{'s' if n != 1 else ''} of it have landed")
    # "Whirlwind while Bloodthirst is more than 1.5 seconds away" (2026-11-09: the Fury page listed Whirlwind above Bloodthirst with no
    # condition, since this clause fell through and was dropped)
    m = re.match(r"time until (.+?) is ready > ([\d.]+)s?$", c)
    if m:
        return ("when", f"**{m.group(1)}** is more than {_sec(m.group(2))} second{"s" if _sec(m.group(2)) != "1" else ""} from ready")
    m = re.match(r"time left in the fight (≥|>) ([\d.]+)s?$", c)
    if m:
        return ("until", float(m.group(2))) if float(m.group(2)) >= 10 else None
    if re.fullmatch(r"time left in the fight (?:>|≥) “.+?”", c):   # a named fight-time threshold (2026-11-20: the official Destruction
        return ("named", c.split("“", 1)[1].rstrip("”"))             # list's Bane of Doom while its "Doom tick" can still land)
    if c.startswith("time left in the fight"):
        return None
    m = re.match(r"mana ≥ \(time left in the fight × [\d.]+\)$", c)
    if m:
        return ("when", "you have mana to spare for the rest of the fight")
    m = re.match(r"mana % (≥|>) ([\d.]+)%$", c)
    if m:
        return ("when", f"you have at least {_n(m.group(2))}% mana")
    m = re.match(r"mana % (?:≤|<) ([\d.]+)%$", c)
    if m:
        return ("when", f"your mana is below {_n(m.group(1))}%")
    if c.startswith("mana"):
        return None
    m = re.match(r"energy (≥|>) ([\d.]+)$", c)
    if m:
        return ("when", f"you have {_count(m.group(1), m.group(2))}+ energy")
    if c.startswith("energy"):
        return None
    m = re.match(r"number of targets (≥|>) ([\d.]+)$", c)
    if m:
        return ("when", f"there are {_count(m.group(1), m.group(2))} or more targets")
    m = re.match(r"time left on (.+?) (≤|<) ([\d.]+)s?$", c)
    if m:
        if m.group(1) == spell:
            return ("keep", spell)
        return ("when", f"{m.group(1)} has under {_n(m.group(3))} seconds left")
    m = re.fullmatch(r"not (.+?) is on the target", c)
    if m and m.group(1) != spell:
        return ("when", f"{m.group(1)} is not on the target")
    m = re.match(r"(?:time left on (.+?) (?:≤|<) .+|not (.+?) is on the target|(.+?) should be refreshed)$", c)
    if m:
        x = next(g for g in m.groups() if g)
        return ("keep", x) if x == spell else None
    m = re.match(r"(.+?) is on the target$", c)
    if m and m.group(1) != spell:
        return ("when", f"{m.group(1)} is on the target")
    if re.match(r"time left on the totem ≤ .+", c):
        return ("keep", spell)
    m = re.match(r"(not )?(.+?) is up$", c)
    if m:
        if m.group(2) == spell:
            return ("keepself", spell) if m.group(1) else None   # "is up" is your own aura (render_sim_presets: a target's reads "on the target")
        if m.group(2) not in ok and m.group(2) in other_class_spells(CUR[0]):   # another class's buff (a rogue's Expose Armor for a warrior)
            return None
        return ("when", f"{m.group(2)} is {'not ' if m.group(1) else ''}active")
    m = re.match(r"stacks of (.+?)( on the target| on you)? (≥|>|=|<|≤) ([\d.]+)$", c)
    if m:   # whose stacks: the target's (Scorch's Fire Vulnerability) or yours (Fingers of Frost; 2026-11-21, the audit session's A3)
        name, where, op, x = m.groups()
        who = "you have" if where == " on you" else "the target has"
        if op in ("<", "≤"):
            n = math.ceil(float(x) - 1e-9) if op == "<" else math.floor(float(x) + 1e-9) + 1   # "fewer than n"
            if name == spell:
                return ("stack", f"{n - 1}")
            return ("when", f"{who} fewer than {n} stacks of {name}")
        n = _count(op, x)
        if op == "=":
            return ("when", f"{who} exactly {n} stack{'s' if n != 1 else ''} of {name}")
        return ("when", f"{who} {n} or more stacks of {name}")
    m = re.match(r"execute phase \(E(\d+)\)$", c)
    if m:
        return ("when", f"the target is below {m.group(1)}% health")
    m = re.match(r"health % (?:≤|<) ([\d.]+)%$", c)
    if m:
        return ("when", f"your health is below {_n(m.group(1))}%")
    m = re.match(r"rage (≥|>) ([\d.]+)$", c)
    if m:
        return ("when", f"you have {_count(m.group(1), m.group(2))}+ rage")
    m = re.match(r"rage (<|≤) ([\d.]+)$", c)
    if m:
        n = math.ceil(float(m.group(2)) - 1e-9) if m.group(1) == "<" else math.floor(float(m.group(2)) + 1e-9) + 1
        return ("when", f"you have less than {n} rage")
    m = re.match(r"combo points (≥|>|=|≤|<) ([\d.]+)$", c)
    if m:
        n = _count(m.group(1), m.group(2))
        if m.group(1) in ("≥", ">"):
            return ("when", f"you have {n} combo points" if n >= 5 else f"you have {n} or more combo points")
        if m.group(1) == "=":
            return ("when", f"you have exactly {n} combo points")
        return ("when", f"you have {n} or fewer combo points")
    return None   # anything else is fine tuning a new player can skip


_JOINED = []


def _joined_names():
    """Every spell and talent name of any class that contains ' and ' or ' or ' (Slice and Dice): split conditions keep them whole."""
    if not _JOINED:
        names = set()
        for f in (HERE / "forever-spells").glob("*.json"):
            for tab in json.load(open(f, encoding="utf-8"))["tabs"]:
                names.update(sp["name"] for sp in tab["spells"])
        for f in (HERE / "forever-talents").glob("*.json"):
            for tr in json.load(open(f, encoding="utf-8")).get("trees", []):
                names.update(t["name"] for t in tr.get("talents", []))
        _JOINED.extend(sorted((n for n in names if " and " in n or " or " in n), key=len, reverse=True) or [""])
    return [n for n in _JOINED if n]


def _protect(c):
    for n in _joined_names():
        c = c.replace(n, n.replace(" and ", " ∧ ").replace(" or ", " ∨ "))
    return c


def _restore(c):
    return c.replace(" ∧ ", " and ").replace(" ∨ ", " or ")


def _split_top(cond, sep):
    """Split a condition on its top-level `sep` (" and " / " or "); names that contain it (Slice and Dice) stay whole."""
    parts, depth, cur = [], 0, ""
    for tok in re.split(r"(\(|\)|" + re.escape(sep) + ")", _protect(cond)):
        if tok == "(":
            depth += 1
        elif tok == ")":
            depth -= 1
        if tok == sep and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += tok
    parts.append(cur)
    return [_restore(p) for p in parts if p.strip()]


def _cond_parts(cond):
    """Split a condition on its top-level ' and ' (names that contain ' and ', such as Slice and Dice, stay whole)."""
    return _split_top(cond, " and ")


# the condition ends at the FIRST ": " before an action (2026-12-09, the Delegator's page read A2: greedy, it ran on through a named
# sequence's own colon, "sequence 'HHA': cast Summon Hawk; ...", and the Beast Mastery list lost its hawks and Arcane Shot)
LINE = re.compile(r"^(?:[Ii]f (.+?): )?((?:cast|channel|keep|use|strict sequence|sequence)\b.*)$", re.I)


# abilities that only light up after something happens: said so when the rotation line has no condition of its own
REACTIVE = {"Mongoose Bite": "when it lights up (Expose Prey on your marked target; a dodge of yours too)",   # Forever: after you dodge,
            # or for 10 sec when Expose Prey procs off your Hunter's Mark (2026-11-20: a raid page read "after you dodge", which a hunter
            # beside the tank almost never does)
            "Overpower": "when it lights up (after the target dodges)",
            "Riposte": "after you parry", "Counterattack": "after you parry", "Revenge": "after you block, dodge or parry",
            "Victory Rush": "after a kill", "Hammer of Wrath": "when the target is below 20% health", "Shadow Word: Death": "",
            "Execute": "when the target is below 20% health"}
# one-shot boosts whose condition times them for the ability after them (Cold Blood's "4 or more combo points" means: right before the
# finisher), said in those words alone so the line does not read as if the boost spent combo points (2026-10-09, user report)
PREP = {"Cold Blood": "right before your finisher", "Inner Focus": "right before your next big spell",
        "Presence of Mind": "right before a long cast", "Nature's Swiftness": "right before a long cast",
        "Elemental Mastery": "right before your next big spell", "Divine Favor": "right before your next big heal"}
KEEP_UP = {"Summon Hawk", "Ghostly Strike"}   # kept up on you (or as your pet), not on the target
# spells whose stacks are a buff on you (2026-11-09 audit M17: "Arcane Blast: keep it on the target" read like a debuff; Forever's Arcane
# Blast gives you spell damage from Intellect, stacking to 4)
SELF_STACK = {"Arcane Blast": "keep its buff stacked on you"}
MANA_TOOLS = {"Evocation", "Life Tap", "Innervate", "Mana Tide Totem", "Dark Pact", "Shadowfiend", "Aspect of the Viper", "Dark Sacrifice"}
CUR = [None]   # the class being parsed (for _clause's other-class test)
# the rotation's named conditions that are constants, {name: True/False} (render_modes sets it for each page from the rotation file;
# 2026-11-21: Subtlety's "Use Backstab" line, a switch the rotation keeps off, had read as a line of the list)
CONST_NAMED = {}
# buffs of gear (an enchant, an item) that the page's gear set does not have: a line that needs one never fires there (render_modes sets
# it per page; 2026-11-21, A5: the Demonology list's Shadow Bolt on Revelation, an enchant the simulated weapon lacks)
GEAR_MISSING = set()
# the class's talent abilities the page's build does not take (render_modes sets it per page; 2026-12-09, the Delegator's page read A6:
# Subtlety's Preparation read "when ... Cold Blood is on cooldown and Blade Flurry is on cooldown", talents neither build has: a spell
# the build lacks is never ready, so a "not ready" clause on it always holds and is not worded)
LACKING = set()
FLOOR = [None]   # (spell, seconds) when the line just parsed is an always-ready spell cast while more than that many seconds are left


def _swing_guard(p):
    """A realism guard on the swing timer ("autoTimeSinceLast ≥ 0.1s", "time to the next auto attack ≥ 0.1s"; 0.25 s or less): it keeps a
    cast off the instant of a swing and tells a player nothing (2026-11-22, the audit session: the paladin tank's top Holy Strike line, cast
    while Judgement cools down, had been read as swing-timed and dropped for the plain Holy Strike line further down)."""
    m = re.fullmatch(r"(?:autoTimeSinceLast|time to the next auto attack) (?:≥|>) ([\d.]+)s?", _unwrap(p).strip())
    return bool(m) and float(m.group(1)) <= 0.25


def _own_refresh(cond, sp):
    """True when every swing-timer part of a seal's condition is the seal's own renewal before the next swing ("time left on Seal of Fury
    < time to the next auto attack"): a seal kept up, not seal twisting (2026-11-22, the audit session: the paladin tank's Seal of Fury had
    gone to the Advanced list, and "Keep up all fight" named no seal)."""
    parts = [_unwrap(p).strip() for p in _cond_parts(cond or "")]
    sw = [p for p in parts if "time to the next auto attack" in p and not _swing_guard(p)]
    return bool(sw) and all(re.fullmatch(r"time left on " + re.escape(sp) + r" < time to the next auto attack", p) for p in sw)


def _window(cond):
    """A cooldown cast only at the pull or near the end: "(time left in the fight ≤ A or time left in the fight ≥ B)" -> plain words."""
    m = re.fullmatch(r"\(?time left in the fight ≤ ([\d.]+)s? or time left in the fight ≥ ([\d.]+)s?\)?", _unwrap(cond or ""))
    if not m:
        return None
    a, b = float(m.group(1)), float(m.group(2))
    if b >= FIGHT:   # the opening window never happens in a 3-minute fight: it is saved for the end
        return f"save it for the last {_n(a)} seconds of the fight"
    return f"at the pull, and again in the last {_n(a)} seconds of the fight"


def _parse(cls, t):
    """A translated line -> (spells, plain line, is_swing_timed) or None when nothing of it stays."""
    ok = class_spells(cls)
    CUR[0] = cls
    m = LINE.match(t.strip())
    if not m:
        return None
    cond, act = m.group(1), m.group(2)
    swing = bool(cond and any("time to the next auto attack" in p for p in _cond_parts(cond) if not _swing_guard(p)))
    if "every other cooldown" in act:
        return None
    if act.lower().startswith(("strict sequence", "sequence")):
        sp = [re.sub(r" \(rank \d+\)$", "", x.strip()) for x in re.findall(r"cast ([^;]+)", act)]
        sp = [x for x in sp if x in ok and x not in RACIAL]
        if act.lower().startswith("sequence") and len(sp) >= 2:   # a plain sequence: its casts in turn, each when it is ready, then
            runs = []                                             # from the start (the official hunter lists' hawk, hawk, Arcane Shot)
            for x in sp:
                if runs and runs[-1][0] == x:
                    runs[-1][1] += 1
                else:
                    runs.append([x, 1])
            parts = [f"**{x}**" + {1: "", 2: " twice"}.get(n, f" {n} times") for x, n in runs]
            return (list(dict.fromkeys(sp)), ", ".join(parts[:-1]) + ", then " + parts[-1]
                    + ", in turn, each as it is ready; then from the start again", swing)
        return (sp, f"**{sp[0]}**, then straight away **{sp[1]}**", swing) if len(sp) >= 2 else None
    km = re.match(r"^[Kk]eep (.+?) on up to", act)
    if km:
        sp = km.group(1).strip()
        return ([sp], f"**{sp}**: " + SELF_STACK.get(sp, "keep it on the target"), swing) if sp in ok else None
    cm = re.match(r"^(?:[Cc]ast|[Cc]hannel) (.+?)(?: \((?:interrupt|stop it when) (.*)\))?$", act)
    if not cm:
        return None
    sp = cm.group(1).strip()
    stop = cm.group(2)
    rk = re.search(r" \(rank (\d+)\)$", sp)   # a lower rank (render_sim_presets, 2026-10-15): named on the line
    if rk:
        sp = sp[:rk.start()]
    if sp not in ok or sp in RACIAL:
        return None
    if sp in MANA_TOOLS and sp != "Life Tap":   # Evocation, Innervate, Dark Sacrifice...: the Advanced list says when (advanced())
        return None
    if sp in EMERGENCY:   # the Advanced list says when (advanced())
        return None
    # a line for packs: the pages' list is one target (2026-11-08 full page read S4: Magma Totem beside Searing Totem in one fire totem
    # slot). Only a required part counts (2026-11-20: Elemental's Chain Lightning, "(2+ targets or mana to spare)", had been dropped)
    nts = [re.fullmatch(r"number of targets (≥|>) ([\d.]+)", _unwrap(p).strip()) for p in (_cond_parts(cond) if cond else [])]
    if any(nt and _count(nt.group(1), nt.group(2)) >= 2 for nt in nts):
        return None
    if swing and sp.startswith("Seal of") and not _own_refresh(cond, sp):   # seal twisting (a second seal timed to the swing): the
        return None                                                          # Advanced list explains it
    if sp.startswith("Seal of") and cond:
        other = re.search(r"(Seal of [A-Z][\w' ]+?) is up", cond)
        if other and other.group(1) != sp:   # a seal cast while another is up: seal twisting, not a second seal to keep up
            whens = [v for k, v in (_clause(x, sp, ok) or ("", "") for x in _cond_parts(cond)) if k == "when" and "Seal of" not in v]
            return ([sp], f"TWIST:{sp}|{other.group(1)}|{' and '.join(whens)}", swing)
    if sp.endswith("Totem") or is_self(sp):   # totems and self-buffs go in the "keep up all fight" line
        how = []
        cps = [(op, float(x)) for op, x in re.findall(r"combo points (≥|>) ([\d.]+)", cond or "")]
        if cps:   # a finisher kept up: how few combo points it may take, and when it is refreshed early (Slice and Dice)
            lo = min(_count(op, x) for op, x in cps)
            hi = max(_count(op, x) for op, x in cps)
            how.append(f"put it back up as soon as it drops, even with {lo} combo point{'s' if lo != 1 else ''}")
            rf = re.search(r"time left on " + re.escape(sp) + r" < ([\d.]+)", cond or "")
            if hi > lo and rf:
                how.append(f"refresh it early at {hi} combo points when it has under {_n(rf.group(1))} seconds left")
        return ([sp], f"KEEP:{sp}" + (f"|{'; '.join(how)}" if how else ""), swing)
    whole = _unwrap(cond) if cond else ""
    fl = re.fullmatch(r"time left in the fight (?:≥|>) ([\d.]+)s?", whole)
    if fl and float(fl.group(1)) <= 10 and cooldowns(cls).get(sp) is False:
        FLOOR[0] = (sp, float(fl.group(1)))   # an always-ready spell cast until the last seconds: what follows is end-of-fight play
        # (2026-11-24, the audit session's page read item 2: the Smite list's rank-4 filler lost its rank here and read as top-rank Smite)
        return ([sp], f"**{sp}**" + (f" (rank {rk.group(1)})" if rk else ""), swing)
    # a spell cast only when the filler's cast would not land before the fight ends (2026-11-20: the official Destruction list's Searing
    # Pain, "(cast time of Incinerate + spellTravelTime) > time left in the fight", had read as a plain line above Incinerate)
    lf = re.fullmatch(r"\(?cast time of (.+?)(?: \+ spellTravelTime)?\)? (?:>|≥) time left in the fight", whole)
    if lf:   # named for the spell whose cast would not land (2026-11-21, B11: Death Coil said "another Wrack"; it is a Shadow Bolt)
        # (2026-12-09, the second read, item 25) the window is that spell's cast time, which talents change: no fixed "3 seconds"
        return ([sp], f"LATE:0:{lf.group(1)}", swing)
    lm = re.fullmatch(r"time left in the fight (?:≤|<) ([\d.]+)s?", whole)
    if lm:
        left = float(lm.group(1))
        if left < 10:   # a last-seconds spell (Searing Pain, Shadowburn as the boss dies): the Advanced list's end-of-fight line
            return ([sp], f"LATE:{left}", swing)
        return ([sp], f"**{sp}**: in the last {_n(left)} seconds of the fight", swing)
    win = _window(cond)
    if win:
        return ([sp], f"**{sp}**: a big cooldown, {win}", swing)
    raw = [_clause(x, sp, ok) for x in (_cond_parts(cond) if cond else [])]
    if any(c and c[0] == "false" for c in raw):   # a condition that never holds on the page's setup (a racial's buff, gear's buff)
        return None
    clauses = [c for c in raw if c and c[0] not in ("true", "drop")]
    kinds = dict((k, v) for k, v in clauses if k not in ("when", "until", "named"))
    named = any(k == "named" for k, v in clauses)
    whens = list(dict.fromkeys(v for k, v in clauses if k == "when"))
    until = max((v for k, v in clauses if k == "until"), default=None)
    if "stack" in kinds:
        n = int(kinds['stack']) + 1 if int(kinds['stack']) < 5 else 5
        txt = f"**{sp}**: stack its buff to {n} on you" if sp in SELF_STACK else f"**{sp}**: stack it to {n} on the target"
    elif "keep" in kinds or "keepself" in kinds:
        txt = f"**{sp}**: " + ("keep it down" if sp.endswith("Totem") else SELF_STACK[sp] if sp in SELF_STACK
                               else "keep it up" if is_self(sp) or sp in KEEP_UP or "keepself" in kinds else "keep it on the target")
    else:
        txt = f"**{sp}**"
    if rk and txt == f"**{sp}**":
        txt += f" (rank {rk.group(1)})"
    if PREP.get(sp):   # its condition times it for the next ability: say that alone
        return ([sp], f"**{sp}** {PREP[sp]}", swing)
    if not whens and REACTIVE.get(sp):
        whens = [REACTIVE[sp].replace("when ", "", 1)] if REACTIVE[sp].startswith("when ") else []
        if not whens:
            txt += f" {REACTIVE[sp]}"
    if whens:
        if len(whens) > 1:   # an either-or group next to other conditions: "and either A or B" (Eviscerate's Slice and Dice or 79 energy)
            whens = [("either " + w[1:]) if w.startswith(EITHER) else w for w in whens]
        whens = [w.replace(EITHER, "") for w in whens]
        txt += (" when " if txt in (f"**{sp}**", f"**{sp}** (rank {rk.group(1) if rk else ''})") else ", when ") + " and ".join(whens).replace(" and you have ", " and ")
    if until:
        txt += f"{',' if txt != f'**{sp}**' else ''} until the last {_n(until)} seconds of the fight"
    if stop:   # a channel's stop rule (2026-11-21, the audit session's A8)
        sc = _clause(stop, sp, ok)
        if sc and sc[0] == "when":
            txt += f"; stop it when {sc[1].replace(EITHER, '')}"
        else:
            named = True
    if named:   # a condition the rotation names (official simulator rotations): the guide below says when
        txt += " (timing: see below)"   # (the page's guide, or the link to the full rotation under the list)
    return ([sp], txt, swing)


def _cp_key(txt):
    """A line with its combo-point number taken out (stricter copies of a finisher line differ only in it)."""
    m = re.search(r"you have (\d+)(?: or more)? combo points", txt)
    return (re.sub(r"you have \d+(?: or more)? combo points", "you have CP combo points", txt), int(m.group(1)) if m else None)


MOVING = []   # spells the last simplify() found cast only out of melee range, in order (the melee hunter's step out and back)
STEP_OUT = [None]   # the buff the rotation steps out under ("Strider Kick"), when a move line names one


def moving_line():
    """The page's sentence for MOVING (2026-11-20, the audit session: the melee hunter's Arcane Shot and Multi-Shot had printed with no
    condition above Mongoose Bite; the official melee rotation casts them only on the walk back into melee, and Serpent Sting only on a
    step out past the dead zone), or None."""
    sp = list(dict.fromkeys(MOVING))
    if not sp:
        return None
    rest = [x for x in sp if x != "Serpent Sting"]
    b = lambda xs: " and ".join(f"**{x}**" for x in xs)   # noqa: E731
    if "Serpent Sting" in sp:
        why = f" while **{STEP_OUT[0]}**'s speed is up" if STEP_OUT[0] else ""
        return (f"**Out of melee:** step out to re-apply **Serpent Sting** when it falls off{why}"
                + (f", and shoot {b(rest)} on the way back in" if rest else "") + "; never step out only to shoot.")
    return f"**Out of melee:** {b(rest)} only while you are out of melee range (on the way back in)."


CUT = {}   # spell -> its simple line, for lines the eight-line limit cut (simplify fills it, advanced reads it)


def simplify(cls, texts, late=None, extras=None):
    """(keep up all fight, the priority list) for a build's used rotation lines (the translated APL texts, in priority order).
    A line after an always-ready spell cast only while some seconds of the fight are left (the Frost raid rotation's Frostbolt while 3+
    seconds are left, then Fire Blast), and a line cast only in the last seconds (Searing Pain), is end-of-fight play, not the filler:
    it goes to `late` as (spell, seconds, the filler). Seal twisting goes to `extras` as plain lines. A line cast only out of melee range
    goes to MOVING (moving_line() words it)."""
    MOVING.clear()
    CUT.clear()
    STEP_OUT[0] = None
    parsed = []
    for t in texts:
        # (2026-12-09, the second read, item 27) "two or more targets, or <a single-target rule>": the one-boss part stays (Elemental's
        # Chain Lightning had been dropped with the multi-target lines and shown only as "part of the rotation")
        t = re.sub(r"^if \(number of targets (?:≥|>) ?[2-9] or (.+)\): (cast .+)$", r"if \1: \2", t.strip())
        # a line for two or more targets never fires in the pages' one-boss fight (2026-11-20: the official cat rotation's cleave lines
        # come first, so the cat's list had been read from its 2-target conditions and the single-target lines dropped as repeats)
        if re.search(r"number of targets (?:=|≥|>) ?[2-9]", t) and not re.search(r"not \(number of targets = [2-9]", t):
            continue   # (the official cat's single-target lines carry "not (number of targets = 2 or ... = 3)": those stay)
        if re.search(r"unitDistance > “[^”]*range[^”]*”", t):
            m = re.search(r":\s*cast (.+?)(?: \(rank \d+\))?\s*$", t)
            if m:
                MOVING.append(m.group(1))
                continue
        if re.search(r"move to “", t):
            mo = re.search(r"if ([A-Z][\w' ]+?) is up(?![a-z])", t)
            if mo:
                STEP_OUT[0] = mo.group(1)
            continue
        FLOOR[0] = None
        x = _parse(cls, t)
        if x:
            parsed.append((*x, FLOOR[0]))
    plain = {s for sp, _, sw, _ in parsed if not sw for s in sp}   # swing-timed lines (clipped shots) only when nothing else casts the spell
    keep, out, closed, twists = [], [], None, {}
    shown = {}   # spell -> the texts shown for it
    done = set()   # spells shown with no condition: a later line of theirs adds nothing
    pend = []   # (spell, seconds, filler or None) for `late`
    closed_at = None   # the index of the line that closes the list (an always-ready filler cast until the last seconds)
    for pi, (sp, txt, sw, floor) in enumerate(parsed):
        if sw and all(s in plain for s in sp):
            continue
        if txt.startswith("LATE:"):
            lt = txt[5:].split(":", 1)
            pend.append((sp[0], float(lt[0]), lt[1] if len(lt) > 1 else None))
            continue
        if txt.startswith("TWIST:"):
            a, b, w = txt[6:].split("|")
            if (a, b) not in twists or len(w) < len(twists[(a, b)]):
                twists[(a, b)] = w
            continue
        if txt.startswith("KEEP:"):
            if txt[5:].split("|")[0] not in {k.split("|")[0] for k in keep}:
                keep.append(txt[5:])
            continue
        if closed:   # end-of-fight play after an always-ready filler
            pend += [(s, closed[1], closed[0]) for s in sp]
            continue
        if set(sp) & done or any(txt in shown.get(s, []) for s in sp):
            continue
        if len(sp) == 1 and shown.get(sp[0]):
            prev = shown[sp[0]]
            if ("keep it" in txt or "stack it" in txt) and any("keep it" in p or "stack it" in p for p in prev):
                continue   # the spell is already kept up
            if " when " not in txt and not floor and not all(", then straight away " in p for p in prev):
                continue   # a fallback with no condition of its own (Ret's rank-1 Consecration, a second Judgement): fine tuning
                # (never the line that closes the list: 2026-11-24, Smite's rank-4 filler until the last 10 seconds had been skipped
                # here, so the last-seconds rank-7 line read as the filler)
            if " when " in txt and any(txt.split(" when ", 1)[1] in p for p in prev):
                continue
            k, n = _cp_key(txt)
            if n is not None and any(_cp_key(p)[0] == k and (_cp_key(p)[1] or 0) <= n for p in prev):
                continue   # a stricter copy (Eviscerate at 5 combo points below Eviscerate at 4 or more)
        out.append(txt)   # the 8-line limit is applied below, after the dot lines are merged (2026-11-20)
        for s in sp:
            shown.setdefault(s, []).append(txt)
        if len(sp) == 1 and txt in (f"**{sp[0]}**", f"**{sp[0]}** {REACTIVE.get(sp[0], '')}".strip()):
            done.add(sp[0])
        closed = floor
        if floor and closed_at is None:
            closed_at = pi
    # dots kept on the target, one line (2026-11-20: with the official simulator's groups expanded, Destruction listed Bane of Agony,
    # Immolate and Corruption on three lines and its filler fell past the limit): consecutive plain "keep it on the target" lines merge
    merged = []
    for txt in out:
        m = re.fullmatch(r"(\*\*.+?\*\*): keep it on the target", txt)
        pm = re.fullmatch(r"(.+?): keep (?:it|them) on the target", merged[-1]) if merged else None
        if m and pm and ": keep" in merged[-1] and not re.search(r" when |, until ", merged[-1]):
            names = re.findall(r"\*\*.+?\*\*", pm.group(1)) + [m.group(1)]
            merged[-1] = (", ".join(names[:-1]) + " and " + names[-1]) + ": keep them on the target"
        else:
            merged.append(txt)
    out = merged
    # (2026-12-09, the Delegator's read A4) the melee hunter's sting goes on only on a step out: the kept-up line says so, so it does not
    # read against "never step out only to shoot"
    if "Serpent Sting" in MOVING:
        out = [x + " (**Serpent Sting** only when you step out for it: see Out of melee, below)"
               if "**Serpent Sting**" in x and re.search(r": keep (?:it|them) on the target$", x) else x for x in out]
    # the filler always ends the list: the last line of an always-ready damage spell with no condition (never a mana tool: a
    # warlock's closing Life Tap is the out-of-mana fallback), in place of the eighth line when the list is longer
    fill_ln = next((txt for sp, txt, sw, fl in reversed(parsed if closed_at is None else parsed[:closed_at + 1])
                    if len(sp) == 1 and sp[0] not in MANA_TOOLS and cooldowns(cls).get(sp[0]) is False
                    and re.fullmatch(r"\*\*" + re.escape(sp[0]) + r"\*\*(?: \(rank \d+\))?", txt)), None)
    if fill_ln and fill_ln not in out and not any(fill_ln[2:].split("**")[0] in done for _ in [0]):
        out.append(fill_ln)   # dropped above as a plain fallback after a conditioned copy (Demonology's Shadow Bolt): the filler stays
    if len(out) > LIMIT:
        head = [x for x in out if x != fill_ln][: LIMIT - (1 if fill_ln in out else 0)]
        for x in out:   # (the second read, item 28) a line the limit cuts keeps its wording for the Advanced list
            if x not in head and x != fill_ln:
                for nm in re.findall(r"\*\*(.+?)\*\*", x)[:1]:
                    CUT.setdefault(nm, x)
        out = head + ([fill_ln] if fill_ln in out else [])
    if extras is not None:
        for (a, b), w in twists.items():
            extras.append(f"**{a}**: seal twisting. While **{b}** is up" + (f" and {w}" if w else "") + f", switch to {a}; just before "
                          f"your next swing, switch back to **{b}**, so the swing gets both seals")
    fill = filler(cls, out)
    if late is not None:
        late += [(s, n, f or fill or (re.findall(r"\*\*(.+?)\*\*", out[-1])[0] if out else None)) for s, n, f in pend]
    return keep, out


def filler(cls, prio):
    """The spell to cast whenever nothing above is ready: the last line, when it has no condition and the spell no cooldown (Bloodrage,
    Aimed Shot, Fire Nova or Sniper Shot at the bottom of a list are cooldowns, not fillers)."""
    if not prio:
        return None
    names = re.findall(r"\*\*(.+?)\*\*", prio[-1])
    if len(names) != 1 or not re.fullmatch(re.escape(f"**{names[0]}**") + r"(?: \(rank \d+\))?", prio[-1]):
        return None
    return names[0] if cooldowns(cls).get(names[0]) is False else None


def auto_line(cls, entry):
    """What fills the gaps when the list has no filler: a hunter's Auto Shot, a melee's white swings (by the raid entry's range)."""
    dist = (entry or {}).get("distance", 5)
    if cls == "hunter" and dist > 5:
        return "Between these, **Auto Shot** keeps firing on its own."
    if dist <= 5:
        return "Between these, your white swings do the rest."
    return None


def pre_pull(cls, pre, held=None):
    """Spells of the class cast or activated before the pull (the APL's prepull actions); a talent's ability only when the build has the
    talent (`held`: the build's talent names; 2026-10-09: Amplify Curse was listed for builds without it)."""
    ok = class_spells(cls)
    tal = talent_names(cls)
    def on(a):   # a pre-pull line behind a switch the rotation keeps on (2026-11-21, B15: Marksmanship's "Use Sniper Shot")
        m = re.match(r"^if (not )?“(.+?)”: (.+)$", a)
        if not m:
            return a
        v = CONST_NAMED.get(m.group(2))
        return m.group(3) if v is not None and v != bool(m.group(1)) else ""
    names = [m.group(1).strip() for _, a in pre for m in [re.match(r"^(?:cast|channel|activate) (.+?)(?: \(rank \d+\))?(?: on [a-z ]+)?$", on(a))] if m]
    return [n for n in dict.fromkeys(names) if n in ok and n not in RACIAL and (held is None or n not in tal or n in held)]


def mcd_when(cls, texts):
    """The words for a condition on the rotation's "use every other cooldown" line that is no end-of-fight window ("when the target has
    exactly 5 stacks of Fire Vulnerability", "when Missile Barrage is active or Arcane Wrath is ready"), else None (2026-12-09, the
    second read, items 22-23: Combustion and Arcane Power had read "at the start of the fight")."""
    for t in texts:
        m = re.match(r"^if (.+): use every other cooldown", t.strip(), re.I)
        if m and not re.match(r"time left in the fight", m.group(1)):
            x = _parse(cls, f"if {m.group(1)}: cast Combustion")
            if x and " when " in x[1]:
                return "when " + x[1].split(" when ", 1)[1]
    return None


def mcd_window(texts):
    """Seconds before the end of the fight in which the rotation fires its other cooldowns ("if time left in the fight ≤ 45s: use every
    other cooldown when ready": Fury's Recklessness and trinkets wait for the last 45 seconds), else None."""
    for t in texts:
        m = re.match(r"^if time left in the fight (?:≤|<) ([\d.]+)s?: use every other cooldown", t.strip(), re.I)
        if m:
            return float(m.group(1))
    return None


# what to say for a cooldown whose use the generic line gets wrong
ADV_TEXT = {"Preparation": "once a fight, right after **Vanish**: it finishes the cooldown on your other rogue abilities, so you can Vanish again",
            "Swift Judgement": "whenever it is ready: it finishes the cooldown on **Judgement** and makes the next one free, so judge again at once",
            "Readiness": "once a fight, right after your other cooldowns: it finishes their cooldowns",
            # (2026-12-09, the second read, item 26) a 5-minute curse the list puts up first, once a fight
            "Curse of the Elements": "first thing in the fight, once: it lasts 5 minutes (the simulated raid leaves this curse to you)",
            # (2026-12-09, the second read, item 7) no seal to keep up: one cast before the pull, for the first Judgement
            "Seal of the Crusader": "once, just before the pull, when your raid assigns you its judgement (the simulated raid does): "
                                    "your first **Judgement** puts it on the boss, then your seals go as the list says"}


def _often(n):
    """How often a spell is needed, from its casts a fight: "in about 3 of 10 fights", or below one in ten "in about 1 of 17 fights"."""
    return f"in about {round(n * 10)} of 10 fights" if n >= 0.095 else f"in about 1 of {max(11, round(1 / max(n, 1e-6)))} fights"


def advanced(cls, casts, shown, window=None, cond=None):
    """The advanced extras: the class's own spells a build casts in the simulator that the simple list leaves out (cooldowns such as
    Presence of Mind, Bestial Wrath, Death Wish, mana tools such as Evocation), with how often per fight. `casts` is the report's casts
    per fight for the build; `shown` the spells already in the simple list; `window` the rotation's end-of-fight cooldown window
    (mcd_window)."""
    ok = set(cooldowns(cls))   # the active spells of the beta spellbook: a passive talent's effect (Ignite) shows in the casts too
    cds = cooldown_seconds(cls)
    out = []
    for sp, n in sorted(casts.items(), key=lambda kv: -kv[1]):
        if sp not in ok or sp in shown or sp in RACIAL or n < 0.05 or sp in ("Auto Shot", "Attack", "Shoot"):   # automatic attacks
            continue
        times = f"about {round(n)} time{'s' if round(n) != 1 else ''} a fight"
        if sp in ADV_TEXT:
            out.append(f"**{sp}**: {ADV_TEXT[sp]}")
        elif sp.startswith("Track ") and n < 2:   # a tracking is turned on once, not a cooldown (2026-12-09, the Delegator's read G35)
            # (the second read, item 6) it adds damage only through Improved Tracking: left out for a build without the talent
            if "Improved Tracking" not in LACKING:
                kind = sp[len("Track "):].rstrip("s")
                out.append(f"**{sp}**: turn it on before the pull when the target is a {kind} (the simulator's target is one); it "
                           f"stays on, and **Improved Tracking** adds its damage bonus against that type")
        elif sp in EMERGENCY:
            out.append(f"**{sp}**: {EMERGENCY[sp]}")
        elif is_self(sp):   # an aura, a seal or a form is no cooldown (2026-11-08 full page read S1: "Retribution Aura: a cooldown")
            out.append(f"**{sp}**: " + ("put it up at the start and keep it up" if n < 2 else f"part of the rotation ({times})"))
        elif n < 8 and cooldowns(cls).get(sp) is False:   # no cooldown: say how often, not "whenever it is ready"
            out.append(f"**{sp}**: {times}" if n >= 0.95 else f"**{sp}**: now and then (" + _often(n) + ")")
        elif sp in MANA_TOOLS:
            out.append(f"**{sp}**: when you run out of mana (needed " + _often(n) + ")" if n < 0.95 else
                       f"**{sp}**: when you run low on mana ({times})")
        elif n >= 8 and sp in CUT:   # a line the eight-line limit cut: its own wording (the second read, item 28)
            out.append(f"{CUT[sp]} (about {n:.0f} times a fight; a line below the eight the short list has room for)")
        elif n >= 8:   # a regular spell the short list had no room for
            out.append(f"**{sp}**: part of the rotation (about {n:.0f} times a fight)")
        elif n >= 0.95:
            when = f"in the last {_n(window)} seconds of the fight" if window else cond or "at the start of the fight"
            if cds.get(sp, 0) >= 600:   # Recklessness (30 min), Preparation (10 min): once a fight
                out.append(f"**{sp}**: once a fight, {when}")
            elif cond and not window:   # the rotation's own trigger for its cooldowns (mcd_when)
                out.append(f"**{sp}**: a cooldown, use it {cond} ({times})")
            elif window and (round(n) - 1) * cds.get(sp, 0) <= window:
                out.append(f"**{sp}**: a cooldown, use it {when} ({times})")
            elif window:   # (2026-12-01, the audit session's read, finding 8) uses that do not fit in the window: Berserker Rage 3 a
                out.append(f"**{sp}**: a cooldown, use it whenever it is ready ({times})")   # fight on a 30-second cooldown, not "the last 45 s"
            else:
                out.append(f"**{sp}**: a cooldown, use it at the start of the fight and again whenever it is ready ({times})")
        else:
            out.append(f"**{sp}**: now and then (" + _often(n) + ")")
    return out
