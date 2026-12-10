# Combat Daggers (raid DPS) — 21/30/0

*[Rogue](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 21/30/0 (Assassination / Combat / Subtlety) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |
| **Based on** | Classic baseline `combat-daggers-raid` |

## Summary

The conservative dagger adaptation: Puncturing Wounds replaces Improved Backstab (+30% Backstab crit and up to 45% chance for an extra combo point), Hack and Slash replaces Dagger Specialization (crit with daggers), and Opportunity is now only 2 points. Compare with the Assassination Mutilate build.

## Point allocation

### Assassination (21)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Improved Gouge** | 2/3 | changed | Increases the duration of your Gouge ability by 1 sec. |
| **Malice** | 5/5 | changed | Increases your critical strike chance with all attacks and Poisons by 5%. |
| **Improved Expose Armor** | 2/2 | changed | Reduces the Energy cost of your Expose Armor ability by 10, and refunds 2 Combo Points when cast with 5 Combo Points. |
| **Improved Slice and Dice** | 3/3 | unchanged | Increases the duration of your Slice and Dice ability by 45%. |
| **Ruthlessness** | 3/3 | unchanged | Gives your finishing moves a 60% chance to add a Combo Point to your target. |
| **Lethality** | 2/2 | changed | Increases the critical strike damage bonus of your Sinister Strike, Gouge, Backstab, Mutilate, Ghostly Strike, and Hemorrhage abilities by 20%. |
| **Vigor** | 2/2 | changed | Increases your maximum Energy by 10. |
| **Cold Blood** | 1/1 | changed | When activated, increases the critical strike chance of your next Sinister Strike, Backstab, Ambush, Eviscerate, or Mutilate by 100%. |
| **Relentless Strikes** | 1/5 | unchanged | Your finishing moves have a 4% chance per Combo Point to restore 25 Energy. |

### Combat (30)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Coup de Grace** | 3/3 | changed | Increases the damage done by your Eviscerate ability by 20%, and the damage and storage rate of your Death Mark ability by 20%. |
| **Lightning Reflexes** | 5/5 | unchanged | Increases your Dodge chance by 5%. |
| **Deflection** | 2/3 | changed | Increases your Parry chance by 4%. |
| **Precision** | 3/3 | changed | Improves your chance to hit by 3%. |
| **Puncturing Wounds** | 3/3 | **NEW** | Increases the critical strike chance of your Backstab by 30% and your Mutilate by 15%, and gives Backstab a 45% chance to add an additional Combo Point. |
| **Aggression** | 3/3 | changed | Increases the damage of your Sinister Strike and Eviscerate abilities by 30%. |
| **Flawless Execution** | 1/1 | **NEW** | Reduces the Energy cost of your Eviscerate ability by 15. |
| **Weapon Expertise** | 2/2 | changed | Reduces the chance for your attacks to be Dodged or Parried by 2%. |
| **Blade Flurry** | 1/1 | changed | Increases your melee attack speed by 20% and your melee attacks strike an additional nearby opponent. Lasts 15 sec. |
| **Dual Wield Specialization** | 2/2 | changed | Increases the damage done by your off-hand weapon by 100%. |
| **Hack and Slash** | 5/5 | **NEW** | Gives your melee weapon attacks a benefit depending on the weapon.   Axe/Sword: Your successful  melee attacks have a 5% chance  to trigger an extra attack on the   target.   Dagger/Fist: Increases your  critical strike chance by 5%.   Mace: Your attacks ignore 15% of  your target's armor. |

### Subtlety (0)

*No points.*

## Core talents (priority order)

1. **Puncturing Wounds** — +30% Backstab crit and a 45% chance for an extra combo point on Backstab — replaces Improved Backstab and then some.
2. **Hack and Slash** — Dagger/fist: crit chance (max rank estimated at 5%, like the old Dagger Specialization).
3. **Dual Wield Specialization** — Off-hand damage.
4. **Flawless Execution** — (renamed from Restless Blades in the beta client) Cooldown reduction from finishers.
5. **Aggression** — +6% Backstab.
6. **Precision** — Hit.
7. **Blade Flurry** — Haste/cleave.

## Flex points

| Pts | Default | Alternatives | Why |
|---|---|---|---|
| 2 | Lethality | Cold Blood 1 + Lethality 1 | Sixteenth Assassination point; Cold Blood is now a tier-4 (15-point) talent. |
| 2 | Lightning Reflexes | Improved Sinister Strike (useless for daggers), Deflection | Tier-1 Combat filler. |

## Rank among our builds and the community simulator's

**10 of 11** for `combat-daggers-raid` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | *Death Mark with Slice* | community simulator | - | 639 | +0.0% | - | - | 0 s |
| 2 | *Death Mark no Slice* | community simulator | - | 615 | -3.7% | - | - | 0 s |
| 3 | *Hemo Seal Fate* | community simulator | - | 591 | -7.4% | 812 | -0.6% | 0 s |
| 4 | *Asn Muti* | community simulator | - | 537 | -16.0% | 817 | +0.0% | 0 s |
| 5 | *Combat Venom* | community simulator | - | 499 | -21.8% | 726 | -11.1% | 0 s |
| 6 | [`combat-ml-raid`](combat-ml-raid.md) | ours: derived (ML search) | 21/30/0 | 472 | -26.1% | 798 | -2.3% | 0 s |
| 7 | [`daggers-split-open-raid`](daggers-split-open-raid.md) | ours: derived (open search) | 29/22/0 | 464 | -27.4% | 808 | -1.1% | 0 s |
| 8 | *Combat SS* | community simulator | - | 449 | -29.8% | 695 | -14.9% | 0 s |
| 9 | *Combat BS* | community simulator | - | 438 | -31.4% | 785 | -3.8% | 0 s |
| 10 | **[`combat-daggers-raid`](combat-daggers-raid.md)** | ours: hand draft | 21/30/0 | 387 | -39.4% | 693 | -15.2% | 0 s |
| 11 | [`opt-combat-daggers-raid-raid-dps`](opt-combat-daggers-raid-raid-dps.md) | ours: optimizer | 21/30/0 | 387 | -39.4% | 693 | -15.2% | 0 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** the entry's base rotation (`_reference/data/raidsim/apls/rogue/sim-presets/default.apl.json`), untuned. The rotation search of 2026-09-28 to 2026-10-02 (6 changes, `combat-daggers-raid-rotation-search.json`) tuned an earlier base that this entry no longer plays.
- **A fully buffed raid:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 12 passes, the last 2026-11-09, 14 changes to the base rotation; third-seed check: open winner 727 -> 787 DPS (+8.3%), combat-daggers-raid 615 -> 674 DPS (+9.6%), sim preset: Asn Muti 804 -> 809 DPS (+0.6%)):
  1. insert at the top: if combo points ≥ 4 and (Slice and Dice is up or energy ≥ 79 or time left in the fight < 6): cast Eviscerate (+0.9%, pass 1)
  2. insert at the top: if combo points ≥ 4 and Slice and Dice is up: cast Cold Blood (+0.3%, pass 1)
  3. spell probe: insert before the filler: cast Mutilate (+9.9%, pass 4)
  4. drop the condition: if energy < 59 and timeToNextEnergyTick < 1: cast Adrenaline Rush (+1.5%, pass 6)
  5. insert at the top: if (energy ≤ 15 or Eureka! is known and energy ≤ 25 and Eureka! is up) and (combo points < 3 or variableRef or Eureka! is up): cast Thistle Tea (+2.2%, pass 8)
  6. insert in the middle: if not Cutthroat is up and variableRef and variableRef and (not variableRef or energy > (current cost + current cost) and not variableRef or not variableRef or variableRef or variableRef) and variableRef: cast Backstab (rank 8) (+0.6%, pass 8)
  7. insert at the top: if not variableRef and variableRef and variableRef and not Garrote is on the target: cast Garrote (+0.3%, pass 8)
  8. rotation replaced by the official simulator's default.apl.json at 54ceac638 (rotation-lag audit after the re-pin) (+0.7%, pass 9)
  9. threshold 3 -> 1: if (combo points ≥ 5 or combo points = 4 and Mutilate is known or combo points ≥ 4 and time left on Slice and Dice ≤ 6s and not variableRef or combo points ≥ 3 and variableRef) and (not talentIsKnown or time left on Rupture ≥ 4 or variableRef or variableRef) and not variableRef: cast Eviscerate (rank 8) (+0.3%, pass 10)
  10. insert before the filler: cast Backstab (+1.5%, pass 11)
  11. drop: if not Mutilate is known and not Hemorrhage is known and not variableRef and variableRef and (not variableRef or energy > (current cost + current cost) and not variableRef or not variableRef or variableRef or variableRef) and variableRef: cast Sinister Strike (+3.1%, pass 11)
  12. threshold 4 -> 3: if (combo points ≥ 5 or combo points = 4 and Mutilate is known or combo points ≥ 4 and time left on Slice and Dice ≤ 6s and not variableRef or combo points ≥ 3 and variableRef) and not variableRef and not talentIsKnown: cast Eviscerate (rank 8) (+0.3%, pass 11)
  13. threshold 3 -> 1: if (combo points ≥ 5 or combo points = 4 and Mutilate is known or combo points ≥ 3 and time left on Slice and Dice ≤ 6s and not variableRef or combo points ≥ 3 and variableRef) and not variableRef and not talentIsKnown: cast Eviscerate (rank 8) (+0.2%, pass 11)
  14. threshold 5 -> 3.75: if (combo points ≥ 5 or combo points = 4 and Mutilate is known or combo points ≥ 3 and time left on Slice and Dice ≤ 6s and not variableRef or combo points ≥ 1 and variableRef) and not variableRef and not talentIsKnown: cast Eviscerate (rank 8) (+0.6%, pass 12)

