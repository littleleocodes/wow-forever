# Assassination/Subtlety hybrid — Raid (open talent search) — 27/2/22

*[Rogue](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 27/2/22 (Assassination / Combat / Subtlety) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The Assassination/Subtlety hybrid (an Assassination/Subtlety hybrid) raid build the open talent search found on 2026-11-10: every legal 51-point build with no tree rule, searched in the community simulator's subtlety-raid rotation in a full raid (every raid buff and debuff: the group setting; raidsim/family_search.py: every pair of keystones polished by a short hill climb first, then the machine-learning search, the winner raced against the rotation's builds over 30,000 fights). +24.4% over subtlety-hemo-raid, the best of our builds in that rotation.

## Point allocation

### Assassination (27)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Improved Gouge** | 1/3 | changed | Increases the duration of your Gouge ability by 0.5 sec. |
| **Malice** | 5/5 | changed | Increases your critical strike chance with all attacks and Poisons by 5%. |
| **Ruthlessness** | 3/3 | unchanged | Gives your finishing moves a 60% chance to add a Combo Point to your target. |
| **Improved Slice and Dice** | 3/3 | unchanged | Increases the duration of your Slice and Dice ability by 45%. |
| **Vigor** | 1/2 | changed | Increases your maximum Energy by 5. |
| **Blood Splatter** | 1/1 | **NEW** | Increases the duration of your Rupture ability by 6 sec and your Garrote ability by 9 sec. |
| **Lethality** | 2/2 | changed | Increases the critical strike damage bonus of your Sinister Strike, Gouge, Backstab, Mutilate, Ghostly Strike, and Hemorrhage abilities by 20%. |
| **Improved Poisons** | 4/5 | changed | Increases the chance to apply Poisons to your target by 8%, and gives Poison applications a 40% chance to not consume a charge. |
| **Relentless Strikes** | 5/5 | unchanged | Your finishing moves have a 20% chance per Combo Point to restore 25 Energy. |
| **Venom** | 1/1 | **NEW** | Causes your Shank ability to increase your Poison damage by 30% and your chance to apply Poisons by 20% for 6 sec. |
| **Seal Fate** | 1/3 | moved | Your critical strikes from abilities that add Combo Points have a 33% chance to add an additional Combo Point. |

### Combat (2)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Efficient Strikes** | 2/2 | unchanged | Reduces the Energy cost of your Sinister Strike and Hemorrhage abilities by 5. |

### Subtlety (22)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Setup** | 2/3 | changed | Gives you a 30% chance to add a Combo Point to your target after Dodging their attack or fully resisting one of their spells. |
| **Opportunity** | 5/5 | changed | Increases the damage dealt by your Backstab, Garrote, Ambush, and Mutilate abilities by 20%. |
| **Dirty Deeds** | 2/2 | changed | Reduces the Energy cost of your Cheap Shot and Garrote abilities by 20, and your Garrote ability no longer requires you to be behind your target. |
| **Camouflage** | 2/3 | changed | Reduces your speed penalty from your Stealth ability by 10% and reduces its cooldown by 4 sec. |
| **Improved Ambush** | 1/3 | moved | Increases the critical strike chance of your Ambush ability by 15%. |
| **Initiative** | 3/3 | changed | Gives you a 100% chance to add an additional combo point to your target when using your Ambush, Garrote, or Cheap Shot ability. |
| **Premeditation** | 1/1 | changed | Adds 2 Combo Points to your target. You must add to or use those combo points within 20 sec or the combo points are lost. |
| **Serrated Blades** | 3/3 | changed | Causes your attacks to ignore 9% of your target's Armor and increases the damage dealt by your Rupture ability by 30%. |
| **Ghostly Strike** | 1/1 | changed | A strike that deals 125% (180% if a Dagger is equipped in your Main Hand) weapon damage, increases your chance to dodge by 15% for 7 sec, and causes your next Ambush or Garrote cast within 7 sec to not require Stealth. Awards 1 combo point. |
| **Preparation** | 1/1 | unchanged | When activated, this ability immediately finishes the cooldown on your other Rogue abilities. |
| **Hemorrhage** | 1/1 | changed | An instant strike that deals 145% weapon damage (210% if a Dagger is equipped) and causes the target to take 40% increased Rupture and Garrote damage from the Rogue. Lasts 15 sec. Awards 1 Combo Point. |

## Core talents (priority order)

