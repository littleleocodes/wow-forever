"""Stat values and caps for the in-game gear add-on, every class (2026-11-13, user: "this is being made for all classes right? And before
it's built I think we should make sure all the stats are scored"; replaces addon_weights.py, which covered Arcea and Tara only).

    python _reference/data/characters/addon_values.py      -> _reference/data/characters/addon/forever-gear-values.json

- leveling: every leveling page pick (weights/leveling/<class>-<build id>.json, stat_weights_all.py): by level the fight lab's seconds per
  kill each point of a stat saves (negative readings are the lab's noise: 0), the kill time, the build's damage by spell school (one lab
  run per level: school-specific spell damage counts by that share) and the unit the add-on shows a gain in (Spell Power or attack power,
  whichever the build values more);
- raid: every damage spec with an ML record: the simulator's stat weights in the spec's phase-1 BiS set (gear.bis.weights) over the unit
  stat's, with hit below the cap from raidsim/hit-below-cap.json (a BiS set at the cap reads hit as 0);
- raid, the pages the ML records leave out (raidsim/page_stat_weights.py: Protection-Retribution, Shockadin, Assassination-Subtlety; hit
  under the cap for Beast Mastery): the simulator's weights for the page's pick in its BiS set;
- heal: every healer spec at 60 (heallab/heal_values.py: the healer lab's capacity per point in the spec's BiS set, in healing power;
  haste also with a hasted global cooldown, which is open);
- tank: weights/<class>-tank.json (tank_weights.py: the raid simulator's tank value per point) over Stamina's;
- raid and tank `errors` (2026-11-14, as the healers already had): one standard error per value in the values' unit, from
  raidsim/weight-errors.json (raidsim/weight_errors.py: each value's own stat-weights run repeated with the bench's weights_se);
- ratings and caps (_reference/forever-stats.md).
Numbers are models of the beta (fight lab, simulator), not measurements.
"""
import datetime
import json
import math
import os
import pathlib
import sys

import addon_privacy

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parent.parent
RAID = DATA / "raidsim"
OUT = HERE / "addon"
# (2026-12-10) comparisons only, never for the shipped file: leave the second leveling gear point out (deep-runs/r1210/standard_moves_1210.py
# compares the standard point while the best-set point is being re-measured)
SKIP_BEST = False
LEVEL_CLASSES = "druid hunter mage paladin priest rogue shaman warlock warrior".split()   # GearCheck's leveling data files
sys.path[:0] = [str(DATA / "fightlab"), str(DATA / "scorer"), str(DATA)]

RATINGS = {"hit_rating": 10, "crit_rating": 14, "haste_rating": 10, "expertise_rating": 10, "dodge_rating": 12, "parry_rating": 15,
           "block_rating": 5, "defense_rating": 1}
CAPS = {
    "spell_hit": {"unit": "percent", "vs_level_diff": {"-3": 1, "-2": 2, "-1": 3, "0": 4, "1": 5, "2": 6, "3": 17},
                  "note": "Spell miss by the target's level minus yours (bosses +3). No 1% minimum miss: hit counts up to the whole miss "
                          "chance and nothing above. Count talent and racial hit (the character's current spell hit). Leveling: the "
                          "same-level row (4%); raids: 17%. Client tooltip CR_*_HIT_CAP_TOOLTIP."},
    "melee_hit": {"unit": "percent", "vs_level_diff": {"0": 5, "1": 5.5, "2": 6, "3": 8}, "dual_wield_white_extra": 19,
                  "note": "Special attacks and a single weapon's swings; a dual-wielder's white swings miss 19 points more (27% vs bosses). "
                          "Client tooltip: 8% melee/ranged and 27% dual wielding against raid bosses, 5% against your level."},
    "expertise": {"unit": "percent", "mob_dodge": 5, "mob_parry": 5, "boss_dodge": 6.5, "boss_parry": 14,
                  "note": "Expertise lowers the target's dodge and parry alike: worth its value until dodge is gone (parry too when you "
                          "stand in front, as solo leveling and tanking do)."},
    "defense": {"unit": "skill", "crit_immune_at_60": 440, "per_point_percent": 0.04,
                "note": "A boss crits a tank 5.6% at 300 defense skill, 0.04% less per point: 440 at 60. Below 60: 5 x level + 140 "
                        "against a boss three levels up."},
    "spell_penetration": {"note": "Spell Piercing: past the target's resistance it is bonus damage, on average P / (P + 8 x your level + 19) of a "
                                   "spell's damage, a tenth on DoT ticks, none on Holy (wowsims/forever issue #76, 138 Forever combat logs; EV-0142). "
                                   "A bonus under 1% pays nothing: with fewer than about 5 points in total it reads 0, so the raid value is "
                                   "the slope at the measured set's own penetration; raid targets carry no resistance. "
                                   "Leveling values from the fight lab (2026-11-13), raid values from the simulator."},
    "haste": {"note": "10 rating = 1% faster casts and swings at every level. Whether haste shortens the global cooldown is open "
                      "(the simulator says yes for spells, the client's Nature's Grace suggests no; _reference/forever-stats.md row 7)."},
}
SIM_STAT = {"StatStrength": "strength", "StatAgility": "agility", "StatStamina": "stamina", "StatIntellect": "intellect", "StatSpirit": "spirit",
            "StatSpellDamage": "spell_power", "StatHolyDamage": "holy_damage", "StatArcaneDamage": "arcane_damage", "StatFireDamage": "fire_damage",
            "StatFrostDamage": "frost_damage", "StatNatureDamage": "nature_damage", "StatShadowDamage": "shadow_damage", "StatHealingPower": "healing",
            "StatMP5": "mp5", "StatAttackPower": "attack_power", "StatRangedAttackPower": "ranged_attack_power",
            "StatFeralAttackPower": "feral_attack_power", "StatCritRating": "crit_rating", "StatHitRating": "hit_rating",
            "StatHasteRating": "haste_rating", "StatExpertiseRating": "expertise_rating", "StatArmorPenetration": "armor_penetration",
            "StatSpellPiercing": "spell_penetration", "StatArmor": "armor", "StatDefenseRating": "defense_rating", "StatDodgeRating": "dodge_rating",
            "StatParryRating": "parry_rating", "StatBlockRating": "block_rating", "StatBlockValue": "block_value",
            "PseudoStatMainHandDps": "mh_weapon_dps", "PseudoStatOffHandDps": "oh_weapon_dps", "PseudoStatRangedDps": "ranged_weapon_dps"}
# Left out on purpose: StatHealth, StatMana, StatArmorNoMods, StatBonusArmor (armor counts once, the item's whole armor), StatPhysicalDamage,
# resistances (not scored) and every other PseudoStat (percent channels no item line carries).
TANK_STAT = {"hit": "hit_rating", "crit": "crit_rating", "haste": "haste_rating", "expertise": "expertise_rating", "defense": "defense_rating",
             "block": "block_rating", "dodge": "dodge_rating", "parry": "parry_rating", "weapon_dps": "mh_weapon_dps"}
CLASSES = "druid hunter mage paladin priest rogue shaman warlock warrior".split()


def r(x):
    return round(x, 5)


VERSION = 1
TOLERANCE = 1e-6
TALENT_TOLERANCE = 1e-5   # talent_vectors' expected values are rounded to 5 decimals (r), so a port that does not round is up to 5e-6 off
NOT_SCORED = {"health_regen": "not measured (the fight lab's eating time does not read health regeneration from gear)",
              "resistances": "worth 0 (no simulator models resistance)",
              "effects": "Use, Equip-proc, chance-on-hit and set-bonus effects are not scored (static stats only); relics, idols, librams and "
                         "totems with only an effect score 0 and say so"}


def norm(v, mode, cls=None):
    """The three spell lines, each with its own value for the mode (2026-11-13: the add-on maps one tooltip line to one key):
    "+N Spell Power" (damage and healing) -> spell_power, "+N Spell Damage" -> spell_damage, "+N Spell Healing" -> spell_healing.
    Leveling: the lab's spell_power raises damage and heals alike, its healing heals only; damage alone is not measured apart (the
    leveling builds' own heals are small), so spell_damage takes spell_power's value. Raid damage specs: the simulator's spell damage,
    healing worth nothing. Healers: healing power, damage worth nothing. Tanks: the simulator's spell damage (threat) plus healing."""
    v = dict(v)
    if mode == "leveling":
        sp, h = v.get("spell_power", 0.0), v.pop("healing", 0.0)
        v.update(spell_power=sp, spell_damage=sp, spell_healing=h)
    elif mode == "raid":
        sp = v.get("spell_power", 0.0)
        v.pop("healing", None)
        v.update(spell_power=sp, spell_damage=sp, spell_healing=0.0)
    elif mode == "heal":
        h = v.pop("healing", 0.0)
        v.update(spell_power=h, spell_damage=0.0, spell_healing=h)
    elif mode == "tank":
        sp, h = v.get("spell_power", 0.0), v.pop("healing", 0.0)
        v.update(spell_power=sp + h, spell_damage=sp, spell_healing=h)
    if cls == "druid" and "feral_attack_power" not in v:
        v["feral_attack_power"] = v.get("attack_power", 0.0)   # "+N Attack Power in Cat, Bear ... forms": the forms' attack power
    return {k: r(x) for k, x in v.items()}


def talents_of(b):
    return {n: k for lst in (b or {}).get("allocation", {}).values() for n, k in lst if k} if b else None


# ----------------------------------------------------------------------------------------------------------------------------------
# Talent transforms (2026-11-14, user: "Can we make it read talents exactly and take those talents into consideration?", then "yes,
# build the talent data side for GearCheck"). The values are measured on one build per entry (its talents at each level are in the
# entry); a player's own talents can differ in exactly the talents that change what a stat is worth. Those talents, by class, with
# their per-rank numbers read from each rank's own tooltip (forever-talents/<class>.json), so a patch that changes a number changes
# the table. Kinds:
#   stat_pct    +p% of a stat (Lightning Reflexes: Agility): every point of the stat on gear is (1 + p) points
#   health_pct  +p% total health (Survivalist): Stamina's value, which is its health, scales the same way
#   mana_pct    +p% maximum mana (Fel Vitality): Intellect's own value scales with it (the lab's Intellect is mostly mana)
#   armor_pct   +p% armor from items (Toughness, Moonkin Form): armor's value scales
#   offhand_pct +p% off-hand damage (Predator's Edge, Dual Wield Specialization): the off-hand weapon's DPS value scales
#   convert     p% of stat F becomes stat T (Careful Aim: Intellect to attack power): F gains p x T's value per point of F
# A transform with "form" applies only to an entry played in that form (the entry's "forms": druids). Left out: flat bonuses (Predatory
# Strikes, Demonic Knowledge), temporary procs (Spirit Tap, Dark Inspiration), weapon-type talents (Weaponmaster, Hack and Slash) and
# crit or hit talents (they move other stats' values only second-order). talent_adjust is the reference implementation the add-on
# ports; talent_vectors in the file are its results.
TALENT_TRANSFORMS = {
    "druid": [("Heart of the Wild", "stat_pct", {"stat": "intellect"}, r"Intellect by (\d+)%"),
              ("Heart of the Wild", "stat_pct", {"stat": "stamina", "form": "bear"}, r"Stamina is increased by (\d+)%"),
              ("Heart of the Wild", "stat_pct", {"stat": "strength", "form": "cat"}, r"Strength is increased by (\d+)%"),
              ("Living Spirit", "stat_pct", {"stat": "spirit"}, r"Spirit by (\d+)%"),
              ("Natural Instinct", "convert", {"from": "intellect", "to": "spell_healing"}, r"spell healing by (\d+)% of your Intellect"),
              ("Moonkin Form", "armor_pct", {"form": "moonkin"}, r"Armor contribution from items by (\d+)%")],
    "hunter": [("Lightning Reflexes", "stat_pct", {"stat": "agility"}, r"Agility by (\d+)%"),
               ("Careful Aim", "convert", {"from": "intellect", "to": "attack_power"}, r"Attack Power by (\d+)% of your Intellect"),
               ("Survivalist", "health_pct", {}, r"Health by (\d+)%"),
               ("Predator's Edge", "offhand_pct", {}, r"Off Hand weapon damage by (\d+)%")],
    "mage": [("Arcane Mind", "stat_pct", {"stat": "intellect"}, r"Intellect by (\d+)%"),
             ("Arcane Resilience", "convert", {"from": "intellect", "to": "armor"}, r"Armor by an amount equal to (\d+)% of your Intellect")],
    "paladin": [("Divine Strength", "stat_pct", {"stat": "strength"}, r"Strength by (\d+)%"),
                ("Divine Intellect", "stat_pct", {"stat": "intellect"}, r"Intellect by (\d+)%"),
                ("Toughness", "armor_pct", {}, r"armor value from items by (\d+)%"),
                ("Champion of the Light", "convert", {"from": "intellect", "to": "spell_damage"}, r"spell damage by up to (\d+)% of your Intellect")],
    "priest": [("Mental Strength", "stat_pct", {"stat": "intellect"}, r"Intellect by (\d+)%"),
               ("Spiritual Guidance", "convert", {"from": "spirit", "to": "spell_healing"}, r"spell healing by up to (\d+)% of your total Spirit"),
               ("Spiritual Guidance", "convert", {"from": "spirit", "to": "spell_damage"}, r"spell damage by up to (\d+)% of your total Spirit")],
    "rogue": [("Dual Wield Specialization", "offhand_pct", {}, r"off-hand weapon by (\d+)%")],
    "shaman": [("Ancestral Knowledge", "stat_pct", {"stat": "intellect"}, r"Intellect by (\d+)%"),
               ("Toughness", "stat_pct", {"stat": "stamina"}, r"Stamina by (\d+)%"),
               ("Mental Quickness", "convert", {"from": "intellect", "to": "spell_power"}, r"spell damage and healing by up to (\d+)% of your Intellect"),
               ("Mental Dexterity", "convert", {"from": "intellect", "to": "attack_power"}, r"Attack Power by an amount equal to (\d+)% of your Intellect"),
               ("Improved Reincarnation", "health_pct", {}, r"maximum health by (\d+)%")],
    "warlock": [("Demonic Embrace", "stat_pct", {"stat": "stamina"}, r"Stamina by (\d+)%"),
                ("Fel Vitality", "mana_pct", {}, r"your maximum Mana by (\d+)%")],
    "warrior": [("Dual Wield Specialization", "offhand_pct", {}, r"off-hand weapon by (\d+)%")],
}


