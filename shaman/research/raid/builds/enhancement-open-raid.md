# Enhancement — Raid (open talent search) — 18/31/2

*[Shaman](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 18/31/2 (Elemental / Enhancement / Restoration) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The Enhancement raid build the open talent search found on 2026-11-17: every legal 51-point build with no tree rule, searched in the community simulator's enhancement-dps rotation in a full raid (every raid buff and debuff: the group setting; raidsim/family_search.py: every pair of keystones polished by a short hill climb first, then the machine-learning search, the winner raced against the rotation's builds over 30,000 fights). +1.6% over enhancement-ml-raid, the best of our builds in that rotation.

## Point allocation

### Elemental (18)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Concussion** | 5/5 | changed | Increases the damage done by your Lightning Bolt, Chain Lightning, and Earth Shock spells by 5%. |
| **Elemental Devastation** | 3/3 | changed | Your Critical Strikes with direct damage spells increase your chance to get a Critical Strike with melee attacks by 9% for 10 sec. |
| **Reverberation** | 4/5 | changed | Reduces the cooldown of your Shock spells by 0.8 sec. |
| **Call of Flame** | 3/3 | changed | Increases the damage done by your Fire Totems and by your Flame Shock and Fire Nova spells by 15%, as well as increases the duration of your Flame Shock spell by 9 sec. |
| **Elemental Focus** | 1/1 | moved | Gives you a 10% chance to enter a Clearcasting state after casting any Fire, Frost, or Nature damage spell. The Clearcasting state reduces the mana cost of your next damage spell by 100%. |
| **Trial by Fire** | 2/2 | **NEW** | Increases the damage done by your Fire Nova spell by 20% and reduces its cooldown by 4 sec, and increases the duration of your Magma Totem by 20 sec. |

### Enhancement (31)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Thundering Strikes** | 5/5 | changed | Improves your chance to get a critical strike with all spells and attacks by 5%. |
| **Ancestral Knowledge** | 5/5 | changed | Increases your Intellect by 10%. |
| **Mental Dexterity** | 3/3 | **NEW** | Increases your Attack Power by an amount equal to 100% of your Intellect. |
| **Elemental Weapons** | 1/3 | moved | Increases the melee attack power bonus of your Rockbiter Weapon by 7%, your Windfury Weapon effect by 13% and increases the damage caused by your Flametongue Weapon and Frostbrand Weapon by 5%. |
| **Shamanistic Focus** | 1/1 | **NEW** | Reduces the mana cost of your Shock and Lightning Shield spells by 45%. |
| **Flurry** | 5/5 | changed | Increases your attack speed by 30% for your next 3 swings after dealing a melee critical strike. |
| **Stormstrike** | 1/1 | changed | Instantly strike for 100% weapon damage and increase the damage you deal to the target with your next Lightning Bolt, Chain Lightning, or Earth Shock spell by 20% for 12 sec. |
| **Mental Quickness** | 2/2 | **NEW** | Increases your spell damage and healing by up to 30% of your Intellect. |
| **Improved Stormstrike** | 2/2 | **NEW** | When you Stormstrike, you have a 100% chance to gain 50% mana regeneration while casting spells for 15 sec, and Stormstrike's cooldown has a 100% chance to reset each time you Dodge or Parry. |
| **Maelstrom Weapon** | 5/5 | **NEW** | Increases your chance to hit with spells by 9% and when you deal damage with a melee attack, you have a chance (based on weapon speed) to reduce the cast time and Mana cost of your next Lightning Bolt spell by 20% and to increase its damage by 15%. Stacks up to 5 times. Lasts 30 sec. Activates about 10 times per minute. |
| **Rage of the Farseer** | 1/1 | **NEW** | Increases your attack speed by 30% for 25 sec. |

### Restoration (2)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Tidal Focus** | 2/5 | changed | Reduces the Mana cost of your healing spells by 2% and improves your chance to hit by 2%. |

## Core talents (priority order)