1. **Dirty Deeds** — 273 DPS lost without it (34% of the build in a full raid; removal, 12,000 fights).
2. **Hemorrhage** — 69 DPS lost without it (9% of the build in a full raid; removal, 12,000 fights).
3. **Relentless Strikes** — 64 DPS lost without it (8% of the build in a full raid; removal, 12,000 fights).
4. **Blood Splatter** — 44 DPS lost without it (6% of the build in a full raid; removal, 12,000 fights).
5. **Venom** — 44 DPS lost without it (6% of the build in a full raid; removal, 12,000 fights).
6. **Ghostly Strike** — 44 DPS lost without it (6% of the build in a full raid; removal, 12,000 fights).
7. **Efficient Strikes** — 35 DPS lost without it (4% of the build in a full raid; removal, 12,000 fights).
8. **Malice** — 35 DPS lost without it (4% of the build in a full raid; removal, 12,000 fights).

## Rank among our builds and the community simulator's

**3 of 4** for `subtlety-raid` by training-dummy DPS in the community simulator (wowsims/forever 03b1a2c (client 71037)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`subtlety-ml-raid`](subtlety-ml-raid.md) | ours: derived (ML search) | 12/8/31 | 486 | +0.0% | 826 | -0.0% | 0 s |
| 2 | *Subtlety Hemo* | community simulator | - | 486 | +0.0% | 826 | -0.0% | 0 s |
| 3 | **[`hybrid-assassination-subtlety-open-raid`](hybrid-assassination-subtlety-open-raid.md)** | ours: derived (open search) | 27/2/22 | 469 | -3.6% | 826 | +0.0% | 0 s |
| 4 | [`subtlety-hemo-raid`](subtlety-hemo-raid.md) | ours: hand draft | 21/0/30 | 377 | -22.4% | 676 | -18.2% | 0 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 7 passes, the last 2026-10-10, 17 changes to the base rotation; third-seed check: open winner 349 -> 374 DPS (+7.2%), subtlety-hemo-raid 347 -> 399 DPS (+14.9%), sim preset: Subtlety Hemo 15/0/36 319 -> 356 DPS (+11.5%)):
  1. drop 'combo points ≥ 4' from the condition: if combo points ≥ 4 and not Rupture is on the target and time left in the fight > 8: cast Rupture (+1.8%, pass 1)
  2. only with 20s or more of the fight left: if (combo points ≥ 1 and not Slice and Dice is up and time left in the fight ≥ 6 or combo points ≥ 5 and time left on Slice and Dice < 3 and time left in the fight > 9): cast Slice and Dice (+0.6%, pass 1)
  3. threshold 20s -> 40s: if (combo points ≥ 1 and not Slice and Dice is up and time left in the fight ≥ 6 or combo points ≥ 5 and time left on Slice and Dice < 3 and time left in the fight > 9) and time left in the fight ≥ 20s: cast Slice and Dice (+0.6%, pass 1)
  4. threshold 40s -> 80s: if (combo points ≥ 1 and not Slice and Dice is up and time left in the fight ≥ 6 or combo points ≥ 5 and time left on Slice and Dice < 3 and time left in the fight > 9) and time left in the fight ≥ 40s: cast Slice and Dice (+0.5%, pass 1)
  5. insert at the top: if time left on Expose Armor < 3 and combo points ≥ 5 and time left in the fight ≥ 3: cast Expose Armor (+2.5%, pass 1)
  6. threshold 4 -> 5: if combo points ≥ 4 and (Slice and Dice is up or energy ≥ 79 or time left in the fight < 6): cast Eviscerate (+2.2%, pass 1)
  7. only with 20s or more of the fight left: if time left on Expose Armor < 3 and combo points ≥ 5 and time left in the fight ≥ 3: cast Expose Armor (+0.2%, pass 1)
  8. insert at the top: if energy ≤ 29 and combo points < 5 and time left on Expose Armor ≤ 6 and timeToNextEnergyTick > 1 and not Adrenaline Rush is up: cast Thistle Tea (+0.4%, pass 3)
  9. threshold 20s -> 10s: if time left on Expose Armor < 3 and combo points ≥ 5 and time left in the fight ≥ 3 and time left in the fight ≥ 20s: cast Expose Armor (+0.3%, pass 3)
  10. threshold 8 -> 12: if not Rupture is on the target and time left in the fight > 8: cast Rupture (+0.2%, pass 3)
  11. threshold 3 -> 5: if time left on Expose Armor < 3 and combo points ≥ 5 and time left in the fight ≥ 3 and time left in the fight ≥ 10s: cast Expose Armor (+0.2%, pass 3)
  12. insert in the middle: cast Garrote (+3.0%, pass 4)
  13. spell probe: insert before the filler: cast Blade Flurry (+0.5%, pass 5)
  14. threshold 80s -> 160s: if (combo points ≥ 1 and not Slice and Dice is up and time left in the fight ≥ 6 or combo points ≥ 5 and time left on Slice and Dice < 3 and time left in the fight > 9) and time left in the fight ≥ 80s: cast Slice and Dice (+1.8%, pass 6)
  15. threshold 60 -> 30: if energy ≥ 60 and combo points ≤ 1 and Slice and Dice is up and time left in the fight > 10: cast Vanish (+0.5%, pass 6)
  16. drop: if energy ≤ 29 and combo points < 5 and time left on Expose Armor ≤ 6 and timeToNextEnergyTick > 1 and not Adrenaline Rush is up: cast Thistle Tea (+3.0%, pass 7)
  17. insert at the end: cast Preparation (+0.3%, pass 7)
