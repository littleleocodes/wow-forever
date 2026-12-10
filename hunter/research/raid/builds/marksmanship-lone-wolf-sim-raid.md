# Marksmanship — Lone Wolf (the simulator's own build) — 5/41/5

*[Hunter](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 5/41/5 (Beast Mastery / Marksmanship / Survival) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The official wowsims/forever simulator's own Marksmanship build (MM, 5/41/5), played without a pet (Lone Wolf) in the mm-lonewolf-raid entry on the simulator's own turret rotation: 963.6 / 963.6 in a full raid against our Lone Wolf build's 962.8 / 963.3 (2026-11-20, 10,000 fights, seeds 1 / 2): a tie.

## Point allocation

### Beast Mastery (5)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deadly Aspects** | 5/5 | **NEW** | While Aspect of the Hawk is active, Auto Shot has a 10% chance of increasing ranged attack speed by 30% for 12 sec. While Aspect of the Beast is active, all melee auto attacks have a 10% chance of increasing melee attack speed by 30% for 12 sec. |

### Marksmanship (41)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Lethal Attacks** | 5/5 | **NEW** | Increases your critical strike chance with all attacks by 5%. |
| **Improved Stings** | 3/3 | **NEW** | Increases the damage of your Serpent Sting ability by 20%, reduces the cooldown of your Viper Sting ability by 6 sec, and increases the duration of your Scorpid Sting ability by 45 sec. |
| **Efficiency** | 4/5 | changed | Reduces the Mana cost of your Shots, Stings, and melee abilities by 12%. |
| **Careful Aim** | 5/5 | **NEW** | Increases your Attack Power by 100% of your Intellect. |
| **Rapid Killing** | 2/2 | **NEW** | Reduces the cooldown on your Rapid Fire ability by 2 min. In addition, when you kill a non-trivial enemy or it dies while afflicted by your Serpent Sting, you gain Rapid Killing, increasing the damage of your next Shot ability within 20 sec by 20%. |
| **Improved Arcane Shot** | 5/5 | changed | Reduces the cooldown of your Arcane Shot by 1.5 sec. Does not affect the cooldown of abilities which share a cooldown with Arcane Shot. |
| **Lone Wolf** | 1/1 | **NEW** | You deal 15% increased damage with all attacks while you do not have an active pet. |
| **Trueshot Aura** | 1/1 | changed | Increases the Ranged Attack Power of party or raid members within 45 yds by 15. |
| **Mortal Shots** | 5/5 | changed | Increases the critical strike damage bonus on all ranged abilities by 30%. |
| **Rapid Recuperation** | 2/2 | **NEW** | Afflicting a target with Serpent Sting allows 50% of your Mana Regeneration to continue while casting for 15 sec, increased to 100% when Rapid Killing is consumed. |
| **Barrage** | 2/3 | changed | Increases the damage done by your Multi-Shot, Aimed Shot, and Volley abilities by 10%. |
| **Ranged Weapon Specialization** | 5/5 | unchanged | Increases the damage you deal with ranged weapons by 5%. |
| **Sniper Shot** | 1/1 | **NEW** | A long-range shot that deals ranged damage plus 320 and increases the range of your next 3 Shots by 10 yards for 10 sec. |

### Survival (5)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Improved Tracking** | 5/5 | **NEW** | While tracking Beasts, Demons, Dragonkin, Elementals, Giants, Humanoids, or Undead, all damage you deal to the tracked creature type is increased by 5%. |

## Core talents (priority order)

1. **Sniper Shot** — A long-range shot that deals ranged damage plus 160 and increases the range of your next 3 Shots by 10 yards for 10 sec
2. **Ranged Weapon Specialization** — Increases the damage you deal with ranged weapons by 5%
3. **Rapid Recuperation** — Afflicting a target with Serpent Sting allows 50% of your Mana Regeneration to continue while casting for 15 sec, increased to 100% when Rapid Killing is consumed
4. **Barrage** — Increases the damage done by your Multi-Shot, Aimed Shot, and Volley abilities by 15%
5. **Trueshot Aura** — Increases the Ranged Attack Power of party or raid members within 45 yds by 20

## Rank among our builds and the community simulator's

**1 of 9** for `mm-lonewolf-raid` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | **[`marksmanship-lone-wolf-sim-raid`](marksmanship-lone-wolf-sim-raid.md)** | ours: derived (simulator preset) | 5/41/5 | 464 | +0.0% | 988 | -0.6% | 69 s |
| 2 | [`mm-lone-wolf-raid`](mm-lone-wolf-raid.md) | ours: hand draft | 5/41/5 | 460 | -0.9% | 994 | +0.0% | 73 s |
| 3 | [`opt-mm-lonewolf-raid-raid-dps`](opt-mm-lonewolf-raid-raid-dps.md) | ours: optimizer | 7/41/3 | 460 | -1.0% | 934 | -6.1% | 59 s |
| 4 | *SV Weave* | community simulator | - | 405 | -12.7% | 818 | -17.7% | 58 s |
| 5 | *SV* | community simulator | - | 405 | -12.8% | 841 | -15.4% | 63 s |
| 6 | *MM* | community simulator | - | 405 | -12.9% | 988 | -0.6% | 65 s |
| 7 | [`marksmanship-ml-raid`](marksmanship-ml-raid.md) | ours: derived (ML search) | 7/39/5 | 395 | -14.9% | 825 | -17.0% | 76 s |
| 8 | *BM* | community simulator | - | 340 | -26.9% | 657 | -33.9% | 58 s |
| 9 | *SV Melee* | community simulator | - | 311 | -33.1% | 609 | -38.7% | 65 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/turret.apl.json`), untuned. The rotation search of 2026-09-27 to 2026-10-07 (9 changes, `mm-lonewolf-raid-rotation-search.json`) tuned an earlier base that this entry no longer plays.
- **A fully buffed raid:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/turret.apl.json`), untuned. The rotation search of 2026-09-27 to 2026-11-10 (14 changes, `mm-lonewolf-raid-rotation-search.json`) tuned an earlier base that this entry no longer plays.

