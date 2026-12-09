"""Shaman module for the fight lab (Enhancement leveling with a slow two-hander).

Spell ranks are read from `_reference/data/forever-spells/shaman.json` (the snapshot `data_build.BUILD` names); talent numbers from
each rank's tooltip in `_reference/data/forever-talents/shaman.json`. Blizzard's notes of 2026-11-02 (client 1.60.1.70753) raised
Lightning Bolt and Chain Lightning without numbers per rank and the export kept the old texts: `lightning_1102` fills them in
(LB_CLASSIC_SHARE, CL_LB_DAMAGE, CL_LB_MANA below). Weapon damage uses a quest-green two-hander by level,
attack power from the client's base stats (2 AP per Strength) plus the weapon imbue (Rockbiter's attack power, or Windfury's
extra attacks from 30).

Playstyle `enhancement-dps` (the scorer's model id, used for leveling): Lightning Shield (Water Shield when talented and low on
mana) and the weapon imbue kept up, Searing Totem dropped at the pull, a Lightning Bolt while the mob walks in, then Stormstrike,
Earth Shock (buffed by Stormstrike), Flame Shock while mana allows and instant Maelstrom Lightning Bolts between white swings;
Stoneclaw Totem and a Lesser Healing Wave when low, Nature's Swiftness + Healing Wave in an emergency; Reincarnation makes a
death cheap once an hour. Between fights: heals back to 80% health, water below 35% mana.
"""
import copy
import dataclasses
import json
import pathlib
import re

from engine import parse_interrupt, BaseModule, Player, Spell, Weapon
from tables import (DEATH_TIME, GCD, MELEE_RANGE, PARTIAL_RESIST_LOSS, SPELL_HIT_CAP, WEAPON_SPEED, class_attack_power, class_base_health,
                    class_base_mana, class_base_stats, class_dodge, class_health_regen_tick, class_mana_regen_tick, class_melee_crit,
                    class_spell_crit, gear_stats, rank_amounts, spell_miss, weapon_dps)

ROOT = pathlib.Path(__file__).resolve().parents[3]
SPELLBOOK = json.load(open(ROOT / "_reference/data/forever-spells/shaman.json", encoding="utf-8"))
import tables as _tables  # noqa: E402
SPELLBOOK = _tables.trainer_ranks_only(SPELLBOOK)   # no class-book ranks (2026-11-19, the audit's H18)
LS_OFFICIAL = True   # Lightning Shield's orbs: can miss, cannot crit (the official simulator; H19); False = the lab before
TREE = json.load(open(ROOT / "_reference/data/forever-talents/shaman.json", encoding="utf-8"))

NUM = re.compile(r"(\d+(?:\.\d+)?)")
# "inflicts": Fire Nova ("Instantly inflicts 413 to 459 fire damage to enemies within 10 yd of your active Fire totem"), which parsed to 0
# damage until 2026-10-09 (the AoE variant paid 520 mana a cast for nothing)
DMG = re.compile(r"(?:for|causing|dealing|inflicts) (\d[\d,]*) to (\d[\d,]*) (\w+) damage")
# Magma Totem: "... for 20 sec that causes 73 Fire damage to creatures within 8 yards every 2 seconds" (0 damage until 2026-10-09)
MAGMA = re.compile(r"for (\d+) sec that causes (\d+) Fire damage to creatures within (\d+) yards every (\d+) seconds")
FLAME = re.compile(r"causing (\d[\d,]*) Fire damage immediately and (\d[\d,]*) Fire damage over (\d+) sec")
HEAL = re.compile(r"Heals (?:a|the) friendly target for (\d[\d,]*) to (\d[\d,]*)")
HOT = re.compile(r"Heals a friendly target for (\d[\d,]*) over (\d+) sec")   # Riptide since 2026-11-02 (heal over time only; not cast solo)
ROCK = re.compile(r"increasing melee attack power by (\d+)")
# Windfury Weapon's proc aura (439431) has a 1.5 sec ProcCategoryRecovery (the old fork's weapon_imbues.go, from the client data; the
# tooltip does not say): no second proc within 1.5 s (audit 2026-10-18 #73; before, every landed hit rolled)
WF_ICD = 1.5
WIND = re.compile(r"(\d+)% chance of granting you (\d) extra attacks with (\d+) extra melee attack power")
FLAME_W = re.compile(r"Each (?:main hand )?hit causes (\d+) to (\d+) additional Fire damage")   # Flametongue Totem ranks 2-4: "Each main hand hit" (lint, 2026-10-18)
# Flametongue Weapon's damage by weapon speed: the tooltip's X to Y spans swings of 1.3 to 4.0 s, linear in the speed (the raid simulator's
# weapon_imbues.go: 16344's m1 per 100 s of swing plus 10444's base; every main-hand hit, no roll)
FT_SPEEDS = (1.3, 4.0)
FROST_W = re.compile(r"Each hit has a chance of causing (\d+) additional Frost damage")
# Frostbrand Weapon's chance: 9 procs a minute of swinging, an ASSUMPTION (the tooltip says "a chance"; the raid simulator's
# spell_overrides.go carries Classic's 9 as "Vanilla value - verify in-game"); the 25% slow is not modelled (mobs run only in a sensitivity)
FROSTBRAND_PPM = 9.0
SHIELD = re.compile(r"struck for (\d+) Nature damage")
SEARING = re.compile(r"for (\d+) sec that repeatedly attacks an enemy within (\d+) yards for (\d+) to (\d+) Fire damage")
CLAW = re.compile(r"Stoneclaw Totem with (\d+) health at the feet of the caster for (\d+) sec")
SLOW = re.compile(r"slowing movement speed by (\d+)%\. Lasts (\d+) sec")
COEF = re.compile(r"([\d.]+)% of spell power \((\w+(?: \w+)?)\)")
NORM = re.compile(r"(\d+)% (?:normalized )?weapon damage")   # Stormstrike; the export of 2026-11-27 dropped "normalized" from the text, but the
# simulator's spell data (496baf7f1, stormstrike.go: effect 1 a normalized main-hand strike) keeps it: still read as normalized
NORMALIZED_2H = 3.3   # Classic's normalized speed of a two-hander (the client's rule for "normalized weapon damage")
BOLT = re.compile(r"for (\d[\d,]*) to (\d[\d,]*) Nature damage")
# Lightning Bolt and Chain Lightning, Blizzard's notes of 2026-11-02 (client 70753): "Lightning Bolt: Base damage of all ranks increased, with
# larger percentage increases on the higher ranks. Max rank was increased by 80%. Each rank's new base damage is roughly 78% of the base
# damage as the Classic Era version (but cast time is lower than Classic Era)"; "Chain Lightning cast time increased to 2.5 seconds. Primary
# target base damage increased to approximately 145% of comparable rank Lightning Bolt base damage. Mana cost increased to approximately 225%
# of comparable rank Lightning Bolt Mana cost." No per-rank numbers: talentsforever.com's 2026-11-03 export keeps the old texts (Lightning
# Bolt rank 10 189 to 211, Chain Lightning rank 4 119 to 133 for 315 mana) and changed only Chain Lightning's cast. Our reading: each
# Lightning Bolt rank deals 78% of its Classic Era damage (from the export's Classic text) or its old Forever damage, whichever is higher
# (ranks 1-3 keep theirs; rank 10 334 to 371, +76% where the notes say 80%); a Chain Lightning rank deals 145% and costs 225% of the
# highest Lightning Bolt rank taught at its level (rank 4 at 56: 484 to 538 for 495 mana). max() keeps a later export's real numbers.
LB_CLASSIC_SHARE = 0.78
CL_LB_DAMAGE = 1.45
CL_LB_MANA = 2.25
# the live client's Chain Lightning costs by rank (SpellPower, wago.tools build 1.60.1.70862: ids 421, 930, 2860, 10605), taken when
# tables.CL_CLIENT is on (2026-11-21; the export's cost field is the pre-notes 145/200/250/315 and live_spells.py takes descriptions only)
CL_CLIENT_COST = {1: 245, 2: 360, 3: 425, 4: 495}

# Lightning and Water Shield: "Only one ball/globe will fire every few seconds": 3.5 s, as the healer lab (heallab/shaman.py
# WATER_SHIELD_ICD) and the raid simulator (sim/shaman/shields.go at db4d14a); 3.0 s before 2026-10-18 (audit 2026-10-18 #73).
SHIELD_ICD = 3.5
# Totemic Recall (a trained spell, 70425: "giving you 25% of the mana required to cast each totem destroyed"): not cast. Between fights
# it returns a quarter of one Searing Totem's cost (about 40 mana at 60) for a global cooldown; drinking restores more in that time
# (audit 2026-10-18 #25).
TALENT_SPELLS = {"Stormstrike": "Stormstrike", "Rage of the Farseer": "Rage of the Farseer", "Water Shield": "Water Shield", "Mana Tide Totem": "Mana Tide Totem",
                 "Nature's Swiftness": "Nature's Swiftness", "Riptide": "Riptide", "Lightning Mastery": "Lightning Mastery"}