Before the pull: at -3: cast Blade Flurry; at -2s: cast Premeditation; at -1s: if “Start In Stealth”: cast Stealth.

| # | Priority (the first line whose condition holds is cast) | [`combat-daggers-raid`](combat-daggers-raid.md) casts/min |
|---|---|---|
| 1 | if not “Use Ambush Opener” and “Use Vanish for Damage” and “Current Points less than 5” and not Garrote is on the target: cast Garrote | 0.3 |
| 2 | if not Garrote is on the target and energy ≥ current cost and not “Use Ambush Opener” and “Use Vanish for Damage” and “Current Points less than 5” and not “SnD Fall Imminent” and time into the fight ≥ 1s: cast Vanish | 0.3 |
| 3 | if Blade Flurry is ready and Blood Fury is known: strict sequence: cast Blood Fury; cast Blade Flurry | 0.7 |
| 4 | if Slice and Dice is up: use every other cooldown when ready | as ready |
| 5 | if “Gnome Eureka - Should Cast”: strict sequence: wait until energy ≥ 90 | as ready |
| 6 | if (“Boot Knife Known” and combo points ≤ 3 and energy ≤ 80 or not “Boot Knife Known” and energy ≤ 80): cast Shank | 6.1 |
| 7 | if (not Blade Flurry is known or Blade Flurry is up): cast OffensivePotion | as ready |
| 8 | if (energy ≤ 15 and not Death Mark is taken or Eureka! is known and energy ≤ 25 and energy ≤ 25 or energy ≤ 25 and Death Mark is on the target) and (combo points < 3 or “Expose - Low Duration” or Eureka! is up): cast Thistle Tea | as ready |
| 9 | if “At or Below SnD Clipping Threshold” and “Above SnD Point Threshold” and not “Fight About to End” and not “Expose - Prevent Other Finishers”: cast Slice and Dice | 3.2 |
| 10 | if combo points = 5 and not “SnD Fall Imminent” and energy ≥ current cost and not “Expose - Prevent Other Finishers” and not Elune's Light is up: cast Cold Blood | 0.3 |
| 11 | if (combo points ≥ 5 or combo points = 4 and Mutilate is known or combo points ≥ 4 and time left on Slice and Dice ≤ 6s and not “SnD Fall Imminent” or combo points ≥ 3 and “Fight About to End”) and not “Expose - Prevent Other Finishers” and not Death Mark is taken: cast Eviscerate | 2.7 |
| 12 | if not Mutilate is known and not Hemorrhage is known and not “Use Backstab” and “Current Points less than 5” and (not “SnD Fall Imminent” or energy > (current cost + current cost) and not “SnD Fall Imminent” or not “Above SnD Point Threshold” or “In Danger of Energy Capping” or “Expose - Low Duration”) and “Gnome Eureka - Active or Not Ready”: cast Sinister Strike | 14.9 |

