# Beast-Survival — Raid (open talent search) — 16/11/24

*[Hunter](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 16/11/24 (Beast Mastery / Marksmanship / Survival) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The Beast-Survival (a Beast Mastery/Survival hybrid) raid build: the best Summon Hawk + Expose Prey family of the melee-dps open search (raidsim/family_search.py: every pair of keystones of two trees polished by a short hill climb), kept by the raid keep rule of 2026-11-19. Under the simulator's own melee rotation (since 2026-11-20) it does 863.6 DPS in a full raid, 3.3% above melee-survival-raid (835.9) in the same entry; the Survival page's pick, survival-raptor-raid with a Raptor out, does 914.9 in its own entry.

## Point allocation

### Beast Mastery (16)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deadly Aspects** | 5/5 | **NEW** | While Aspect of the Hawk is active, Auto Shot has a 10% chance of increasing ranged attack speed by 30% for 12 sec. While Aspect of the Beast is active, all melee auto attacks have a 10% chance of increasing melee attack speed by 30% for 12 sec. |
| **Endurance Training** | 5/5 | changed | Increases the Health and Armor of your pets by 15%. |
| **Unleashed Fury** | 5/5 | changed | Increases the damage done by your pets and hawks by 15%. |
| **Summon Hawk** | 1/1 | **NEW** | Command a hawk to dive-bomb your targeted enemy, dealing 24 plus 4% of your Ranged Attack Power Physical damage and continuing its assault for 18 sec. Only 2 hawks can be active at once. Summon Hawk shares its cooldown with Arcane Shot. |

### Marksmanship (11)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Lethal Attacks** | 5/5 | **NEW** | Increases your critical strike chance with all attacks by 5%. |
| **Careful Aim** | 5/5 | **NEW** | Increases your Attack Power by 100% of your Intellect. |
| **Lone Wolf** | 1/1 | **NEW** | You deal 15% increased damage with all attacks while you do not have an active pet. |

### Survival (24)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Improved Tracking** | 5/5 | **NEW** | While tracking Beasts, Demons, Dragonkin, Elementals, Giants, Humanoids, or Undead, all damage you deal to the tracked creature type is increased by 5%. |
| **Savage Strikes** | 2/2 | changed | Increases the critical strike chance of all your melee abilities by 4%. |
| **Survivalist** | 3/5 | changed | Increases your total Health by 6%. |
| **Clever Traps** | 2/2 | unchanged | Increases the duration of Freezing and Frost trap effects by 30% and the damage of Immolation and Explosive trap effects by 30%. |
| **Surefooted** | 3/3 | changed | Increases your hit chance by 3% and reduces the duration of movement impairing effects on you by 30%. |
| **Predator's Edge** | 5/5 | **NEW** | Increases your melee ability critical strike damage by 30% and your Off Hand weapon damage by 50%. |
| **Expose Prey** | 2/2 | **NEW** | Grants your melee and ranged attacks against enemies afflicted by Hunter's Mark a 10% chance to allow an activation of Mongoose Bite. Lasts 10 sec. |
| **Survivalist's Discipline** | 1/2 | **NEW** | Reduces the cooldown of your Trap and Deterrence abilities by 20%. |
| **Strider Kick** | 1/1 | **NEW** | A powerful kick that deals 100% melee weapon damage and increases movement speed by 30% for 3 sec. Strider Kick shares its cooldown with Aimed Shot and Multi-Shot. |

## Rank among our builds and the community simulator's

**5 of 6** for `melee-dps` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`survival-raid`](survival-raid.md) | ours: derived (simulator search) | 5/16/30 | 385 | +0.0% | 812 | -6.5% | 13 s |
| 2 | [`melee-survival-raid`](melee-survival-raid.md) | ours: hand draft | 5/11/35 | 381 | -1.2% | 850 | -2.1% | 35 s |
| 3 | [`opt-melee-dps-raid-dps`](opt-melee-dps-raid-dps.md) | ours: optimizer | 5/15/31 | 365 | -5.2% | 800 | -7.8% | 10 s |
| 4 | [`survival-ml-parse`](survival-ml-parse.md) | ours: derived (ML search) | 5/14/32 | 291 | -24.4% | 805 | -7.2% | 99 s |
| 5 | **[`beast-survival-open-raid`](beast-survival-open-raid.md)** | ours: derived (open search) | 16/11/24 | 283 | -26.5% | 868 | +0.0% | 113 s |
| 6 | *SV Melee* | community simulator | - | 251 | -35.0% | 740 | -14.7% | 115 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/melee.apl.json`), untuned. The rotation search of 2026-09-29 to 2026-10-05 (9 changes, `melee-dps-rotation-search.json`) tuned an earlier base that this entry no longer plays.
- **A fully buffed raid:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/melee.apl.json`), untuned. The rotation search of 2026-09-29 to 2026-11-10 (7 changes, `melee-dps-rotation-search.json`) tuned an earlier base that this entry no longer plays.