# 2026-11-02 notes (client 70753): Lava Burst left the game (Call of Thunder, +5% crit for Lightning Bolt and Chain Lightning, takes its
# cell) and Elemental Mastery is Lightning Mastery (same effect: 15 s of Lightning Bolt 0.5 s faster and no Chain Lightning cooldown).


def _num(s):
    return float(s.replace(",", ""))


def _seconds(s):
    m = re.search(r"([\d.]+)\s*(sec|min)", s or "")
    if not m:
        return 0.0
    return float(m.group(1)) * (60 if m.group(2) == "min" else 1)


def load_spellbook():
    book = {}
    for tab in SPELLBOOK["tabs"]:
        for sp in tab["spells"]:
            for r in sp["ranks"]:
                txt = (r.get("text") or "").replace("\n", " ")
                cost_txt = (r.get("cost") or "").replace(",", "")   # a cost of 1,000 or more read as 1 before 2026-10-18 (audit #30)
                cost = _num(NUM.search(cost_txt).group(1)) if NUM.search(cost_txt) else 0.0
                cast_txt = (r.get("cast") or "").lower()
                cast = 0.0 if "instant" in cast_txt or not cast_txt else _seconds(cast_txt)
                coefs = {k: float(v) / 100 for v, k in COEF.findall(r.get("coefficient") or "")}
                rm = re.search(r"(\d+) yd range", r.get("range") or "")
                name = sp["name"]
                s = Spell(name=name, school=(r.get("school") or "nature").lower(), rank=int(NUM.search(r.get("rank") or "1").group(1)) if NUM.search(r.get("rank") or "") else 1,
                          level=int(r.get("level") or 1), cost=cost, cast=cast, cooldown=_seconds(r.get("cooldown")),
                          range=_num(rm.group(1)) if rm else 0.0, coef=coefs.get("direct", 0.0), tags=("cost_pct",) if "base mana" in cost_txt else ())
                s.text = txt
                s.interrupt = parse_interrupt(txt)
                s.classic_text = ((r.get("classic") or {}).get("text") or "").replace("\n", " ")
                dm, fs, he, rk, wf, ft, sh, se, cl, sl, mg = (rx.search(txt) for rx in (DMG, FLAME, HEAL, ROCK, WIND, FLAME_W, SHIELD, SEARING, CLAW, SLOW, MAGMA))
                if name == "Stormstrike":   # 70753: "Instantly strike for 150% normalized weapon damage" (100% unnormalized before)
                    nm = NORM.search(txt)
                    pct = float(nm.group(1)) / 100 if nm else 1.0
                    s.kind, s.weapon_pct, s.school = "melee", pct, "physical"
                    if nm:   # normalized: the attack power part counts NORMALIZED_2H s, not the weapon's speed (engine.weapon_damage uses
                        #       the speed): the difference comes off through the attack power coefficient
                        s.coef = -pct * (WEAPON_SPEED["2h"] - NORMALIZED_2H) / 14.0
                elif fs:
                    s.dmg_min = s.dmg_max = _num(fs.group(1))
                    s.dot, s.dot_dur, s.dot_ticks, s.dot_coef = _num(fs.group(2)), float(fs.group(3)), 4, coefs.get("per tick", 0.0)
                elif dm:
                    s.dmg_min, s.dmg_max = _num(dm.group(1)), _num(dm.group(2))
                elif HOT.search(txt):
                    ho = HOT.search(txt)
                    s.kind, s.hot, s.hot_dur, s.heal_coef = "heal", _num(ho.group(1)), float(ho.group(2)), coefs.get("per tick", 0.0)
                elif he:
                    s.kind, s.heal_min, s.heal_max, s.heal_coef = "heal", _num(he.group(1)), _num(he.group(2)), coefs.get("heal", 0.0)
                if rk:
                    s.kind, s.imbue_ap = "buff", float(rk.group(1))
                if wf:
                    s.kind, s.wf_chance, s.wf_attacks, s.wf_ap = "buff", float(wf.group(1)) / 100, int(wf.group(2)), float(wf.group(3))
                if ft:
                    s.kind, s.ft_min, s.ft_max = "buff", float(ft.group(1)), float(ft.group(2))
                fb = FROST_W.search(txt)
                if fb:   # the kind stays as it was (a Frostbrand Weapon in the book changed nothing before the IMBUE knobs)
                    s.fb_dmg = float(fb.group(1))
                if sh:
                    s.kind, s.shield_dmg = "buff", float(sh.group(1))
                if se:
                    s.kind, s.totem_dur, s.totem_min, s.totem_max = "buff", float(se.group(1)), float(se.group(3)), float(se.group(4))
                if cl:
                    s.kind, s.claw_hp, s.claw_dur = "buff", float(cl.group(1)), float(cl.group(2))
                if mg:   # a totem summon (no hit roll): on_hit lays its pulses on every mob within reach (ShamanModule.drop_magma)
                    s.kind, s.totem_dur, s.totem_pulse, s.totem_radius, s.totem_every = "buff", float(mg.group(1)), float(mg.group(2)), float(mg.group(3)), float(mg.group(4))
                    s.totem_coef = coefs.get("per tick", 0.0)
                if "of your active Fire totem" in txt:
                    s.needs_fire_totem = True
                if sl:
                    s.daze, s.chill_dur = float(sl.group(1)) / 100, float(sl.group(2))
                if name in ("Water Shield", "Nature's Swiftness", "Rage of the Farseer", "Lightning Mastery", "Mana Tide Totem", "Strength of Earth Totem", "Stoneskin Totem",
                            "Grace of Air Totem", "Windfury Totem", "Healing Stream Totem", "Mana Spring Totem", "Ghost Wolf", "Reincarnation", "Totemic Recall"):
                    s.kind = "buff"
                book.setdefault(name, []).append(s)
    for name in book:
        book[name].sort(key=lambda x: (x.level, x.rank))
    lightning_1102(book)
    return book


def lightning_1102(book):
    """Lightning Bolt and Chain Lightning by Blizzard's notes of 2026-11-02 (LB_CLASSIC_SHARE above): in place on the loaded ranks."""
    for lb in book.get("Lightning Bolt", []):
        m = BOLT.search(lb.classic_text or "")
        if m:
            lb.dmg_min = max(lb.dmg_min, round(LB_CLASSIC_SHARE * _num(m.group(1))))
            lb.dmg_max = max(lb.dmg_max, round(LB_CLASSIC_SHARE * _num(m.group(2))))
    for cl in book.get("Chain Lightning", []):
        bolts = [x for x in book.get("Lightning Bolt", []) if x.level <= cl.level]
        if not bolts:
            continue
        lb = bolts[-1]
        fmin, fmax = round(CL_LB_DAMAGE * lb.dmg_min), round(CL_LB_DAMAGE * lb.dmg_max)
        if not (_tables.CL_CLIENT and cl.dmg_min >= 0.98 * fmin and cl.dmg_max >= 0.98 * fmax):   # the live tooltip's numbers stand
            cl.dmg_min = max(cl.dmg_min, fmin)
            cl.dmg_max = max(cl.dmg_max, fmax)
        cl.cost = CL_CLIENT_COST.get(cl.rank, cl.cost) if _tables.CL_CLIENT else max(cl.cost, round(CL_LB_MANA * lb.cost))


BOOK = load_spellbook()


def talent_numbers():
    out = {}
    for tr in TREE["trees"]:
        for t in tr["talents"]:
            out[t["name"]] = [[float(x) for x in NUM.findall((rank or "").replace(",", ""))] for rank in t["ranks"]]
    return out


TNUM = talent_numbers()

