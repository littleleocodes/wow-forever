# Beast-Survival — Raid (the simulator's SV Melee 16/10/25, Raptor) — 16/10/25

*[Hunter](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 16/10/25 (Beast Mastery / Marksmanship / Survival) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The official simulator's current SV Melee preset (16/10/25), the Beast-Survival raid pick by "simulator build first" (the audit session's ruling of 2026-11-30, (d2) b): dual wield in melee with a Raptor out (Faster Attack II), under survival-pet-raid's raid rotation (the simulator's own melee.apl.json). In the page setting (the hybrid's True Pre-BiS list set, full raid, 180 +- 15 s) it reads 996.7 / 995.9 DPS on seeds 1 and 2 against 976.2 / 977.3 for the old pick beast-survival-open-raid in melee-dps (no pet: Summon Hawk and Lone Wolf), +2.0%; each build wins only in its own setup (the old pick with the Raptor reads 942, this one without a pet 831). It presses **Raptor Strike**, **Mongoose Bite**, **Strider Kick**, **Summon Hawk** and **Wing Clip**, keeps **Serpent Sting** and **Immolation Trap** going, and the Raptor does about 18% of the damage. The simulator's model of the beta, not an in-game measurement.

## Point allocation

### Beast Mastery (16)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deadly Aspects** | 5/5 | **NEW** | While Aspect of the Hawk is active, Auto Shot has a 10% chance of increasing ranged attack speed by 30% for 12 sec. While Aspect of the Beast is active, all melee auto attacks have a 10% chance of increasing melee attack speed by 30% for 12 sec. |
| **Endurance Training** | 3/5 | changed | Increases the Health and Armor of your pets by 9%. |
| **Focused Fire** | 2/2 | **NEW** | Increases all damage you and your pet deal by 2% while your pet is active. |
| **Unleashed Fury** | 5/5 | changed | Increases the damage done by your pets and hawks by 15%. |
| **Summon Hawk** | 1/1 | **NEW** | Command a hawk to dive-bomb your targeted enemy, dealing 24 plus 4% of your Ranged Attack Power Physical damage and continuing its assault for 18 sec. Only 2 hawks can be active at once. Summon Hawk shares its cooldown with Arcane Shot. |

### Marksmanship (10)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Lethal Attacks** | 5/5 | **NEW** | Increases your critical strike chance with all attacks by 5%. |
| **Careful Aim** | 5/5 | **NEW** | Increases your Attack Power by 100% of your Intellect. |

### Survival (25)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Improved Tracking** | 5/5 | **NEW** | While tracking Beasts, Demons, Dragonkin, Elementals, Giants, Humanoids, or Undead, all damage you deal to the tracked creature type is increased by 5%. |
| **Deflection** | 3/5 | unchanged | Increases your Parry chance by 3%. |
| **Savage Strikes** | 2/2 | changed | Increases the critical strike chance of all your melee abilities by 4%. |
| **Clever Traps** | 2/2 | unchanged | Increases the duration of Freezing and Frost trap effects by 30% and the damage of Immolation and Explosive trap effects by 30%. |
| **Surefooted** | 3/3 | changed | Increases your hit chance by 3% and reduces the duration of movement impairing effects on you by 30%. |
| **Predator's Edge** | 5/5 | **NEW** | Increases your melee ability critical strike damage by 30% and your Off Hand weapon damage by 50%. |
| **Expose Prey** | 2/2 | **NEW** | Grants your melee and ranged attacks against enemies afflicted by Hunter's Mark a 10% chance to allow an activation of Mongoose Bite. Lasts 10 sec. |
| **Survivalist's Discipline** | 2/2 | **NEW** | Reduces the cooldown of your Trap and Deterrence abilities by 40%. |
| **Strider Kick** | 1/1 | **NEW** | A powerful kick that deals 100% melee weapon damage and increases movement speed by 30% for 3 sec. Strider Kick shares its cooldown with Aimed Shot and Multi-Shot. |

## Rank among our builds and the community simulator's

**3 of 4** for `survival-pet-raid` by training-dummy DPS in the community simulator (wowsims/forever 03b1a2c (client 71037)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`melee-survival-raid`](melee-survival-raid.md) | ours: hand draft | 5/11/35 | 427 | +0.0% | 812 | -9.2% | 0 s |
| 2 | [`survival-raptor-raid`](survival-raptor-raid.md) | ours: derived (simulator preset) | 16/4/31 | 360 | -15.7% | 890 | -0.5% | 107 s |
| 3 | **[`beast-survival-sv-melee-preset-raid`](beast-survival-sv-melee-preset-raid.md)** | ours: derived (simulator preset) | 16/10/25 | 359 | -15.9% | - | - | 107 s |
| 4 | *SV Melee* | community simulator | - | 359 | -15.9% | 894 | +0.0% | 107 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/melee.apl.json`), untuned. The rotation search of 2026-09-29 to 2026-10-05 (9 changes, `survival-pet-raid-rotation-search.json`) tuned an earlier base that this entry no longer plays.
- **A fully buffed raid:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/melee.apl.json`), untuned. The rotation search of 2026-09-29 to 2026-11-10 (7 changes, `survival-pet-raid-rotation-search.json`) tuned an earlier base that this entry no longer plays.

