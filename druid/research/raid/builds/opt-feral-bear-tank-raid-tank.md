# Optimizer — Maul 40%, white 30%, Swipe 15%, Faerie Fire/Demoralizing Roar 5%, Thorns 10%; Mangle arrives as a talent effect (raid-tank) — 9/37/5

*[Druid](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 9/37/5 (Balance / Feral Combat / Restoration) |
| **Role** | TANK — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

Produced by the stats model (`_reference/data/scorer/`) for spec model `feral-bear-tank` and profile `raid-tank`: score +155.7% (tank score: 0.5 x threat gain + 0.5 x mitigation gain + 0.1 x mana gain vs. no talents). Every number behind it is in the effect files (tooltip-parsed or hand-entered with its arithmetic); change those, not this build.

## Point allocation

### Balance (9)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Genesis** | 5/5 | **NEW** | Increases the periodic damage and healing done by your spells and abilities by 10%. |
| **Nature's Majesty** | 2/2 | **NEW** | Increases your critical strike chance with spells and melee attacks by 4%. |
| **Nature's Reach** | 2/2 | changed | Increases the range of your offensive Balance spells by 20% and improves your chance to hit by 4%. |

### Feral Combat (37)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Ferocity** | 5/5 | changed | Reduces the cost of your Maul, Primal Bite, Swipe, Claw, and Rake abilities by 5 Rage or Energy. |
| **Feral Swiftness** | 2/2 | **NEW** | Increases your movement speed while in Cat Form by 30%, and increases your chance to Dodge by 4%. |
| **Thick Hide** | 3/3 | changed | While in Bear Form, Cat Form, Dire Bear Form, or Moonkin Form, you gain 3 additional base Armor per level and another 3.00 base Armor for each point of defense skill beyond five times your level. This amount can be further increased by multipliers from those forms. |
| **Feral Charge** | 1/1 | changed | Charge an enemy, immobilizing them and interrupting any spell they are casting for 4 sec.  Feral Charge (Cat): 8-25 yd range, Instant, 30 sec cooldown, Requires Cat Form. Leap behind an enemy. |
| **Savage Fury** | 2/2 | changed | Increases the damage caused by your Claw, Rake, Shred, Maul, and Swipe abilities by 10%. |
| **Sharpened Claws** | 2/2 | changed | Increases your critical strike chance while in Bear Form, Dire Bear Form, or Cat Form by 6%. |
| **Shredding Attacks** | 3/3 | **NEW** | Reduces the Energy cost of your Shred ability by 18 and reduces the Rage cost of your Lacerate ability by 3. |
| **Blood Frenzy** | 2/2 | changed | Gives you a 100% chance to gain an additional 5 Rage any time you get a critical strike while in Bear Form or Dire Bear Form. In addition, your non-periodic critical strikes from Cat Form abilities that generate Combo Points have a 100% chance to add an additional Combo Point. |
| **Predatory Strikes** | 3/3 | changed | Increases your melee Attack Power in Cat Form, Bear Form, and Dire Bear Form by 150% of your level. |
| **Leader of the Pack** | 1/1 | changed | While in Cat Form, Bear Form, or Dire Bear Form, the Leader of the Pack increases the Critical Strike chance of all party or raid members within 45 yards by 3%. |
| **Natural Instinct** | 2/2 | **NEW** | Increases the critical strike damage bonus of your melee abilities by 20% and increases your spell healing by 25% of your Intellect. |
| **Natural Reaction** | 5/5 | **NEW** | Increases your dodge chance by 10%, and gives you a 100% chance to gain 5 Rage each time you dodge. |
| **Rend and Tear** | 5/5 | **NEW** | Increases damage done by your melee abilities on Bleeding targets by 15%. |
| **Primal Bite** | 1/1 | **NEW** | Bite the target, dealing 100% normal damage plus 42 and generating a high amount of threat. |

### Restoration (5)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Heart of the Wild** | 5/5 | changed | Increases your Intellect by 10%. In addition, while in Bear Form or Dire Bear Form your Stamina is increased by 20% and while in Cat Form your Strength is increased by 10%. |

## Core talents (priority order)

1. **Ferocity** — Removing it costs 58.3 points of score in this model.
2. **Blood Frenzy** — Removing it costs 54.8 points of score in this model.
3. **Sharpened Claws** — Removing it costs 19.6 points of score in this model.
4. **Shredding Attacks** — Removing it costs 17.0 points of score in this model.
5. **Nature's Majesty** — Removing it costs 13.2 points of score in this model.
6. **Natural Reaction** — Removing it costs 12.1 points of score in this model.
7. **Leader of the Pack** — Removing it costs 10.3 points of score in this model.
8. **Rend and Tear** — Removing it costs 9.5 points of score in this model.

## Rank among our builds and the community simulator's

**4 of 6** for `feral-bear-tank` by tank value in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Tank value | vs best | Threat/s | Damage taken/s |
|---|---|---|---|---|---|---|---|
| 1 | [`feral-combat-bear-preset-tank`](feral-combat-bear-preset-tank.md) | ours: derived (simulator preset) | 9/32/10 | 1.916 | +0.0% | 2245 | 433 |
| 2 | *Bear* | community simulator | - | 1.871 | -2.3% | 2079 | 378 |
| 3 | *Hybrid* | community simulator | - | 1.869 | -2.5% | 2174 | 434 |
| 4 | **[`opt-feral-bear-tank-raid-tank`](opt-feral-bear-tank-raid-tank.md)** | ours: optimizer | 9/37/5 | 1.319 | -31.2% | 1210 | 363 |
| 5 | [`feral-combat-ml-tank`](feral-combat-ml-tank.md) | ours: derived (ML search) | 9/35/7 | 1.010 | -47.3% | 774 | 379 |
| 6 | [`feral-bear-tank`](feral-bear-tank.md) | ours: hand draft | 7/35/9 | 1.000 | -47.8% | 758 | 378 |

## Rotation (community simulator, raid setting)

- **A fully buffed raid:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 14 passes, the last 2026-11-22, 9 changes to the base rotation; third-seed check: opt-feral-bear-tank-raid-tank 364 -> 364 DPS (-0.0%), sim preset: Bear 564 -> 561 DPS (-0.4%), feral-bear-tank 257 -> 257 DPS (+0.0%), feral-combat-ml-tank 263 -> 263 DPS (+0.0%)):
  1. threshold 25 -> 50: if rage ≥ 25: cast Maul (+0.9%, pass 1)
  2. move down below 'if (stacks of Lacerate < 5 or time left on Lacerate ≤ 4.5s): cast Lacerate': cast Primal Bite (+0.6%, pass 1)
  3. insert before the filler: cast Barkskin (+2.2%, pass 3)
  4. only with 20s or more of the fight left: cast Lacerate (+1.2%, pass 11)
  5. drop the condition: if rage ≥ 50: cast Maul (+6.6%, pass 12)
  6. drop: cast Primal Bite (+2.2%, pass 12)
  7. insert before the filler: if rage < 20: cast Enrage (+1.2%, pass 12)
  8. drop 'stacks of Lacerate < 5' from the condition: if (stacks of Lacerate < 5 or time left on Lacerate ≤ 4.5s): cast Lacerate (+0.3%, pass 12)
  9. drop: if unitDistance > 5: move to 5 yd (+0.3%, pass 14)

