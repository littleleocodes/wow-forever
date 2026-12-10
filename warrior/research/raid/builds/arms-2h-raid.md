# Fury — Two-Handed (Improved Slam / Bloodthrill) — 19/31/1

*[Warrior](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 19/31/1 (Arms / Fury / Protection) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |
| **Based on** | Classic baseline `fury-2h-raid` |

## Summary

Allocation adopted on 2026-09-26 from `opt-arms-2h-raid-raid-dps`, the best build in the community simulator (+8.5% DPS vs the previous draft with the simulator's gear, rotation and buffs; the previous draft is kept under raid/raidsim/candidates/). Core talents are ranked by the simulator's removal cost. Previous summary: Improved Slam moved from Fury to Arms tier 6 and no longer resets the swing timer, so the two-hander build becomes an Arms build: Mortal Strike, Weaponmaster (crit/armor/extra attacks by weapon type), Bloodthrill (Overpower procs from Rend) and Improved Slam, with Cruelty, Unbridled Wrath and Improved Execute from Fury. Replaces the Classic 2H Fury/Bloodthirst build, which can no longer reach Improved Slam.

## Point allocation

### Arms (19)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deflection** | 5/5 | unchanged | Increases your Parry chance by 5%. |
| **Improved Rend** | 3/3 | changed | Increases the Bleed damage done by your Rend ability by 35%. |
| **Improved Tactical Mastery** | 3/3 | **NEW** | Tactical Mastery lets you retain up to an additional 15 Rage when you change stances. |
| **Anger Management** | 1/1 | changed | Generates 1 Rage every 3 sec while in combat, and reduces Rage loss while out of combat by 30%. |
| **Deep Wounds** | 3/3 | changed | Your critical strikes cause your opponent to Bleed, dealing 60% of your melee weapon's average damage over 12 sec. |
| **Impale** | 1/2 | changed | Increases the critical strike damage bonus of your abilities by 10%. |
| **Two-Handed Weapon Specialization** | 3/3 | changed | Increases the damage you deal with two-handed melee weapons by 6%. |

### Fury (31)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Booming Voice** | 5/5 | changed | Increases the area of effect of your Shouts by 50% and reduces the Rage cost by of your Shouts and Howls by 25%. |
| **Cruelty** | 5/5 | changed | Improves your chance to get a critical strike with melee attacks by 5%. |
| **Lingering Rage** | 2/5 | changed | Increases the time before your Rage begins to decay after leaving combat by 4 sec. |
| **Unbridled Wrath** | 5/5 | changed | Gives you a 60% chance to generate 1 additional Rage when you deal melee damage with a weapon. |
| **Improved Execute** | 2/2 | changed | Reduces the Rage cost of your Execute ability by 5. |
| **Death Wish** | 1/1 | changed | When activated, increases your Physical damage done by 20% and makes you immune to Fear effects, but increases all damage you take by 5%. Lasts 30 sec. |
| **Flurry** | 3/3 | changed | Increases your melee attack speed by 30% for your next 3 swings after dealing a melee critical strike. |
| **Improved Whirlwind** | 2/2 | **NEW** | Reduces the cooldown of your Whirlwind ability by 2 sec and increases the damage it deals to the closest enemy by 30%. |
| **Bloodthirst** | 1/1 | changed | Instantly attack the target causing damage equal to 45% of your Attack Power plus 30 and increasing your movement speed by 10% for 10 sec. |
| **Blood Craze** | 3/3 | changed | Regenerates 3% of your total Health over 6 sec after being the victim of a critical strike or suffering more than 20% of your maximum Health from a single attack. |
| **Gore Drinker** | 2/2 | **NEW** | Your Enrage, Berserker Rage, Bloodrage, Death Wish, Reckless Swings, and Bloodthirst abilities cause your next 3 melee attacks to restore 1.0% of your maximum Health. |

### Protection (1)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Iron Will** | 1/5 | changed | Reduces the duration of Stun and Fear effects inflicted on you by 3%. |

## Core talents (priority order)

1. **Flurry** — Raid sim (2026-09-26): removing it costs +12% DPS.
2. **Cruelty** — +5% crit. Raid sim (2026-09-26): removing it costs +9% DPS.
3. **Bloodthirst** — Raid sim (2026-09-26): removing it costs +9% DPS.
4. **Death Wish** — Raid sim (2026-09-26): removing it costs +6% DPS.
5. **Deep Wounds** — Bleed on crit; two-handers make it hit hard. Raid sim (2026-09-26): removing it costs +5% DPS.
6. **Improved Execute** — Raid sim (2026-09-26): removing it costs +3% DPS.
7. **Two-Handed Weapon Specialization** — Now 3 ranks (+3% est.). Raid sim (2026-09-26): removing it costs +3% DPS.

## Flex points

| Pts | Default | Alternatives | Why |
|---|---|---|---|
| 3 | Deflection | Improved Heroic Strike, any utility talent legal at that tier | Measures +0.4% DPS in the community simulator (noise): these points are free to move. |
| 3 | Improved Rend | any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |
| 5 | Improved Tactical Mastery | any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |
| 2 | Booming Voice | any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |
| 3 | Booming Voice | any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |

## Rank among our builds and the community simulator's

**4 of 7** for `arms-2h-raid` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`opt-arms-2h-raid-raid-dps`](opt-arms-2h-raid-raid-dps.md) | ours: optimizer | 20/31/0 | 388 | +0.0% | 904 | -1.0% | 0 s |
| 2 | [`fury-open-raid`](fury-open-raid.md) | ours: derived (open search) | 20/31/0 | 388 | -0.0% | 913 | +0.0% | 0 s |
| 3 | *Fury 2H* | community simulator | - | 388 | -0.0% | 913 | +0.0% | 0 s |
| 4 | **[`arms-2h-raid`](arms-2h-raid.md)** | ours: hand draft | 19/31/1 | 376 | -3.0% | 891 | -2.4% | 0 s |
| 5 | *Fury* | community simulator | - | 367 | -5.3% | 866 | -5.2% | 0 s |
| 6 | *Fury Dragonkin/Giant* | community simulator | - | 367 | -5.3% | 866 | -5.2% | 0 s |
| 7 | *Arms* | community simulator | - | 324 | -16.5% | 752 | -17.6% | 0 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 6 passes, the last 2026-10-08, 18 changes to the base rotation; third-seed check: open winner 302 -> 367 DPS (+21.3%), opt-arms-2h-raid-raid-dps 299 -> 372 DPS (+24.5%), sim preset: DPS 280 -> 341 DPS (+22.0%), arms-2h-raid 296 -> 357 DPS (+20.7%)):
  1. drop: if false: cast Recklessness (+16.4%, pass 1)
  2. insert before the filler: if stacks of Sunder Armor < 5: cast Sunder Armor (+5.8%, pass 1)
  3. drop: if rage < 90: cast Bloodrage (+1.7%, pass 1)
  4. drop the condition: if time until Bloodthirst is ready > 1.5s: cast Whirlwind (+3.2%, pass 1)
  5. drop: if stacks of Sunder Armor < 1 and not Expose Armor is up: cast Sunder Armor (+2.2%, pass 1)
  6. threshold 30s -> 22.5s: if (time left in the fight ≤ 30s or time left in the fight ≥ 140s): use every other cooldown when ready (+1.3%, pass 1)
  7. drop: if number of targets = 1 and (rage ≥ 40 or execute phase (E20)): cast Heroic Strike (+0.9%, pass 1)
  8. move to the top: if execute phase (E20): cast Execute (+0.4%, pass 1)
  9. threshold 22.5s -> 23.5s: if (time left in the fight ≤ 22.5s or time left in the fight ≥ 140s): use every other cooldown when ready (+0.3%, pass 1)
  10. threshold 23.5s -> 24.5s: if (time left in the fight ≤ 23.5s or time left in the fight ≥ 140s): use every other cooldown when ready (+0.9%, pass 1)
  11. threshold 24.5s -> 25.5s: if (time left in the fight ≤ 24.5s or time left in the fight ≥ 140s): use every other cooldown when ready (+0.5%, pass 1)
  12. show the hidden: if time until Bloodthirst is ready > 1.5s and time until Whirlwind is ready > 1.5s: cast Berserker Rage (+0.8%, pass 5)
  13. threshold 140s -> 70s: if (time left in the fight ≤ 25.5s or time left in the fight ≥ 140s): use every other cooldown when ready (+0.7%, pass 5)
  14. drop the condition: if number of targets > 1: cast Whirlwind (+0.2%, pass 5)
  15. drop the condition: if time until Bloodthirst is ready > 1.5s and time until Whirlwind is ready > 1.5s: cast Berserker Rage (+0.4%, pass 5)
  16. move to the top: if not Battle Shout is up: cast Battle Shout + move to the top: cast Berserker Rage (+0.5%, pass 5)
  17. insert in the middle: if stacks of Sunder Armor < 1 and not Expose Armor is up: cast Sunder Armor + threshold 1 -> 3: if stacks of Sunder Armor < 1 and not Expose Armor is up: cast Sunder Armor (+2.0%, pass 5)
  18. threshold 3 -> 4: if stacks of Sunder Armor < 3 and not Expose Armor is up: cast Sunder Armor (+0.5%, pass 5)