MECHANICS = {
    "Convection": "-2%/rank mana on shocks, Lightning Bolt, Chain Lightning",
    "Concussion": "+1%/rank Lightning Bolt, Chain Lightning, Earth Shock",
    "Elemental Warding": "no caster mobs here",
    "Reverberation": "-0.2 s/rank shock cooldown",
    "Call of Flame": "+5%/rank Searing and Magma Totem, Flame Shock and Fire Nova; +3 s/rank Flame Shock (more ticks, client 70425)",
    "Elemental Devastation": "direct damage spell crits (client 70425; was any spell crit): +3%/rank melee crit for 10 s",
    "Elemental Focus": "10% chance after any Fire, Frost or Nature damage spell cast, hit or miss: Clearcasting, the next damage spell is free",
    "Elemental Alacrity": "-0.17 s/rank Lightning Bolt and Chain Lightning cast (0.50 s at 3/3)",
    "Trial by Fire": "+10%/rank Fire Nova damage, -2 s/rank cooldown, +10 s/rank Magma Totem (client 70425's Improved Fire Nova; pulls of several mobs, and "
                     "single targets as the FIRE_NOVA_SINGLE knob allows since 2026-11-20: Fire Nova while a Fire totem stands, never Magma Totem)",
    "Eye of the Storm": "a 23%/rank chance to ignore a pushback on Lightning Bolt and Chain Lightning (tooltip: 70% at 3/3)",
    "Elemental Reach": "+3 yd/rank Lightning Bolt (longer pulls); its Chain Lightning and Fire Nova range is not used",
    "Call of Thunder": "+5% crit for Lightning Bolt and Chain Lightning (70753: back in Lava Burst's cell)",
    "Lightning Overload": "10/20/30% (70753; 3/7/10% before): a free half-damage copy of Lightning Bolt or Chain Lightning (the chain's jumps too)",
    "Earthbound": "not used",
    "Elemental Fury": "spell, Searing and Magma Totem crit damage bonus +20% per rank of the 50% bonus (x2.0 at 5/5)",
    "Lightning Mastery": "Elemental: cast at the start of a fight when ready (3 min cooldown, a global cooldown assumed): 15 s of Lightning Bolt 0.5 s "
                         "faster and no Chain Lightning cooldown (70753; Elemental Mastery before, which also sped up Lava Burst)",
    "Earth's Grasp": "+25%/rank Stoneclaw Totem health",
    "Thundering Strikes": "+1%/rank crit with spells and attacks",
    "Ancestral Knowledge": "+2%/rank Intellect",
    "Guardian Totems": "not used (Stoneskin Totem is not dropped per fight)",
    "Mental Dexterity": "+50%/rank of Intellect as attack power (70753; 33% before)",
    "Improved Ghost Wolf": "travel only",
    "Improved Lightning Shield": "+5%/rank Lightning Shield damage",
    "Elemental Weapons": "+6.7%/rank Rockbiter attack power, +13%/rank Windfury attack power, +? Flametongue",
    "Shamanistic Focus": "-45% mana on shocks and Lightning Shield",
    "Anticipation": "+2%/rank dodge",
    "Toughness": "+2%/rank Stamina",
    "Flurry": "crits: +6%/rank attack speed for the next 3 swings (70753; 5% before)",
    "Stormstrike": "unlocks Stormstrike (100% normalized weapon damage, +20% on the next Lightning Bolt / Chain Lightning / Earth Shock, 8 s cooldown: the 2026-11-10 hotfix; 150% and 6 s from 70753)",
    "Spirit Weapons": "+5% parry",
    "Mental Quickness": "+15%/rank of Intellect as spell damage",
    "Improved Stormstrike": "Stormstrike: a 50%/rank chance of 50% mana regen while casting for 15 s; a 50%/rank chance to reset Stormstrike when you dodge or parry",
    "Maelstrom Weapon": "-4%/rank cast time and mana per stack on the next Lightning Bolt (5 stacks at 5/5: instant and free); stacks come at 4 procs per minute per "
                        "point on landed melee hits (the raid simulator's 2 per point, doubled by the 2026-11-02 notes; a stack on every landed hit at 5/5 "
                        "with the lab's 3.4 s two-hander)",
    "Rage of the Farseer": "+30% attack speed for 25 s (on the pull, every 3 min assumed)",
    "Improved Healing Wave": "-0.1 s/rank Healing Wave cast",
    "Totemic Focus": "-5%/rank totem mana",
    "Mindfulness": "17%/rank mana regen while casting",
    "Natural Grace": "threat only",
    "Tidal Focus": "-1%/rank heal mana, +1%/rank hit (melee and spells)",
    "Improved Reincarnation": "+2%/rank health, -10 min/rank Reincarnation cooldown",
    "Ancestral Healing": "not used",
    "Healing Focus": "23%/rank less pushback on heals",
    "Water Shield": "unlocks Water Shield: 2% mana per hit taken or spell crit (client 70425: any spell; 3 charges, one every 3.5 s), used when mana is low",
    "Tidal Mastery": "+1%/rank heal crit (in combat and the expected crit of the heals between fights)",
    "Restorative Totems": "not used (Mana Spring / Healing Stream are not dropped per fight)",
    "Mana Tide Totem": "not used solo (5 min cooldown; drinking is modelled)",
    "Healing Way": "+8.3%/rank Healing Wave",
    "Nature's Swiftness": "instant Healing Wave every 3 min when low",
    "Purification": "+2%/rank heals",
    "Riptide": "not used",
}
FIT = {
    "Thundering Strikes": "scale", "Ancestral Knowledge": "scale", "Mental Dexterity": "scale", "Improved Lightning Shield": "scale", "Elemental Weapons": "scale",
    "Shamanistic Focus": "scale", "Anticipation": "scale", "Toughness": "scale", "Flurry": "scale",
    "Stormstrike": ("replace", [{"channel": "dmg", "scope": ["type:melee"], "values": [0.10]}]),
    "Spirit Weapons": "scale", "Mental Quickness": "scale", "Improved Stormstrike": "scale", "Maelstrom Weapon": "scale", "Rage of the Farseer": "scale",
    "Convection": "scale", "Concussion": "scale", "Reverberation": "scale", "Call of Flame": "scale", "Elemental Devastation": "scale", "Elemental Focus": "scale",
    "Elemental Alacrity": "scale", "Eye of the Storm": "scale", "Trial by Fire": "scale", "Lightning Mastery": "scale", "Call of Thunder": "scale", "Elemental Reach": "scale", "Lightning Overload": "scale", "Elemental Fury": "scale",
    "Improved Healing Wave": "scale", "Totemic Focus": "scale", "Mindfulness": "scale", "Tidal Focus": "scale", "Improved Reincarnation": "scale", "Healing Focus": "scale",
    "Water Shield": "scale", "Tidal Mastery": "scale", "Restorative Totems": "scale", "Mana Tide Totem": "scale", "Healing Way": "scale", "Nature's Swiftness": "scale",
    "Purification": "scale",
}
SHARE_SOURCE = {'Chain Lightning': 'chain_lightning', 'Fire Nova': 'fire_nova', 'Magma Totem': 'magma', "Melee": "white", "Windfury": "windfury", "Earth Shock": "earth_shock", "Lightning Bolt": "lightning_bolt", "Flame Shock": "flame_shock",
                "Lightning Shield": "lightning_shield", "Stormstrike": "stormstrike", "Searing Totem": "searing_totem", "Flametongue Weapon": "rockbiter",
                "Frostbrand Weapon": "rockbiter"}
NEW_SOURCES = {'chain_lightning': {'id': 'chain_lightning', 'share': 0.0, 'min_level': 32, 'tags': ['type:spell', 'school:nature', 'aoe', 'ability:Chain Lightning', 'enh-nature'], 'cast': 2.5, 'min_cast': 2.0}, 'fire_nova': {'id': 'fire_nova', 'share': 0.0, 'min_level': 12, 'tags': ['type:spell', 'school:fire', 'instant', 'aoe', 'ability:Fire Nova', 'ability:Fire Nova Totem', 'totem']}, 'magma': {'id': 'magma', 'share': 0.0, 'min_level': 26, 'tags': ['type:spell', 'school:fire', 'dot', 'aoe', 'ability:Magma Totem', 'totem']}, "stormstrike": {"id": "stormstrike", "share": 0.0, "min_level": 25, "tags": ["type:melee", "yellow", "school:physical", "ability:Stormstrike", "weapon:2h"], "cooldown": 8},
               "searing_totem": {"id": "searing_totem", "share": 0.0, "min_level": 10, "tags": ["type:spell", "school:fire", "ability:Searing Totem", "ability:Fire Totems", "totem"], "can_crit": True}}
KEY_TALENTS = ["Stormstrike", "Flurry", "Maelstrom Weapon"]
DESCRIPTION = ("Single-target leveling fights against normal mobs of your level with a slow two-hander: Lightning Shield (Water Shield when talented and mana is low) and "
               "the weapon imbue up (Rockbiter's attack power until 30, Windfury's extra attacks from 30), Searing Totem dropped at the pull, a Lightning Bolt while the mob "
               "walks in, then Stormstrike, Earth Shock (buffed by Stormstrike), Flame Shock while mana allows and instant Maelstrom Lightning Bolts between white swings; "
               "Stoneclaw Totem and a Lesser Healing Wave when low, Nature's Swiftness + Healing Wave in an emergency; a death with Reincarnation ready costs 30 s "
               "instead of 90. Between fights: 2 s loot, 6 s travel, heals back to 80% health, water below 35% mana.")
NOT_MODELLED = ("runners, adds, Strength of Earth / Stoneskin / Grace of Air totems (5-minute totems left behind between mobs), Frost Shock kiting, Totemic Call, "
                "Ghost Wolf travel, gear upgrades within a level bracket, where a Fire totem stands (Fire Nova and Magma Totem reach the mobs around you).")
