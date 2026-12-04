# Feral Combat — Raid (open talent search) — 9/32/10

*[Druid](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 9/32/10 (Balance / Feral Combat / Restoration) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71139 (2026-12-04 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The Feral Combat raid build the open talent search found on 2026-11-01: every legal 51-point build with no tree rule, searched in the community simulator's feral-cat-dps rotation in a full raid (every raid buff and debuff: the group setting; raidsim/family_search.py: every pair of keystones polished by a short hill climb first, then the machine-learning search, the winner raced against the rotation's builds over 30,000 fights). 

## Point allocation

### Balance (9)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Genesis** | 5/5 | **NEW** | Increases the periodic damage and healing done by your spells and abilities by 10%. |
| **Nature's Majesty** | 2/2 | **NEW** | Increases your critical strike chance with spells and melee attacks by 4%. |
| **Nature's Reach** | 2/2 | changed | Increases the range of your offensive Balance spells by 20% and improves your chance to hit by 4%. |

### Feral Combat (32)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Ferocity** | 5/5 | changed | Reduces the cost of your Maul, Primal Bite, Swipe, Claw, and Rake abilities by 5 Rage or Energy. |
| **Furor** | 2/5 | changed | Gives you a 40% chance to gain 10 Rage when shapeshifting into Bear Form or Dire Bear Form. Shapeshifting into Cat Form restores 40% of the Energy you had when last in Cat Form, plus 4 Energy per second spent outside Bear Form or Dire Bear Form, up to 40 Energy. |
| **Shredding Attacks** | 3/3 | **NEW** | Reduces the Energy cost of your Shred ability by 18 and reduces the Rage cost of your Lacerate ability by 3. |
| **Savage Fury** | 2/2 | changed | Increases the damage caused by your Claw, Rake, Shred, Maul, and Swipe abilities by 10%. |
| **Sharpened Claws** | 2/2 | changed | Increases your critical strike chance while in Bear Form, Dire Bear Form, or Cat Form by 6%. |
| **Predatory Strikes** | 3/3 | changed | Increases your melee Attack Power in Cat Form, Bear Form, and Dire Bear Form by 150% of your level. |
| **Predatory Discipline** | 1/1 | **NEW** | Your Ferocious Bite ability no longer converts extra Energy into damage, but still deals extra damage based on your excess Energy. |
| **Blood Frenzy** | 2/2 | changed | Gives you a 100% chance to gain an additional 5 Rage any time you get a critical strike while in Bear Form or Dire Bear Form. In addition, your non-periodic critical strikes from Cat Form abilities that generate Combo Points have a 100% chance to add an additional Combo Point. |
| **Natural Instinct** | 2/2 | **NEW** | Increases the critical strike damage bonus of your melee abilities by 20% and increases your spell healing by 25% of your Intellect. |
| **Rend and Tear** | 5/5 | **NEW** | Increases damage done by your melee abilities on Bleeding targets by 15%. |
| **Shifting Power** | 1/1 | **NEW** | Instantly convert 55% of base Mana into 40 Energy. Shifting Power's cost is reduced by effects that reduce the cost of Shapeshifting. |
| **Feral Charge** | 1/1 | changed | Charge an enemy, immobilizing them and interrupting any spell they are casting for 4 sec.  Feral Charge (Cat): 8-25 yd range, Instant, 30 sec cooldown, Requires Cat Form. Leap behind an enemy. |
| **Thick Hide** | 3/3 | changed | While in Bear Form, Cat Form, Dire Bear Form, or Moonkin Form, you gain 3 additional base Armor per level and another 2.00 base Armor for each point of defense skill beyond five times your level. This amount can be further increased by multipliers from those forms. |

### Restoration (10)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Heart of the Wild** | 5/5 | changed | Increases your Intellect by 10%. In addition, while in Bear Form or Dire Bear Form your Stamina is increased by 20% and while in Cat Form your Strength is increased by 10%. |
| **Naturalist** | 5/5 | **NEW** | Reduces the cast time of your Healing Touch and Wild Growth spells by 0.5 sec and increases all damage you deal by 10%. |

## Core talents (priority order)

1. **Shifting Power** — 120 DPS lost without it (16% of the build in a full raid; removal, 12,000 fights).
2. **Naturalist** — 68 DPS lost without it (9% of the build in a full raid; removal, 12,000 fights).
3. **Shredding Attacks** — 64 DPS lost without it (8% of the build in a full raid; removal, 12,000 fights).
4. **Rend and Tear** — 42 DPS lost without it (5% of the build in a full raid; removal, 12,000 fights).
5. **Sharpened Claws** — 38 DPS lost without it (5% of the build in a full raid; removal, 12,000 fights).
6. **Natural Instinct** — 28 DPS lost without it (4% of the build in a full raid; removal, 12,000 fights).
7. **Genesis** — 25 DPS lost without it (3% of the build in a full raid; removal, 12,000 fights).
8. **Nature's Majesty** — 25 DPS lost without it (3% of the build in a full raid; removal, 12,000 fights).

## Rank among our builds and the community simulator's

**3 of 6** for `feral-cat-dps` by training-dummy DPS in the community simulator (wowsims/forever 03b1a2c (client 71037)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | *Cat* | community simulator | - | 557 | +0.0% | 921 | -1.2% | 24 s |
| 2 | [`feral-combat-shifting-power-raid`](feral-combat-shifting-power-raid.md) | ours: derived (simulator preset) | 9/33/9 | 553 | -0.6% | 916 | -1.8% | 23 s |
| 3 | **[`feral-combat-open-raid`](feral-combat-open-raid.md)** | ours: derived (open search) | 9/32/10 | 546 | -1.8% | 932 | +0.0% | 24 s |
| 4 | *Hybrid* | community simulator | - | 512 | -8.0% | 862 | -7.5% | 26 s |
| 5 | [`opt-feral-cat-dps-raid-dps`](opt-feral-cat-dps-raid-dps.md) | ours: optimizer | 9/30/12 | 475 | -14.6% | 770 | -17.4% | 0 s |
| 6 | [`feral-cat-dps`](feral-cat-dps.md) | ours: hand draft | 9/32/10 | 466 | -16.2% | 756 | -18.9% | 0 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** the entry's base rotation (`_reference/data/raidsim/apls/druid/upstream/adaptive.apl.json`), untuned. The rotation search of 2026-09-28 to 2026-10-10 (10 changes, `feral-cat-dps-rotation-search.json`) tuned an earlier base that this entry no longer plays.
- **A fully buffed raid:** the entry's base rotation (`_reference/data/raidsim/apls/druid/upstream/adaptive.apl.json`), untuned. The rotation search of 2026-09-28 to 2026-11-02 (10 changes, `feral-cat-dps-rotation-search.json`) tuned an earlier base that this entry no longer plays.

Before the pull: at -33s: if Manual Crowd Pummeler is known: swap to the Swap1 item set; at -1s: cast Prowl; at -0.01s: if not activeItemSwapSet: swap to the Main item set; at -0.01s: cast Dash.

| # | Priority (the first line whose condition holds is cast) | [`feral-combat-open-raid`](feral-combat-open-raid.md) casts/min |
|---|---|---|
| 1 | if “Ready to return to the main weapon”: swap to the Main item set | as ready |
| 2 | if “Drop Prowl for this opener”: cancel Prowl | as ready |
| 3 | if Faerie Fire is known and Faerie Fire should be refreshed: cast Faerie Fire | 1.9 |
| 4 | if unitDistance > 5: move to 5 yd | as ready |
| 5 | if unitDistance > 5: wait until not (unitDistance > 5) | as ready |
| 6 | if Manual Crowd Pummeler is known and “Ready to activate MCP”: cast Manual Crowd Pummeler | as ready |
| 7 | if not Cat Form is up: cast Cat Form | 0.3 |
| 8 | if “Final-global Bite”: cast Ferocious Bite | 0.7 |
| 9 | use every other cooldown when ready | as ready |
| 10 | if “Mana potion fits and is needed”: cast ResourcePotion on self | as ready |
| 11 | if “Midfight Bite is worthwhile”: cast Ferocious Bite | 0.7 |
| 12 | if “Bleed-immune Bite is ready”: cast Ferocious Bite | 0.7 |
| 13 | if “Shifting Power ready”: cast Shifting Power | 6.2 |
| 14 | if “Tea is selected and energy is low”: cast Thistle Tea | as ready |
| 15 | if “Demonic Rune can restore mana after Tea”: cast Demonic Rune | as ready |
| 16 | if “Dark Rune can restore mana after Tea”: cast Dark Rune | as ready |
| 17 | if OffensivePotion is known and Cat Form is up: cast OffensivePotion | as ready |
| 18 | if “Fight-end Bite is worthwhile”: cast Ferocious Bite | 0.7 |
| 19 | if Cat Form is up and Clearcasting is up: cast Shred | 15.0 |
| 20 | if Cat Form is up and “Rip due”: cast Rip | 4.7 |
| 21 | if Cat Form is up and “Rake due”: cast Rake | 6.2 |
| 22 | if Cat Form is up and Shredding Attacks is taken and energy ≥ current cost and “Paid builder fits the energy pool”: cast Shred | 15.0 |
| 23 | if “Innervate can restore needed mana”: cast Innervate | 0.3 |

Lines of the simulator's rotation these builds never cast: cast Ravage, cast Elune's Light, cast Claw (its condition never held in these fights).

Damage by ability:

| Ability | [`feral-combat-open-raid`](feral-combat-open-raid.md) |
|---|---|
| Rip | 34% |
| Shred | 22% |
| Auto Attack | 20% |
| Rake | 18% |
| Ferocious Bite | 2% |
| Demonic Rune | 2% |
| Goblin Sapper Charge | 1% |
| Item and consumable procs | 0% |

## Notes

- +20.8% over the best hand draft of the spec, feral-cat-dps, over the replacement bar: this build is the spec's raid pick, the hand draft stays as the alternative.
- Open search result (feral-cat-dps, full raid): 9/32/10 (Feral Combat) at 767.7 DPS; feral-combat-shifting-power-raid 754.3, opt-feral-cat-dps-raid-dps 642.6, feral-cat-dps 635.3 in the same fights; 4,174 builds simulated, 2 independent runs reached the top.
- Sibling rotations tried on it (10,000 fights): balance-dps -66.1%; none adopted.
- Talents the simulator measures at 0 DPS in this build (tier fillers; the filler audit may move them): Leader of the Pack.
- Simulator numbers are the community's model of the beta (wowsims/forever 54ceac6 (client 70707) with this project's patches), not in-game measurements.
- 2026-11-01 filler audit (raidsim/filler_audit.py, user question on zero-value fillers): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Leader of the Pack -> Feral Charge (interrupt); Furor -> Thick Hide (survival); Furor -> Thick Hide (survival); Furor -> Thick Hide (survival). Net +0.00% on a third seed.

## Open questions (verify in the live game)

- An open-search Feral Combat build: check it against the community's Feral Combat builds at launch.

## Sources

- <https://github.com/ElliotWood/Forever>
- <https://talentsforever.com/druid/60/050022-55000032023012125001-055-7>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