- **A fully buffed raid:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 12 passes, the last 2026-11-08, 17 changes to the base rotation; third-seed check: open winner 685 -> 911 DPS (+32.9%), opt-arms-2h-raid-raid-dps 680 -> 902 DPS (+32.7%), sim preset: Fury 648 -> 862 DPS (+33.0%), arms-2h-raid 668 -> 888 DPS (+32.9%)):
  1. drop: if false: cast Recklessness (+12.7%, pass 1)
  2. drop: if number of targets = 1 and (rage ≥ 40 or execute phase (E20)): cast Heroic Strike (+5.3%, pass 1)
  3. drop: if not Battle Shout is up: cast Battle Shout (+1.0%, pass 1)
  4. drop the condition: if time until Bloodthirst is ready > 1.5s: cast Whirlwind (+0.4%, pass 1)
  5. drop the condition: if time until Bloodthirst is ready > 1.5s and time until Whirlwind is ready > 1.5s and rage > 80: cast Hamstring (+6.8%, pass 5)
  6. drop 'time left in the fight ≥ 140s' from the condition: if (time left in the fight ≤ 30s or time left in the fight ≥ 140s): use every other cooldown when ready (+1.0%, pass 5)
  7. threshold 30s -> 45s: if (time left in the fight ≤ 30s or time left in the fight ≥ 211.5s): cast Death Wish (+0.7%, pass 5)
  8. threshold 30s -> 45s: if time left in the fight ≤ 30s: use every other cooldown when ready (+0.3%, pass 5)
  9. move to the top: cast Bloodthirst (+0.3%, pass 5)
  10. insert before the filler: cast Mighty Rage Potion (+0.5%, pass 7)
  11. insert at the top: if time until Bloodthirst is ready > 1.5s: cast Whirlwind (+0.2%, pass 7)
  12. threshold 45s -> 33.75s: if time left in the fight ≤ 45s: use every other cooldown when ready (+0.2%, pass 7)
  13. insert before the filler: if time until Bloodthirst is ready ≥ 1.5s and time until Whirlwind is ready ≥ 1.5s and (Improved Berserker Rage is known or Improved Berserker Rage is known): cast Berserker Rage (+0.4%, pass 8)
  14. insert in the middle: if not execute phase (E20) and rage ≥ 90 and not talentIsKnown: cast Heroic Strike (+0.2%, pass 9)
  15. insert before the filler: cast Reckless Swings (+0.5%, pass 10)
  16. insert at the top: if execute phase (E20): cast Recklessness (+0.2%, pass 11)
  17. move down below 'cast Mighty Rage Potion': if rage < 90: cast Bloodrage (+0.2%, pass 11)

