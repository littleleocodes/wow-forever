# Combat Rogue — PvP

[Rogue](../README.md) > [PvP](README.md) > Combat

**Thin: 2 counted Forever sources, no agreed build.** Both are shown; neither leads. This page is checked again as guides appear.

**What they share:** Improved Gouge 3, Malice 5, Ruthlessness 2-3, Vigor 1-2, Lethality 2, Coup de Grace 3, Efficient Strikes 2, Deflection 3, Precision 3, Improved Sprint 2, Endurance 2, Riposte 1, Improved Kick 2, Flawless Execution 1, Aggression 3, Dual Wield Specialization 2, Blade Flurry 1, Hack and Slash 5, Flash of Steel 4-5, Adrenaline Rush 1.

## The builds

| Source | Kind | Date | Build | What it is for | Counted |
|---|---|---|---|---|---|
| [WoWForeverBuilds](https://wowforeverbuilds.com/guide/combat-rogue-pvp-guide) | fan site or theorycraft | 2026-11-22 | [13/38/0](https://talentsforever.com/rogue/60/305200102-3200332210212321551--12) | Adrenaline Rush with swords, for battlegrounds and world PvP; written before the 2026-12-04 changes | yes |
| [Forever Battlegrounds (Rag)](https://foreverbattlegrounds.com/classes/rogue/combat/) | guide site, named author | 2026-12-04 | [16/35/0](https://talentsforever.com/rogue/60/30530020201-3200332210210321541--12) | battlegrounds: Adrenaline Rush, Endurance; written before the 2026-12-04 changes | yes |
| [Forever Battlegrounds (Rag)](https://foreverbattlegrounds.com/classes/rogue/combat/) | guide site, named author | 2026-12-04 | [13/38/0](https://talentsforever.com/rogue/60/305300002-3250332210210021551--12) | flag runner (dodge and escape); written before the 2026-12-04 changes | no: shown only |

Not read: RankedBoost: no Assassination or Combat PvP page (404); its Assassination build is a card on the class's builds page. Elitist Gaming: a seller, not read. Reddit and aotc.gg: closed to our tools.

## Since the sources were written

- 2026-12-01 and 2026-12-03 (rogue): Shadow Focus and Relentless Strikes fixes.
- 2026-12-04 (rogue tuning): Mutilate (100% weapon damage and 44 a weapon, +50% on poisoned targets); Hemorrhage (145% weapon damage, 210% with a dagger, bleed bonus 40%); Aggression 10/20/30%; Dual Wield Specialization 50/100%; Boot Knife's Shank also takes 10 Energy off the next finisher; Eviscerate, Garrote (+17%), Rupture, Instant Poison (+20%) and Deadly Poison (+33%) up.

Every source but Wowhead's Standard PvP page was written before the 2026-12-04 tuning or may have been: Forever Battlegrounds' pages carry that date, but its Assassination and Combat text gives the old Mutilate, Aggression and Dual Wield Specialization numbers, and its Subtlety text says nothing either way. The tuning changed talents these builds choose between (Mutilate, Hemorrhage, Aggression, Dual Wield Specialization, Boot Knife): their builds are marked, and kept until sources written after the change exist.

## The duel lab's note

This project's duel lab (level-60 duels between its own AI, an open field; a model, not PvP) no longer picks the build. What it says about the community's:

The duel lab still plays the rogue's numbers from before the 2026-12-04 tuning; they come in with the December re-pin.

| Build | Source | Duels won against the field | Easiest | Hardest |
|---|---|---|---|---|
| [16/35/0](https://talentsforever.com/rogue/60/30530020201-3200332210210321541--12) | Forever Battlegrounds (Rag) | 45% | Druid 95% | Hunter 1% |
| [13/38/0](https://talentsforever.com/rogue/60/305200102-3200332210212321551--12) | WoWForeverBuilds | 38% | Druid 95% | Hunter 1% |
| [13/38/0](https://talentsforever.com/rogue/60/305300002-3250332210210021551--12) | Forever Battlegrounds (Rag) (flag runner (dodge and escape)) | 31% | Druid 92% | Hunter 1% |

240 duels a matchup on each of two seeds against the field (each class's most-tagged PvP build on talentsforever.com). A few points between builds is within what the lab's AI can tell apart; battlegrounds are not simulated.

- **The lab's own duel build:** 2/32/17, 42% of duels (duelled on 2026-12-07 with the builds above, on the same fights and seeds) ([open the talent tree](https://talentsforever.com/rogue/60/002-3250330010112321041-330111121211-12); every tree's search is on [the research page](../research/pvp/README.md)).
- **Where the two differ** (the lab's build first, then the WoWForeverBuilds build): the shaman 83% and 54%, the rogue 71% and 51%, the warlock 26% and 41%, the priest 43% and 55%. Against the rest of the field they are within 10 points. The lab's AI plays every build the same way; whether the gap holds in real play is open.
- **What wins those duels for the lab's build:** partly examined. Against the shaman the lab's build finishes with Eviscerate 1.3 times a duel against 0.5 (Premeditation, Initiative and Setup give it combo points), for 1,191 Eviscerate damage against 324; against the priest and the warlock the WoWForeverBuilds build wins more (the profile shows it for the priest too: 58% of duels against 43%), which is not explained. (duel_profile.py: 120 duels a matchup, seed 3, the lab's default gear; it shows the direction of the gaps, not their full size, and the record is _reference/data/duellab/profiles/rogue-2026-12-07.log. The lab plays the numbers from before the 12-04 tuning.)
- **It agrees on:** Coup de Grace, Efficient Strikes, Deflection, Precision, Riposte, Flawless Execution, Aggression, Dual Wield Specialization, Blade Flurry, Flash of Steel, Adrenaline Rush.
- **It leaves out:** Improved Gouge (2 of 2 sources take 3; it takes 0), Malice (2 of 2 sources take 5; it takes 2), Ruthlessness (2 of 2 sources take 2-3; it takes 0), Vigor (2 of 2 sources take 1-2; it takes 0), Lethality (2 of 2 sources take 2; it takes 0), Improved Sprint (2 of 2 sources take 2; it takes 0), Endurance (2 of 2 sources take 2; it takes 0), Improved Kick (2 of 2 sources take 2; it takes 1), Hack and Slash (2 of 2 sources take 5; it takes 0). Where these are escapes, defensives or control (the lab's blind spots, which it values least), the community's choice stands with no cost shown.
- **It takes what no source takes:** Lightning Reflexes, Setup, Master of Deception, Dirty Deeds, Camouflage, Improved Ambush, Dirty Tricks, Initiative, Premeditation, Serrated Blades, Elusiveness, Ghostly Strike.

## Limits

- The sources were read on 2026-12-07 and decoded against the live talent trees (client 1.60.1.71309); each counted build is legal there. A community build is what players recommend, not a measurement; no simulator plays battlegrounds.
- Talentsforever.com's popular list carries no mode, so it is no PvP source on its own.

More: [the research page](../research/pvp/README.md) (the duel lab's searches and checks) and [every matchup of the field](../../_reference/pvp-matchups.md).

**Macro ideas:** [every spec's macros](../macros.md), with the keys each one frees.

---
*Generated by `_reference/data/duellab/render_pvp_pages.py` on 2026-12-07 from `_reference/data/pvp-community.json` (sources read 2026-12-07) and the duel lab's records. Do not hand-edit.*