def talent_transforms(cls):
    """[{talent, kind, per_rank: [%...], stat|from|to|form}] for the class, each rank's number read from its own tooltip; a talent
    the current trees lack or whose wording no longer matches is left out with a warning."""
    import re
    trees = json.loads((DATA / "forever-talents" / f"{cls}.json").read_text(encoding="utf-8"))["trees"]
    by = {t["name"]: t for tr in trees for t in tr["talents"]}
    out = []
    for name, kind, extra, pat in TALENT_TRANSFORMS.get(cls, []):
        t = by.get(name)
        if t is None:
            print(f"WARNING: {cls} talent transform: {name} is not in the trees")
            continue
        nums = []
        for rk in t.get("ranks") or []:
            txt = rk if isinstance(rk, str) else (rk or {}).get("text") or ""
            m = re.search(pat, txt)
            nums.append(float(m.group(1)) if m else None)
        if not nums or None in nums or any(b < a for a, b in zip(nums, nums[1:])):
            print(f"WARNING: {cls} talent transform: {name} ({kind}) not read from its tooltips: {nums}")
            continue
        out.append(dict({"talent": name, "kind": kind, "per_rank": nums}, **extra))
    return out


def entry_forms(cls, mode, e):
    """The druid forms an entry is played in (its values were measured there): cat, bear or moonkin; [] for every other class."""
    if cls != "druid":
        return []
    rot, spec = (e.get("rotation") or ""), (e.get("spec") or "")
    if mode == "tank" or "bear" in spec.lower():
        return ["bear"]
    if "cat" in rot or "Feral" in spec:
        return ["cat"]
    if "balance" in rot or "Balance" in spec:
        return ["moonkin"]
    return []


def talent_pct(tr, ranks):
    """The transform's fraction for a talent rank map (rank 0 or absent: 0; a rank above the table: its last number)."""
    k = int((ranks or {}).get(tr["talent"], 0) or 0)
    return tr["per_rank"][min(k, len(tr["per_rank"])) - 1] / 100.0 if k > 0 else 0.0


def talent_adjust(values, transforms, forms, build_talents, player_talents):
    """Values measured with build_talents, re-stated for player_talents (first order). Per stat S with stat_pct p (summed over its
    transforms) and conversions S -> T at c: the build's conversion part, (1 + p_build) x c_build x v[T], is taken out, the rest
    (S's own worth) scales by (1 + p_player) / (1 + p_build), and the player's conversion part, (1 + p_player) x c_player x v[T], is
    added back, with v[T] as measured. Then Stamina by health_pct, Intellect's own worth by mana_pct, armor by armor_pct and the
    off-hand weapon's DPS by offhand_pct, each (1 + player) / (1 + build). Values stay at 0 or above."""
    live = [tr for tr in transforms if not tr.get("form") or tr["form"] in (forms or [])]
    v = dict(values)
    agg = {}
    for tr in live:
        pb, pp = talent_pct(tr, build_talents), talent_pct(tr, player_talents)
        if tr["kind"] == "stat_pct":
            a = agg.setdefault(("stat", tr["stat"]), [0.0, 0.0])
            a[0] += pb
            a[1] += pp
        elif tr["kind"] in ("health_pct", "mana_pct", "armor_pct", "offhand_pct"):
            a = agg.setdefault((tr["kind"], None), [0.0, 0.0])
            a[0] += pb
            a[1] += pp
    stats = {tr["stat"] for tr in live if tr["kind"] == "stat_pct"} | {tr["from"] for tr in live if tr["kind"] == "convert"}
    if ("mana_pct", None) in agg:   # Fel Vitality: Intellect's own part scales with mana even with no Intellect talent (2026-11-14,
        stats.add("intellect")      # the Addons session: the warlock had kept it unscaled)
    touched = set()
    for s in sorted(stats):
        if s not in values:
            continue
        mb, mp = agg.get(("stat", s), [0.0, 0.0])
        conv = [tr for tr in live if tr["kind"] == "convert" and tr["from"] == s]
        cb = sum(talent_pct(tr, build_talents) * values.get(tr["to"], 0.0) for tr in conv)
        cp = sum(talent_pct(tr, player_talents) * values.get(tr["to"], 0.0) for tr in conv)
        own = values[s] - (1 + mb) * cb
        if s == "intellect" and ("mana_pct", None) in agg:
            nb, npl = agg[("mana_pct", None)]
            own *= (1 + npl) / (1 + nb)
        v[s] = own * (1 + mp) / (1 + mb) + (1 + mp) * cp
        touched.add(s)
    for kind, key in (("health_pct", "stamina"), ("armor_pct", "armor"), ("offhand_pct", "oh_weapon_dps")):
        if (kind, None) in agg and key in v:
            b, p = agg[(kind, None)]
            v[key] = v[key] * (1 + p) / (1 + b)
            touched.add(key)
    # only the re-stated values are clamped and rounded; every other value stays exactly as measured (a tank's slightly negative haste
    # had turned 0 the moment talents were read, 2026-11-14, the Addons session)
    return {k: (r(max(0.0, x)) if k in touched else x) for k, x in v.items()}


def talent_vectors(o):
    """Cases the add-on's port of talent_adjust must reproduce (within TOLERANCE): one per class with transforms, from a real entry's
    values and talents; the player's talents are the entry's with the class's transform talents moved (dropped to 0, or set to the
    top rank), plus a guildmate's melee Survival hunter (2026-11-14) as the hunter's case."""
    out = []
    hyrax = {"Lethal Attacks": 5, "Careful Aim": 1, "Improved Tracking": 5, "Savage Strikes": 2, "Survivalist": 3, "Clever Traps": 2,
             "Surefooted": 3, "Predator's Edge": 5, "Resourcefulness": 2, "Expose Prey": 2, "Survivalist's Discipline": 2, "Strider Kick": 1,
             "Lightning Reflexes": 5}
    for cls in CLASSES:
        trs = o["talent_transforms"].get(cls) or []
        if not trs:
            continue
        c = o["classes"][cls]
        for mode in ("leveling", "raid", "heal", "tank"):
            ents = c.get(mode) or []
            ents = [ents] if isinstance(ents, dict) else ents
            if cls == "hunter" and mode == "leveling":   # the guildmate's case wants the melee Survival entry
                ents = sorted(ents, key=lambda e: "survival-open" not in (e.get("build") or ""))
            for e in ents:
                if mode == "leveling":
                    lv = e.get("levels", {}).get("45") or next(iter(e.get("levels", {}).values()), None)
                    if not lv:
                        continue
                    values, talents, level = lv["gear"][0]["values"], lv.get("talents") or {}, 45
                else:
                    values, talents, level = e.get("values") or {}, e.get("talents") or {}, 60
                names = {tr["talent"] for tr in trs if not tr.get("form") or tr["form"] in e.get("forms", [])}
                if not values or not names:
                    continue
                player = dict(talents)
                for n in sorted(names):   # flip each transform talent: taken -> 0, missing -> its top rank (sorted: a set's order varies by run)
                    top = len(next(tr for tr in trs if tr["talent"] == n)["per_rank"])
                    player[n] = 0 if talents.get(n) else top
                if cls == "hunter" and mode == "leveling" and "survival" in e.get("build", ""):
                    player = hyrax
                exp = talent_adjust(values, trs, e.get("forms", []), talents, player)
                out.append({"name": f"{cls} {mode} {e.get('build') or e.get('spec')} level {level}: talents flipped" if player is not hyrax
                            else "hunter melee Survival at 45 with another player's level-47 talents", "class": cls, "mode": mode,
                            "entry": e.get("build"), "level": level, "forms": e.get("forms", []), "values": values,
                            "build_talents": talents, "player_talents": player, "expected": exp, "tolerance": TALENT_TOLERANCE})
                break
    return out


def builds_of(cls):
    return {b["id"]: b for b in json.loads((ROOT / cls / "research" / "talents" / "forever" / "proposed-builds.json").read_text(encoding="utf-8"))["builds"]}


def tree_points(cls, alloc):
    """[{index, name, points}] in the talent tabs' order (the client's GetTalentTabInfo index 1-3; the Forever tree data's order)."""
    import pawn_scales as PS
    pts = PS.tree_points(cls, alloc)
    order = [t["name"] for t in json.loads((DATA / "forever-talents" / f"{cls}.json").read_text(encoding="utf-8"))["trees"]]
    return [{"index": i + 1, "name": n, "points": pts.get(n, 0)} for i, n in enumerate(order)]


def level_info(cls, alloc, level, rot):
    """The build's damage by spell school at one level (300 fights; physical damage left out) and the lab player's totals in its
    standard gear: Spell Power, attack power and ranged attack power; whether the build fights in melee (hunters)."""
    import run as FR
    mod = FR.make_module(cls, alloc, level, rot)
    p = mod.make_player(level)
    o = FR.simulate(cls, alloc, level, rot, 300, 9, 0)
    by = {}
    for name, dmg in (o.get("shares") or {}).items():   # damage share by spell (white hits and pets have no school in the book)
        sp = mod.book.get(name) if hasattr(mod, "book") else None
        sch = getattr(sp, "school", None) if sp is not None else None
        if sch and sch != "physical" and dmg:
            by[sch] = by.get(sch, 0.0) + dmg
    tot = sum(by.values())
    share = {k: round(v / tot, 3) for k, v in sorted(by.items(), key=lambda kv: -kv[1])} if tot else {}
    melee = bool(getattr(mod, "is_melee", None) and mod.is_melee())
    split = {}
    for k, x in share.items():   # "fire, frost" (Frostfire Bolt): the spell takes either school's bonus, so each school line counts
        for sch in k.split(","):
            split[sch.strip()] = round(split.get(sch.strip(), 0.0) + x, 3)
    share = split
    totals_dual = bool(getattr(p, "dual_wield", False))
    allsh = sum((o.get("shares") or {}).values()) or 1.0
    white = (o.get("shares") or {}).get("Melee", 0.0) / allsh   # the player's own white swings (a pet's melee has its own name)
    phys = 0.0
    for name, dmg in (o.get("shares") or {}).items():   # white swings and physical specials (no school in the book, or physical)
        sp = mod.book.get(name) if hasattr(mod, "book") else None
        sch = getattr(sp, "school", None) if sp is not None else None
        if not sch or sch == "physical":
            phys += dmg
    setup = {"white_share": round(white, 3), "physical_share": round(phys / allsh, 3), "mh_kind": getattr(getattr(p, "mh", None), "kind", None)}
    return share, {"dual_wield": totals_dual, "spell_power_total": round(p.spell_power, 1), "attack_power_total": round(p.attack_power, 1),
                   "ranged_attack_power_total": round(getattr(p, "ranged_ap", 0.0), 1), "setup": setup}, melee


def school_shares(cls, alloc, level, rot):
    return level_info(cls, alloc, level, rot)[0]


WAND_CLASSES = ("mage", "priest", "warlock")
BASE_FILE = HERE / "weights" / "forever-base.json"


def set_stats(cls, std, setup, dual, ranged, level, bonus=None):
    """A gear point's summed item stats in the add-on's keys (hit and expertise left out): the lab's standard gear (forever-base.json
    "standard" plus the lab's weapon and wand dps for the level) and, with `bonus`, the best Forever set (standard + its GEAR_BONUS)."""
    import tables as TB
    o = {k: std.get(k, 0.0) for k in ("intellect", "spirit", "stamina", "agility", "strength", "armor")}
    o["spell_power"] = std.get("spell_power", 0.0)
    o["spell_healing"] = std.get("healing", 0.0)
    o["attack_power"] = std.get("attack_power", 0.0)
    if setup.get("mh_kind"):
        o["mh_weapon_dps"] = TB.weapon_dps(level, setup["mh_kind"])
    if dual:
        o["oh_weapon_dps"] = TB.weapon_dps(level, "1h")
    if ranged:
        o["ranged_weapon_dps"] = TB.weapon_dps(level, "ranged")
    if cls in WAND_CLASSES:
        o["wand_dps"] = TB.wand_dps(level)
    for k, v in (bonus or {}).items():
        if k in ("hit_rating", "expertise_rating"):
            continue
        key = {"healing": "spell_healing"}.get(k, k)
        o[key] = o.get(key, 0.0) + v
    return {k: round(v, 2) for k, v in sorted(o.items()) if v}


def totals_with(cls, alloc, level, rot, bonus):
    """The lab player's Spell Power, attack power and ranged attack power totals with a GEAR_BONUS on top of the standard gear."""
    import run as FR
    import tables as TB
    TB.GEAR_BONUS.clear()
    TB.GEAR_BONUS.update(bonus)
    try:
        mod = FR.make_module(cls, alloc, level, rot)
        p = mod.make_player(level)
        return {"spell_power_total": round(p.spell_power, 1), "attack_power_total": round(p.attack_power, 1),
                "ranged_attack_power_total": round(getattr(p, "ranged_ap", 0.0), 1)}
    finally:
        TB.GEAR_BONUS.clear()


_TT = {}


PE_WHOLE_HIT_SINCE = "2026-11-15"   # fightlab/hunter.py PE_WHOLE_HIT: off-hand values measured from this date carry Predator's Edge


def lab_offhand_fix(cls, alloc, w=None):
    """The factor a hunter's measured off-hand weapon DPS value takes (2026-11-14). Until 2026-11-15 the fight lab applied Predator's
    Edge's off-hand bonus to the off-hand weapon's own damage only (hunter.make_player), so a measured point of off-hand DPS
    (GEAR_BONUS's dps_bonus) carried none of it; the game's aura (A_MOD_OFFHAND_DAMAGE_PCT) and the raid simulator scale the whole
    off-hand hit. Such a value is scaled by 1 + the build's Predator's Edge fraction at that level, which is what the offhand_pct talent
    transform expects inside it. Since 2026-11-15 the lab applies the bonus to the whole hit (hunter.PE_WHOLE_HIT): a value measured from
    then on (w: the weight file; its off-hand DPS's date in `added`, else the file's date) needs nothing. Warriors and rogues need
    nothing: their Dual Wield Specialization already multiplies the whole off-hand hit in the lab."""
    if cls != "hunter":
        return 1.0
    if w is not None and ((w.get("added") or {}).get("oh_weapon_dps") or w.get("date", "")) >= PE_WHOLE_HIT_SINCE:
        return 1.0
    if cls not in _TT:
        _TT[cls] = next((t for t in talent_transforms(cls) if t["talent"] == "Predator's Edge"), None)
    tr = _TT[cls]
    return 1.0 + (talent_pct(tr, alloc) if tr else 0.0)