Before the pull: at -24s: cast Track Beasts; at -24s: cast Track Demons; at -24s: cast Track Dragonkin; at -24s: cast Track Elementals; at -24s: cast Track Giants; at -24s: cast Track Humanoids; at -24s: cast Track Undead; at -22s: cast Hunter's Mark; at -20s: cast Aspect of the Beast; at -19s: move to “Pull range” yd.

| # | Priority (the first line whose condition holds is cast) | [`beast-survival-sv-melee-preset-raid`](beast-survival-sv-melee-preset-raid.md) casts/min |
|---|---|---|
| 1 | if time into the fight ≥ 5s: use every other cooldown when ready | as ready |
| 2 | if number of targets ≥ 5: channel Volley | as ready |
| 3 | cast Raptor Strike | 3.3 |
| 4 | if not Hunter's Mark is on the target: cast Hunter's Mark | 0.7 |
| 5 | if Strider Kick is up and not Serpent Sting is on the target and mana % > 30%: move to “Shoot spot” yd | as ready |
| 6 | if unitDistance > “Melee range” and not Serpent Sting is on the target: cast Serpent Sting | 0.9 |
| 7 | if unitDistance > “Melee range” and mana % > 50%: keep Serpent Sting on up to 3 targets (refresh under 0ms) | 0.9 |
| 8 | if unitDistance > “Melee range”: cast Arcane Shot | 0.4 |
| 9 | if unitDistance > “Melee range”: cast Multi-Shot | 0.4 |
| 10 | if unitDistance > “Melee range” and not (Arcane Shot is in range and (“Windup close” or “Just shot”)): move to “Melee range” yd | as ready |
| 11 | if unitDistance > “Melee range”: wait inputDelay | as ready |
| 12 | cast Immolation Trap | 1.4 |
| 13 | cast Mongoose Bite | 4.6 |
| 14 | cast Strider Kick | 2.4 |
| 15 | if “Use Summon Hawk”: cast Summon Hawk | 3.0 |
| 16 | cast Wing Clip | 5.9 |

Lines of the simulator's rotation these builds never cast: cast Explosive Trap (its condition never held in these fights).

Damage by ability:

| Ability | [`beast-survival-sv-melee-preset-raid`](beast-survival-sv-melee-preset-raid.md) |
|---|---|
| Auto Attack | 37% |
| Pet: Auto Attack | 23% |
| Immolation Trap | 7% |
| Pet: Claw | 6% |
| Mongoose Bite | 6% |
| Serpent Sting | 4% |
| Raptor Strike | 4% |
| Demonic Rune | 3% |
| Strider Kick | 3% |
| Summon Hawk | 2% |

## Notes

- 2026-11-30: signature PASS on the hybrid's rule (core 71.0% against 50%, the pet in the core); play check without a failure (dead points: Deflection 3 and Endurance Training 3, tier gates; Immolation Trap cast 10 times a fight against a 30 s cooldown, an explain note): deep-runs/bsv-checks-1130.json, bsv-entries-1130.json. Survival's own pick survival-raptor-raid stays 0.7% ahead of it in the same entry (1003.2).

## Open questions (verify in the live game)

- Whether a Raptor's melee keeps up in Forever raids (the simulator's pet model; the old pick plays without a pet).

## Sources

- <https://github.com/wowsims/forever (ui/specs/hunter/survival/presets.ts: SV Melee)>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
