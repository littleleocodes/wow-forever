# Marksmanship — Lone Wolf (simulator winner adopted 2026-09-26) — 5/41/5

*[Hunter](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 5/41/5 (Beast Mastery / Marksmanship / Survival) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

Allocation adopted on 2026-09-26 from `opt-mm-lonewolf-raid-raid-dps`, the best build in the community simulator (+13.8% DPS vs the previous draft with the simulator's gear, rotation and buffs; the previous draft is kept under raid/raidsim/candidates/). Core talents are ranked by the simulator's removal cost. Previous summary: Lone Wolf (+20% damage with no pet) plus the full Marksmanship core, with Survival for Improved Tracking (+5% vs. the tracked creature type), Surefooted (+3% hit) and Deterrence. The petless alternative to the BM/MM build; no Classic baseline.

## Point allocation

### Beast Mastery (5)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deadly Aspects** | 5/5 | **NEW** | While Aspect of the Hawk is active, Auto Shot has a 10% chance of increasing ranged attack speed by 30% for 12 sec. While Aspect of the Beast is active, all melee auto attacks have a 10% chance of increasing melee attack speed by 30% for 12 sec. |

### Marksmanship (41)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Lethal Attacks** | 5/5 | **NEW** | Increases your critical strike chance with all attacks by 5%. |
| **Careful Aim** | 5/5 | **NEW** | Increases your Attack Power by 100% of your Intellect. |
| **Improved Stings** | 3/3 | **NEW** | Increases the damage of your Serpent Sting ability by 20%, reduces the cooldown of your Viper Sting ability by 6 sec, and increases the duration of your Scorpid Sting ability by 45 sec. |
| **Efficiency** | 3/5 | changed | Reduces the Mana cost of your Shots, Stings, and melee abilities by 9%. |
| **Lone Wolf** | 1/1 | **NEW** | You deal 15% increased damage with all attacks while you do not have an active pet. |
| **Rapid Killing** | 2/2 | **NEW** | Reduces the cooldown on your Rapid Fire ability by 2 min. In addition, when you kill a non-trivial enemy or it dies while afflicted by your Serpent Sting, you gain Rapid Killing, increasing the damage of your next Shot ability within 20 sec by 20%. |
| **Trueshot Aura** | 1/1 | changed | Increases the Ranged Attack Power of party or raid members within 45 yds by 15. |
| **Mortal Shots** | 5/5 | changed | Increases the critical strike damage bonus on all ranged abilities by 30%. |
| **Barrage** | 3/3 | changed | Increases the damage done by your Multi-Shot, Aimed Shot, and Volley abilities by 15%. |
| **Rapid Recuperation** | 2/2 | **NEW** | Afflicting a target with Serpent Sting allows 50% of your Mana Regeneration to continue while casting for 15 sec, increased to 100% when Rapid Killing is consumed. |
| **Ranged Weapon Specialization** | 5/5 | unchanged | Increases the damage you deal with ranged weapons by 5%. |
| **Sniper Shot** | 1/1 | **NEW** | A long-range shot that deals ranged damage plus 320 and increases the range of your next 3 Shots by 10 yards for 10 sec. |
| **Improved Arcane Shot** | 5/5 | changed | Reduces the cooldown of your Arcane Shot by 1.5 sec. Does not affect the cooldown of abilities which share a cooldown with Arcane Shot. |

### Survival (5)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Improved Tracking** | 5/5 | **NEW** | While tracking Beasts, Demons, Dragonkin, Elementals, Giants, Humanoids, or Undead, all damage you deal to the tracked creature type is increased by 5%. |

## Core talents (priority order)

1. **Lone Wolf** — +20% damage with all attacks while no pet is active. Raid sim (2026-09-26): removing it costs +20% DPS.
2. **Deadly Aspects** — Raid sim (2026-09-26): removing it costs +11% DPS.
3. **Sniper Shot** — Capstone snipe. Raid sim (2026-09-26): removing it costs +8% DPS.
4. **Careful Aim** — AP from Intellect. Raid sim (2026-09-26): removing it costs +6% DPS.
5. **Mortal Shots** — Ranged crit damage. Raid sim (2026-09-26): removing it costs +6% DPS.
6. **Lethal Attacks** — Crit. Raid sim (2026-09-26): removing it costs +5% DPS.
7. **Ranged Weapon Specialization** — Ranged damage. Raid sim (2026-09-26): removing it costs +4% DPS.
8. **Improved Stings** — Raid sim (2026-09-26): removing it costs +3% DPS.
9. **Improved Tracking** — +5% damage against every raid creature type but Mechanical (beta tooltip; the simulator reads +4.9% in a full raid since the bench's target got a creature type, 2026-10-06).

## Flex points

| Pts | Default | Alternatives | Why |
|---|---|---|---|
| 2 | Rapid Killing | any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |

## Rank among our builds and the community simulator's

**2 of 9** for `mm-lonewolf-raid` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`marksmanship-lone-wolf-sim-raid`](marksmanship-lone-wolf-sim-raid.md) | ours: derived (simulator preset) | 5/41/5 | 464 | +0.0% | 988 | -0.6% | 69 s |
| 2 | **[`mm-lone-wolf-raid`](mm-lone-wolf-raid.md)** | ours: hand draft | 5/41/5 | 460 | -0.9% | 994 | +0.0% | 73 s |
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

| # | Priority (the first line whose condition holds is cast) | [`mm-lone-wolf-raid`](mm-lone-wolf-raid.md) casts/min |
|---|---|---|
| 1 | if time into the fight ≥ 5s: use every other cooldown when ready | as ready |
| 2 | if not Hunter's Mark is on the target: cast Hunter's Mark | 0.7 |
| 3 | if number of targets ≥ 4: channel Volley | as ready |
| 4 | if not Serpent Sting is on the target: cast Serpent Sting | 2.6 |
| 5 | keep Serpent Sting on up to 3 targets (refresh under 0ms) | 2.6 |
| 6 | if “Use Arcane Shot” and not “Use Summon Hawk”: cast Arcane Shot | 8.9 |
| 7 | if “Use Aimed Shot”: cast Aimed Shot | 3.9 |
| 8 | if “Use Sniper Shot”: cast Sniper Shot | 2.2 |
| 9 | if unitDistance ≠ “Shoot spot” and not (Arcane Shot is in range and (“Windup close” or “Just shot”)): move to “Shoot spot” yd | as ready |
| 10 | if unitDistance ≠ “Shoot spot”: wait inputDelay | as ready |

Lines of the simulator's rotation these builds never cast: cast Multi-Shot (its condition never held in these fights); reset sequence 'HHA', sequence 'HHA': cast Summon Hawk; cast Summon Hawk; cast Arcane Shot, cast Summon Hawk, cast Multi-Shot (a switch this rotation keeps off).

Damage by ability:

| Ability | [`mm-lone-wolf-raid`](mm-lone-wolf-raid.md) |
|---|---|
| Auto Shot | 45% |
| Arcane Shot | 18% |
| Serpent Sting | 15% |
| Aimed Shot | 12% |
| Sniper Shot | 8% |
| Demonic Rune | 2% |

## Notes

- 2026-11-21: flex entries removed for Efficiency (3), Trueshot Aura (1), Rapid Recuperation (2), Improved Tracking (5): they said the points measured +0.0% and were free to move, but the raid play check of 2026-11-20 measures these talents as live (their removal changes the full-raid DPS); a point is free only when its removal leaves the DPS the same.
- 2026-11-21: the flex entry "Improved Arcane Shot, 3 points, +0.0% (noise)" is gone: the build holds 5 points and the simulator's own rotation (since 2026-11-20) casts Arcane Shot 37 times a fight; the raid play check's only zero talent here is Rapid Killing 2.
- Adopted from the community simulator on 2026-09-26: opt-mm-lonewolf-raid-raid-dps beat the previous draft by +13.8% DPS; the rationale below predates the adoption where it names talents no longer taken.
- No pet means no Focused Fire, no pet damage, but also no pet management, no Growl pulls and no dead-pet downtime.
- 2026-09-27 scenario audit: Improved Revive Pet 2 -> Efficiency 2. Improved Revive Pet speeds up reviving a pet this build never has out (Lone Wolf). Efficiency's cheaper shots and stings are mana over a long fight (scorer +0.4 points; the simulator's 120 s fight shows no mana shortage).
- Summon Hawk (new-builds survey, 2026-09-28): this draft does not take Summon Hawk, and the Marksmanship rotation never casts it. In the simulator one point in it, under a rotation that casts it on cooldown, is worth +47% to bm-mm-raid on the training dummy: see mm-hawk-raid, whose lead rests on the simulator's guess at the hawks' follow-up attacks.
- 2026-09-29 filler audit, undone 2026-10-06: it had moved Improved Tracking 5 -> Endurance Training because the simulator measured Improved Tracking at 0, but that was the bench's blind spot: its target had no creature type, and Improved Tracking is +5% damage against every raid creature type but Mechanical (the bench's target is an Elemental since 2026-10-06; it reads +4.9% in a full raid now). The 5 points are back in Improved Tracking. Its other move, Sniper Shot 1 -> Improved Aspect of the Monkey (the rotation never cast Sniper Shot), stands.
- 2026-10-06 filler audit (raidsim/filler_audit.py, user question on zero-value fillers): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Rapid Recuperation -> Sniper Shot (+6.2% DPS); Hawk Eye -> Improved Arcane Shot (+0.5% DPS); Efficiency -> Improved Arcane Shot (+1.1% DPS); Hawk Eye -> Improved Arcane Shot (+1.3% DPS); Hawk Eye -> Improved Arcane Shot (+1.3% DPS); Improved Aspect of the Monkey -> Improved Arcane Shot (+1.0% DPS). Net +11.88% on a third seed.
- 2026-10-15: the 70291 machine-learning search (ElliotWood/Forever 2ce8265 with this project's patches, ml_pipeline.py --fresh) confirms this build for Marksmanship: its full-raid winner is +0.31% against it, under the 0.5% bar for a new build.
- 2026-11-20: the short check's confirmed move applied ahead of the full search (raidsim/talent_opt.py --setting raid --rounds 2 from this build in mm-lonewolf-raid, full raid, seeds 1 / 2): Efficiency -> Rapid Recuperation (+0.80% / +0.67%); +0.74% in all (988.4 -> 995.6 DPS on a third seed.). The audit session's call: a page should not ship a pick with a confirmed better neighbour; the full search stays for the optimality pass.

## Open questions (verify in the live game)

- Lone Wolf +20% vs. a Ferocity/Unleashed Fury pet: needs a sim or parse comparison at 60.

## Sources

- <https://warcraftforever.games/talents/hunter>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