| # | Priority (the first line whose condition holds is cast) | [`arms-2h-raid`](arms-2h-raid.md) casts/min |
|---|---|---|
| 1 | cast Berserker Rage | 2.2 |
| 2 | if not Battle Shout is up: cast Battle Shout | 0.5 |
| 3 | if execute phase (E20): cast Execute | 4.9 |
| 4 | cast Goblin Sapper Charge | as ready |
| 5 | cast Dense Dynamite | as ready |
| 6 | if (time left in the fight ≤ 30s or time left in the fight ≥ 211.5s): cast Death Wish | 0.3 |
| 7 | if (time left in the fight ≤ 20s or time left in the fight ≥ 140s): cast Potion | as ready |
| 8 | if (time left in the fight ≤ 30s or time left in the fight ≥ 130s): cast Earthstrike | as ready |
| 9 | if (time left in the fight ≤ 30s or time left in the fight ≥ 130s): cast Slayer's Crest | as ready |
| 10 | if stacks of Sunder Armor on the target < 4 and not Expose Armor is on the target and not (Expose Armor is on the target or Expose Armor is on the target): cast Sunder Armor | 7.0 |
| 11 | if (time left in the fight ≤ 30s or time left in the fight ≥ 130s): cast Slayer's Crest | as ready |
| 12 | if (time left in the fight ≤ 25.5s or time left in the fight ≥ 70s): use every other cooldown when ready | as ready |
| 13 | cast Whirlwind | 4.7 |
| 14 | cast Bloodthirst | 5.0 |
| 15 | cast Death Wish | 0.3 |
| 16 | cast Whirlwind | 4.7 |
| 17 | if time until Bloodthirst is ready > 1.5s and time until Whirlwind is ready > 1.5s and rage > 80: cast Hamstring | 0.7 |
| 18 | if stacks of Sunder Armor on the target < 5 and not (Expose Armor is on the target or Expose Armor is on the target): cast Sunder Armor | 7.0 |

