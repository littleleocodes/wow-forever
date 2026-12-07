# Fire Mage — PvP

[Mage](../README.md) > [PvP](README.md) > Fire

**Thin: 2 counted Forever sources, no agreed build.** Both are shown; neither leads. This page is checked again as guides appear.

**What they share:** Incineration 3-5, Accelerant 3-5, Ignite 5, Impact 3, Pyroblast 1, Improved Fire Blast 2, Heating Up 1, Critical Mass 3, Precision 2-3.

They split on the second tree: Arcane (Presence of Mind, Improved Counterspell) against Frost (Ice Block, Frostbite, Shatter).

No Forever PvP specialist covers Fire; LFCarry's tier list grades it C.

## The builds

| Source | Kind | Date | Build | What it is for | Counted |
|---|---|---|---|---|---|
| [Wowhead (Foolipe)](https://www.wowhead.com/forever/guide/classes/mage/fire/talent-builds-pve-dps) | guide site, named author | 2026-11-04 | [21/28/2](https://talentsforever.com/mage/60/050205220002201-35523001230103-002-12) | Presence of Mind and Pyroblast burst; long-range Improved Fire Blast builds Heating Up; Improved Scorch for long fights; Impact stuns; keeps Improved Counterspell | yes |
| [WoWForeverBuilds](https://wowforeverbuilds.com/guide/fire-mage-pvp-guide) | fan site or theorycraft | 2026-11-16 | [0/31/20](https://talentsforever.com/mage/60/-53503301200133101-2031323101013-12) | Fire burst with Frost control (Frostbite, Improved Frost Nova, Permafrost, Shatter, Ice Block); Impact and Blast Wave for area control | yes |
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
| [0/31/20](https://talentsforever.com/mage/60/-53503301200133101-2031323101013-12) | WoWForeverBuilds | 36% | Warrior 93% | Paladin 0% |
| [21/28/2](https://talentsforever.com/mage/60/050205220002201-35523001230103-002-12) | Wowhead (Foolipe) | 22% | Mage 86% | Paladin 0% |

240 duels a matchup on each of two seeds against the field (each class's most-tagged PvP build on talentsforever.com). A few points between builds is within what the lab's AI can tell apart; battlegrounds are not simulated.

- **The lab's own duel build:** 0/33/18, 34% of duels (duelled on 2026-12-07 with the builds above, on the same fights and seeds) ([open the talent tree](https://talentsforever.com/mage/60/-45513301200103131-2131313001201-12); every tree's search is on [the research page](../research/pvp/README.md)).
- **Where the two differ** (the lab's build first, then the Wowhead (Foolipe) build): the warrior 88% and 33%, the rogue 28% and 7%, the shaman 49% and 29%. Against the rest of the field they are within 10 points. The lab's AI plays every build the same way; whether the gap holds in real play is open.
- **What wins those duels for the lab's build:** its play rather than one talent. Against the warrior the lab's build spends 4 seconds a duel casting against the Wowhead build's 11 (more Fireballs and Frostbolts, half a Polymorph a duel) and deals 192 damage a second against 148; against the rogue the Wowhead build spends one global cooldown a duel on Polymorph and deals 68 a second against 91. Which talents make the two play that way is not examined, and the druid gap does not show in the profile. (duel_profile.py: 120 duels a matchup, seed 3, the lab's default gear; it shows the direction of the gaps, not their full size, and the record is _reference/data/duellab/profiles/mage-2026-12-07.log.)
- **It agrees on:** Incineration, Accelerant, Ignite, Impact, Pyroblast, Improved Fire Blast, Heating Up, Critical Mass, Precision.
- **It takes what no source takes:** Fire Power, Improved Frostbolt, Arctic Reach.

## Limits

- The sources were read on 2026-12-07 and decoded against the live talent trees (client 1.60.1.71309); each counted build is legal there. A community build is what players recommend, not a measurement; no simulator plays battlegrounds.
- Talentsforever.com's popular list carries no mode, so it is no PvP source on its own.

More: [the research page](../research/pvp/README.md) (the duel lab's searches and checks) and [every matchup of the field](../../_reference/pvp-matchups.md).

**Macro ideas:** [every spec's macros](../macros.md), with the keys each one frees.

---
*Generated by `_reference/data/duellab/render_pvp_pages.py` on 2026-12-07 from `_reference/data/pvp-community.json` (sources read 2026-12-07) and the duel lab's records. Do not hand-edit.*