- **A fully buffed raid:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 13 passes, the last 2026-11-10, 24 changes to the base rotation; third-seed check: open winner 789 -> 796 DPS (+0.9%), subtlety-hemo-raid 626 -> 639 DPS (+2.0%), sim preset: Subtlety Hemo 788 -> 788 DPS (+0.0%)):
  1. drop 'combo points ≥ 4' from the condition: if combo points ≥ 4 and not Rupture is on the target and time left in the fight > 8: cast Rupture (+1.1%, pass 1)
  2. only with 20s or more of the fight left: if (combo points ≥ 1 and not Slice and Dice is up and time left in the fight ≥ 6 or combo points ≥ 5 and time left on Slice and Dice < 3 and time left in the fight > 9): cast Slice and Dice (+0.3%, pass 1)
  3. insert at the top: if combo points ≥ 4 and not Rupture is on the target and time left in the fight > 8: cast Rupture (+0.2%, pass 2)
  4. threshold 5 -> 3.75: if (combo points ≥ 1 and not Slice and Dice is up and time left in the fight ≥ 6 or combo points ≥ 5 and time left on Slice and Dice < 3 and time left in the fight > 9) and time left in the fight ≥ 20s: cast Slice and Dice (+0.3%, pass 2)
  5. threshold 4 -> 2: if combo points ≥ 4 and not Rupture is on the target and time left in the fight > 8: cast Rupture (+0.2%, pass 2)
  6. insert in the middle: if not Garrote is on the target: cast Garrote (+1.7%, pass 4)
  7. spell probe: insert before the filler: cast Cold Blood (+0.4%, pass 5)
  8. spell probe: insert before the filler: if auraIsInactive: cast Ghostly Strike (+0.4%, pass 5)
  9. threshold 1 -> 3: if energy ≥ 60 and combo points ≤ 1 and Slice and Dice is up and time left in the fight > 10: cast Vanish (+0.2%, pass 6)
  10. move down below 'cast Cold Blood': if auraIsInactive: cast Ghostly Strike (+0.2%, pass 6)
  11. insert before the filler: if (combo points ≥ 1 and not Slice and Dice is up and time left in the fight ≥ 6 or combo points ≥ 5 and time left on Slice and Dice < 2 and time left in the fight > 9): cast Slice and Dice (+0.2%, pass 7)
  12. spell probe: insert before the filler: cast Blade Flurry (+0.3%, pass 9)
  13. insert in the middle: if (energy ≤ 15 or Eureka! is known and energy ≤ 25 and Eureka! is up) and (combo points < 3 or variableRef or Eureka! is up): cast Thistle Tea (+2.7%, pass 10)
  14. drop: if auraIsInactive: cast Ghostly Strike (+0.3%, pass 10)
  15. threshold 3 -> 1: if (energy ≤ 15 or Eureka! is known and energy ≤ 25 and Eureka! is up) and (combo points < 3 or variableRef or Eureka! is up): cast Thistle Tea (+0.3%, pass 10)
  16. drop: if (combo points ≥ 1 and not Slice and Dice is up and time left in the fight ≥ 6 or combo points ≥ 3.75 and time left on Slice and Dice < 3 and time left in the fight > 9) and time left in the fight ≥ 20s: cast Slice and Dice (+0.3%, pass 10)
  17. threshold 60 -> 45: if energy ≥ 60 and combo points ≤ 3 and Slice and Dice is up and time left in the fight > 10: cast Vanish (+0.2%, pass 10)
  18. insert at the end: if not Vanish is ready: cast Preparation (+0.2%, pass 11)
  19. insert at the top: if true and not Hemorrhage is up and combo points < 5: cast Hemorrhage (+0.2%, pass 11)
  20. drop the condition: if not Garrote is on the target: cast Garrote (+0.2%, pass 11)
  21. threshold 8s -> 6s: if not variableRef and variableRef and (not variableRef or energy > (current cost + current cost) and not variableRef or not variableRef or variableRef or variableRef) and variableRef and (time left on Garrote ≥ 8s or not talentIsKnown): cast Hemorrhage (+0.5%, pass 12)
  22. threshold 4 -> 5: if (combo points ≥ 5 or combo points = 4 and Mutilate is known or combo points ≥ 4 and time left on Slice and Dice ≤ 6s and not variableRef or combo points ≥ 3 and variableRef) and not variableRef and not talentIsKnown: cast Eviscerate (rank 8) (+0.2%, pass 12)
  23. drop '(combo points < 3 or variableRef or Eureka! is up)' from the condition: if (energy ≤ 15 and not talentIsKnown or Eureka! is known and energy ≤ 25 and energy ≤ 25 or energy ≤ 25 and Death Mark is on the target) and (combo points < 3 or variableRef or Eureka! is up): cast Thistle Tea (+0.2%, pass 12)
  24. drop 'variableRef' from the condition: if variableRef and not Hemorrhage is up and variableRef: cast Hemorrhage (+0.2%, pass 12)