Lines of the simulator's rotation these builds never cast: cast Blood Fury, cast Cleave, cast Berserker Stance (its condition never held in these fights); cast Mortal Strike (needs the Mortal Strike talent); cast Spearing Strike (needs the Spearing Strike talent).

Damage by ability:

| Ability | [`arms-2h-raid`](arms-2h-raid.md) |
|---|---|
| Auto Attack | 46% |
| Whirlwind | 16% |
| Execute | 16% |
| Bloodthirst | 15% |
| Deep Wound | 7% |
| Dragonbreath Chili | 0% |
| Hamstring | 0% |

## Notes

- 2026-11-21: flex entries removed for Impale (1), Enrage (5): they said the points measured +0.0% and were free to move, but the raid play check of 2026-11-20 measures these talents as live (their removal changes the full-raid DPS); a point is free only when its removal leaves the DPS the same.
- Adopted from the community simulator on 2026-09-26: opt-arms-2h-raid-raid-dps beat the previous draft by +8.5% DPS; the rationale below predates the adoption where it names talents no longer taken.
- Rotation hypothesis: Rend up -> Mortal Strike on cooldown -> Overpower when Bloodthrill procs -> Slam filler -> Heroic Strike when rage-capped.
- This is a Battle Stance build; Sweeping Strikes is both the cleave and the Mortal Strike prerequisite.
- 2026-09-29 filler audit (raidsim/filler_audit.py, user question on zero-value fillers): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Boundless Rage -> Booming Voice (range); Boundless Rage -> Booming Voice (range); Boundless Rage -> Booming Voice (range); Improved Heroic Strike -> Deflection (survival); Improved Heroic Strike -> Deflection (survival); Improved Heroic Strike -> Deflection (survival). Net +0.00% on a third seed.
- 2026-09-30: renamed from "Arms — Two-Handed / Improved Slam / Bloodthrill (simulator winner adopted 2026-09-26)" so the name matches the spec the pages file it under (the point split decides the spec, spec_modes.py).
- 2026-10-03: repaired for beta build 1.60.1.70170 (talents removed, renamed or moved): Precision 3 out; Lingering Rage 3 in; to be re-optimized.
- 2026-10-17 (audit of 2026-10-17, finding 26): flex alternative Boundless Rage dropped (removed in build 70170).
- 2026-11-03 (repair_builds.py, client build 1.60.1.70753 trees): 19/32/0 -> 19/32/0; Improved Tactical Mastery 5 -> 3 (rank cap); Flurry 5 -> 3 (rank cap); +1 Deflection (tier gating for Anger Management); +1 Deflection (tier gating for Impale); +1 Raging Blows (tier gating for Bloodthirst); +1 Improved Whirlwind (back into Fury) (refill: the arms-2h-raid model, raid-dps).
- 2026-11-03 (repair_builds.py, client build 1.60.1.70753 trees): 19/32/0 -> 19/32/0; Raging Blows 1 gone; +1 Improved Whirlwind (back into Fury) (refill: the arms-2h-raid model, raid-dps).
- 2026-11-20: filler points moved (3 points from Enrage to Blood Craze; 2 points from Enrage to Gore Drinker; 1 point from Lingering Rage to Iron Will): the same DPS bit for bit in a full raid and on the training dummy. The new talents follow the utility order (interrupt protection, threat, mana, range, survival; dodge, parry and block count for nothing in a damage dealer's raid), which the simulator cannot measure (deep-runs/credited_fillers_1120.py; the user's rule of 2026-11-08 that a page pick holds no talent that does nothing).

## Open questions (verify in the live game)

- Does Improved Slam really remove the swing reset at rank 1 (demo text says so)? If yes Slam may be the primary filler.
- Weaponmaster proc/crit values at max rank; which weapon type wins.
- Whether a Bloodthirst dual-wield build still out-damages this — Classic history says DW wins with hit and weapon skill, but Improved Slam's rework may change that.

## Sources

- <https://warcraftforever.games/talents/warrior>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