1. **Stormstrike** — 163 DPS lost without it (18% of the build in a full raid; removal, 12,000 fights).
2. **Flurry** — 91 DPS lost without it (10% of the build in a full raid; removal, 12,000 fights).
3. **Mental Dexterity** — 78 DPS lost without it (9% of the build in a full raid; removal, 12,000 fights).
4. **Maelstrom Weapon** — 58 DPS lost without it (6% of the build in a full raid; removal, 12,000 fights).
5. **Shamanistic Focus** — 46 DPS lost without it (5% of the build in a full raid; removal, 12,000 fights).
6. **Call of Flame** — 41 DPS lost without it (5% of the build in a full raid; removal, 12,000 fights).
7. **Thundering Strikes** — 39 DPS lost without it (4% of the build in a full raid; removal, 12,000 fights).
8. **Trial by Fire** — 30 DPS lost without it (3% of the build in a full raid; removal, 12,000 fights).

## Rank among our builds and the community simulator's

**1 of 7** for `enhancement-dps` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | **[`enhancement-open-raid`](enhancement-open-raid.md)** | ours: derived (open search) | 18/31/2 | 527 | +0.0% | 730 | +0.0% | 0 s |
| 2 | *Standard* | community simulator | - | 524 | -0.6% | 727 | -0.5% | 0 s |
| 3 | *Default* | community simulator | - | 524 | -0.6% | - | - | 0 s |
| 4 | [`enhancement-ml-raid`](enhancement-ml-raid.md) | ours: derived (ML search) | 17/31/3 | 511 | -3.1% | 719 | -1.5% | 0 s |
| 5 | [`opt-enhancement-dps-raid-dps`](opt-enhancement-dps-raid-dps.md) | ours: optimizer | 14/31/6 | 508 | -3.7% | 688 | -5.9% | 1 s |
| 6 | [`elemental-enhancement-ml-raid`](elemental-enhancement-ml-raid.md) | ours: derived (ML search) | 17/29/5 | 500 | -5.2% | 719 | -1.6% | 0 s |
| 7 | [`enhancement-raid-dps`](enhancement-raid-dps.md) | ours: hand draft | 11/31/9 | 479 | -9.1% | 659 | -9.8% | 0 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 7 passes, the last 2026-10-03, 5 changes to the base rotation; third-seed check: deep: Enhancement (dummy) 400 -> 417 DPS (+4.2%), deep: Enhancement (raid) 395 -> 412 DPS (+4.4%), deep: Hybrid Elemental/Enhancement (raid) 342 -> 363 DPS (+6.1%), sim preset: Level 60 390 -> 405 DPS (+3.7%), enhancement-raid-dps 393 -> 407 DPS (+3.5%), opt-enhancement-dps-raid-dps 392 -> 413 DPS (+5.3%)):
  1. insert before the filler: if not Flame Shock is on the target: cast Flame Shock (+0.6%, pass 1)
  2. only above 60% mana: cast Earth Shock (+1.1%, pass 1)
  3. drop the condition: if mana % ≥ 60%: cast Earth Shock (+3.0%, pass 2)
  4. threshold 5 -> 3.75: if stacks of Maelstrom Weapon ≥ 5: cast Lightning Bolt (+0.8%, pass 4)
  5. insert at the end: if number of targets = 1 and not Searing Totem is on the target: cast Searing Totem (+0.4%, pass 4)