Before the pull: at -3: cast Blade Flurry; at -2s: cast Premeditation; at -1s: if “Start In Stealth”: cast Stealth.

| # | Priority (the first line whose condition holds is cast) | [`hybrid-assassination-subtlety-open-raid`](hybrid-assassination-subtlety-open-raid.md) casts/min |
|---|---|---|
| 1 | if (not “Use Ambush Opener” or “Use Vanish for Damage” and not “Use Ambush when Vanishing”) and “Current Points less than 5” and not Garrote is on the target: cast Garrote | 2.3 |
| 2 | if (“Vanish - Garrote” or “Vanish - Ambush”): cast Vanish | 0.4 |
| 3 | if not Vanish is ready and not Ghostly Strike is ready and not Premeditation is ready and not Cold Blood is ready and not Blade Flurry is ready and energy ≤ 85: cast Preparation | 0.3 |
| 4 | if Slice and Dice is up: use every other cooldown when ready | as ready |
| 5 | if “Gnome Eureka - Should Cast”: strict sequence: wait until energy ≥ 90 | as ready |
| 6 | if (“Boot Knife Known” and combo points ≤ 3 and energy ≤ 80 or not “Boot Knife Known” and energy ≤ 80): cast Shank | 6.0 |
| 7 | if (not Blade Flurry is known or Blade Flurry is up): cast OffensivePotion | as ready |
| 8 | if (energy ≤ 15 and not Death Mark is taken or Eureka! is known and energy ≤ 25 and energy ≤ 25 or energy ≤ 25 and Death Mark is on the target) and (combo points < 3 or “Expose - Low Duration” or Eureka! is up): cast Thistle Tea | as ready |
| 9 | if combo points ≤ 3: cast Premeditation | 1.0 |
| 10 | if (Blood Splatter is taken or Hemorrhage is taken) and (combo points ≥ 3) and not Rupture is on the target and not “Fight About to End” and not “Expose - Prevent Other Finishers” and not Flawless Execution is taken: cast Rupture | 3.0 |
| 11 | if “At or Below SnD Clipping Threshold” and “Above SnD Point Threshold” and not “Fight About to End” and not “Expose - Prevent Other Finishers”: cast Slice and Dice | 2.8 |
| 12 | if (combo points ≥ 5 or combo points ≥ 4 and “Use Backstab” or combo points ≥ 3 and (Mutilate is known or “Fight About to End”)) and not “Expose - Prevent Other Finishers” and not Death Mark is taken and (not Serrated Blades is taken or time left on Rupture ≥ 3s) and not “SnD Fall Imminent”: cast Eviscerate | 2.8 |
| 13 | if “Current Points less than 5” and (not in front of the target or “Dirty Deeds Known”) and (time left on Garrote ≤ 4s or time left on Garrote ≥ 21s and time left on Hemorrhage ≥ 2s): cast Ghostly Strike | 2.4 |
| 14 | if not “Use Backstab” and “Current Points less than 5” and (not “SnD Fall Imminent” or energy > (current cost + current cost) and not “SnD Fall Imminent” or not “Above SnD Point Threshold” or “In Danger of Energy Capping” or “Expose - Low Duration”) and “Gnome Eureka - Active or Not Ready” and (“Hemo+Ghostly - Check for Timers” or not Ghostly Strike is taken or “In Danger of Energy Capping”): cast Hemorrhage | 18.8 |