Lines of the simulator's rotation these builds never cast: cast Expose Armor, cast Ambush, cast Vanish, cast Hemorrhage, cast Backstab (a switch this rotation keeps off); cast Preparation (needs the Preparation talent); cast Blood Fury, cast Elune's Light, cast Eureka!, cast Rupture (its condition never held in these fights); cast Adrenaline Rush, strict sequence: cast Blood Fury; cast Adrenaline Rush, strict sequence: cast Elune's Light; cast Adrenaline Rush (needs the Adrenaline Rush talent); cast Premeditation (needs the Premeditation talent); cast Death Mark (needs the Death Mark talent); cast Ghostly Strike (needs the Ghostly Strike talent); cast Mutilate (needs the Mutilate talent); cast Hemorrhage (needs the Hemorrhage talent).

Damage by ability:

| Ability | [`combat-daggers-raid`](combat-daggers-raid.md) |
|---|---|
| Auto Attack | 46% |
| Item and consumable procs | 18% |
| Sinister Strike | 18% |
| Eviscerate | 14% |
| Shank | 2% |
| Garrote | 2% |
| Dragonbreath Chili | 1% |

## Notes

- Backstab requires being behind the target; Mutilate does not — one reason the Assassination build may win.
- 2026-09-29 filler audit (raidsim/filler_audit.py, user question on zero-value fillers): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Endurance -> Lightning Reflexes (survival); Endurance -> Lightning Reflexes (survival); Improved Sprint -> Lightning Reflexes (survival); Improved Sprint -> Deflection (survival). Net +0.00% on a third seed.
- 2026-11-03 (repair_builds.py, client build 1.60.1.70753 trees): 16/33/2 -> 21/30/0; Murder 2 gone; Improved Eviscerate -> Coup de Grace (renamed); Dual Wield Specialization 5 -> 2 (rank cap); +1 Improved Expose Armor (tier gating for Relentless Strikes); +1 Improved Expose Armor (tier gating for Relentless Strikes); +1 Cold Blood (tier gating for Relentless Strikes); +1 Vigor (tier gating for Relentless Strikes); +1 Vigor (tier gating for Relentless Strikes); +1 Improved Gouge (tier gating for Relentless Strikes); +1 Improved Gouge (tier gating for Relentless Strikes); +1 Deflection (tier gating for Adrenaline Rush); -1 Opportunity (over 51); -1 Opportunity (over 51); -1 Adrenaline Rush (over 51) (refill: the combat-daggers-raid model, raid-dps).
- 2026-11-09 page audit: core entries for talents the allocation no longer holds removed (Opportunity, Adrenaline Rush; a tree change or a repair took them out).

## Open questions (verify in the live game)

- Hack and Slash dagger rank scaling (only rank 1 = 1% crit was read; ranks 2-5 are extrapolated).

## Sources

- <https://warcraftforever.games/talents/rogue>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