# rebuild.py: which scorer model, hand draft and optimizer build the pipeline calibrates, races and reports for this class
PIPELINE = {"variants": [{'spec': 'enhancement-dps', 'opt': 'opt-enhancement-dps-leveling-aoe', 'tag': 'aoe', 'profile': 'leveling-aoe', 'lookahead': 16, 'sets': ['MOBS_PER_PULL=3'], 'levels': '30,40,50,60', 'calibrate_levels': '40,60', 'label': 'AoE grinding, 3 mobs per pull'},
                          {'spec': 'elemental-dps', 'opt': 'opt-elemental-dps-leveling-st', 'tag': 'ele', 'profile': 'leveling-st', 'lookahead': 16, 'sets': [],
                           'levels': '20,30,40,50,60', 'calibrate_levels': '30,60', 'label': 'Elemental (its own rotation)', 'report': 'elemental-dps-opt'}], "spec": "enhancement-dps", "hand": "leveling-enhancement", "opt": "opt-enhancement-dps-leveling-st", "tag": "enh", "lookahead": 16,
            "levels": "20,30,40,50,60", "calibrate_levels": "30,60",
            "extra_reports": [{"spec": "elemental-dps", "build": "opt-elemental-dps-leveling-st", "compare": ["opt-enhancement-dps-leveling-st"]}]}


# Lightning Mastery (70753's tooltip): "reducing the cast time of Lightning Bolt by 0.5 sec, and removing the cooldown from Chain Lightning.
# Lasts 15 sec."
LIGHTNING_MASTERY_CAST = 0.5
LIGHTNING_MASTERY_DUR = 15.0

# Searing Totem shoots every 2.435 s: the raid simulator's value from beta logs (sim/shaman/fire_totems.go: the 2.2 s pulse cast plus a
# 0.23 s wait, the median of 1,267 attacks); the fight lab used 2.2 s until 2026-10-09
SEARING_INTERVAL = 2.435
# Maelstrom Weapon's proc rate: the client gives none, so the raid simulator's assumption, 2 procs per minute per talent point on landed
# melee hits (sim/shaman/talents_enhancement.go: a full stack about every 30 s at 5/5; 10 a minute at any rank in the official simulator at
# bac92dbd5), doubled by Blizzard's notes of 2026-11-02 ("Maelstrom Weapon: Chance to trigger doubled"): 4 per point. The per-hit chance is
# rate x weapon speed / 60, capped at 1 (1.13 with the lab's 3.4 s two-hander at 5/5: every landed hit; 0.57 before 2026-11-03). The fight
# lab used 4% a hit per point until 2026-10-09.
MW_PPM_PER_POINT = 4.0
# Blizzard's hotfix of 2026-11-10 (live 11-12, hotfix_text.SHAMAN_1110): "activates 6/7/8/9/10 times per minute" by rank, "(was 20 times
# per minute regardless of rank)"; its tooltip example, 60% a hit with a 3.6 s weapon at 5 points, is 10 a minute. MW_HOTFIX_1110 = False
# is the model before (MW_PPM_PER_POINT). The cut per stack is the tooltip's (20% at every rank since the same hotfix).
MW_HOTFIX_1110 = True
MW_PPM_BY_RANK = (0.0, 6.0, 7.0, 8.0, 9.0, 10.0)
# The class tuning of 2026-12-04 (in hotfix data: the official simulator's a04bfc5 reads the talent's effects 4 and 5): Maelstrom Weapon
# also gives spell hit, and each stack adds Lightning Bolt damage for the bolt that spends them. Rank 5's 9% and 15% are the client's
# (spell 408498); the lower ranks are Blizzard's tuning post's 1/3/5/7 and 3/6/9/12. MW_1204 = False is the lab before; the December
# re-pin's adopting run turns it on (the Delegator's design of 2026-12-07).
MW_1204 = True   # on since 2026-12-08 (the December re-pin, stage C)
MW_HIT_BY_RANK = (0.0, 1.0, 3.0, 5.0, 7.0, 9.0)
MW_BOLT_PER_STACK_BY_RANK = (0.0, 3.0, 6.0, 9.0, 12.0, 15.0)


