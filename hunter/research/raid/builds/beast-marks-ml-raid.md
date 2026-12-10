# Beast-Marks — Raid (machine-learning search) — 27/22/2

*[Hunter](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 27/22/2 (Beast Mastery / Marksmanship / Survival) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The Beast-Marks build the machine-learning talent search found in a full raid (every raid buff and debuff: the group setting) on 2026-11-02 in the community simulator, in the spec's phase-1 BiS gear and the raid rotation of the entry bm-raid (raidsim/ml_talents.py: a random forest trained on simulated builds guides a genetic search over every legal build of the spec; the finalists are raced on fresh seeds and the winner is checked against all its one-move and prerequisite-chain neighbours).

## Point allocation

### Beast Mastery (27)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deadly Aspects** | 5/5 | **NEW** | While Aspect of the Hawk is active, Auto Shot has a 10% chance of increasing ranged attack speed by 30% for 12 sec. While Aspect of the Beast is active, all melee auto attacks have a 10% chance of increasing melee attack speed by 30% for 12 sec. |
| **Endurance Training** | 3/5 | changed | Increases the Health and Armor of your pets by 9%. |
| **Focused Fire** | 2/2 | **NEW** | Increases all damage you and your pet deal by 2% while your pet is active. |
| **Bestial Swiftness** | 1/1 | changed | Increases the movement speed of your pets by 30%. |
| **Unleashed Fury** | 5/5 | changed | Increases the damage done by your pets and hawks by 15%. |
| **Ferocity** | 5/5 | changed | Increases the critical strike chance of your pets and hawks by 10%. |
| **Summon Hawk** | 1/1 | **NEW** | Command a hawk to dive-bomb your targeted enemy, dealing 24 plus 4% of your Ranged Attack Power Physical damage and continuing its assault for 18 sec. Only 2 hawks can be active at once. Summon Hawk shares its cooldown with Arcane Shot. |
| **Intimidation** | 1/1 | changed | Command your pet to Stun the target for 3 sec on its next successful attack, which also gains 100% increased critical strike chance. Generates high threat. |
| **Bestial Discipline** | 2/2 | changed | Increases the Focus regeneration of your pets by 20% and allows 50% of your Mana regeneration to continue while casting. |
| **Frenzy** | 2/5 | unchanged | Gives your pet a 40% chance to gain a 30% attack speed increase for 8 sec after dealing a critical strike. |

### Marksmanship (22)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Lethal Attacks** | 5/5 | **NEW** | Increases your critical strike chance with all attacks by 5%. |
| **Improved Stings** | 3/3 | **NEW** | Increases the damage of your Serpent Sting ability by 20%, reduces the cooldown of your Viper Sting ability by 6 sec, and increases the duration of your Scorpid Sting ability by 45 sec. |
| **Careful Aim** | 5/5 | **NEW** | Increases your Attack Power by 100% of your Intellect. |
| **Improved Arcane Shot** | 2/5 | changed | Reduces the cooldown of your Arcane Shot by 0.6 sec. Does not affect the cooldown of abilities which share a cooldown with Arcane Shot. |
| **Mortal Shots** | 5/5 | changed | Increases the critical strike damage bonus on all ranged abilities by 30%. |
| **Barrage** | 2/3 | changed | Increases the damage done by your Multi-Shot, Aimed Shot, and Volley abilities by 10%. |

### Survival (2)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Improved Tracking** | 2/5 | **NEW** | While tracking Beasts, Demons, Dragonkin, Elementals, Giants, Humanoids, or Undead, all damage you deal to the tracked creature type is increased by 2%. |

## Rank among our builds and the community simulator's

**4 of 4** for `bm-raid` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | *BM* | community simulator | - | 410 | +0.0% | 881 | -0.7% | 127 s |
| 2 | [`beast-mastery-ml-raid`](beast-mastery-ml-raid.md) | ours: derived (ML search) | 31/20/0 | 403 | -1.8% | 887 | +0.0% | 127 s |
| 3 | [`mm-hawk-raid`](mm-hawk-raid.md) | ours: hand draft | 22/29/0 | 401 | -2.1% | 863 | -2.7% | 117 s |
| 4 | **[`beast-marks-ml-raid`](beast-marks-ml-raid.md)** | ours: derived (ML search) | 27/22/2 | 398 | -2.9% | 885 | -0.2% | 126 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/turret_hawk.apl.json`), untuned. The rotation search of 2026-09-28 to 2026-10-09 (15 changes, `bm-raid-rotation-search.json`) tuned an earlier base that this entry no longer plays.
- **A fully buffed raid:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/turret_hawk.apl.json`), untuned. The rotation search of 2026-09-28 to 2026-11-20 (15 changes, `bm-raid-rotation-search.json`) tuned an earlier base that this entry no longer plays.