Before the pull: at -24s: cast Track Beasts; at -24s: cast Track Demons; at -24s: cast Track Dragonkin; at -24s: cast Track Elementals; at -24s: cast Track Giants; at -24s: cast Track Humanoids; at -24s: cast Track Undead; at -22s: cast Hunter's Mark; at -20s: cast Aspect of the Hawk; at -19s: move to “Pull range” yd; if “Use Sniper Shot”: cast Sniper Shot.

| # | Priority (the first line whose condition holds is cast) | [`marksmanship-lone-wolf-sim-raid`](marksmanship-lone-wolf-sim-raid.md) casts/min |
|---|---|---|
| 1 | if time into the fight ≥ 5s: use every other cooldown when ready | as ready |
| 2 | if not Hunter's Mark is on the target: cast Hunter's Mark | 0.7 |
| 3 | if number of targets ≥ 4: channel Volley | as ready |
| 4 | if not Serpent Sting is on the target: cast Serpent Sting | 2.6 |
| 5 | keep Serpent Sting on up to 3 targets (refresh under 0ms) | 2.6 |
| 6 | if “Use Arcane Shot” and not “Use Summon Hawk”: cast Arcane Shot | 9.1 |
| 7 | if “Use Aimed Shot”: cast Aimed Shot | 4.0 |
| 8 | if “Use Sniper Shot”: cast Sniper Shot | 2.3 |
| 9 | if unitDistance ≠ “Shoot spot” and not (Arcane Shot is in range and (“Windup close” or “Just shot”)): move to “Shoot spot” yd | as ready |
| 10 | if unitDistance ≠ “Shoot spot”: wait inputDelay | as ready |

Lines of the simulator's rotation these builds never cast: cast Multi-Shot (its condition never held in these fights); reset sequence 'HHA', sequence 'HHA': cast Summon Hawk; cast Summon Hawk; cast Arcane Shot, cast Summon Hawk, cast Multi-Shot (a switch this rotation keeps off).

Damage by ability:

| Ability | [`marksmanship-lone-wolf-sim-raid`](marksmanship-lone-wolf-sim-raid.md) |
|---|---|
| Auto Shot | 45% |
| Arcane Shot | 18% |
| Serpent Sting | 15% |
| Aimed Shot | 12% |
| Sniper Shot | 8% |
| Demonic Rune | 2% |

## Notes

- The simulator's own build, credited (Simulator build first, 2026-11-20): the page starts from it; ours replaces it only when 0.5% ahead on two seeds and passing the spec's rules.
- Simulator numbers are the community's model of the game, not in-game measurements.

## Sources

- <https://github.com/wowsims/forever/blob/2e6e77d844dc4d6790f984b9a1817fc583f7ca2e/ui/specs/hunter/dps/builds/mm.siml>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