def leveling(cls):
    import level_guides as LG
    import run as FR
    import stat_weights as SW
    SA = LG.fightlab_signature_audit()
    out = []
    for slot in SA.page_slots(cls, signature=True):
        if not slot[1]:
            continue
        spec, b = slot[0], slot[1][0]
        f = HERE / "weights" / "leveling" / f"{cls}-{b['id']}.json"
        if not f.exists():
            out.append({"spec": spec, "build": b["id"], "missing": f.name})
            continue
        w = json.loads(f.read_text(encoding="utf-8"))
        final = w.get("steps") == {k: SW.FULL_STEPS[k] for k in SW.CLASS_STATS[cls]}
        fb = HERE / "weights" / "leveling-best" / f.name   # the second gear point: each level's best Forever set (forever_base.py)
        wb = json.loads(fb.read_text(encoding="utf-8")) if fb.exists() and not SKIP_BEST else None
        base = json.loads(BASE_FILE.read_text(encoding="utf-8"))["builds"].get(f"{cls}-{b['id']}", {}) if BASE_FILE.exists() else {}
        _, order, _, rot = LG.pick(cls, spec)
        # (2026-12-10, the Delegator after lessons 4t and 4w) a leveling point measured on another lab (code, table knobs, rules, data,
        # the build and its order) is refused, as raid_points refuses a raid point; the second gear point likewise
        for pf, pw, base_kind in ((f, w, "standard"), (fb, wb, "best")):
            if pw is None:
                continue
            now = SW.lab_fingerprint(cls, rot, {"allocation": b["allocation"], "order": order}, base_kind)
            if pw.get("lab") != now:
                raise SystemExit(f"addon_values: {cls} {pf.parent.name}/{pf.name}: measured {pw.get('date')} on lab {pw.get('lab')}, now {now}: "
                                 f"run characters/stat_weights_all.py {cls}{' --base best' if base_kind == 'best' else ''}")
        lv = {}
        for L, row in sorted(w["levels"].items(), key=lambda kv: int(kv[0])):
            alloc = FR.allocation_at({"allocation": b["allocation"], "order": order}, int(L))
            v = {k: max(0.0, x) for k, x in row["weights"].items()}
            ohf = lab_offhand_fix(cls, alloc, w)
            if "oh_weapon_dps" in v:
                v["oh_weapon_dps"] *= ohf
            share, totals, melee = level_info(cls, alloc, int(L), rot)
            dual = totals.pop("dual_wield")
            setup = totals.pop("setup")
            ranged = cls == "hunter" and not melee
            caster = cls in WAND_CLASSES   # druids, shamans and paladins: set for the whole build below
            unit = "spell_power" if caster else ("ranged_attack_power" if ranged else "attack_power")
            brow = base.get(L)
            if v.get("spell_power"):
                for sch, x in share.items():
                    v[f"{sch}_damage"] = v["spell_power"] * x
            # hit past the special-attack cap: a dual-wielder's white swings (stat_weights.py --only hit_rating_above_cap, 2026-11-13); else 0
            v["hit_rating_above_cap"] = max(0.0, row["weights"].get("hit_rating_above_cap", 0.0)) if dual else 0.0
            gear = [dict(label="standard", **totals, seconds_per_kill=row["time_per_kill"], values=norm(v, "leveling", cls))]
            if brow:
                gear[0]["item_stats"] = set_stats(cls, brow["standard"], setup, dual, ranged, int(L))
            if wb and L in wb["levels"]:
                rb = wb["levels"][L]
                vb = {k: max(0.0, x) for k, x in rb["weights"].items()}
                if "oh_weapon_dps" in vb:
                    vb["oh_weapon_dps"] *= lab_offhand_fix(cls, alloc, wb)
                if vb.get("spell_power"):
                    for sch, x in share.items():
                        vb[f"{sch}_damage"] = vb["spell_power"] * x
                vb["hit_rating_above_cap"] = max(0.0, rb["weights"].get("hit_rating_above_cap", 0.0)) if dual else 0.0
                gear.append(dict(label="best Forever set", **totals_with(cls, alloc, int(L), rot, wb["base_bonus"][L]),
                                 seconds_per_kill=rb["time_per_kill"], values=norm(vb, "leveling", cls)))
                if brow:
                    gear[-1]["item_stats"] = set_stats(cls, brow["standard"], setup, dual, ranged, int(L), wb["base_bonus"][L])
            lv[L] = {"tree_points": tree_points(cls, alloc), "talents": {n: k for n, k in sorted(alloc.items()) if k}, "unit": unit,
                     "caster": caster, "white_share": setup["white_share"], "physical_share": setup["physical_share"],
                     "dual_wield": dual, "school_share": share, "gear": gear}
        # caster or melee (2026-11-13; Addons: a per-level white-swing rule made rogues casters from 30-40 and Enhancement from 50): one
        # flag per build. Mages, priests and warlocks are casters; rogues, warriors and hunters never; a druid, shaman or paladin build is a
        # caster when its physical damage (white swings and physical specials) is under 30% of its damage at levels 20-60 (Elemental
        # 11-16%, Balance 0%; Enhancement 48-55%, paladins 30-56%, the cat 95%). The value per point is no guide: a paladin's seals and a
        # shaman's shocks make Spell Power worth more per point than attack power.
        if cls in ("druid", "shaman", "paladin"):
            ph = [x["physical_share"] for L, x in lv.items() if 20 <= int(L) <= 60]
            cst = bool(ph) and sum(ph) / len(ph) < 0.3
            for x in lv.values():
                x["caster"] = cst
                x["unit"] = "spell_power" if cst else "attack_power"
        out.append({"spec": spec, "build": b["id"], "rotation": rot,
                    # (2026-12-10, the Delegator) both points' date and lab fingerprint, so a mixed entry cannot hide behind one date
                    "source": (f"fight lab, {w['fights']} fights x 2 seeds; standard point {w['date']} (lab {w.get('lab')})"
                               + (f"; best Forever set point {wb['date']} (lab {wb.get('lab')})" if wb else "")
                               + ("" if final else "; FIRST PASS (small steps, noisy): being re-measured")),
                    "final": final, "levels": lv})
    # the tie-break for the add-on's spec match (2026-11-13, Addons: three mage builds share 0/0/21 at 30): the class's fastest leveling
    # build, by the mean seconds per kill at levels 20-60 in the lab's standard gear
    def mean_spk(e):
        xs = [lv["gear"][0]["seconds_per_kill"] for L, lv in e["levels"].items() if 20 <= int(L) <= 60]
        return sum(xs) / len(xs) if xs else 1e9
    have = [e for e in out if "levels" in e]
    if have:
        best = min(have, key=mean_spk)
        for e in have:
            e["default"] = e is best
    return out


WERR_FILE = RAID / "weight-errors.json"
# characters/tank_weights.py KEYS (the simulator's stat names -> its share_per_point keys), copied: importing it would put raidsim's run.py
# in sys.modules next to the fight lab's
TANK_SIM = {"StatStrength": "strength", "StatAgility": "agility", "StatStamina": "stamina", "StatIntellect": "intellect",
            "StatSpirit": "spirit", "StatSpellDamage": "spell_power", "StatHealingPower": "healing", "StatAttackPower": "attack_power",
            "StatHitRating": "hit", "StatCritRating": "crit", "StatHasteRating": "haste", "StatExpertiseRating": "expertise",
            "StatDefenseRating": "defense", "StatBlockRating": "block", "StatBlockValue": "block_value", "StatDodgeRating": "dodge",
            "StatParryRating": "parry", "StatArmor": "armor", "StatMP5": "mp5", "PseudoStatMainHandDps": "weapon_dps"}
RAID_ERRORS_NOTE = (
    "one standard error of each value, same unit (raid simulator: the value's own stat-weights run repeated with its standard errors, "
    "raidsim/weight_errors.py, weight-errors.json: weights_stdev / sqrt(sample_counts) over the unit stat's weight). The unit stat carries "
    "its own error, not 0: with every error taken over the same weight, sqrt(sum ((new - old) x error)^2) over a swap's stats is the swap's "
    "error where it decides, at a gain of 0 (the ratio's scale error only rescales a gain, never its sign). hit_rating: the error of the "
    "value under the cap (the run with the set's hit taken off); a dual-wielder's is the larger of it and the BiS reading's "
    "(hit_rating_above_cap). Sum stats' errors as independent: over 12 seeds (weight-errors.json study) real slot swaps spread 0.8-1.1x "
    "that sum; per stat the errors are 0.6-1.3x the spread for crit, haste, hit, expertise and the main stats, and up to 1.8x low for "
    "spell power, attack power, strength and weapon DPS, whose errors are about 0.1% of their values. A gain inside about two errors is "
    "a tie")
TANK_ERRORS_NOTE = (
    "one standard error of each value, same unit (raid simulator: tank_weights.py's stat-weights run repeated with its standard errors, "
    "raidsim/weight_errors.py, weight-errors.json): each stat's threat and damage-taken errors combined as tank_weights.py combines the "
    "weights (0.5 x / TPS, 0.25 x / DTPS, taken as independent; effective health is exact), over Stamina's share. Stamina carries its "
    "own error where the simulator weighed it; a stat with no key has none (the warrior's and the druid's Stamina: its share is "
    "effective health alone). spell_power: spell damage's and healing's errors together. Sum stats' errors as independent. Over 12 seeds (weight-errors.json "
    "study, the paladin) the shares spread 0.9x these errors overall; dodge, parry, block rating and defense about half of them (their "
    "threat and damage-taken readings move together), so those are conservative. A gain inside about two errors is a tie")


def raid_errors(cls, vals, unit, base, dual, main, hit):
    """{item stat: one standard error in the values' unit} for a raid entry, or None without a measurement. main: weight-errors.json's
    entry of the run the values came from, hit: the run hit_rating_below_cap came from (or None). Keyed as GearCheck reads them:
    hit_rating (see RAID_ERRORS_NOTE), the weapon pseudo-stats as mh/oh/ranged_weapon_dps, spell_damage as spell_power (norm), the druid's
    feral_attack_power as attack power when the simulator's weights gave it none (norm copies the value)."""
    if not main or not main.get("se"):
        return None
    e = {k: x / base for k, x in sim_keys(main["se"]).items()}
    main_hit = e.pop("hit_rating", None)
    below = (hit or {}).get("se", {}).get("StatHitRating")
    if "hit_rating_below_cap" in vals and below is not None:
        e["hit_rating"] = max(below / base, main_hit or 0.0) if dual else below / base
    elif main_hit is not None:
        e["hit_rating"] = main_hit
    if "spell_power" in e:
        e["spell_damage"] = e["spell_power"]
    if cls == "druid" and "feral_attack_power" not in vals and "attack_power" in e:
        e["feral_attack_power"] = e["attack_power"]
    return {k: round(x, 6) for k, x in sorted(e.items())}


def error_note(note, *ents):
    """The note, plus a line for each measurement that did not reproduce its stored means (measured on the closest configuration)."""
    bad = [x for x in ents if x and not x.get("reproduced")]
    if bad:
        note += ("; NOT REPRODUCED, errors from the closest configuration: " + ", ".join(x.get("config_from", "") for x in bad))
    return note


def unit_score(k, vals, ist):
    """The share of a set's damage resting on unit k (spell_power, attack_power, ranged_attack_power): its weight x the set's own total
    of it, plus Strength and Agility (attack power) or Agility (ranged attack power) at their own weights (2026-12-14)."""
    own = vals.get(k, 0.0) * (ist.get(k, 0.0) + 1.0)
    if k == "attack_power":
        own += vals.get("strength", 0.0) * ist.get("strength", 0.0) + vals.get("agility", 0.0) * ist.get("agility", 0.0)
    elif k == "ranged_attack_power":
        own += vals.get("agility", 0.0) * ist.get("agility", 0.0)
    return own


def raid_row(cls, spec, slug, bid, B, vals, source, main=None, hit=None, unit=None):
    """vals: our keys (sim_keys). Dual wield = the set's off-hand weapon DPS has a value. A dual-wielder's white swings miss 19 points
    more than its special attacks (caps.melee_hit): its phase-1 BiS set sits past the special-attack cap (gear hit 70-90 rating plus
    talents), so the BiS reading of hit is hit's value from that cap to the white cap (hit_rating_above_cap); below the special-attack
    cap a hit point is worth hit_rating_below_cap (hit_below_cap.py). Everyone else: 0 above the cap. main, hit: the values' entries in
    raidsim/weight-errors.json (raid_errors)."""
    unit = unit or max(("spell_power", "attack_power", "ranged_attack_power"), key=lambda k: vals.get(k, 0.0))
    base = vals.get(unit) or 1.0
    b = B.get(bid)
    dual = vals.get("oh_weapon_dps", 0.0) > 0
    v = {k: max(0.0, x) / base for k, x in vals.items()}
    v["hit_rating_above_cap"] = v.get("hit_rating", 0.0) if dual else 0.0
    row = {"spec": spec, "slug": slug, "build": bid, "tree_points": tree_points(cls, b["allocation"]) if b else None,
           "talents": talents_of(b), "unit": unit, "dual_wield": dual, "source": source, "values": norm(v, "raid", cls)}
    errs = raid_errors(cls, vals, unit, base, dual, main, hit)
    if errs is not None:   # hit_rating stays when only hit_rating_below_cap is a value (a set at the cap: Arms has no hit_rating key)
        row["errors"] = {k: x for k, x in errs.items() if k in row["values"] or (k == "hit_rating" and "hit_rating_below_cap" in row["values"])}
        row["errors_note"] = error_note(RAID_ERRORS_NOTE, main, hit)
    return row


def sim_keys(w):
    return {SIM_STAT[k]: x for k, x in w.items() if k in SIM_STAT}