Before the pull: at -24s: cast Track Beasts; at -24s: cast Track Demons; at -24s: cast Track Dragonkin; at -24s: cast Track Elementals; at -24s: cast Track Giants; at -24s: cast Track Humanoids; at -24s: cast Track Undead; at -22s: cast Hunter's Mark; at -20s: cast Aspect of the Hawk; at -19s: move to “Pull range” yd.

| # | Priority (the first line whose condition holds is cast) | [`beast-marks-ml-raid`](beast-marks-ml-raid.md) casts/min |
|---|---|---|
| 1 | if time into the fight ≥ 5s: use every other cooldown when ready | as ready |
| 2 | if not Hunter's Mark is on the target: cast Hunter's Mark | 0.7 |
| 3 | if number of targets ≥ 5: channel Volley | as ready |
| 4 | if not Serpent Sting is on the target: cast Serpent Sting | 1.3 |
| 5 | if mana % > 50%: keep Serpent Sting on up to 3 targets (refresh under 0ms) | 1.3 |
| 6 | if “Use Summon Hawk” and “Use Arcane Shot” and the sequence is complete: reset sequence 'HHA' | as ready |
| 7 | if “Use Summon Hawk” and “Use Arcane Shot”: sequence 'HHA': cast Summon Hawk; cast Summon Hawk; cast Arcane Shot | 10.6 |
| 8 | if “Use Aimed Shot”: cast Aimed Shot | 2.2 |
| 9 | if unitDistance ≠ “Shoot spot” and not (Arcane Shot is in range and (“Windup close” or “Just shot”)): move to “Shoot spot” yd | as ready |
| 10 | if unitDistance ≠ “Shoot spot”: wait inputDelay | as ready |

Lines of the simulator's rotation these builds never cast: cast Multi-Shot (its condition never held in these fights); cast Summon Hawk, cast Arcane Shot, cast Multi-Shot (a switch this rotation keeps off).

Damage by ability:

| Ability | [`beast-marks-ml-raid`](beast-marks-ml-raid.md) |
|---|---|
| Auto Shot | 43% |
| Pet: Auto Attack | 29% |
| Pet: Claw | 8% |
| Serpent Sting | 8% |
| Aimed Shot | 7% |
| Arcane Shot | 4% |
| Summon Hawk | 2% |
| Pet: Bite | 1% |

## Notes

- Against the best hand draft mm-hawk-raid in a full raid, same gear and fights (100,000, one seed): +5.6% (over the replacement bar: this build is the spec's raid pick, the hand draft stays as the alternative).
- Where the simulator measured no difference, the points follow mm-hawk-raid: Improved Mend Pet → Summon Hawk, Improved Tracking → Improved Stings (within 0.01% of the search winner 28/20/3 on one seed, 30,000 fights).
- Search result (full raid): 28/20/3 at 798.1 ± 0.08 DPS over 100,000 fights; runner-up 28/20/3 (+0.00%; the winner takes Endurance Training 3, Improved Mend Pet 1; the runner-up Endurance Training 2, Improved Aspect of the Monkey 1, Pathfinding 1); 4,870 builds simulated; certificate: none of its 223 one-move and chain-move neighbours was 0.1% ahead.
- Simulator numbers are the community's model of the beta (wowsims/forever 54ceac6 (client 70707) with this project's patches), not in-game measurements; the talents are the simulator's answer for this gear and rotation.
- Pre-BiS gear: 28/20/3 at 798.8 DPS in a full raid (the same talents).
- Alone on the training dummy (only your own buffs) the search's best is 29/18/4 at 415.0 DPS.
- 2026-11-20: the short check's confirmed moves applied ahead of the full search (raidsim/talent_opt.py --setting raid --rounds 2 from this build in bm-raid, full raid, seeds 1 / 2): Improved Arcane Shot -> Barrage (+0.98% / +0.85%); Frenzy -> Barrage (+0.12% / +0.22%); +1.06% in all (932.4 -> 942.3 DPS on a third seed.). The audit session's call: a page should not ship a pick with a confirmed better neighbour; the full search stays for the optimality pass.

## Open questions (verify in the live game)

- A machine-searched Beast-Marks build: check it against the community's Beast-Marks builds at launch.

## Sources

- <https://github.com/wowsims/forever>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
