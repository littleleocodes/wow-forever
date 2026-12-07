# Arcane Mage — PvP

[Mage](../README.md) > [PvP](README.md) > Arcane

**Thin: 2 counted Forever sources, no agreed build.** Both are shown; neither leads. This page is checked again as guides appear.

**What they share:** Improved Channeling 2-5, Arcane Concentration 5, Missile Barrage 1-2, Arcane Blast 1, Improved Counterspell 2, Arcane Meditation 2-3, Arcane Wrath 1, Presence of Mind 1, Arcane Mind 5, Arcane Instability 3, Arcane Power 1.

They split on the second tree: Fire (Pyroblast, Impact) against Frost (Ice Block, Shatter).

## The builds

| Source | Kind | Date | Build | What it is for | Counted |
|---|---|---|---|---|---|
| [Wowhead (Foolipe)](https://www.wowhead.com/forever/guide/classes/mage/arcane/talent-builds-pve-dps) | guide site, named author | 2026-11-18 | [32/19/0](https://talentsforever.com/mage/60/050205220102211531-505230012001--12) | "Pyro PoM Pyro": control a target, hard-cast Pyroblast, then Presence of Mind into an instant Pyroblast or Arcane Wrath; Heating Up from long-range Fire Blasts; Impact; tied to the 3-minute cooldowns | yes |
| [WoWForeverBuilds](https://wowforeverbuilds.com/guide/arcane-mage-pvp-guide) | fan site or theorycraft | 2026-11-16 | [32/0/19](https://talentsforever.com/mage/60/023025102102311531--2030323101013-12) | Presence of Mind and Arcane Power burst for duels, with Frost control and Ice Block | yes |
| [LFCarry](https://lfcarry.com/guides/wow-forever-mage-pvp) | boost or gold seller | 2026-12-03 | 17/0/34, 0/21/30, 21/0/30 | - | no: a seller, splits only |
| [talentsforever.com PvP tags](https://talentsforever.com/) | players' tags on talentsforever.com | 2026-11-04 | 3/5/43 (3 tags) | - | no: background: players' tags; the duel lab's field build |

Not read: Mobalytics: no mage PvP guide (its Frost guide is PvE). aotc.gg: refused automated reads (HTTP 429). Reddit: closed to our tools. Blizzard forums: no Forever mage PvP thread on 2026-12-07. Timesaver: a leveling build only.

## Since the sources were written

- 2026-12-01 (mage): Fingers of Frost rolls once per Blizzard wave; Frigid Power (Ice Barrier's Frost damage buff) can be dispelled; Clearcasting and Arcane Blast fixes; Stamina gives 15 health a point above 20.
- 2026-12-04: no mage change.

No change since the sources touches a talent the builds choose between, so no build is marked as written before a change.

## The duel lab's note

This project's duel lab (level-60 duels between its own AI, an open field; a model, not PvP) no longer picks the build. What it says about the community's:

| Build | Source | Duels won against the field | Easiest | Hardest |
|---|---|---|---|---|
| [32/19/0](https://talentsforever.com/mage/60/050205220102211531-505230012001--12) | Wowhead (Foolipe) | 33% | Mage 97% | Warlock 0% |
| [32/0/19](https://talentsforever.com/mage/60/023025102102311531--2030323101013-12) | WoWForeverBuilds | 22% | Warrior 76% | Warlock 0% |

240 duels a matchup on each of two seeds against the field (each class's most-tagged PvP build on talentsforever.com). A few points between builds is within what the lab's AI can tell apart; battlegrounds are not simulated.

- **The lab's own duel build:** 33/7/11, 52% of duels ([open the talent tree](https://talentsforever.com/mage/60/250005222110311431-5002-2320102001-12); every tree's search is on [the research page](../research/pvp/README.md)).
- **Where the two differ** (the lab's build first, then the Wowhead (Foolipe) build): the shaman 95% and 49%, the warrior 79% and 46%, the hunter 45% and 17%, the rogue 32% and 5%. Against the rest of the field they are within 10 points. The lab's AI plays every build the same way; whether the gap holds in real play is open.
- **What wins those duels for the lab's build:** not clear from the records. Against the warrior and the shaman the two deal damage at about the same rate, and the lab's build ends its duels with more health left (48% against 21% against the warrior); the hunter and rogue gaps do not show in the profile (19% and 17%, 12% and 3%). Cause not examined beyond that. (duel_profile.py: 120 duels a matchup, seed 3, the lab's default gear; it shows the direction of the gaps, not their full size, and the record is _reference/data/duellab/profiles/mage-2026-12-07.log.)
- **It agrees on:** Improved Channeling, Arcane Concentration, Missile Barrage, Arcane Blast, Arcane Meditation, Arcane Wrath, Presence of Mind, Arcane Instability, Arcane Power.
- **It leaves out:** Improved Counterspell (2 of 2 sources take 2; it takes 0), Arcane Mind (2 of 2 sources take 5; it takes 4). Where these are escapes, defensives or control (the lab's blind spots, which it values least), the community's choice stands with no cost shown.
- **It takes what no source takes:** Wand Specialization, Arcane Shielding, Improved Frostbolt.

## Limits

- The sources were read on 2026-12-07 and decoded against the live talent trees (client 1.60.1.71309); each counted build is legal there. A community build is what players recommend, not a measurement; no simulator plays battlegrounds.
- Talentsforever.com's popular list carries no mode, so it is no PvP source on its own.

More: [the research page](../research/pvp/README.md) (the duel lab's searches and checks) and [every matchup of the field](../../_reference/pvp-matchups.md).

**Macro ideas:** [every spec's macros](../macros.md), with the keys each one frees.

---
*Generated by `_reference/data/duellab/render_pvp_pages.py` on 2026-12-07 from `_reference/data/pvp-community.json` (sources read 2026-12-07) and the duel lab's records. Do not hand-edit.*