- **A fully buffed raid:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 18 passes, the last 2026-11-17, 15 changes to the base rotation; third-seed check: open winner 834 -> 908 DPS (+8.9%), enhancement-ml-raid 827 -> 893 DPS (+7.9%), sim preset: Standard 835 -> 906 DPS (+8.5%), enhancement-raid-dps 789 -> 830 DPS (+5.1%), opt-enhancement-dps-raid-dps 793 -> 856 DPS (+7.9%), elemental-enhancement-ml-raid 815 -> 883 DPS (+8.4%)):
  1. insert in the middle: if not Flame Shock is on the target: cast Flame Shock (+1.0%, pass 1)
  2. threshold 5 -> 3.75: if stacks of Maelstrom Weapon ≥ 5: cast Lightning Bolt (+0.3%, pass 1)
  3. drop 'time left in the fight ≥ 20s' from the condition: if time left on the totem ≤ 0s and time left in the fight ≥ 20s: cast Searing Totem (+0.2%, pass 1)
  4. insert before the filler: cast Fire Nova (+7.3%, pass 2)
  5. move down below 'cast Stormstrike': if not Flame Shock is on the target: cast Flame Shock (+0.3%, pass 2)
  6. move down below 'cast Earth Shock': cast Fire Nova + only with 10s or more of the fight left: if not Flame Shock is on the target: cast Flame Shock (+0.2%, pass 2)
  7. threshold 3.75 -> 2.812: if stacks of Maelstrom Weapon ≥ 3.75: cast Lightning Bolt (+0.3%, pass 4)
  8. threshold 2.812 -> 4.218: if stacks of Maelstrom Weapon ≥ 2.812: cast Lightning Bolt (+5.1%, pass 8)
  9. insert at the end: if auraIsInactive: cast Rockbiter Weapon (+3.5%, pass 10)
  10. insert in the middle: if auraIsInactive: cast Magma Totem (+1.4%, pass 10)
  11. only above 25% mana: if auraIsInactive: cast Magma Totem (+0.2%, pass 10)
  12. only above 10% mana: cast Fire Nova (+0.4%, pass 13)
  13. move to the top: if not Flame Shock is on the target and time left in the fight ≥ 10s: cast Flame Shock (+0.2%, pass 13)
  14. drop: if auraIsInactive: cast Rockbiter Weapon (+9.8%, pass 16)
  1. the raid rotation replaced by the simulator's own Enhancement rotation (ui/specs/shaman/enhancement/builds/default.build.json's player.rotation at the pin 03b1a2c1e; our aura patches: none; trainer ranks: no change), copied to apls/shaman/upstream/enhancement-default.apl.json (gain not re-measured, pass 18)

Before the pull: at -4.5s: cast Strength of Earth Totem; at -3s: cast Grace of Air Totem; at -1.5s: cast Searing Totem.

| # | Priority (the first line whose condition holds is cast) | [`enhancement-open-raid`](enhancement-open-raid.md) casts/min |
|---|---|---|
| 1 | if time left on the totem ≤ 0s: cast Strength of Earth Totem | 0.3 |
| 2 | if time left on the totem ≤ 0s: cast Grace of Air Totem | 0.3 |
| 3 | use every other cooldown when ready | as ready |
| 4 | cast Stormstrike | 7.5 |
| 5 | if stacks of Maelstrom Weapon on you ≥ 3.75: cast Lightning Bolt | 4.4 |
| 6 | if time left on the totem ≤ 0s and time left in the fight ≥ 20s: cast Searing Totem | 1.3 |
| 7 | if not Flame Shock is on the target: cast Flame Shock | 2.8 |
| 8 | cast Earth Shock | 7.8 |
| 9 | if number of targets = 1 and time left on the totem ≤ 0s: cast Searing Totem | 1.3 |

Damage by ability:

| Ability | [`enhancement-open-raid`](enhancement-open-raid.md) |
|---|---|
| Earth Shock | 21% |
| Lightning Bolt | 20% |
| Auto Attack | 17% |
| Windfury Weapon | 11% |
| Flame Shock | 11% |
| Stormstrike | 7% |
| Searing Totem | 5% |
| Item and consumable procs | 3% |
| Dragonbreath Chili | 2% |
| Demonic Rune | 2% |

## Notes

- +9.4% over the best hand draft of the spec, enhancement-raid-dps, over the replacement bar: this build is the spec's raid pick, the hand draft stays as the alternative.
- Open search result (enhancement-dps, full raid): 18/31/2 (Enhancement) at 907.0 DPS; enhancement-ml-raid 892.6, elemental-enhancement-ml-raid 883.5, opt-enhancement-dps-raid-dps 855.9, enhancement-raid-dps 829.0 in the same fights; 2,375 builds simulated, 1 independent runs reached the top.
- The enhancement-dps raid rotation was re-tuned on this build (a pass in its rotation-search record); the numbers use it.
- Sibling rotations tried on it (10,000 fights): elemental-dps -53.4%, stormcaller-dps -52.2%; none adopted.
- Simulator numbers are the community's model of the beta (wowsims/forever 2e6e77d (client 70938) with this project's patches), not in-game measurements.

## Open questions (verify in the live game)

- An open-search Enhancement build: check it against the community's Enhancement builds at launch.

## Sources

- <https://github.com/ElliotWood/Forever>
- <https://talentsforever.com/shaman/60/053403102-055030110051002251-02-12>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