Lines of the simulator's rotation these builds never cast: cast Expose Armor, cast Hemorrhage, cast Backstab (a switch this rotation keeps off); cast Ambush, cast Blood Fury, cast Elune's Light, cast Eureka!, cast Sinister Strike (its condition never held in these fights); strict sequence: cast Blood Fury; cast Blade Flurry (needs the Blade Flurry talent); cast Adrenaline Rush, strict sequence: cast Blood Fury; cast Adrenaline Rush, strict sequence: cast Elune's Light; cast Adrenaline Rush (needs the Adrenaline Rush talent); cast Death Mark (needs the Death Mark talent); cast Cold Blood (needs the Cold Blood talent); cast Mutilate (needs the Mutilate talent).

Damage by ability:

| Ability | [`hybrid-assassination-subtlety-open-raid`](hybrid-assassination-subtlety-open-raid.md) |
|---|---|
| Auto Attack | 26% |
| Item and consumable procs | 20% |
| Rupture | 15% |
| Garrote | 14% |
| Hemorrhage | 13% |
| Eviscerate | 7% |
| Ghostly Strike | 2% |
| Goblin Sapper Charge | 1% |
| Shank | 1% |

## Notes

- Open search result (subtlety-raid, full raid): 27/2/22 (Assassination/Subtlety hybrid (an Assassination/Subtlety hybrid)) at 795.2 DPS; subtlety-hemo-raid 639.1 in the same fights; 2,316 builds simulated, 1 independent runs reached the top.
- The subtlety-raid raid rotation was re-tuned on this build (a pass in its rotation-search record); the numbers use it.
- Sibling rotations tried on it (10,000 fights): combat-swords-raid -0.8%, combat-daggers-raid -1.5%, assassination-raid -2.2%; none adopted.
- A phase-1 BiS set picked for this family (_reference/data/raidsim/gear_sets/forever/tiers/rogue-hybrid-assassination-subtlety-bis.gear.json, item level 62.4): 795.9 DPS against 795.2 in the rotation's standard set: a lead for the gear sets (not applied).
- Talents the simulator measures at 0 DPS in this build (tier fillers; the filler audit may move them): Setup, Camouflage, Improved Ambush.
- Simulator numbers are the community's model of the beta (wowsims/forever 16e8542 (client 70790) with this project's patches), not in-game measurements.
- 2026-12-08 (the December re-pin, stage C; the Delegator's answer 1b): Vile Poisons 1 moved to Improved Gouge 1 (a tier point for Relentless Strikes and Venom). At 9d41fb0 the 2026-12-04 rogue tuning grew Garrote and the poisons, which sit outside the core of the rule this hybrid is judged by (Subtlety's: melee, Hemorrhage, Ghostly Strike, Ambush, Eviscerate, Death Mark; the entry subtlety-raid is built for Subtlety, raid_signature.rule_specs since 2026-10-23), and the search's build read 58.8% against the 60% floor. Short check of five legal moves out of the poison talents (deep-runs/repin-1207/rogue-hybrid-check-1208.json, page setting, 10,000 fights, seeds 1 and 2): this one keeps 59.1% (the one-point tolerance) at 1060.9 / 1061.0 DPS against 1066.7 / 1066.8 for the failing build (-0.55%); the others pass at 1046.3 and below.

## Open questions (verify in the live game)

- An open-search Assassination/Subtlety hybrid build: check it against the community's Assassination/Subtlety hybrid builds at launch.

## Sources

- <https://github.com/ElliotWood/Forever>
- <https://talentsforever.com/rogue/60/0053031121045101-02-2052210313010011-12>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