class ShamanModule(BaseModule):
    resource = "mana"
    melee = True
    IMBUE = "auto"   # "auto" = the IMBUE_* knobs; "rockbiter" / "windfury" / "flametongue" / "frostbrand" to force one
    # The weapon imbue (2026-11-15, search-improvements 0h; user: "go with your recs"), rule knobs by level: IMBUE_EARLY before Windfury
    # Weapon is trained (30), IMBUE_LATE from then on, IMBUE_TOP from IMBUE_TOP_FROM (with the imbues' numbers at their level, Rockbiter
    # overtook Windfury for the Enhancement page build at 50-60: 1-2% per kill, Windfury ahead at 30-48). The defaults are the
    # hand-written Rockbiter, then Windfury (IMBUE_TOP "windfury" changes nothing). An imbue the level does not know yet (Flametongue 10,
    # Frostbrand 20) falls back to Rockbiter. Chosen in make_player, after the rules have set the knobs. A PvE choice: the duel lab keeps
    # the defaults (duellab/duel.PVE_KNOBS).
    IMBUE_EARLY = "rockbiter"
    IMBUE_LATE = "windfury"
    IMBUE_TOP = "windfury"
    IMBUE_TOP_FROM = 50
    CL_SINGLE = 0          # Elemental: Chain Lightning on a single mob (0 never, 1 under Lightning Mastery, 2 whenever ready)
    CL_SINGLE_MANA = 0.5   # ... only above this share of the mana
    # Fire Nova on a single mob (2026-11-20, the independent audit's H4: "single targets never use Fire Nova" was hard-coded, while the raid
    # Enhancement build casts it 21 times a fight for 8% of its damage): 0 never (the lab before, bit-identical), 1 after the shocks while
    # a Fire totem stands and the mob is within its 10 yards, above FIRE_NOVA_MANA of the mana
    FIRE_NOVA_SINGLE = 0
    FIRE_NOVA_MANA = 0.3
    # the forced lines the Enhancement leveling rules may take (2026-11-22, engine.BaseModule.forced_line: the forced runs found Frost
    # Shock 2.8% faster per kill at 20 and Flame Shock 1.4% at 30 when pressed; Frost Shock is tried first, the shocks share a cooldown)
    FORCE_SPELLS = {"enhancement-dps": ("Frost Shock", "Flame Shock")}
    ROTATION_KNOBS = {"CL_SINGLE": [0, 1, 2], "CL_SINGLE_MANA": [0.0, 0.3, 0.5, 0.7],   # tuned by rotation_opt.py ("knobs" in rotations/shaman-<spec>.json)
                      "FIRE_NOVA_SINGLE": [0, 1], "FIRE_NOVA_MANA": [0.1, 0.3, 0.5],
                      "IMBUE_EARLY": ["rockbiter", "flametongue", "frostbrand"], "IMBUE_LATE": ["windfury", "rockbiter", "flametongue", "frostbrand"],
                      "IMBUE_TOP": ["windfury", "rockbiter", "flametongue", "frostbrand"], "IMBUE_TOP_FROM": [40, 50, 54]}

    AOE = {'direct': ['Chain Lightning', 'Fire Nova', 'Magma Totem'], 'dots': ['Flame Shock'], 'min_near': 2}

    def __init__(self, talents, level, spec="enhancement-dps", gear="leveling"):
        self.t = {k: v for k, v in talents.items() if v > 0}
        self.level = level
        self.spec = spec
        self.gear = gear
        self.book = {name: self.rank_at(name) for name in BOOK}
        self.spells = {n: s for n, s in self.book.items() if s is not None}
        for tname, sname in TALENT_SPELLS.items():
            if not self.t.get(tname):
                self.spells.pop(sname, None)
        # Call of Flame (client 70425): "increases the duration of your Flame Shock spell by 3/6/9 sec": more ticks of the same size
        fs, ext = self.spells.get("Flame Shock"), self.tv("Call of Flame", 1)
        if fs is not None and ext > 0 and fs.dot_ticks:
            every = fs.dot_dur / fs.dot_ticks
            extra = int(round(ext / every))
            fs = copy.copy(fs)
            fs.dot, fs.dot_dur, fs.dot_ticks = fs.dot * (fs.dot_ticks + extra) / fs.dot_ticks, fs.dot_dur + extra * every, fs.dot_ticks + extra
            self.spells["Flame Shock"] = fs
        self._fight = None
        self._base_mana = 0.0
        self.flurry_swings = 0
        self.fire_totem = None   # the active Fire totem: {"name", "until"} (+ Searing Totem's shot), for Fire Nova and one-Fire-totem rules
        self.set_imbue()

    def set_imbue(self):
        """The imbue on the weapon (pick_imbue) and the report's label; again in make_player, after the rules have set the knobs."""
        self.imbue = self.level_imbue(self.pick_imbue())
        self.armor_spell_used = f"{self.imbue.name if self.imbue else 'no imbue'}, Lightning Shield" if "Lightning Shield" in self.spells else "none"

    def level_imbue(self, imb):
        """The imbue's numbers at the shaman's level (2026-11-15): Rockbiter's and Windfury's attack power, Flametongue's per-swing amount
        and Frostbrand's damage live in the spells the imbue references and grow with the level inside a rank like any spell
        (spell_scaling.json's referenced rows, tables.rank_amounts; Rockbiter rank 5: 212 attack power at 34, 355 from 42). Before, every
        rank read its tooltip's top number from the level it is trained. The tooltip's numbers stay when the rows are missing."""
        if imb is None:
            return None
        am = rank_amounts("shaman", imb.name, imb.level, self.level)
        if not am:
            return imb
        s = copy.copy(imb)
        if "attack_power" in am and getattr(s, "wf_chance", 0.0):
            s.wf_ap = float(am["attack_power"])
        elif "attack_power" in am and getattr(s, "imbue_ap", 0.0):
            s.imbue_ap = float(am["attack_power"])
        if "proc" in am and getattr(s, "ft_max", 0.0):
            s.ft_per_100s = float(am["proc"])
        if "direct" in am and getattr(s, "fb_dmg", 0.0):
            s.fb_dmg = float(am["direct"])
        return s

    def pick_imbue(self):
        wf, rb = self.spells.get("Windfury Weapon"), self.spells.get("Rockbiter Weapon")
        by = {"rockbiter": rb, "windfury": wf, "flametongue": self.spells.get("Flametongue Weapon"),
              "frostbrand": self.spells.get("Frostbrand Weapon")}
        if self.IMBUE != "auto":
            return by.get(self.IMBUE) or rb
        if wf is None:
            return by.get(self.IMBUE_EARLY) or rb
        return by.get(self.IMBUE_TOP if self.level >= self.IMBUE_TOP_FROM else self.IMBUE_LATE) or rb

    # ------------------------------------------------------------ talent helpers
    def rank(self, name):
        return self.t.get(name, 0)

    def tv(self, name, idx=0, default=0.0):
        r = self.rank(name)
        if not r:
            return default if default else 0.0
        nums = TNUM.get(name, [])
        if r - 1 < len(nums) and idx < len(nums[r - 1]):
            return nums[r - 1][idx]
        return 0.0

    def not_simulated(self):
        return sorted(n for n in self.t if n not in MECHANICS)

    def rank_at(self, name):
        ranks = [s for s in BOOK.get(name, []) if s.level <= self.level]
        return self.scale_rank(ranks[-1]) if ranks else None   # the rank at this level (row 8)

    # ------------------------------------------------------------ character
    def make_player(self, level):
        self.set_imbue()
        base = class_base_stats("shaman", level)
        g = gear_stats(level, self.gear, "shaman-caster" if self.spec.startswith("elemental") else "shaman")   # caster row (audit 2026-10-18 row 65)
        strength = base["strength"] + g["strength"]
        agility = base["agility"] + g["agility"]
        stamina = (base["stamina"] + g["stamina"]) * (1 + self.tv("Toughness", 0) / 100)
        intellect = (base["intellect"] + g["intellect"]) * (1 + self.tv("Ancestral Knowledge", 0) / 100)
        spirit = base["spirit"] + g["spirit"]
        bm = class_base_mana("shaman", level)
        p = Player(level=level, hp_max=(class_base_health("shaman", level) + _tables.health_from_stamina(stamina)) * (1 + self.tv("Improved Reincarnation", 1) / 100), hp=0.0,
                   mana_max=bm + _tables.mana_from_intellect(intellect), mana=0.0, base_mana=bm, spirit=spirit, intellect=intellect,
                   spell_power=g["spell_power"] + intellect * self.tv("Mental Quickness", 0) / 100, armor=g["armor"],
                   spell_crit=class_spell_crit("shaman", level, intellect) + self.tv("Thundering Strikes", 0) / 100,
                   dodge=class_dodge("shaman", level, agility) + self.tv("Anticipation", 0) / 100, ranged_crit=0.0)
        p.strength, p.agility, p.stamina = strength, agility, stamina
        ap = class_attack_power("shaman", level, strength, agility) + intellect * self.tv("Mental Dexterity", 0) / 100
        imb = self.imbue
        if imb is not None and getattr(imb, "imbue_ap", 0.0):
            ap += imb.imbue_ap * (1 + self.tv("Elemental Weapons", 0) / 100)
        p.attack_power = ap
        p.melee_crit = class_melee_crit("shaman", level, agility) + self.tv("Thundering Strikes", 0) / 100
        p.hit_bonus = self.tv("Tidal Focus", 1) / 100
        p.parry = 0.05 if self.rank("Spirit Weapons") else 0.0
        dps = weapon_dps(level, "2h")
        p.mh = Weapon(dmg_min=dps * WEAPON_SPEED["2h"] * 0.8, dmg_max=dps * WEAPON_SPEED["2h"] * 1.2, speed=WEAPON_SPEED["2h"], kind="2h")
        p.hp, p.mana = p.hp_max, p.mana_max
        p.regen_while_casting = self.tv("Mindfulness", 0) / 100
        self.base_regen_while_casting = p.regen_while_casting
        return p

    def pull_range(self):
        lb = self.spells.get("Lightning Bolt")
        return (lb.range if lb and lb.range else 30.0) + self.tv("Elemental Reach", 0)

    # ------------------------------------------------------------ engine hooks: numbers
    def mana_cost(self, spell):
        cost = spell.cost
        if "cost_pct" in spell.tags:
            cost = cost / 100 * self._base_mana
        if spell.name in ("Earth Shock", "Flame Shock", "Frost Shock", "Lightning Bolt", "Chain Lightning"):
            cost *= 1 - self.tv("Convection", 0) / 100
        if spell.name in ("Earth Shock", "Flame Shock", "Frost Shock", "Lightning Shield") and self.rank("Shamanistic Focus"):
            cost *= 0.55
        if spell.name.endswith("Totem"):
            cost *= 1 - self.tv("Totemic Focus", 0) / 100
        if spell.kind == "heal":
            cost *= 1 - self.tv("Tidal Focus", 0) / 100
        if spell.name == "Lightning Bolt" and self._fight:
            mw = self._fight.p.buff("Maelstrom Weapon", self._fight.t)
            if mw:
                cost *= max(0.0, 1 - self.mw_per_stack() * mw["stacks"])
        return cost

    def mw_per_stack(self):
        """Maelstrom Weapon's cut per stack (the tooltip's: 20% at every rank since the 2026-11-10 hotfix; 4/8/12/16/20% from 2026-10-09 to
        it, a flat 20% before)."""
        return self.tv("Maelstrom Weapon", 0) / 100

    def mw_ppm(self):
        """Maelstrom Weapon's procs a minute: MW_PPM_BY_RANK since the 2026-11-10 hotfix (MW_HOTFIX_1110), else MW_PPM_PER_POINT a point."""
        r = self.rank("Maelstrom Weapon")
        return MW_PPM_BY_RANK[min(r, 5)] if MW_HOTFIX_1110 else MW_PPM_PER_POINT * r

    def fire_totem_up(self, t):
        ft = self.fire_totem
        return ft["name"] if ft and ft["until"] > t else None

    def fire_nova_single(self, fight, can):
        """Fire Nova on a single mob as FIRE_NOVA_SINGLE allows (H4): a Fire totem up (its 10 yards reach the mob beside you), the mob
        in reach, mana above FIRE_NOVA_MANA, and more health left than half a hit."""
        if not self.FIRE_NOVA_SINGLE:
            return None
        p, m, t = fight.p, fight.m, fight.t
        fn = self.spells.get("Fire Nova")
        if (fn is not None and can(fn) and self.fire_totem_up(t) is not None and m.dist <= 10.0
                and p.mana > self.FIRE_NOVA_MANA * p.mana_max and m.hp > fn.dmg_min * 0.5):
            return fn
        return None

    def final_cost(self, fight, spell, cost):
        if fight.p.buff("Clearcasting", fight.t) and spell.dmg_max > 0:
            del fight.p.buffs["Clearcasting"]
            return 0.0
        return cost

    def cast_time(self, spell):
        c = spell.cast
        f = self._fight
        if spell.name in ("Lightning Bolt", "Chain Lightning"):
            c = max(GCD, c - self.tv("Elemental Alacrity", 0))
            if spell.name == "Lightning Bolt" and f and f.p.buff("Lightning Mastery", f.t):   # "reducing the cast time of Lightning Bolt by 0.5 sec"
                c = max(GCD, c - LIGHTNING_MASTERY_CAST)
            if spell.name == "Lightning Bolt" and f:
                mw = f.p.buff("Maelstrom Weapon", f.t)
                if mw:
                    c = c * max(0.0, 1 - self.mw_per_stack() * mw["stacks"])
                    if c < 0.05:   # 5 stacks at 5/5: instant (4/5 leaves a 0.5 s cast)
                        c = 0.0
        if spell.name == "Healing Wave":
            c = max(GCD, c - 0.1 * self.rank("Improved Healing Wave"))
        if c > 0 and f and f.p.buff("Nature's Swiftness", f.t) and spell.school == "nature":
            return 0.0
        return c

    def hit_bonus(self, spell):
        # Tidal Focus "improves your chance to hit by 1-5%": melee already has it in p.hit_bonus, so the spells get it here (until 2026-10-17
        # the spells did not)
        if spell.kind in ("melee", "ranged"):
            return 0.0
        h = self.tv("Tidal Focus", 1) / 100
        if MW_1204 and self.rank("Maelstrom Weapon"):
            h += MW_HIT_BY_RANK[min(5, self.rank("Maelstrom Weapon"))] / 100
        return h

    def crit_bonus(self, spell, frozen):
        c = 0.0
        f = self._fight
        if spell.kind == "melee" and f and f.p.buff("Elemental Devastation", f.t):
            c += self.tv("Elemental Devastation", 0) / 100
        if spell.kind == "heal":   # Tidal Mastery: "critical effect chance of your healing spells by 1-5%" (until 2026-10-17 never applied)
            c += self.tv("Tidal Mastery", 0) / 100
        if spell.name in ("Lightning Bolt", "Chain Lightning"):   # Call of Thunder (70753): "critical strike chance of Lightning Bolt and Chain Lightning by 5%"
            c += self.tv("Call of Thunder", 0) / 100
        return c

    def crit_damage_bonus(self, spell):
        if spell.kind in ("spell", "channel") or spell.name in ("Searing Totem", "Magma Totem"):
            return 0.5 * self.tv("Elemental Fury", 0) / 100   # 100% of a spell crit's 50% bonus: x2.0 (x2.5 until 2026-10-09)
        return 0.0

    def damage_multiplier(self, spell, frozen):
        m = 1.0
        f = self._fight
        if spell.name in ("Lightning Bolt", "Chain Lightning", "Earth Shock"):
            m *= 1 + self.tv("Concussion", 0) / 100
            if f and f.p.buff("Stormstrike", f.t):
                m *= 1.20
        if spell.name in ("Flame Shock", "Searing Totem", "Magma Totem", "Fire Nova"):
            m *= 1 + self.tv("Call of Flame", 0) / 100
        if spell.name == "Fire Nova":
            m *= 1 + self.tv("Trial by Fire", 0) / 100
        if spell.name == "Lightning Shield":
            m *= 1 + self.tv("Improved Lightning Shield", 0) / 100
        if MW_1204 and spell.name == "Lightning Bolt" and f and self.rank("Maelstrom Weapon"):
            mw = f.p.buff("Maelstrom Weapon", f.t)   # the stacks this bolt spends (on_hit takes them off after the damage)
            if mw:
                m *= 1 + MW_BOLT_PER_STACK_BY_RANK[min(5, self.rank("Maelstrom Weapon"))] * mw.get("stacks", 1) / 100
        return m

    def heal_multiplier(self, spell):
        m = 1 + self.tv("Purification", 0) / 100
        if spell.name == "Healing Wave":
            m *= 1 + self.tv("Healing Way", 0) / 100
        return m

    def periodic_can_crit(self, spell):
        return True

    def swing_speed_factor(self):
        f = 1.0 / (1 + self.tv("Flurry", 0) / 100) if self.flurry_swings > 0 else 1.0
        if self._fight and self._fight.p.buff("Rage of the Farseer", self._fight.t):
            f /= 1.3
        return f

    def mana_regen(self, p, t):
        p.regen_while_casting = max(self.base_regen_while_casting, self.tv("Improved Stormstrike", 1) / 100 if p.buff("Improved Stormstrike", t) else 0.0)
        return class_mana_regen_tick("shaman", p.spirit)

    def health_regen(self, p):
        return class_health_regen_tick("shaman", p.spirit)

    def pushback_resisted(self, fight, spell):
        if spell.name in ("Lightning Bolt", "Chain Lightning") and self.rank("Eye of the Storm"):
            return fight.rng.random() < self.tv("Eye of the Storm", 0) / 100
        if spell.kind == "heal" and self.rank("Healing Focus"):
            return fight.rng.random() < self.tv("Healing Focus", 0) / 100
        return False

    def death_time(self, p, t):
        if "Reincarnation" in self.spells and p.ready("Reincarnation", t):
            p.cooldowns["Reincarnation"] = t + max(600.0, 3600.0 - 600.0 * self.rank("Improved Reincarnation"))
            return 30.0
        return DEATH_TIME

    # ------------------------------------------------------------ engine hooks: events
    def on_fight_start(self, fight):
        self._fight = fight
        self._base_mana = fight.p.base_mana
        p, t = fight.p, fight.t
        self.flurry_swings = 0
        # shields: Lightning Shield by default, Water Shield when talented and mana is low
        ls, ws = self.spells.get("Lightning Shield"), self.spells.get("Water Shield")
        sh = p.buffs.get("Shield")
        if sh is None or sh.get("charges", 0) <= 0:
            if ws is not None and p.mana < 0.6 * p.mana_max:
                p.buffs["Shield"] = {"until": t + 600.0, "charges": 3, "kind": "water", "icd": 0.0}
            elif ls is not None and p.mana >= self.mana_cost(ls) + 100:
                p.mana -= self.mana_cost(ls)
                p.buffs["Shield"] = {"until": t + 600.0, "charges": 3, "kind": "lightning", "icd": 0.0, "dmg": ls.shield_dmg + ls.coef * p.spell_power}
                fight.casts["Lightning Shield"] = fight.casts.get("Lightning Shield", 0) + 1
        # Searing Totem: a fire totem that shoots the mob every 2.435 s (one Fire totem at a time; a new pull drops a new one). A pull of
        # several mobs leaves the Fire totem slot to Magma Totem once you know it (decide_aoe drops it when two mobs stand in its reach).
        self.fire_totem = None
        st = self.spells.get("Searing Totem")
        aoe_pull = len(fight.mobs) > 1 and "Magma Totem" in self.spells
        if st is not None and not aoe_pull and p.mana >= self.mana_cost(st) + 200 and p.mana > 0.5 * p.mana_max:
            p.mana -= self.mana_cost(st)
            ticks = int(st.totem_dur / SEARING_INTERVAL)
            per = ((st.totem_min + st.totem_max) / 2 + st.coef * p.spell_power) * self.damage_multiplier(st, False)
            crit, mult = p.spell_crit, 1.5 + self.crit_damage_bonus(st)
            fight.refresh_dot("Searing Totem", per * ticks, ticks, SEARING_INTERVAL, crit, mult)
            fight.casts["Searing Totem"] = fight.casts.get("Searing Totem", 0) + 1
            self.fire_totem = {"name": "Searing Totem", "until": t + st.totem_dur, "per": per, "crit": crit, "mult": mult}
            p.gcd_until = t + 1.0
        rf = self.spells.get("Rage of the Farseer")
        if rf is not None and p.ready("Rage of the Farseer", t):
            p.buffs["Rage of the Farseer"] = {"until": t + 25.0}
            p.cooldowns["Rage of the Farseer"] = t + (rf.cooldown or 180.0)

    def on_swing(self, fight, spell, outcome, amount, hand):
        p, m, t = fight.p, fight.m, fight.t
        if outcome in ("miss", "dodge", "parry"):
            return
        if outcome == "crit" and self.rank("Flurry"):
            self.flurry_swings = 3
        elif spell.name == "Melee" and self.flurry_swings > 0:
            self.flurry_swings -= 1
        imb = self.imbue
        if imb is not None and not getattr(fight, "_wf", False):
            if getattr(imb, "wf_chance", 0.0) and t >= getattr(fight, "_wf_ready", 0.0) and fight.rng.random() < imb.wf_chance:
                fight._wf = True
                fight._wf_ready = t + WF_ICD
                bonus = imb.wf_ap * (1 + self.tv("Elemental Weapons", 1) / 100)
                p.attack_power += bonus
                for _ in range(imb.wf_attacks):
                    fight.resolve_attack(Spell("Windfury", "physical", kind="melee", resource="none"), white=True, hand="mh")
                p.attack_power -= bonus
                fight._wf = False
            elif getattr(imb, "ft_max", 0.0) and hand == "mh":
                if getattr(imb, "ft_per_100s", 0.0):   # the raid simulator's perSwing x speed / 100 (the attack's own base is 0)
                    dmg = imb.ft_per_100s * p.mh.speed / 100.0
                else:
                    lo, hi = FT_SPEEDS
                    dmg = imb.ft_min + (imb.ft_max - imb.ft_min) * (min(hi, max(lo, p.mh.speed)) - lo) / (hi - lo)
                self.imbue_proc(fight, "Flametongue Weapon", "fire", dmg * (1 + self.tv("Elemental Weapons", 2) / 100))
            elif (getattr(imb, "fb_dmg", 0.0) and hand == "mh"
                  and fight.rng.random() < min(1.0, FROSTBRAND_PPM * p.mh.speed / 60.0)):
                self.imbue_proc(fight, "Frostbrand Weapon", "frost", imb.fb_dmg * (1 + self.tv("Elemental Weapons", 2) / 100))
        if self.rank("Maelstrom Weapon") and fight.rng.random() < min(1.0, self.mw_ppm() * p.mh.speed / 60.0):
            b = p.buffs.get("Maelstrom Weapon")
            stacks = min(5, (b["stacks"] if b and b["until"] > t else 0) + 1)
            p.buffs["Maelstrom Weapon"] = {"until": t + 30.0, "stacks": stacks}
        if spell.name == "Stormstrike":
            p.buffs["Stormstrike"] = {"until": t + 12.0}
            # Improved Stormstrike: "a 50% (100% at 2/2) chance to gain 50% mana regeneration while casting spells for 15 sec"
            if self.rank("Improved Stormstrike") and fight.rng.random() < self.tv("Improved Stormstrike", 0) / 100:
                p.buffs["Improved Stormstrike"] = {"until": t + self.tv("Improved Stormstrike", 2)}

    def imbue_proc(self, fight, name, school, base):
        """A weapon imbue's damage (Flametongue, Frostbrand): rolled like a spell, as the raid simulator's OutcomeMagicHitAndCrit (engine
        resolve_spell's hit, crit and multipliers), without counting a cast or firing on_hit."""
        p, m = fight.p, fight.m
        sp = Spell(name, school)
        if fight.rng.random() > min(SPELL_HIT_CAP, 1.0 - spell_miss(m.level - p.level) + self.hit_bonus(sp) + p.spell_hit):
            fight.note(f"{name} MISS")
            return
        crit = fight.rng.random() < p.spell_crit + self.crit_bonus(sp, False)
        amount = base * self.damage_multiplier(sp, False) * (1.0 - PARTIAL_RESIST_LOSS * self.resist_factor())
        if crit:
            amount *= 1.5 + self.crit_damage_bonus(sp)
        fight.deal(sp, amount, crit)
        fight.note(f"{name}{' CRIT' if crit else ''} {amount:.0f} -> mob {max(0, m.hp):.0f}")

    def stormstrike_reset(self, fight):
        """Improved Stormstrike: "Stormstrike's cooldown has a 50% (100% at 2/2) chance to reset each time you Dodge or Parry"."""
        if "Stormstrike" in self.spells and self.rank("Improved Stormstrike") and fight.rng.random() < self.tv("Improved Stormstrike", 3) / 100:
            fight.p.cooldowns["Stormstrike"] = fight.t

    def on_dodge(self, fight):
        self.stormstrike_reset(fight)

    def on_parry(self, fight):
        self.stormstrike_reset(fight)

    def on_hit(self, fight, spell, amount, crit, frozen):
        p, m, t = fight.p, fight.m, fight.t
        if spell.name in ("Lightning Bolt", "Chain Lightning", "Earth Shock") and p.buff("Stormstrike", t) and amount > 0:
            del p.buffs["Stormstrike"]
        if spell.name == "Lightning Bolt" and p.buff("Maelstrom Weapon", t):
            del p.buffs["Maelstrom Weapon"]
        # Lightning Overload: "Lightning Bolt and Chain Lightning ... a second, similar spell on the same target at no additional cost that causes
        # half damage" (Chain Lightning's copy jumps like the original, each jump with its own roll)
        if spell.name in ("Lightning Bolt", "Chain Lightning") and self.rank("Lightning Overload") and amount > 0 and fight.rng.random() < self.tv("Lightning Overload", 0) / 100:
            fight.deal(Spell(spell.name, "nature"), amount * 0.5, False)
            if spell.name == "Chain Lightning" and spell.aoe and fight.others():
                fight.hit_others(dataclasses.replace(spell, dmg_min=spell.dmg_min * 0.5, dmg_max=spell.dmg_max * 0.5, coef=spell.coef * 0.5))
        if spell.name == "Magma Totem":
            self.drop_magma(fight, spell)
        if crit and spell.kind == "spell" and spell.dmg_max > 0 and self.rank("Elemental Devastation"):   # direct damage spells (70425)
            p.buffs["Elemental Devastation"] = {"until": t + 10.0}
        if crit and spell.kind in ("spell", "heal"):   # Water Shield: "when one of the caster's spells gets a critical result" (70425)
            self.water_globe(p, t)
        if spell.name == "Lightning Mastery":
            p.buffs["Lightning Mastery"] = {"until": t + LIGHTNING_MASTERY_DUR}
        if spell.name == "Nature's Swiftness":
            p.buffs["Nature's Swiftness"] = {"until": t + 60.0}
        if spell.name == "Stoneclaw Totem":
            m.stun_until = max(m.stun_until, t + 4.0)   # the mob turns on the totem for a few hits
            m.threat_player += 0.0
        if spell.kind == "heal" and spell.cast > 0 and p.buff("Nature's Swiftness", t):
            del p.buffs["Nature's Swiftness"]

    def water_globe(self, p, t):
        """Water Shield's globe on one of your spell crits (client 70425): 2% of maximum mana, one globe every SHIELD_ICD s, as for a hit taken."""
        sh = p.buffs.get("Shield")
        if sh and sh.get("kind") == "water" and sh.get("charges", 0) > 0 and t >= sh.get("icd", 0.0):
            sh["charges"] -= 1
            sh["icd"] = t + SHIELD_ICD
            p.mana = min(p.mana_max, p.mana + 0.02 * p.mana_max)

    def on_hit_taken(self, fight, dmg, crit=False):
        p, m, t = fight.p, fight.m, fight.t
        sh = p.buffs.get("Shield")
        if sh and sh.get("charges", 0) > 0 and t >= sh.get("icd", 0.0):
            sh["charges"] -= 1
            sh["icd"] = t + SHIELD_ICD
            if sh["kind"] == "lightning":
                dmg_out = sh["dmg"] * self.damage_multiplier(Spell("Lightning Shield", "nature"), False)
                if LS_OFFICIAL and m is not None and fight.rng.random() < _tables.spell_miss(m.level - p.level):
                    fight.note("Lightning Shield's orb misses")   # the orb is a spell that can miss and cannot crit (the official
                    return                                       # simulator; the lab let it crit and never miss until 2026-11-19: H19)
                lcrit = (not LS_OFFICIAL) and fight.rng.random() < p.spell_crit
                if lcrit:
                    dmg_out *= 1.5 + self.crit_damage_bonus(Spell("Lightning Shield", "nature", kind="spell"))
                fight.deal(Spell("Lightning Shield", "nature"), dmg_out, lcrit)
            else:
                p.mana = min(p.mana_max, p.mana + 0.02 * p.mana_max)

    def drop_magma(self, fight, s):
        """Magma Totem: one Fire totem at a time, so the Searing Totem goes; its pulses ("N Fire damage to creatures within 8 yards every 2
        seconds" for 20 s, 3.3% of spell power each) become a periodic effect on every mob of the pull within reach when it lands (the
        totem stands at your feet; a mob that walks in later is not added: an assumption that undercounts a straggler)."""
        p, t = fight.p, fight.t
        for om in fight.mobs:
            om.dots = [d for d in om.dots if d[0] != "Searing Totem"]
        dur = s.totem_dur + self.tv("Trial by Fire", 2)   # Trial by Fire: "increases the duration of your Magma Totem by 10/20 sec" (70425)
        ticks = max(1, int(round(dur / s.totem_every)))
        per = (s.totem_pulse + s.totem_coef * p.spell_power) * self.damage_multiplier(s, False)
        crit, mult = p.spell_crit, 1.5 + self.crit_damage_bonus(s)
        reach = max(s.aoe_range, s.totem_radius) + 0.5
        target = fight.m
        try:
            for om in fight.alive():
                if om.dist <= reach:
                    fight.m = om
                    fight.refresh_dot("Magma Totem", per * ticks, ticks, s.totem_every, crit, mult)
        finally:
            fight.m = target
        self.fire_totem = {"name": "Magma Totem", "until": t + dur}

    def searing_follows(self, fight):
        """A pull of several mobs: the Searing Totem shoots the next mob once its target dies (the totem lives 55 s; the fight lab's
        Searing Totem was a periodic effect on the first mob only until 2026-10-09). No effect on single-mob fights."""
        ft = self.fire_totem
        t = fight.t
        if ft and ft["name"] == "Searing Totem" and ft["until"] > t and fight.m.hp > 0 and not fight.dot_active("Searing Totem"):
            ticks = int((ft["until"] - t) / SEARING_INTERVAL)
            if ticks > 0:
                fight.refresh_dot("Searing Totem", ft["per"] * ticks, ticks, SEARING_INTERVAL, ft["crit"], ft["mult"])

    def decide_aoe(self, fight):
        """The area priority (engine.BaseModule.decide_aoe) with the Fire totem rules: Fire Nova only while a Fire totem is down ("enemies
        within 10 yd of your active Fire totem"), and no second Magma Totem while one still pulses."""
        up = self.fire_totem_up(fight.t)
        hide = [n for n in self.spells if (n == "Fire Nova" and up is None) or (n == "Magma Totem" and up == "Magma Totem")]
        held = {n: self.spells.pop(n) for n in hide}
        try:
            return super().decide_aoe(fight)
        finally:
            self.spells.update(held)

    def after_cast(self, fight, spell):
        p, t = fight.p, fight.t
        # Elemental Focus: "a 10% chance to enter a Clearcasting state after casting any Fire, Frost, or Nature damage spell": rolled when
        # the cast is done, hit or miss (rolled on hits only until 2026-10-09); totems are the totem's, not the shaman's (as the raid simulator)
        if (self.rank("Elemental Focus") and spell.kind == "spell" and (spell.dmg_max > 0 or spell.dot > 0) and spell.school in ("fire", "frost", "nature")
                and fight.rng.random() < self.tv("Elemental Focus", 0) / 100):
            p.buffs["Clearcasting"] = {"until": t + 15.0}
        cd = spell.cooldown
        if spell.name == "Fire Nova":
            cd = max(0.0, cd - self.tv("Trial by Fire", 1))
        if spell.name == "Chain Lightning" and p.buff("Lightning Mastery", t):   # "removing the cooldown from Chain Lightning"
            cd = 0.0
        if spell.name in ("Earth Shock", "Flame Shock", "Frost Shock"):
            cd = max(GCD, cd - self.tv("Reverberation", 0))
            for other in ("Earth Shock", "Flame Shock", "Frost Shock"):   # shocks share a cooldown
                p.cooldowns[other] = max(p.cooldowns.get(other, 0.0), t + cd)
            return
        if cd > 0:
            p.cooldowns[spell.name] = t + cd

    def after_fight(self, p, t):
        spent = 0.0
        hw, lhw = self.spells.get("Healing Wave"), self.spells.get("Lesser Healing Wave")
        for _ in range(3):
            if p.hp >= 0.80 * p.hp_max:
                break
            missing = p.hp_max - p.hp
            heal = lhw if (lhw is not None and missing < (lhw.heal_min + lhw.heal_max) / 2 * 1.5) else (hw or lhw)
            if heal is None or p.mana < self.mana_cost(heal):
                break
            p.mana -= self.mana_cost(heal)
            cc = min(1.0, p.spell_crit + self.crit_bonus(heal, False))   # the expected crit (x1.5), Tidal Mastery included
            amount = ((heal.heal_min + heal.heal_max) / 2 + heal.heal_coef * p.spell_power) * self.heal_multiplier(heal) * (1 + 0.5 * cc)
            p.hp = min(p.hp_max, p.hp + amount)
            spent += max(GCD, self.cast_time(heal))
        return spent

    # ------------------------------------------------------------ priority list
    def decide_elemental(self, fight, can, in_melee):
        """Elemental: Lightning Mastery on a fresh mob when ready, Lightning Bolts from range (the pull and while the mob walks in),
        then Flame Shock and Earth Shock on cooldown with Lightning Bolts between them while mana lasts (Chain Lightning on a single
        mob only as CL_SINGLE allows); a bolt in melee eats pushback (Eye of the Storm resists it); the weapon swings whenever
        nothing is cast. Lava Burst left the game on 2026-11-02 (it was cast on cooldown here)."""
        p, m, t = fight.p, fight.m, fight.t
        sp = self.spells
        lb, es, fs, cl = (sp.get(n) for n in ("Lightning Bolt", "Earth Shock", "Flame Shock", "Chain Lightning"))
        hp = m.hp
        avg_lb = ((lb.dmg_min + lb.dmg_max) / 2 + lb.coef * p.spell_power) * self.damage_multiplier(lb, False) if lb else 0.0
        reserve = (self.mana_cost(es) if es else 0.0) + (self.mana_cost(fs) if fs else 0.0)
        lm = sp.get("Lightning Mastery")   # at the start of a fight, before the bolts (Elemental Mastery's rule since client 70425)
        if lm and can(lm) and hp > 0.6 * m.hp_max and not p.buff("Lightning Mastery", t):
            return lm
        # Chain Lightning on one mob (2026-11-02: 145% of a Lightning Bolt for 225% of its mana, a 2.5 s cast and a 6 s cooldown, none under
        # Lightning Mastery): CL_SINGLE 0 never, 1 only under Lightning Mastery, 2 whenever ready; above CL_SINGLE_MANA of the mana only
        if (cl and self.CL_SINGLE and can(cl) and (self.CL_SINGLE >= 2 or p.buff("Lightning Mastery", t)) and m.dist <= cl.range
                and p.mana >= self.CL_SINGLE_MANA * p.mana_max and hp > avg_lb):
            return cl
        if not in_melee:
            if lb and can(lb) and m.dist <= lb.range + self.tv("Elemental Reach", 0) and (m.dist - MELEE_RANGE) / max(0.1, m.speed(t)) >= self.cast_time(lb) - 0.6:
                return lb
            if fs and can(fs) and not fight.dot_active("Flame Shock") and m.dist <= fs.range and hp > 0.3 * m.hp_max:
                return fs
            if es and can(es) and m.dist <= es.range and hp <= es.dmg_max * 1.2:
                return es
            return None
        if es and can(es) and hp <= es.dmg_max * self.damage_multiplier(es, False):
            return es
        if fs and can(fs) and not fight.dot_active("Flame Shock") and hp > 0.3 * m.hp_max:
            return fs
        if es and can(es) and hp > es.dmg_min * 0.5:
            return es
        fn = self.fire_nova_single(fight, can)
        if fn is not None:
            return fn
        if lb and can(lb) and p.mana - self.mana_cost(lb) >= reserve and hp > avg_lb * 0.6:
            return lb
        return None

    def decide(self, fight):
        if len(fight.mobs) > 1:
            self.searing_follows(fight)
        if fight.others():   # a pull of several mobs: the area priority first (engine.BaseModule.decide_aoe, AOE below)
            r = self.decide_aoe(fight)
            if r is not None:
                return r
        p, m, t = fight.p, fight.m, fight.t
        sp = self.spells
        in_melee = m.in_melee and m.dist <= MELEE_RANGE + 0.5

        def can(s):
            return s is not None and p.ready(s.name, t) and fight.can_afford(s, self.mana_cost(s))

        lb, ss, es, fs, claw, lhw, hw, ns = (sp.get(n) for n in ("Lightning Bolt", "Stormstrike", "Earth Shock", "Flame Shock", "Stoneclaw Totem", "Lesser Healing Wave", "Healing Wave", "Nature's Swiftness"))
        hp = m.hp
        mw = p.buff("Maelstrom Weapon", t)
        # emergencies
        if p.hp < 0.30 * p.hp_max and hp > 0.2 * m.hp_max:
            if ns and can(ns) and hw and not p.buff("Nature's Swiftness", t):
                return ns
            if hw and can(hw) and p.buff("Nature's Swiftness", t):
                return hw
            if claw and can(claw) and not m.stunned(t):
                return claw
        if p.hp < 0.40 * p.hp_max and hp > 0.25 * m.hp_max and lhw and can(lhw) and (m.stunned(t) or not in_melee or p.mana > 0.5 * p.mana_max):
            return lhw
        # a casting mob: Earth Shock interrupts it (2 s lockout, it runs in)
        if m.caster and m.casting(t) and es and can(es) and m.dist <= es.range:
            return es
        if self.spec.startswith("elemental"):
            return self.decide_elemental(fight, can, in_melee)
        # the pull: a bolt while the mob walks in
        if not in_melee:
            if lb and can(lb) and m.dist <= lb.range + self.tv("Elemental Reach", 0) and (m.dist - MELEE_RANGE) / max(0.1, m.speed(t)) >= self.cast_time(lb) - 0.6:
                return lb
            return "advance"
        if lb and can(lb) and mw and mw["stacks"] >= 5 and hp > lb.dmg_max:
            return lb
        if ss and can(ss):
            return ss
        if es and can(es) and hp > es.dmg_min * 0.5:
            return es
        fn = self.fire_nova_single(fight, can)
        if fn is not None:
            return fn
        if fs and can(fs) and not fight.dot_active("Flame Shock") and p.mana > 0.55 * p.mana_max and hp > 0.4 * m.hp_max:
            return fs
        return None