Before the pull: at -24s: cast Track Beasts; at -24s: cast Track Demons; at -24s: cast Track Dragonkin; at -24s: cast Track Elementals; at -24s: cast Track Giants; at -24s: cast Track Humanoids; at -24s: cast Track Undead; at -22s: cast Hunter's Mark; at -20s: cast Aspect of the Beast; at -19s: move to “Pull range” yd.

| # | Priority (the first line whose condition holds is cast) | [`beast-survival-open-raid`](beast-survival-open-raid.md) casts/min |
|---|---|---|
| 1 | if time into the fight ≥ 5s: use every other cooldown when ready | as ready |
| 2 | if number of targets ≥ 5: channel Volley | as ready |
| 3 | cast Raptor Strike | 3.1 |
| 4 | if not Hunter's Mark is on the target: cast Hunter's Mark | 0.7 |
| 5 | if Strider Kick is up and not Serpent Sting is on the target and mana % > 30%: move to “Shoot spot” yd | as ready |
| 6 | if unitDistance > “Melee range” and not Serpent Sting is on the target: cast Serpent Sting | 1.1 |
| 7 | if unitDistance > “Melee range” and mana % > 50%: keep Serpent Sting on up to 3 targets (refresh under 0ms) | 1.1 |
| 8 | if unitDistance > “Melee range”: cast Arcane Shot | 0.4 |
| 9 | if unitDistance > “Melee range”: cast Multi-Shot | 0.3 |
| 10 | if unitDistance > “Melee range” and not (Arcane Shot is in range and (“Windup close” or “Just shot”)): move to “Melee range” yd | as ready |
| 11 | if unitDistance > “Melee range”: wait inputDelay | as ready |
| 12 | cast Immolation Trap | 1.0 |
| 13 | cast Mongoose Bite | 4.5 |
| 14 | cast Strider Kick | 2.3 |
| 15 | if “Use Summon Hawk”: cast Summon Hawk | 2.6 |
| 16 | cast Wing Clip | 5.7 |

Lines of the simulator's rotation these builds never cast: cast Explosive Trap (its condition never held in these fights).

Damage by ability:

| Ability | [`beast-survival-open-raid`](beast-survival-open-raid.md) |
|---|---|
| Auto Attack | 53% |
| Mongoose Bite | 8% |
| Serpent Sting | 8% |
| Immolation Trap | 8% |
| Raptor Strike | 5% |
| Pet: Auto Attack | 5% |
| Strider Kick | 3% |
| Auto Shot | 3% |
| Summon Hawk | 2% |
| Wing Clip | 1% |

## Notes

- Kept from the hybrid check (2026-11-18, `_reference/hybrid-check.md`): an open search writes one build per raid entry, filed under its winner's spec, and the melee-dps entry's winner was another spec's, so Beast-Survival had no raid build. This family passed the raid signature check (core share 64%).
- Simulator numbers are the community's model of the beta (wowsims/forever 2e6e77d (client 70938) with this project's patches), not in-game measurements.
- 2026-11-19 filler audit (raidsim/filler_audit.py, user question on zero-value fillers): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Improved Revive Pet -> Endurance Training (survival); Improved Wing Clip -> Deflection (survival); Improved Wing Clip -> Deflection (survival). Net +0.00% on a third seed.
- 2026-11-20: filler points moved (1 point from Expose Prey to Hawk Eye; 3 points from Deflection to Survivalist): the same DPS bit for bit in a full raid and on the training dummy. The new talents follow the utility order (interrupt protection, threat, mana, range, survival; dodge, parry and block count for nothing in a damage dealer's raid), which the simulator cannot measure (deep-runs/credited_fillers_1120.py; the user's rule of 2026-11-08 that a page pick holds no talent that does nothing).
- 2026-11-20: the filler pass's Expose Prey 1 -> Hawk Eye 1 is undone: Expose Prey had measured exactly 0 only because the converted official melee rotation never cast Hunter's Mark (the cast was mapped to rank 3, which no hunter spell answers to; deep-runs/mark_cast_fix_1120.py), and with the mark up it opens Mongoose Bite (about +4% in the audit session's runs). The Deflection 3 -> Survivalist 3 moves stay.
- 2026-11-20: the short check's confirmed move applied ahead of the full search (raidsim/talent_opt.py --setting raid --rounds 2 from this build in melee-dps, full raid, seeds 1 / 2): Survivalist's Discipline -> Expose Prey (+0.51% / +0.77%); +0.81% in all (857.4 -> 864.3 DPS on a third seed.). The audit session's call: a page should not ship a pick with a confirmed better neighbour; the full search stays for the optimality pass.

## Open questions (verify in the live game)

- An open-search Beast-Survival build: check it against the community's Beast-Survival builds at launch.

## Sources

- <https://talentsforever.com/hunter/60/54001005001-005005001-5102022300500121-12>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