Before the pull: at -10s: if Furor is taken and rage < 10: cast Dire Bear Form; at -10s: cast Enrage; at -33s: if Manual Crowd Pummeler is known: swap to the Swap1 item set; at -0.01s: if not activeItemSwapSet: swap to the Main item set; at -250ms: if number of targets = 3 and rage ≥ current cost: cast Maul.

| # | Priority (the first line whose condition holds is cast) | [`opt-feral-bear-tank-raid-tank`](opt-feral-bear-tank-raid-tank.md) casts/min |
|---|---|---|
| 1 | if unitDistance > 5: wait until not (unitDistance > 5) | as ready |
| 2 | if unitDistance ≤ 5: cast Manual Crowd Pummeler | as ready |
| 3 | if health % ≤ “Barkskin health threshold”: cast Barkskin | 1.0 |
| 4 | if Goblin Sapper Charge is known: cast Goblin Sapper Charge | as ready |
| 5 | if DefensivePotion is known: cast DefensivePotion | as ready |
| 6 | if “Offensive potion is useful without a defensive potion”: cast OffensivePotion | as ready |
| 7 | if selectedConjured and health % ≤ “Healthstone health threshold”: cast Major Healthstone on self | as ready |
| 8 | if health % < “Frenzied Regeneration health threshold”: cast Frenzied Regeneration | 0.3 |
| 9 | if “Enrage can rescue the next attack”: cast Enrage | 1.3 |
| 10 | if “Ready to return to the main weapon”: swap to the Main item set | as ready |
| 11 | if number of targets = 2 and “Enough rage to queue Maul in cleave”: cast Maul | 23.8 |
| 12 | if number of targets = 2 and Primal Bite is known: cast Primal Bite (rank 3) | 10.1 |
| 13 | if number of targets = 3 and “Enough rage to queue Maul for three-target Swipe”: cast Maul | 23.8 |
| 14 | if number of targets = 3 and Primal Bite is known: cast Primal Bite (rank 3) | 10.1 |
| 15 | if not (number of targets = 3) and not (number of targets = 2) and Primal Bite is known: cast Primal Bite (rank 3) | 10.1 |
| 16 | if not (number of targets = 3) and not (number of targets = 2) and “Enough rage to queue Maul”: cast Maul | 23.8 |

Lines of the simulator's rotation these builds never cast: cast Feral Charge (Bear), cast Elune's Light, cast Faerie Fire, cast Demoralizing Roar, cast Swipe (its condition never held in these fights); cast Lacerate on currenttarget, cast Lacerate (needs the Lacerate talent).

Damage by ability (threat for tanks):

| Ability | [`opt-feral-bear-tank-raid-tank`](opt-feral-bear-tank-raid-tank.md) |
|---|---|
| Maul | 51% |
| Primal Bite | 31% |
| Windfury Totem | 6% |
| Frenzied Regeneration | 6% |
| OtherActionRageGain | 1% |
| Judgement of Light | 1% |
| Gift of Arthas | 1% |
| Retribution Aura | 1% |
| Thorns | 1% |
| Auto Attack | 0% |

## Notes

- Report: druid/research/talents/forever/optimizer/feral-bear-tank-raid-tank.md
- 2026-10-30 (repair_builds.py, client build 1.60.1.70707 trees): 9/42/0 -> 9/37/5;  (refill: the feral-bear-tank model, raid-tank).

## Open questions (verify in the live game)

- Hand-entered effect values (see the manual effect file) are the weakest inputs — verify the ones this build leans on.

## Sources

- <https://warcraftforever.games/talents/druid>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