def raid(cls, below, page, werr=None):
    out = []
    B = builds_of(cls)
    we = (werr or {}).get("entries") or {}
    measured = {}   # {ML record stem: the build its BiS weights were measured on, when the entry carries that build's id}
    for f in sorted((RAID / "ml").glob(f"{cls}-*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        w = ((d.get("gear") or {}).get("bis") or {}).get("weights")
        if not w:
            continue
        if (page.get(f.stem) or {}).get("weights"):
            # 2026-11-19: one entry per spec, the page's pick measured on its own talents in the record's BiS set (page_stat_weights.py
            # --all), written by the page loop below. The record's own entry had carried gear.bis.weights, measured on the search's
            # starting build, under the record's `best` id, which for most specs was not the page's pick (Arcane: arcane-blast-raid
            # against the page's arcane-open-raid; Frost's weights were the old 21/0/30's while its page shows 15/5/31)
            continue
        vals = sim_keys(w)
        in_below = (below.get("specs") or {}).get(f.stem)
        hb = in_below or page.get(f.stem)
        if hb and hb.get("hit_below_cap"):
            vals["hit_rating_below_cap"] = hb["hit_below_cap"]
        bid = d.get("best") if d.get("best") in B else (page.get(f.stem) or {}).get("build", d.get("best"))
        if bid == d.get("best"):
            measured[f.stem] = bid
        src = f"raid simulator, {f.name} (the spec's best build in its Raid BiS set, full raid)"
        err = we.get(f"ml:{f.stem}")
        pr = page.get(f.stem) or {}
        if pr.get("weights") and pr.get("build") == bid:
            # 2026-11-19: the page's pick measured in the record's BiS set (page_stat_weights.py --all). The record's weights were measured
            # on the search's starting build when its set was picked, which can differ a lot from the pick (Frost: 21/0/30 against 15/5/31)
            vals = {**sim_keys(pr["weights"]), **({"hit_rating_below_cap": vals["hit_rating_below_cap"]} if "hit_rating_below_cap" in vals else {})}
            src = f"raid simulator, raidsim/page-stat-weights.json (the page's pick in {pr['gear_why']}, full raid)"
            err = we.get(f"page:{f.stem}")
        out.append(raid_row(cls, d["spec"], f.stem.split("-", 1)[1], bid, B, vals, src,
                            err, we.get(f"{'hit' if in_below else 'pagehit'}:{f.stem}") if hb else None))
    for stem, row in sorted(page.items()):
        if row.get("class") != cls or not row.get("weights"):
            continue
        # The page's pick when the spec's ML record has since measured that same build in the spec's own BiS set: a second copy of the
        # entry (same id, spec and talents) that GearCheck never reaches, since /gear spec takes the first match (2026-11-16, the
        # Addons session: paladin ret-full-buffs-raid and rogue hybrid-assassination-subtlety-open-raid were listed twice)
        if measured.get(stem) == row.get("build"):
            continue
        vals = sim_keys(row["weights"])
        if row.get("hit_below_cap"):
            vals["hit_rating_below_cap"] = row["hit_below_cap"]
        out.append(raid_row(cls, row["spec"], stem.split("-", 1)[1], row["build"], B, vals,
                            f"raid simulator, raidsim/page-stat-weights.json (the page's pick in {row['gear_why']}, full raid)",
                            we.get(f"page:{stem}"), we.get(f"pagehit:{stem}") if row.get("hit_below_cap") else None))
    return out


def heal(cls, hv):
    out = []
    B = builds_of(cls)
    for key, row in sorted((hv.get("specs") or {}).items()):
        if row["class"] != cls:
            continue
        v = {k: max(0.0, x["healing_eq"]) for k, x in row["values"].items()}
        b = B.get(row["build"])
        out.append({"spec": row["spec"], "build": row["build"], "tree_points": tree_points(cls, b["allocation"]) if b else None,
                    "talents": talents_of(b), "unit": "healing", "source": f"healer lab, heallab/heal-values.json ({row.get('date') or hv['date']}): capacity per point in {row['gear']}",
                    "values": norm(v, "heal", cls),
                    "errors": {k: x["healing_eq_se"] for k, x in row["values"].items()},
                    "errors_note": "the bootstrap standard error of each value, same unit; for Shift details at most, not the main line",
                    "haste_rating_if_gcd_hasted": r(max(0.0, row["haste_if_gcd_hasted"]["healing_eq"]))})
        # (2026-12-01, shape A) the two gear points: True Pre-BiS (this record, --tier prebis) and Easy Pre-BiS (heal-values-easy.json)
        pts = []
        for label, rr in (("True Pre-BiS", row), ("Easy Pre-BiS", (HV_EASY.get("specs") or {}).get(key))):
            if not rr or rr.get("tier") not in (None, "prebis", "dungeon"):
                continue
            st = rr.get("stats") or {}
            ist = {k: st[k] for k in ("intellect", "spirit", "mp5", "stamina") if st.get(k)}
            if st.get("healing"):
                ist["spell_healing"] = st["healing"]   # the heal values' key for "+N Spell Healing" (healing power)
            for g, rk in (("crit_gear", "crit_rating"), ("haste_gear", "haste_rating")):
                if st.get(g):
                    ist[rk] = round(st[g] * 100 * {"crit_rating": 14.0, "haste_rating": 10.0}[rk], 1)
            pts.append({"label": label, "item_stats": ist, "set": addon_privacy.rel(rr["gear"], ROOT) if rr.get("gear") else None, "capacity": rr.get("capacity"),
                        "values": norm({k: max(0.0, x["healing_eq"]) for k, x in rr["values"].items()}, "heal", cls),
                        "errors": {k: x["healing_eq_se"] for k, x in rr["values"].items()}})
        if len(pts) == 2 or (pts and row.get("tier") == "prebis"):
            out[-1]["gear"] = pts
            out[-1]["gear_note"] = ("healer lab, the fixed 300 s fight: item_stats are the set's healing, Intellect, Spirit, mp5 and crit "
                                    "and haste rating; place the player between the points by their own items, as the raid entries")
    return out


HV_EASY = (json.loads((DATA / "heallab" / "heal-values-easy.json").read_text(encoding="utf-8"))
           if (DATA / "heallab" / "heal-values-easy.json").exists() else {})


def tank_errors(cls, w, e):
    """{item stat: one standard error in the values' unit} for a tank entry (tank_weights.py's share per point, over Stamina's share):
    se(share) = sqrt((0.5 x se_tps / TPS)^2 + (0.25 x se_dtps / DTPS)^2), threat and damage taken as independent, effective health exact.
    Keyed like tank()'s values (TANK_STAT, norm's spell lines, the druid's feral attack power as attack power's)."""
    if not e or not e.get("se"):
        return None
    tps, dtps, sta = w["tps"], w["dtps"], w["share_per_point"]["stamina"]
    se = {}
    for name, key in TANK_SIM.items():
        st, sd = e["se"].get(name), (e.get("dtps_se") or {}).get(name)
        if st is None and sd is None:
            continue
        se[TANK_STAT.get(key, key)] = math.sqrt((0.5 * (st or 0.0) / tps) ** 2 + (0.25 * (sd or 0.0) / dtps) ** 2) / sta
    sp, h = se.pop("spell_power", None), se.pop("healing", None)
    if sp is not None or h is not None:
        se.update(spell_power=math.sqrt((sp or 0.0) ** 2 + (h or 0.0) ** 2), spell_damage=sp or 0.0, spell_healing=h or 0.0)
    if cls == "druid" and "feral_attack_power" not in se and "attack_power" in se:
        se["feral_attack_power"] = se["attack_power"]
    return {k: round(x, 6) for k, x in sorted(se.items())}


def tank_current(cls, name, w):
    """(2026-12-10, lesson 4t) a tank weights file measured on another simulator pin or patch set (or before tank_weights.py stored them)
    is refused, as raid_points refuses a raid point."""
    sys.path.insert(0, str(RAID))
    import setup as _setup
    now = (_setup.GAMES["forever"]["commit"][:9], _setup.patch_hash())
    if (w.get("pin"), w.get("patch_hash")) != now:
        raise SystemExit(f"addon_values: {cls} weights/{name}: measured on simulator {w.get('pin')} patch set {w.get('patch_hash')}, now "
                         f"{now[0]} {now[1]}: run characters/tank_weights.py again")


def tank(cls, werr=None):
    f = HERE / "weights" / f"{cls}-tank.json"
    if not f.exists():
        return None
    w = json.loads(f.read_text(encoding="utf-8"))
    tank_current(cls, f.name, w)
    sp = w["share_per_point"]
    b = builds_of(cls).get(w["build"])
    row = {"spec": "Protection" if cls != "druid" else "Feral Combat (bear)", "build": w["build"],
           "tree_points": tree_points(cls, b["allocation"]) if b else None, "talents": talents_of(b), "unit": "stamina",
           "source": f"raid simulator, {w['build']} in {w['entry']}, {w['date']}: tank value per point (threat, damage taken, effective health)",
           "values": norm({TANK_STAT.get(k, k): x / sp["stamina"] for k, x in sp.items()}, "tank", cls)}
    e = ((werr or {}).get("entries") or {}).get(f"tank:{cls}")
    errs = tank_errors(cls, w, e)
    if errs is not None:
        row["errors"] = {k: x for k, x in errs.items() if k in row["values"]}
        row["errors_note"] = error_note(TANK_ERRORS_NOTE, e)
    # (2026-12-01, shape A) the two gear points: True Pre-BiS (<class>-tank.json, tank_weights.py --gear in the class's True Pre-BiS tank
    # list set) and Easy Pre-BiS (<class>-tank-easy.json, its dungeon set), each in Stamina units with its set's summed item stats
    pts = []
    for label, fn in (("True Pre-BiS", f"{cls}-tank.json"), ("Easy Pre-BiS", f"{cls}-tank-easy.json")):
        pf = HERE / "weights" / fn
        if not pf.exists():
            continue
        pw = json.loads(pf.read_text(encoding="utf-8"))
        if not pw.get("gear") or pw.get("build") != w["build"]:
            continue
        tank_current(cls, fn, pw)
        psp = pw["share_per_point"]
        pts.append({"label": label, "set": addon_privacy.rel(pw["gear"], ROOT), "item_stats": tank_item_stats(pw["gear"]),
                    "values": norm({TANK_STAT.get(k, k): x / psp["stamina"] for k, x in psp.items()}, "tank", cls),
                    "hit_below_cap": (pw.get("hit_below_cap") or {}).get("share_per_point") and
                    round(pw["hit_below_cap"]["share_per_point"] / psp["stamina"], 5)})
    if pts:
        row["gear"] = pts
        row["gear_note"] = ("tank value per point in Stamina units at each gear point (in front of the boss, the entry's raid setting); "
                            "place the player between the points by their own items")
    return row


def tank_item_stats(path):
    """The set's items and enchants summed, in the gear values' keys (raidsim/addon_weights.item_stats's reading)."""
    import addon_block
    db = addon_block._db()
    names = addon_block.stat_index()
    dbj = json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"), encoding="utf-8"))
    ench = {x.get("effectId"): x for x in dbj.get("enchants", [])}
    tot = {}
    for x in json.load(open(ROOT / path, encoding="utf-8"))["items"]:
        if not x:
            continue
        for k, v in (((db.get(x.get("id")) or {}).get("scalingOptions") or {}).get("0", {}).get("stats") or {}).items():
            tot[names.get(int(k), k)] = tot.get(names.get(int(k), k), 0) + v
        es = (ench.get(x.get("enchant")) or {}).get("stats") or {}
        for k, v in (enumerate(es) if isinstance(es, list) else es.items()):
            if v:
                n = names.get(int(k), k)
                tot[n] = tot.get(n, 0) + v
    return dict({k: round(v, 2) for k, v in sorted(sim_keys(tot).items()) if v}, **weapon_stats(path))


def weapon_stats(path):
    """(2026-12-01) the set's weapon DPS in the values' keys (mh_weapon_dps, oh_weapon_dps, ranged_weapon_dps): the item stats alone
    left the melee rows' biggest value out of the placement between gear points."""
    import addon_block
    db = addon_block._db()
    items = json.load(open(ROOT / path, encoding="utf-8"))["items"]
    out = {}
    for slot, key in ((14, "mh_weapon_dps"), (15, "oh_weapon_dps"), (16, "ranged_weapon_dps")):
        x = items[slot] if len(items) > slot else None
        it = db.get((x or {}).get("id")) or {}
        so = (it.get("scalingOptions") or {}).get("0") or {}
        if so.get("weaponDamageMax") and it.get("weaponSpeed"):
            out[key] = round((so.get("weaponDamageMin", 0) + so["weaponDamageMax"]) / 2 / it["weaponSpeed"], 2)
    return out


# ------------------------------------------------------------------ the add-on's math, as a reference for the test vectors
def gear_share(lv, item_stats):
    """Where a character's gear sits between a level's two gear points (0 = the lab's standard gear, 1 = the best Forever set): the
    gain from the standard set to the character's own items over the gain from the standard set to the best set, both scored with
    the standard gear's values (delta(); hit and expertise left out, as the sets leave them out). None without item stats."""
    g = lv["gear"]
    if len(g) < 2 or "item_stats" not in g[0] or "item_stats" not in g[-1]:
        return None
    v = g[0]["values"]
    skip = ("hit_rating", "expertise_rating")
    mine = {k: x for k, x in item_stats.items() if k not in skip}
    den = delta(v, g[0]["item_stats"], g[-1]["item_stats"], {})
    if den <= 0:
        return 0.0
    return min(1.0, max(0.0, delta(v, g[0]["item_stats"], mine, {}) / den))


def lev_at(entry, level, unit_total=None, item_stats=None):
    """(seconds per kill, values) of a leveling entry at a level and the character's unit-stat total: linear between the measured
    levels (below the first: the first), and between gear points by unit_total (clamped at the ends)."""
    lv = sorted(int(k) for k in entry["levels"])
    lo = max([x for x in lv if x <= level] or [lv[0]])
    hi = min([x for x in lv if x >= level] or [lv[-1]])
    k = 0.0 if hi == lo else (level - lo) / (hi - lo)

    def at(L):
        e = entry["levels"][str(L)]
        t = gear_share(e, item_stats) if item_stats is not None else None
        if t is not None:   # placed by the character's own items (the add-on's preferred way)
            a, b = e["gear"][0], e["gear"][-1]
            vals = {s: a["values"].get(s, 0.0) * (1 - t) + b["values"].get(s, 0.0) * t for s in set(a["values"]) | set(b["values"])}
            return a["seconds_per_kill"] * (1 - t) + b["seconds_per_kill"] * t, vals
        key = f"{e['unit']}_total"
        g = sorted(e["gear"], key=lambda x: x[key])
        if len(g) == 1 or unit_total <= g[0][key]:
            a, b, t = g[0], g[0], 0.0
        elif unit_total >= g[-1][key]:
            a, b, t = g[-1], g[-1], 0.0
        else:
            j = next(i for i in range(1, len(g)) if g[i][key] >= unit_total)
            a, b = g[j - 1], g[j]
            t = (unit_total - a[key]) / (b[key] - a[key])
        vals = {s: a["values"].get(s, 0.0) * (1 - t) + b["values"].get(s, 0.0) * t for s in set(a["values"]) | set(b["values"])}
        return a["seconds_per_kill"] * (1 - t) + b["seconds_per_kill"] * t, vals
    s1, v1 = at(lo)
    s2, v2 = at(hi)
    return s1 * (1 - k) + s2 * k, {s: v1.get(s, 0.0) * (1 - k) + v2.get(s, 0.0) * k for s in set(v1) | set(v2)}


def capped(x, room, below, above):
    return min(x, room) * below + max(0.0, x - room) * above


def delta(values, old, new, caps):
    """What swapping `old` (one item, or the summed stats of the items it replaces) for `new` is worth: every stat x its value; each
    capped stat ({stat: {cap_pct, current_pct, below, above}}: hit_rating, expertise_rating) worth `below` up to the cap and `above`
    past it, the room measured from the character's current percent with the old item's rating taken off first."""
    g = sum((new.get(k, 0.0) - old.get(k, 0.0)) * values.get(k, 0.0) for k in set(old) | set(new) if k not in caps)
    for k, c in caps.items():
        per = RATINGS[k]
        room = max(0.0, c["cap_pct"] - (c["current_pct"] - old.get(k, 0.0) / per)) * per
        g += capped(new.get(k, 0.0), room, c["below"], c["above"]) - capped(old.get(k, 0.0), room, c["below"], c["above"])
    return g


def static_score(values, stats):
    return sum(x * values.get(k, 0.0) for k, x in stats.items() if k != "hit_rating")


CASES = {
    "caster": ("INVTYPE_HEAD", "head", {"intellect": 8, "stamina": 6, "spell_power": 7}, {"intellect": 6, "spirit": 5, "spell_power": 12, "crit_rating": 14}),
    "melee": ("INVTYPE_CHEST", "chest", {"strength": 10, "stamina": 8}, {"agility": 9, "stamina": 6, "attack_power": 20, "crit_rating": 14}),
    "weapon": ("INVTYPE_WEAPON", "mainhand", {"mh_weapon_dps": 18.5, "strength": 5}, {"mh_weapon_dps": 21.0, "stamina": 4}),
    "heal": ("INVTYPE_HAND", "hands", {"intellect": 8, "spell_healing": 22, "spell_damage": 7}, {"intellect": 10, "spirit": 6, "spell_power": 18, "mp5": 4}),
    "hit": ("INVTYPE_WAIST", "waist", {"stamina": 5}, {"stamina": 3, "hit_rating": 20}),
    "expertise": ("INVTYPE_HAND", "hands", {"stamina": 5}, {"stamina": 3, "expertise_rating": 30}),
    "offhand": ("INVTYPE_WEAPON", "offhand", {"oh_weapon_dps": 15.0, "agility": 3}, {"oh_weapon_dps": 18.0, "agility": 4}),
}
RINGS = ({"stamina": 6, "intellect": 4}, {"spell_power": 9, "spirit": 3}, {"strength": 7, "agility": 5}, {"attack_power": 14, "stamina": 3})
RING_NEW = {"spell_power": 6, "intellect": 5, "attack_power": 10, "agility": 4}
STAFF_PAIR = ([("mainhand", "INVTYPE_WEAPONMAINHAND", {"intellect": 5, "spell_power": 8}), ("offhand", "INVTYPE_HOLDABLE", {"intellect": 4, "spirit": 3})],
              ("INVTYPE_2HWEAPON", {"intellect": 10, "spirit": 6, "spell_power": 14}))


def caps_for(mode, values, caster, hit_cur=0.0, exp_cur=0.0):
    """The caps a mode applies (the file's caps block): leveling at your own level, raid and heal against a boss (three levels up),
    tanks in front of the boss."""
    if mode == "leveling":
        hit_cap, exp_cap = (4.0 if caster else 5.0), 10.0
        hb, ha = values.get("hit_rating", 0.0), values.get("hit_rating_above_cap", 0.0)
    else:
        hit_cap = 17.0 if caster else 8.0
        exp_cap = 20.5 if mode == "tank" else 6.5
        hb, ha = values.get("hit_rating_below_cap", values.get("hit_rating", 0.0)), values.get("hit_rating_above_cap", 0.0)
    return {"hit_rating": {"cap_pct": hit_cap, "current_pct": hit_cur, "below": hb, "above": ha},
            "expertise_rating": {"cap_pct": exp_cap, "current_pct": exp_cur, "below": values.get("expertise_rating", 0.0), "above": 0.0}}


def vec(name, mode, cls, spec, entry_id, equipped, new, values, caps, extra, expected_of, **more):
    old = {}
    for _, _, st in equipped:
        for k, x in st.items():
            old[k] = old.get(k, 0.0) + x
    d = delta(values, old, new[1], caps)
    return dict({"name": name, "mode": mode, "class": cls, "spec": spec, "entry": entry_id,
                 "hit_cap_pct": caps["hit_rating"]["cap_pct"], "current_hit_pct": caps["hit_rating"]["current_pct"],
                 "expertise_cap_pct": caps["expertise_rating"]["cap_pct"], "current_expertise_pct": caps["expertise_rating"]["current_pct"],
                 "caps": caps, "equipped": [{"slot": s_, "equipLoc": l_, "stats": st} for s_, l_, st in equipped],
                 "new": {"equipLoc": new[0], "stats": new[1]}, "tolerance": TOLERANCE}, **extra, **more, expected=expected_of(d))


def one(case):
    loc, slot, old, new = CASES[case]
    return [(slot, loc, old)], (loc, new)


def test_vectors(o):
    out = []
    for cls, c in o["classes"].items():
        lev = [e for e in c["leveling"] if "levels" in e]
        if lev:
            e = lev[0]
            e20 = e["levels"]["20"]
            caster = e20.get("caster", e20["unit"] == "spell_power")
            ut = e20["gear"][0][e20["unit"] + "_total"] + 15
            extra = {"level": 23, "unit": e20["unit"], "unit_total": ut}
            spk, vals = lev_at(e, 23, ut)

            def exp(d, spk=spk):
                return {"seconds_per_kill": round(spk, 6), "gain_seconds": round(d, 6), "pct_faster": round(100 * d / spk, 6)}
            tag = f"{cls} leveling {e['build']}"
            main = "caster" if caster else "melee"
            out.append(vec(f"{tag}: {main}", "leveling", cls, e["spec"], e["build"], *one(main), vals, caps_for("leveling", vals, caster), extra, exp))
            hc = caps_for("leveling", vals, caster, hit_cur=(3.0 if caster else 4.0))
            out.append(vec(f"{tag}: hit at the cap edge", "leveling", cls, e["spec"], e["build"], *one("hit"), vals, hc, extra, exp))
            if not caster:
                out.append(vec(f"{tag}: weapon", "leveling", cls, e["spec"], e["build"], *one("weapon"), vals, caps_for("leveling", vals, False), extra, exp))
                ec = caps_for("leveling", vals, False, exp_cur=8.0)
                out.append(vec(f"{tag}: expertise at the cap edge", "leveling", cls, e["spec"], e["build"], *one("expertise"), vals, ec, extra, exp))
            else:
                eq, nw = STAFF_PAIR
                out.append(vec(f"{tag}: a staff against main hand + held item", "leveling", cls, e["spec"], e["build"], eq, nw, vals,
                               caps_for("leveling", vals, True), extra, exp, replaced_slots=["mainhand", "offhand"]))
            a, b = (RINGS[0], RINGS[1]) if caster else (RINGS[2], RINGS[3])
            weaker = "finger1" if static_score(vals, a) <= static_score(vals, b) else "finger2"
            r1 = vec(f"{tag}: rings (the weaker is replaced)", "leveling", cls, e["spec"], e["build"],
                     [(weaker, "INVTYPE_FINGER", a if weaker == "finger1" else b)], ("INVTYPE_FINGER", RING_NEW), vals,
                     caps_for("leveling", vals, caster), extra, exp)
            r1["equipped"] = [{"slot": "finger1", "equipLoc": "INVTYPE_FINGER", "stats": a}, {"slot": "finger2", "equipLoc": "INVTYPE_FINGER", "stats": b}]
            r1["expected"]["replaced_slot"] = weaker
            out.append(r1)
            e30 = e["levels"].get("30")
            if e30 and len(e30["gear"]) > 1:   # the gear points alone, at a measured level: halfway between the two sets, and past the best
                key = e30["unit"] + "_total"
                g0, g1 = e30["gear"][0][key], e30["gear"][-1][key]
                for name, ut3 in (("halfway between the standard gear and the best Forever set", (g0 + g1) / 2),
                                  ("past the best Forever set (clamped)", g1 + 40)):
                    spk3, vals3 = lev_at(e, 30, ut3)
                    out.append(vec(f"{tag}: {name}", "leveling", cls, e["spec"], e["build"], *one(main), vals3,
                                   caps_for("leveling", vals3, caster), {"level": 30, "unit": e30["unit"], "unit_total": round(ut3, 6)},
                                   lambda d, spk=spk3: {"seconds_per_kill": round(spk, 6), "gain_seconds": round(d, 6), "pct_faster": round(100 * d / spk, 6)}))
            if e30 and len(e30["gear"]) > 1 and "item_stats" in e30["gear"][0]:   # placed by the character's own items
                s0, s1 = e30["gear"][0]["item_stats"], e30["gear"][-1]["item_stats"]
                for name, f in (("placed by its items, a third of the way to the best Forever set", 1 / 3), ("placed by its items: the best set itself", 1.0)):
                    mine = {k: round(s0.get(k, 0.0) + f * (s1.get(k, 0.0) - s0.get(k, 0.0)), 4) for k in set(s0) | set(s1)}
                    mine = {k: x for k, x in sorted(mine.items()) if x}
                    t = gear_share(e30, mine)
                    for L32 in (30, 32):
                        spk4, vals4 = lev_at(e, L32, item_stats=mine)
                        out.append(vec(f"{tag}: {name}, level {L32}", "leveling", cls, e["spec"], e["build"], *one(main), vals4,
                                       caps_for("leveling", vals4, caster), {"level": L32, "unit": e30["unit"], "item_stats": mine,
                                                                             "gear_share_at_30": round(t, 6)},
                                       lambda d, spk=spk4: {"seconds_per_kill": round(spk, 6), "gain_seconds": round(d, 6), "pct_faster": round(100 * d / spk, 6)}))
            spk7, vals7 = lev_at(e, 7, ut)
            out.append(vec(f"{tag}: below level 10 uses level 10", "leveling", cls, e["spec"], e["build"], *one(main), vals7,
                           caps_for("leveling", vals7, caster), {"level": 7, "unit": e20["unit"], "unit_total": ut},
                           lambda d, spk=spk7: {"seconds_per_kill": round(spk, 6), "gain_seconds": round(d, 6), "pct_faster": round(100 * d / spk, 6)}))
            dw = next((x for x in lev if any(lv.get("dual_wield") for lv in x["levels"].values())), None)
            if dw:
                L = next(k for k, lv in sorted(dw["levels"].items(), key=lambda kv: int(kv[0])) if lv.get("dual_wield") and int(k) >= 20)
                lvl = int(L)
                ut2 = dw["levels"][L]["gear"][0][dw["levels"][L]["unit"] + "_total"]
                spk2, v2 = lev_at(dw, lvl, ut2)
                out.append(vec(f"{cls} leveling {dw['build']}: dual-wield off hand", "leveling", cls, dw["spec"], dw["build"], *one("offhand"), v2,
                               caps_for("leveling", v2, False), {"level": lvl, "unit": dw["levels"][L]["unit"], "unit_total": ut2},
                               lambda d, spk=spk2: {"seconds_per_kill": round(spk, 6), "gain_seconds": round(d, 6), "pct_faster": round(100 * d / spk, 6)}))
        for mode, rows in (("raid", c["raid"][:1] + [x for x in c["raid"][1:] if x.get("dual_wield")][:1]), ("heal", c["heal"][:1]),
                           ("tank", [c["tank"]] if c["tank"] else [])):
            for e in rows:
                v = e["values"]
                caster = e["unit"] in ("spell_power", "healing")
                main = {"raid": "caster" if caster else "melee", "heal": "heal", "tank": "melee"}[mode]
                extra = {"level": 60, "equipped_score": 1000.0}

                def exp(d):
                    return {"score_delta": round(d, 6), "pct": round(100 * d / 1000.0, 6)}
                eid = e.get("slug") or e["build"]
                tag = f"{cls} {mode} {eid}"
                base_caps = caps_for(mode, v, caster)
                out.append(vec(f"{tag}: {main}", mode, cls, e["spec"], eid, *one(main), v, base_caps, extra, exp))
                hc = caps_for(mode, v, caster, hit_cur=base_caps["hit_rating"]["cap_pct"] - 1.0)
                out.append(vec(f"{tag}: hit at the cap edge" + (" (dual wield: past the cap counts the white-swing value)" if e.get("dual_wield") else ""),
                               mode, cls, e["spec"], eid, *one("hit"), v, hc, extra, exp))
                if not caster:
                    ec = caps_for(mode, v, False, exp_cur=base_caps["expertise_rating"]["cap_pct"] - 2.0)
                    out.append(vec(f"{tag}: expertise at the cap edge", mode, cls, e["spec"], eid, *one("expertise"), v, ec, extra, exp))
                if e.get("dual_wield"):
                    out.append(vec(f"{tag}: dual-wield off hand", mode, cls, e["spec"], eid, *one("offhand"), v, base_caps, extra, exp))
    return out


AW_FILE = RAID / "addon-weights.json"


def raid_points(cls):
    """(2026-12-01, the user's order through the audit session; the Addons session's shape A) the class's raid entries from
    raidsim/addon-weights.json (addon_weights.py: each page pick in the page setting at two gear points, True Pre-BiS and Easy Pre-BiS):
    the entry's values are the True Pre-BiS point's, "gear" carries both points with their item_stats, values and errors (the bench's
    weights_se over the unit's weight). A point whose set content or rotation file changed since it was measured is refused (the guard of
    render's page_guard), and since 2026-12-10 one measured on another simulator pin or patch set. None when the file has no rows for the class (the older readings then stand)."""
    if not AW_FILE.exists():
        return None
    import hashlib

    def content_sha(path, bag=None):   # raidsim/page_setting.content_sha, here (page_setting imports the simulator's run.py, a name
        items = [x or {} for x in json.load(open(path, encoding="utf-8"))["items"]]   # this file's path gives to the fight lab's)
        while items and not items[-1]:
            items.pop()
        return hashlib.sha256(json.dumps({"items": items, "bag": bag}, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    aw = json.loads(AW_FILE.read_text(encoding="utf-8"))
    rows = [r for k, r in sorted(aw.get("rows", {}).items()) if r.get("class") == cls and not r.get("tank")]
    # (2026-12-10, lesson 4t) a point measured on another simulator pin or patch set is refused like a changed set
    sys.path.insert(0, str(RAID))
    import setup as _setup
    pin_now, patch_now = _setup.GAMES["forever"]["commit"][:9], _setup.patch_hash()
    if not rows:
        return None
    B = builds_of(cls)
    pf = RAID / "piercing-share.json"
    pierce = json.loads(pf.read_text(encoding="utf-8"))["rows"] if pf.exists() else {}
    INV_SIM = {v: k for k, v in SIM_STAT.items()}
    out = []
    for r in rows:
        rot = ROOT / r["rotation"]
        if hashlib.sha256(rot.read_bytes()).hexdigest()[:16] != r["rotation_sha"]:
            raise SystemExit(f"addon_values: {cls} {r['spec']}: the rotation {r['rotation']} changed since its stat values were measured: "
                             "run raidsim/addon_weights.py again")
        pts = []
        for label in ("True Pre-BiS", "Easy Pre-BiS"):
            p = (r.get("points") or {}).get(label)
            if not p or p.get("missing"):
                continue
            f = ROOT / p["set"]
            if content_sha(f, p.get("bag")) != p["content_sha"]:
                raise SystemExit(f"addon_values: {cls} {r['spec']} {label}: {p['set']} changed since its stat values were measured: run "
                                 "raidsim/addon_weights.py again")
            if (p.get("pin"), p.get("patch_hash")) != (pin_now, patch_now):
                raise SystemExit(f"addon_values: {cls} {r['spec']} {label}: measured on simulator {p.get('pin')} patch set "
                                 f"{p.get('patch_hash')}, now {pin_now} {patch_now}: run raidsim/addon_weights.py again")
            vals = sim_keys(p["weights"])
            if p.get("hit_below_cap") is not None:
                vals["hit_rating_below_cap"] = p["hit_below_cap"]
            src = (f"raid simulator, raidsim/addon-weights.json ({p['made']}): the page's pick in its {label} list set, "
                   f"{aw.get('setting')}, {p['iterations']} fights")
            # (2026-12-01, order item 5) the unit is the stat the set's damage rests on: weight x the set's own total of it, not the
            # largest weight per point (Retribution, Prot/Ret, the Shockadin and Enhancement had read in spell power, whose one point
            # is worth more than one attack power, while their sets carry attack power). Shares (gain / score) do not depend on it.
            # (2026-12-14, the Delegator) Strength and Agility count at their own weights, not as one attack power a point: Retribution's
            # E-lite True Pre-BiS set (Strength 136, spell power 150) had read in spell power (151 against 93), its Strength being worth
            # 2.4 attack power a point (attack power 193 counted so). Agility only for ranged attack power (Strength gives none).
            ist = sim_keys(p.get("item_stats") or {})
            u = max(("spell_power", "attack_power", "ranged_attack_power"), key=lambda k: unit_score(k, vals, ist))
            row = raid_row(cls, r["spec"], SM_slug(r["spec"]), r["build"], B, vals, src, unit=u if label == "True Pre-BiS" else pts[0][1]["unit"])
            base = vals.get(row["unit"]) or 1.0
            se = sim_keys(p.get("weights_se") or {})
            row["errors"] = {k: round(x / base, 6) for k, x in se.items() if k in row["values"]}
            row["errors_note"] = ("one standard error of each value in the same unit (the simulator's weights_stdev over the root of its "
                                  "sample counts, stored by addon_weights.py when it measured)")
            pts.append((label, row, dict(sim_keys(p.get("item_stats") or {}), **weapon_stats(p["set"]))))
        if not pts:
            continue
        top = dict(pts[0][1])
        top["unit_rule"] = ("the stat the True Pre-BiS set's damage rests on: the largest of spell power, attack power and ranged attack "
                            "power by its DPS weight x the set's own total of it, with the set's Strength and Agility at their own weights "
                            "counted with attack power (Agility with ranged attack power); an "
                            "item's share (gain / score) does not depend on the unit")
        top["unit_by_weight_alone"] = max(("spell_power", "attack_power", "ranged_attack_power"), key=lambda k: sim_keys(
            ((r.get("points") or {}).get("True Pre-BiS") or {}).get("weights") or {}).get(k, 0.0))
        top["gear"] = [{"label": lab, "item_stats": ist, "values": rw["values"], "errors": rw.get("errors")} for lab, rw, ist in pts]
        top["gear_note"] = ("two gear points (the Addons session's shape A): place the player between them by their own worn items' "
                            "stats (item_stats), as the leveling entries' gear points; values at the top are the True Pre-BiS point's")
        pr = pierce.get(f"{cls}|{r['spec']}")
        if pr and pr.get("f", 0) > 0 and pr.get("rotation_sha") == r["rotation_sha"]:
            p0 = (r.get("points") or {}).get("True Pre-BiS") or {}
            uw = (p0.get("weights") or {}).get(INV_SIM.get(top["unit"], ""), 0)
            if uw:
                top["piercing"] = {
                    "k": "8 x level + 19 (499 at 60)", "k_at_60": 8 * 60 + 19, "floor_share": 0.01, "min_points_at_60": 5.04,
                    "full_share": pr["f"], "dps_at_0": pr["dps_p0"], "unit_dps_per_point": round(uw, 5),
                    "linear_fallback": top["values"].get("spell_penetration"),
                    "talent_points_in_measure": pr.get("p_talent", 0),
                    "note": ("score piercing from the player's own total P, gear and talents (the mage's Arcane Subtlety: 8 or 15 by rank, "
                             "the only talent that pierces): worth (unit points) = full_share x b(P) x dps_at_0 / "
                             "unit_dps_per_point, b(P) = P / (P + k) and 0 while that is under floor_share; an item's gain is "
                             "worth(P with it) - worth(P without it). full_share is measured (the pick in its True Pre-BiS set at P = 0 "
                             "and 50, raidsim/piercing-share.json); the linear value is the fallback")}
        out.append(top)
    return out


def unit_vectors(o):
    """(2026-12-01, the audit session) for every entry whose unit the set rule changed: the main hand of its True Pre-BiS set as a share
    of the set's score in both units, identical, so a reader sees that only the unit's label moved."""
    import addon_block
    out = []
    aw = json.loads(AW_FILE.read_text(encoding="utf-8"))["rows"] if AW_FILE.exists() else {}
    db = None
    for cls, c in o["classes"].items():
        for e in c.get("raid") or []:
            if e.get("unit_by_weight_alone") in (None, e["unit"]):
                continue
            p = ((aw.get(f"{cls}|{e['spec']}") or {}).get("points") or {}).get("True Pre-BiS") or {}
            raw = sim_keys(p.get("weights") or {})
            ist = sim_keys(p.get("item_stats") or {})
            items = json.load(open(ROOT / p["set"], encoding="utf-8"))["items"]
            mh = items[14] if len(items) > 14 and items[14] else None
            if not mh:
                continue
            db = db or addon_block._db()
            names = addon_block.stat_index()
            st = sim_keys({names.get(int(k), ""): v for k, v in ((db.get(mh["id"]) or {}).get("scalingOptions", {}).get("0", {})
                                                                   .get("stats", {}) or {}).items()})
            for u in (e["unit"], e["unit_by_weight_alone"]):
                v = {k: max(0.0, x) / raw[u] for k, x in raw.items()}
                score = sum(v.get(k, 0.0) * x for k, x in ist.items())
                item = sum(v.get(k, 0.0) * x for k, x in st.items())
                out.append({"class": cls, "spec": e["spec"], "unit": u, "item": mh["id"], "item_score": round(item, 4),
                            "set_score": round(score, 4), "share": round(item / score, 6) if score else None, "tolerance": 1e-6})
    return out


def point_share(e, item_stats):
    """Where a raid, heal or tank character sits between its entry's two gear points (0 = Easy Pre-BiS, 1 = True Pre-BiS): the gain
    from the Easy set's item_stats to the character's own over the gain from the Easy set to the True set, both scored with the Easy
    point's values, hit and expertise left out (the leveling entries' gear_share, with Easy as the low point), clamped 0-1. Values at
    the character's gear = Easy + share x (True - Easy)."""
    g = {x["label"]: x for x in e.get("gear") or []}
    lo, hi = g.get("Easy Pre-BiS"), g.get("True Pre-BiS")
    if not lo or not hi:
        return None
    skip = ("hit_rating", "expertise_rating")
    v = lo["values"]
    den = delta(v, {k: x for k, x in lo["item_stats"].items() if k not in skip}, {k: x for k, x in hi["item_stats"].items() if k not in skip}, {})
    if den <= 0:
        return 0.0
    mine = {k: x for k, x in item_stats.items() if k not in skip}
    return min(1.0, max(0.0, delta(v, {k: x for k, x in lo["item_stats"].items() if k not in skip}, mine, {}) / den))


def placement_vectors(o):
    """(2026-12-01, shape A's test vectors) per raid, heal and tank entry with two points: a character at 30% of the way from the Easy
    set to the True set by item stats, its share and one value there."""
    out = []
    for cls, c in o["classes"].items():
        ents = [("raid", e) for e in c.get("raid") or []] + [("heal", e) for e in c.get("heal") or []]
        if c.get("tank"):
            ents.append(("tank", c["tank"]))
        for mode, e in ents:
            g = {x["label"]: x for x in e.get("gear") or []}
            lo, hi = g.get("Easy Pre-BiS"), g.get("True Pre-BiS")
            if not lo or not hi:
                continue
            keys = set(lo["item_stats"]) | set(hi["item_stats"])
            mine = {k: round(lo["item_stats"].get(k, 0.0) + 0.3 * (hi["item_stats"].get(k, 0.0) - lo["item_stats"].get(k, 0.0)), 4) for k in keys}
            sh = point_share(e, mine)
            if sh is None:
                continue
            stat = max((k for k in hi["values"] if k != e.get("unit")), key=lambda k: hi["values"][k], default=None)
            val = (lo["values"].get(stat, 0.0) + sh * (hi["values"].get(stat, 0.0) - lo["values"].get(stat, 0.0))) if stat else None
            out.append({"class": cls, "mode": mode, "spec": e["spec"], "item_stats": mine, "expected_share": round(sh, 6),
                        "stat": stat, "expected_value": round(val, 5) if val is not None else None, "tolerance": 1e-5})
    return out


def pierce_worth(pb, P):
    """The worth in unit points of P total Spell Piercing for an entry's piercing block (the formula its note gives)."""
    b = P / (P + pb["k_at_60"]) if P > 0 else 0.0
    if b < pb["floor_share"]:
        return 0.0
    return pb["full_share"] * b * pb["dps_at_0"] / pb["unit_dps_per_point"]


def pierce_vectors(o):
    out = []
    for cls, c in o["classes"].items():
        for e in c.get("raid") or []:
            pb = e.get("piercing")
            if pb:
                for P in (0, 4, 15, 50):
                    out.append({"class": cls, "spec": e["spec"], "P": P, "expected": round(pierce_worth(pb, P), 4), "tolerance": 1e-3})
    return out


def SM_slug(spec):
    import spec_modes as SM
    return SM.slug(spec)


# (2026-12-12, GearCheck item 1, the Delegator's yes) Each raid, heal and tank gear point carries the set's own output and what one unit
# point adds to it, so the add-on can turn an item's gain in unit points into a percent of output: pct = gain x pct_per_point. Before,
# the Upgrades tab divided by the score of everything equipped, which read 2-3x high (Arcea's Spellweaver's Turban: 5.6% shown, 1.7-1.9%
# measured). The numbers come from the records the gear points were made from, matched by set content: raid, the page record's DPS
# (raidsim/page-tiers.json) and the unit's DPS weight (raidsim/addon-weights.json); tanks, the share of tank value one Stamina adds
# (characters/weights/<class>-tank[-easy].json); healers, heallab/heal-gear.json's capacity and capacity per healing point, only where its
# set and the point's measured stats are the same (else no fields: the point is listed in output_missing).
POINT_TIER = {"True Pre-BiS": "prebis", "Easy Pre-BiS": "dungeon"}
OUTPUT_FIELDS = ("output", "output_unit", "output_per_point", "pct_per_point")
HEAL_LAB_KEYS = ("intellect", "spirit", "healing", "mp5", "crit_gear")
OUTPUT_NOTE = (
    "Raid, heal and tank gear points carry four fields: output (the set's own output: DPS for a damage entry, the healer lab's healing "
    "capacity for a healer, 1 for a tank, whose tank value is taken as 1 in its own set), output_unit ('dps', 'capacity', 'tank_value'), "
    "output_per_point (the output one point of the entry's unit stat adds, in the output's own unit) and pct_per_point = output_per_point / "
    "output, a FRACTION of output per unit point (0.000756 means 0.0756% a point; not a percent). An item's share of output = its gain in "
    "unit points (sum of stat changes x values, caps applied as for the score) x pct_per_point; place the character between the two gear "
    "points as for the values (placement_note) and interpolate pct_per_point the same way. Measured at each point's own set, so a character "
    "far below the Easy Pre-BiS point reads low (its output is lower, so a point is worth a larger share). A point without the fields "
    "(output_missing says which and why) keeps the older share: gain over the score of everything equipped. output_vectors reproduce "
    "'expected' within 'tolerance'; the 'measured' vectors set the formula beside a simulator run of one character's swaps, and those "
    "marked known_miss are not expected to agree.")


def _set_sha(path, bag=None):
    """raidsim/page_setting.content_sha (as raid_points' copy): a set file's items, trailing empty slots dropped, with the hunter's bag."""
    import hashlib
    items = [x or {} for x in json.load(open(path, encoding="utf-8"))["items"]]
    while items and not items[-1]:
        items.pop()
    return hashlib.sha256(json.dumps({"items": items, "bag": bag}, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def _items_key(items):
    out = [(int((x or {}).get("id") or 0), int((x or {}).get("enchant") or 0)) for x in items]
    while out and out[-1] == (0, 0):
        out.pop()
    return out


def raid_point_set_problem(p, t, root=None):
    """None when a raid gear point's stat values (addon-weights.json) and its DPS (page-tiers.json) are of one set as it stands on disk,
    else what differs (2026-12-10; a test since 2026-12-14: characters/addon_set_guard_tests.py)."""
    root = root or ROOT
    if (p.get("set"), p.get("content_sha")) != (t.get("set"), t.get("content_sha")):
        return f"the DPS ({t.get('set')} {t.get('content_sha')}) and the weights ({p.get('set')} {p.get('content_sha')}) are not of one set"
    if _set_sha(root / p["set"], p.get("bag")) != t["content_sha"]:
        return f"{p['set']} has changed since both were measured"
    return None


def tank_point_set_problem(pw, t, g_set, root=None):
    """None when a tank gear point's values (weights/<class>-tank[-easy].json) were measured on the page record's set as it stands, else
    what differs. Since 2026-12-14 (the Delegator) the weights' own content_sha must be the page record's: the path alone had let values
    measured on an older version of a set pass, and only the pin check had caught it."""
    root = root or ROOT
    wset = (pw.get("gear") or "").replace("\\", "/")   # an absolute path of the checkout that measured it: compared from _reference/ on
    if wset[wset.find("_reference/"):] != t.get("set") or g_set != t.get("set"):
        return f"the weights' set {pw.get('gear')} is not the page record's {t.get('set')}"
    if not pw.get("content_sha"):
        return f"the weights carry no content_sha (measured before 2026-12-14): run characters/tank_weights.py again"
    if pw["content_sha"] != t.get("content_sha"):
        return f"the weights were measured on {t.get('set')} as {pw['content_sha']}, the page record's is {t.get('content_sha')}"
    if _set_sha(root / t["set"]) != t["content_sha"]:
        return f"{t['set']} has changed since the page record measured it"
    return None


def gear_outputs(o):
    """Adds OUTPUT_FIELDS to every raid, heal and tank gear point of `o` (in place) and returns output_missing, the healer points left
    without them. A raid or tank point whose records disagree on its set (path, content, simulator pin) stops the run."""
    INV_SIM = {v: k for k, v in SIM_STAT.items()}
    aw = json.loads(AW_FILE.read_text(encoding="utf-8"))["rows"]
    pt = json.loads((RAID / "page-tiers.json").read_text(encoding="utf-8"))
    hg = json.loads((DATA / "heallab" / "heal-gear.json").read_text(encoding="utf-8"))["specs"]
    hv = json.loads((DATA / "heallab" / "heal-values.json").read_text(encoding="utf-8"))["specs"]
    hve = HV_EASY.get("specs") or {}
    missing = []

    def stop(what):
        raise SystemExit(f"addon_values: output fields: {what}")
    for cls, c in o["classes"].items():
        for e in c.get("raid") or []:
            key = f"{cls}|{e['spec']}"
            a, row = aw.get(key), pt["rows"].get(key)
            if not a or not row or row.get("build") != e["build"] or a.get("build") != e["build"]:
                stop(f"{key}: the page record and the stat-value record do not both hold {e['build']}")
            for g in e.get("gear") or []:
                p, t = a["points"][g["label"]], row["tiers"][POINT_TIER[g["label"]]]
                why = raid_point_set_problem(p, t)
                if why:
                    stop(f"{key} {g['label']}: {why}")
                if p.get("pin") != pt.get("pin"):
                    stop(f"{key} {g['label']}: weights on simulator {p.get('pin')}, DPS on {pt.get('pin')}")
                w = (p.get("weights") or {}).get(INV_SIM[e["unit"]])
                if not w or not t.get("dps"):
                    stop(f"{key} {g['label']}: no DPS or no {e['unit']} weight")
                opp = round(w, 6)
                g.update(output=round(t["dps"], 2), output_unit="dps", output_per_point=opp, pct_per_point=round(opp / round(t["dps"], 2), 10))
        te = c.get("tank")
        if te:
            key = f"{cls}|{'Feral Combat' if cls == 'druid' else 'Protection'} (tank)"
            row = pt["rows"].get(key)
            if not row or row.get("build") != te["build"]:
                stop(f"{key}: the page record does not hold {te['build']}")
            for g in te.get("gear") or []:
                pw = json.loads((HERE / "weights" / f"{cls}-tank{'' if g['label'] == 'True Pre-BiS' else '-easy'}.json").read_text(encoding="utf-8"))
                t = row["tiers"][POINT_TIER[g["label"]]]
                why = tank_point_set_problem(pw, t, g["set"])
                if why:
                    stop(f"{key} {g['label']}: {why}")
                if pw.get("pin") != pt.get("pin") or pw.get("build") != te["build"]:
                    stop(f"{key} {g['label']}: weights of {pw.get('build')} on {pw.get('pin')}, page record on {pt.get('pin')}")
                s = round(pw["share_per_point"]["stamina"], 8)
                g.update(output=1.0, output_unit="tank_value", output_per_point=s, pct_per_point=s)
        for e in c.get("heal") or []:
            key = f"{cls}|{e['spec']}"
            h = hg.get(key) or {}
            for g in e.get("gear") or []:
                lst = POINT_TIER[g["label"]]
                w = (h.get("weights") or {}).get(lst) or {}
                st = ((hv if g["label"] == "True Pre-BiS" else hve).get(key) or {}).get("stats") or {}
                s = (h.get("sets") or {}).get(lst) or {}
                why = None
                if h.get("build") != e["build"]:
                    why = f"heal-gear.json holds {h.get('build')}, the entry {e['build']}"
                elif s.get("gear") != g["set"] or not w.get("weights"):
                    why = f"heal-gear.json measured no weights in {g['set']}"
                elif _items_key(s["items"]) != _items_key(json.load(open(ROOT / g["set"], encoding="utf-8"))["items"]):
                    why = f"{g['set']} changed since heal-gear.json measured it"
                elif any(abs(float(st.get(k, 0)) - float(w["gear"].get(k, 0))) > 1e-9 for k in HEAL_LAB_KEYS):
                    why = ("the point's values were measured at " + ", ".join(f"{k} {st.get(k)}" for k in HEAL_LAB_KEYS) + "; heal-gear.json's "
                           "capacity per point at " + ", ".join(f"{k} {w['gear'].get(k)}" for k in HEAL_LAB_KEYS))
                pv = (hv if g["label"] == "True Pre-BiS" else hve).get(key) or {}
                if why and pv.get("healing_per_point") is not None and pv.get("build") == e["build"] and \
                        addon_privacy.rel(pv.get("gear") or "", ROOT) == g["set"]:
                    # (2026-12-14, the Delegator: every heal point carries the output fields) heal_values.py measured this point's
                    # capacity and its capacity per healing point in this very set (the point's own stats): those are the fields
                    cap, opp = round(pv["capacity_exact"], 6), float(f"{pv['healing_per_point']:.6g}")
                    g.update(output=cap, output_unit="capacity", output_per_point=opp, pct_per_point=float(f"{opp / cap:.6g}"))
                    print(f"output fields: {key} {g['label']} from heal-values ({why})", flush=True)
                    continue
                if why:
                    missing.append({"class": cls, "spec": e["spec"], "point": g["label"], "why": why})
                    print(f"output fields: {key} {g['label']} left without: {why}", flush=True)
                    continue
                cap, opp = round(w["capacity"], 6), w["weights"]["healing"]["w"]
                opp = float(f"{opp:.6g}")
                g.update(output=cap, output_unit="capacity", output_per_point=opp, pct_per_point=float(f"{opp / cap:.6g}"))
    return missing


ARMOR_SLOTS = (0, 4, 6, 8, 2, 9, 7, 5, 3, 1)   # head, chest, hands, legs, shoulders, feet, waist, wrist, back, neck: no ring, trinket or weapon


def _item_keys(db, iid, stat):
    """An item's stats from the simulator's database in this file's keys: spell damage and healing equal -> spell_power, more healing ->
    spell_healing and spell_damage (the healing items' two lines), more damage None (the vectors keep to items whose tooltip lines map one to one)."""
    so = (db[iid].get("scalingOptions") or {}).get("0") or {}
    raw = {stat.get(int(k)): v for k, v in (so.get("stats") or {}).items()}
    sd, hp = raw.pop("StatSpellDamage", 0), raw.pop("StatHealingPower", 0)
    if sd > hp:
        return None
    out = {SIM_STAT[k]: v for k, v in raw.items() if k in SIM_STAT}
    if sd == hp:
        if sd:
            out["spell_power"] = sd
    else:   # a healing item: "+N Spell Healing" with a third as a separate "+N Spell Damage" line (the file's note)
        out["spell_healing"] = hp
        if sd:
            out["spell_damage"] = sd
    return out


ARCEA = {   # (2026-12-12) one character's measured swaps: her Fire talents in her worn gear, the Fire page's setting, 12,000 fights a seed
    "who": "a level-60 Fire mage (the Fire page's talents) in her own pre-raid gear, 714 DPS in the page setting",
    "hit_rating": 20,
    "swaps": [
        ("Spellweaver's Turban", 22267, 10041, [0.0170, 0.0187], None),
        ("Rockfury Bracers", 21186, 16703, [0.0233, 0.0244], None),
        ("Sageblade", 22383, 11922, [0.0409, 0.0420],
         "the formula reads 3.5-3.6% at the two points: she is far below the Easy Pre-BiS point (714 DPS against 814), where a unit point "
         "is a larger share of output; placing her below the Easy point is not in the rule"),
        ("Channeler's Ring", 272406, 7553, [0.0184, 0.0190],
         "replaces Band of the Unicorn (in the other ring slot, over Songstone of Ironforge: +0.64% / +0.76%); the ring adds 14 Intellect "
         "and her set holds 110 against the points' 134 and 172, so Intellect is worth more to her than at either point (the Turban and "
         "the Bracers, which each take 10-11 Intellect away, read a little high for the same reason)"),
        ("Weakness Analyzer", 272438, 22268, [0.0054, 0.0074],
         "replaces Draconic Infused Emblem, whose worth is its Use effect (35 spell damage and healing for 10 s) and whose stats score 0; "
         "the effect is worth about 0.7% here (in the other trinket slot, over Eye of the Beast: -0.50% / -0.45%)"),
    ]}


def output_vectors(o):
    """One listed swap per raid and tank entry at its True Pre-BiS point and per healer point with fields (the list's item over the Easy
    Pre-BiS list's item in the first armor slot where they differ, neither carrying hit or expertise), and ARCEA's measured swaps at both
    Fire points beside what the simulator measured."""
    import argparse
    sys.path.insert(0, str(RAID))
    import gear_tiers as GT
    GT.G.R.set_game("forever")
    db, _ = GT.load_db(GT.G.R.repo_path(argparse.Namespace(repo=None)))
    out = []

    def swap(cls, spec_key, e, g, mode):
        L = (o.get("lists") or {}).get(cls, {}).get(spec_key) or {}
        for s in ARMOR_SLOTS:
            a, b = (L.get("true_prebis") or {}).get(str(s)), (L.get("easy_prebis") or {}).get(str(s))
            if not a or not b or a[0][0] == b[0][0] or a[0][0] not in db or b[0][0] not in db:
                continue
            new, old = _item_keys(db, a[0][0], GT.G.STAT), _item_keys(db, b[0][0], GT.G.STAT)
            if new is None or old is None or any(k in x for x in (new, old) for k in ("hit_rating", "expertise_rating")):
                continue
            gain = sum((new.get(k, 0) - old.get(k, 0)) * g["values"].get(k, 0.0) for k in set(new) | set(old))
            return {"name": f"{cls} {mode} {spec_key}: slot {s}", "mode": mode, "class": cls, "spec": e["spec"], "point": g["label"],
                    "old": {"item": b[0][0], "stats": old}, "new": {"item": a[0][0], "stats": new}, "pct_per_point": g["pct_per_point"],
                    "gain_unit_points": round(gain, 6), "expected": round(gain * g["pct_per_point"], 8), "tolerance": TOLERANCE}
        return None
    for cls, c in o["classes"].items():
        ents = [("raid", e, e["spec"]) for e in c.get("raid") or []] + [("heal", e, f"{e['spec']} (heal)") for e in c.get("heal") or []]
        if c.get("tank"):
            ents.append(("tank", c["tank"], f"{'Feral Combat' if cls == 'druid' else 'Protection'} (tank)"))
        for mode, e, sk in ents:
            for g in e.get("gear") or []:
                if "pct_per_point" not in g or (mode != "heal" and g["label"] != "True Pre-BiS"):
                    continue
                v = swap(cls, sk, e, g, mode)
                if v is None:
                    raise SystemExit(f"addon_values: output vectors: no listed swap for {cls} {sk} {g['label']}")
                out.append(v)
    fire = next(e for e in o["classes"]["mage"]["raid"] if e["spec"] == "Fire")
    for name, new_id, old_id, meas, miss in ARCEA["swaps"]:
        new, old = _item_keys(db, new_id, GT.G.STAT), _item_keys(db, old_id, GT.G.STAT)
        for g in fire["gear"]:
            caps = caps_for("raid", g["values"], True, hit_cur=ARCEA["hit_rating"] / RATINGS["hit_rating"])
            gain = delta(g["values"], old, new, caps)
            v = {"name": f"measured: {name} at {g['label']}", "mode": "raid", "class": "mage", "spec": "Fire", "point": g["label"],
                 "character": ARCEA["who"], "current_hit_rating": ARCEA["hit_rating"], "caps": caps,
                 "old": {"item": old_id, "stats": old}, "new": {"item": new_id, "stats": new}, "pct_per_point": g["pct_per_point"],
                 "gain_unit_points": round(gain, 6), "expected": round(gain * g["pct_per_point"], 8), "tolerance": TOLERANCE,
                 "measured": meas}
            if miss:
                v["known_miss"] = miss
            out.append(v)
    return out


def outputs_only():
    """(2026-12-12) Adds the output fields, output_missing, output_note and output_vectors to the values file as it stands, changing
    nothing else in it (checked byte for byte: the file without the new keys must equal the file before), so a push changes no value the
    add-on reads today. The next full run (main) writes the same fields."""
    p = OUT / "forever-gear-values.json"
    before = p.read_text(encoding="utf-8")
    o = json.loads(before)
    if any(k in o for k in ("output_note", "output_missing", "output_vectors")):
        raise SystemExit("addon_values --outputs-only: the file already has the output fields")
    o["output_missing"] = gear_outputs(o)
    o["output_note"] = OUTPUT_NOTE
    o["output_vectors"] = output_vectors(o)
    strip = json.loads(json.dumps(o))
    for k in ("output_missing", "output_note", "output_vectors"):
        strip.pop(k)
    for c in strip["classes"].values():
        for mode in ("raid", "heal", "tank"):
            ents = c.get(mode) or []
            for e in ([ents] if isinstance(ents, dict) else ents):
                for g in e.get("gear") or []:
                    for k in OUTPUT_FIELDS:
                        g.pop(k, None)
    if json.dumps(strip, indent=1) + "\n" != before:
        raise SystemExit("addon_values --outputs-only: the file without the new fields is not byte-equal to the file before; nothing written")
    addon_privacy.check(o, p.name)
    p.write_text(json.dumps(o, indent=1) + "\n", encoding="utf-8", newline="\n")
    n = sum(1 for c in o["classes"].values() for m in ("raid", "heal", "tank") for e in (([c[m]] if isinstance(c.get(m), dict) else c.get(m)) or [])
            for g in e.get("gear") or [] if "pct_per_point" in g)
    print(f"wrote {p.relative_to(ROOT)}: output fields on {n} gear points, {len(o['output_missing'])} healer points without, "
          f"{len(o['output_vectors'])} output vectors; every other byte as before")


def main():
    below = json.loads((RAID / "hit-below-cap.json").read_text(encoding="utf-8")) if (RAID / "hit-below-cap.json").exists() else {}
    page = json.loads((RAID / "page-stat-weights.json").read_text(encoding="utf-8")).get("specs", {}) if (RAID / "page-stat-weights.json").exists() else {}
    hp = DATA / "heallab" / "heal-values.json"
    hv = json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else {}
    werr = json.loads(WERR_FILE.read_text(encoding="utf-8")) if WERR_FILE.exists() else {}
    o = {"version": VERSION, "made": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "status": "", "ratings_per_percent": RATINGS,
         "caps": CAPS, "not_scored": NOT_SCORED,
         "note": ("Class keys: the client's classFile, lowercased. Leveling: values are seconds per kill one point saves (fight lab), per "
                  "level (every 5 from 10 to 60: interpolate; below 10 the level-10 numbers) and per gear point. Two gear points per level: "
                  "'standard' (the lab's standard gear) and 'best Forever set'; each carries item_stats, the set's summed item stats in "
                  "these keys (hit and expertise left out). Place the character between them by its own items (preferred): share = "
                  "delta(standard values, standard item_stats, your summed item stats without hit and expertise) / delta(standard "
                  "values, standard item_stats, best item_stats), clamped 0-1, computed at each of the two levels around yours; values "
                  "and seconds_per_kill = standard + share x (best - standard). Fallback: interpolate on the character's own total of "
                  "the level's unit stat, clamped. Each level says caster (true: the spell hit cap; false: the melee cap). An item's gain = sum of (new - old) x value, its share of "
                  "faster kills = gain / seconds_per_kill. Raid, heal and tank values: worth per point with the unit stat = 1 (1 Spell "
                  "Power, attack power, healing power or Stamina); an item's share = its score change over the score of everything "
                  "equipped. Spell lines map one to one: '+N Spell Power' -> spell_power, '+N Spell Damage' -> spell_damage, '+N Spell "
                  "Healing' -> spell_healing, '+N Frost Spell Damage' -> frost_damage; count every line the tooltip lists (healing items "
                  "list a third as a separate Spell Damage line). mp5 = the client's mana regeneration. Ratings per rating point, keyed "
                  "by the stat keys (flat at every level). Hit counts only up to the cap (caps; the character's current hit with the "
                  "replaced item's taken off): leveling hit_rating, raid hit_rating_below_cap. Rings and trinkets: the new item replaces "
                  "the one that scores less. Values are clamped at 0. test_vectors: reproduce 'expected' within 'tolerance'. Models of "
                  "the beta (fight lab, raid simulator, healer lab), not measurements."),
         "classes": {}}
    for cls in CLASSES:
        rp = raid_points(cls)   # (2026-12-01) the page picks' two gear points
        if rp is None:   # (2026-12-10, the Delegator's (3)) no silent fallback to the older readings (page-stat-weights.json, 2026-11):
            raise SystemExit(f"addon_values: {cls} has no rows in raidsim/addon-weights.json: run raidsim/addon_weights.py {cls}; "
                             "the older readings (raid(), page-stat-weights.json) are not a fallback")   # the same failure as lesson 4t
        o["classes"][cls] = {"leveling": leveling(cls), "raid": rp, "heal": heal(cls, hv),
                             "tank": tank(cls, werr)}
        print(f"{cls}: {len(o['classes'][cls]['leveling'])} leveling builds, {len(o['classes'][cls]['raid'])} raid specs, "
              f"{len(o['classes'][cls]['heal'])} healer specs, tank {'yes' if o['classes'][cls]['tank'] else 'no'}", flush=True)
    # exact-tie defaults for the raid and heal lists too (Addons, 2026-11-13: a priest halfway between Holy and Discipline): the healer
    # spec with the highest healer-lab capacity, the damage spec with the highest full-raid DPS in its BiS set (the ML records' comparison, else raidsim/pawn-raid-compare.json)
    rc = json.loads((RAID / "pawn-raid-compare.json").read_text(encoding="utf-8")) if (RAID / "pawn-raid-compare.json").exists() else {"rows": []}
    dps = {(x["class"], x["spec"]): x["ours_dps"] for x in rc["rows"]}
    # 2026-11-18 (page-audit Q4): the ML records' own full-raid comparison in the BiS set first (the best of the builds it races; every
    # ML final refreshes it), the Pawn comparison where a spec has none: pawn-raid-compare.json was of 2026-11-13, before the 11-16
    # re-pin, and on current numbers the rogue's default was the Assassination/Combat hybrid where Assassination leads by 4.7%
    for f in sorted((RAID / "ml").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        cmp_ = next((c for c in (d.get("compare_raid"), d.get("compare")) if isinstance(c, dict) and c.get("setting") == "raid"), None)
        best = max((v["dps"] for v in ((cmp_ or {}).get("dps") or {}).values() if isinstance(v, dict) and v.get("dps")), default=None)
        if best and d.get("class") and d.get("spec"):
            dps[(d["class"], d["spec"])] = best
    for cls, c in o["classes"].items():
        if c["heal"]:
            best = max(c["heal"], key=lambda e: (hv.get("specs") or {}).get(f"{cls}|{e['spec']}", {}).get("capacity", 0))
            for e in c["heal"]:
                e["default"] = e is best
        if c["raid"]:
            best = max(c["raid"], key=lambda e: dps.get((cls, e["spec"]), 0))
            for e in c["raid"]:
                e["default"] = e is best
    todo = [e["build"] for c in o["classes"].values() for e in c["leveling"] if not e.get("final")]
    parts = [f"{len(todo)} leveling builds still hold the first pass's noisy small-step numbers" if todo else "",
             "healer values not measured yet" if not hv else "",
             "" if all(len(lv["gear"]) > 1 for c in o["classes"].values() for e in c["leveling"] for lv in e.get("levels", {}).values())
             else "some leveling levels have one gear point only (the lab's standard gear)"]
    o["status"] = ("preliminary: " + "; ".join(x for x in parts if x)) if any(parts) else (
        "complete: two gear points per leveling level (the lab's standard gear and each level's best Forever set), raid, heal and tank values")
    o["test_vectors"] = test_vectors(o)
    # talent transforms (2026-11-14): the add-on re-states each entry's values for the player's own talent ranks
    for cls, c in o["classes"].items():
        for mode in ("leveling", "raid", "heal", "tank"):
            ents = c.get(mode) or []
            for e in ([ents] if isinstance(ents, dict) else ents):
                e["forms"] = entry_forms(cls, mode, e)
    o["talent_transforms"] = {cls: talent_transforms(cls) for cls in CLASSES}
    o["talent_note"] = (
        "Talents that change what a stat is worth, per class (talent_transforms: kind, per_rank percentages read from each rank's tooltip, "
        "stat / from / to / form). Each entry's values were measured with its own talents (leveling: levels.<L>.talents; raid, heal, tank: "
        "talents); re-state them for the player's own ranks before scoring. Per stat S: p = sum of S's stat_pct, c = S's convert "
        "fractions (S -> T); own = v[S] - (1 + p_build) x sum(c_build x v[T]); v'[S] = own x (1 + p_player) / (1 + p_build) + (1 + "
        "p_player) x sum(c_player x v[T]); Intellect's own part also x (1 + mana_player) / (1 + mana_build). Then v'[stamina] x (1 + "
        "health_player) / (1 + health_build), v'[armor] x armor ratio, v'[oh_weapon_dps] x off-hand ratio. A transform with form "
        "applies only to an entry whose forms list it. Fraction for rank k: per_rank[k - 1] / 100 (0 at rank 0; the last number above "
        "the table). Use v[T] as measured. Intellect's mana scaling applies whenever a mana_pct transform is live, with or without an "
        "Intellect stat_pct or convert. Clamp at 0 and round to 5 decimals only the values re-stated; every other value stays exactly "
        "as measured. talent_vectors: reproduce expected within tolerance (1e-5: expected is rounded to 5 decimals). A first-order "
        "re-statement, not a new measurement.")
    o["talent_vectors"] = talent_vectors(o)
    o["piercing_vectors"] = pierce_vectors(o)
    o["unit_vectors"] = unit_vectors(o)
    o["placement_vectors"] = placement_vectors(o)   # (2026-12-01) a character between a raid, heal or tank entry's two gear points
    o["placement_note"] = ("Raid, heal and tank entries carry two gear points (gear: True Pre-BiS, Easy Pre-BiS). Place the character "
                           "by its own items as the leveling entries do, with Easy as the low point: share = delta(Easy values, Easy "
                           "item_stats, your summed item stats) / delta(Easy values, Easy item_stats, True item_stats), hit and "
                           "expertise left out, clamped 0-1; values = Easy + share x (True - Easy). placement_vectors reproduce it.")   # (2026-12-01) the same item's share in the new unit and the old one: identical   # (2026-12-01) each caster entry's piercing block at P = 0, 4, 15 and 50
    # (2026-12-01, the Addons session's shapes B-H) the record-made block: lists, unobtainable, item_values, sets, weapons,
    # type_conditioned, ranged_haste_pct and its note (characters/addon_block.py); new keys only, so GearCheck 0.2.5 reads the file as before
    import addon_block
    o.update(addon_block.block())
    # (2026-12-12, GearCheck item 1) each raid, heal and tank gear point's output and output per unit point (OUTPUT_NOTE)
    o["output_missing"] = gear_outputs(o)
    o["output_note"] = OUTPUT_NOTE
    o["output_vectors"] = output_vectors(o)
    o.update(item_effects())   # (2026-12-14, stage D) only once deep-runs/d1214/item-effects.json exists
    OUT.mkdir(exist_ok=True)
    p = OUT / "forever-gear-values.json"
    addon_privacy.check(o, p.name)
    p.write_text(json.dumps(o, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {p.relative_to(ROOT)}: {o['status']}; {len(o['test_vectors'])} test vectors")
    # The rest-cue file from the same page picks (rest_cues.py, 2026-11-16): the RestCue add-on finds a character's spec through GearCheck's
    # leveling build, so the two files are written together and their build ids never diverge. Its own process (it loads the fight lab's
    # run.py); a failure there leaves forever-rest-cues.json as it was and never blocks the gear values.
    import subprocess
    rc = subprocess.run([sys.executable, "-u", str(HERE / "rest_cues.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = ((rc.stdout or "") + (rc.stderr or "")).strip().splitlines()
    print(("rest cues: " if rc.returncode == 0 else f"WARNING: rest_cues.py failed (rc {rc.returncode}); forever-rest-cues.json left as it was: ")
          + (tail[-1] if tail else ""))
    # (2026-12-10, the Delegator: "every addon_values write is followed by addon_levels; make that one command or a refusal") GearCheck's
    # leveling data files score their check vectors on this file: they are made again here, all nine, and the run refuses to finish while
    # any of them names another values file (on 2026-12-10 the files of 12-05 failed four of Addons' 410 checks against the new values)
    levels(o["made"])


ITEM_EFFECTS_NOTE = (
    "item_effects (stage D, 2026-12-14): each simulated item effect's worth (a proc, an on-use, a conditional equip bonus) in points of the "
    "entry's unit stat, at the raid and tank gear points (damage and tanks; none for healers or leveling, whose labs play no item effects). "
    "Measured in the page setting, 12,000 fights on two seeds: the set with the item against the set with the slot's best effect-free item "
    "(an empty slot only for a relic with no effect-free relic), less the stat difference at the point's weights, over the unit stat's "
    "weight. points: the effect alone, to add to the item's stat score; se: one standard error (the seeds and the weights); noise true: "
    "within 2 errors of 0, count it as 0 (too small to measure). An item listed in item_effects_not_modelled has an effect the simulator "
    "does not play: not counted. Place the player between the two points as the stat values are placed.")


def item_effects():
    """{"item_effects", "item_effects_not_modelled", "item_effects_note"} from stage D's record, each point only while its set is the list
    block's set on disk and its pin the simulator's; {} without the record."""
    f = ROOT / "_reference" / "data" / "deep-runs" / "d1214" / "item-effects.json"
    if not f.exists():
        return {}
    sys.path.append(str(DATA))
    import d_blocks as DB
    sys.path.append(str(RAID))
    import setup as SETUP
    pin = SETUP.GAMES["forever"]["commit"][:9]
    rec = json.loads(f.read_text(encoding="utf-8"))
    out, nm, dropped = {}, set(), []
    for k, p in sorted((rec.get("points") or {}).items()):
        if not p.get("done"):
            continue
        sk = f"{p['class']}|{p['spec']}" + ("|tank" if p.get("tank") else "")
        blk = next((x for x in DB.blocks([sk]) if x["lk"] == p["list"]), None)
        if not blk or DB.block_sha(blk) != p.get("set_sha") or p.get("pin") != pin:
            dropped.append(k)
            continue
        out.setdefault(sk, {})[p["label"]] = {
            "set_sha": p["set_sha"], "pin": p["pin"], "unit": p["unit"],
            "items": {i: {"points": v["points"], "se": v["se"], "noise": v["noise"], "kind": v["kind"]} for i, v in sorted(p["items"].items())}}
        nm |= set(p.get("not_modelled") or [])
    if dropped:
        print(f"WARNING: item_effects: {len(dropped)} points left out (their set or pin changed since): {', '.join(dropped[:6])}")
    print(f"item_effects: {sum(len(v) for v in out.values())} points over {len(out)} specs; {len(nm)} not-modelled items")
    return {"item_effects": out, "item_effects_not_modelled": sorted(nm), "item_effects_note": ITEM_EFFECTS_NOTE}


def levels(made):
    import subprocess
    bad = []
    for cls in LEVEL_CLASSES:
        r = subprocess.run([sys.executable, "-u", str(HERE / "addon_levels.py"), cls, "--write"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        f = OUT / f"forever-gear-leveling-{cls}.json"
        got = json.loads(f.read_text(encoding="utf-8")).get("values_made") if f.exists() else None
        if r.returncode or got != made:
            bad.append(f"{cls} (rc {r.returncode}, scored on {got}): {((r.stderr or r.stdout or '').strip().splitlines() or [''])[-1]}")
    if bad:
        raise SystemExit("addon_values: forever-gear-values.json written, but these leveling data files do not match it; do not hand the "
                         "files over: " + "; ".join(bad))
    print(f"leveling data files: {len(LEVEL_CLASSES)} made again on the values of {made}")


if __name__ == "__main__":
    if "--outputs-only" in sys.argv:   # (2026-12-12) add the output fields to the file as it stands; nothing else changes
        outputs_only()
    else:
        main()
