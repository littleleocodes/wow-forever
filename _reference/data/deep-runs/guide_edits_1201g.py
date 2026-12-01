"""The guide and tagline edits of m1125/guide-fixes-1201b.md (the audit session's GO of 2026-12-01 ~11:4x): exact replacements in the
hand-kept guides/<class>.json and spec_modes.HYBRID_NAMES, each old text found exactly once or the script stops; the files keep their own
bytes otherwise (line ends, escaping)."""
import pathlib
import sys

D = pathlib.Path(__file__).resolve().parents[1]
EDITS = {
    "guides/shaman.json": [
        ("This 29/22/0 build takes no **Lightning Mastery**. In a 3-minute raid fight: **Lightning Bolt** 68 casts, **Chain Lightning** 13, "
         "**Flame Shock** 9, **Searing Totem** 4; **Lightning Bolt** 68% of the damage, **Chain Lightning** 14%, **Flame Shock** 13%, "
         "**Searing Totem** 4%.",
         "This 31/11/9 build takes **Lightning Mastery**: about one and a half times a fight it gives 15 seconds of **Lightning Bolt** casts "
         "0.5 seconds faster and **Chain Lightning** without its cooldown. In a 3-minute raid fight: **Lightning Bolt** 71 casts, **Chain "
         "Lightning** 13, **Flame Shock** 9, **Searing Totem** 4; **Lightning Bolt** 70% of the damage, **Chain Lightning** 14%, **Flame "
         "Shock** 11%, **Searing Totem** 4%."),
        ("**Flame Shock** whenever it is off the boss: 13% of your damage.", "**Flame Shock** whenever it is off the boss: 11% of your damage."),
        ("**Lightning Bolt** is the filler, 68 casts and 68% of your damage", "**Lightning Bolt** is the filler, 71 casts and 70% of your damage"),
        ("**Elemental Fury** (4 points) 80% to your crit bonus (a spell crit deals 190% instead of 150%)",
         "**Elemental Fury** (5 points) 100% to your crit bonus (a spell crit deals 200% instead of 150%)"),
        ("From Enhancement, **Ancestral Knowledge** adds 10% Intellect. **Eye of the Storm**, **Earth's Grasp**, **Anticipation** and "
         "**Toughness** are there to reach the next tiers: the simulator finds no change without any of them.",
         "From Enhancement, **Ancestral Knowledge** adds 10% Intellect. From Restoration, **Tidal Focus** adds 5% to your chance to hit, "
         "**Mindfulness** keeps half your mana regeneration going while you cast, and **Natural Grace** takes 15% off your spells' threat. "
         "**Eye of the Storm** and **Elemental Reach** are there to reach the next tiers: the simulator finds no change without either."),
    ],
    "guides/mage.json": [
        ("Threat: this build has no **Frost Channeling**, so your Frost spells keep their full threat; **Arcane Subtlety** lowers Arcane "
         "threat only.",
         "Threat: **Frost Channeling** (3 points) takes 30% off your Frost spells' threat and 15% off their mana cost; **Arcane Subtlety** "
         "takes 30% off your Arcane threat, and its 15 Spell Piercing counts toward Forever's piercing bonus."),
    ],
    "guides/hunter.json": [
        ("The page's earlier pick, the petless build with **Lone Wolf**, does", "The page's earlier pick, the petless build with Lone Wolf, does"),
        ("against 915 for Melee Survival with **Lone Wolf** on this rotation", "against 915 for Melee Survival with Lone Wolf on this rotation"),
        ("every 24 seconds with 1 point in **Survivalist's Discipline**.", "every 18 seconds with 2 points in **Survivalist's Discipline**."),
    ],
    "spec_modes.py": [
        ('''        "raid": "Dual-wield melee with no pet out: Summon Hawk and Lone Wolf from the other trees (16/11/24). The no-pet option: in a full "
                "raid about 3% ahead of Melee Survival without a pet and 6% behind Survival with its pet (864 against 836 and 915 DPS, "
                "2026-11-22)."}),''',
         '''        # 2026-12-01 (the audit session's GO on m1125/guide-fixes-1201b.md): the pick is the simulator's SV Melee build with the pet out
        "raid": "Dual-wield melee with the pet out: the official simulator's own SV Melee build (16/10/25), Survival's melee talents with "
                "Beast Mastery's pet talents and Summon Hawk; in a full raid level with the Survival page (999 against 1003 DPS, "
                "2026-12-01)."}),'''),
    ],
}

for rel, pairs in EDITS.items():
    p = D / rel
    b = p.read_bytes()
    crlf = b"\r\n" in b
    t = b.decode("utf-8").replace("\r\n", "\n")
    for old, new in pairs:
        n = t.count(old)
        if n != 1:
            sys.exit(f"STOP: {rel}: found {n} times: {old[:80]}")
        t = t.replace(old, new)
    p.write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print(f"{rel}: {len(pairs)} edits")
