# Survival — Full raid (parse) (machine-learning search) — 5/14/32

*[Hunter](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 5/14/32 (Beast Mastery / Marksmanship / Survival) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The Survival build the machine-learning talent search found in a full raid (every raid buff and debuff) on 2026-10-02 in the community simulator, in the spec's phase-1 BiS gear and the rotation of the entry melee-dps (raidsim/ml_talents.py: a random forest trained on simulated builds guides a genetic search over every legal build of the spec; the finalists are raced on fresh seeds and the winner is checked against all its one-move and prerequisite-chain neighbours).

## Point allocation

### Beast Mastery (5)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deadly Aspects** | 5/5 | **NEW** | While Aspect of the Hawk is active, Auto Shot has a 10% chance of increasing ranged attack speed by 30% for 12 sec. While Aspect of the Beast is active, all melee auto attacks have a 10% chance of increasing melee attack speed by 30% for 12 sec. |

### Marksmanship (14)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Lethal Attacks** | 5/5 | **NEW** | Increases your critical strike chance with all attacks by 5%. |
| **Careful Aim** | 5/5 | **NEW** | Increases your Attack Power by 100% of your Intellect. |
| **Lone Wolf** | 1/1 | **NEW** | You deal 15% increased damage with all attacks while you do not have an active pet. |
| **Efficiency** | 3/5 | changed | Reduces the Mana cost of your Shots, Stings, and melee abilities by 9%. |

### Survival (32)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deflection** | 5/5 | unchanged | Increases your Parry chance by 5%. |
| **Savage Strikes** | 2/2 | changed | Increases the critical strike chance of all your melee abilities by 4%. |
| **Survivalist** | 3/5 | changed | Increases your total Health by 6%. |
| **Clever Traps** | 2/2 | unchanged | Increases the duration of Freezing and Frost trap effects by 30% and the damage of Immolation and Explosive trap effects by 30%. |
| **Surefooted** | 3/3 | changed | Increases your hit chance by 3% and reduces the duration of movement impairing effects on you by 30%. |
| **Survival Tactics** | 1/2 | **NEW** | Increases your chance to hit with your Trap and Feign Death abilities by 5%. |
| **Predator's Edge** | 5/5 | **NEW** | Increases your melee ability critical strike damage by 30% and your Off Hand weapon damage by 50%. |
| **Expose Prey** | 2/2 | **NEW** | Grants your melee and ranged attacks against enemies afflicted by Hunter's Mark a 10% chance to allow an activation of Mongoose Bite. Lasts 10 sec. |
| **Survivalist's Discipline** | 2/2 | **NEW** | Reduces the cooldown of your Trap and Deterrence abilities by 40%. |
| **Strider Kick** | 1/1 | **NEW** | A powerful kick that deals 100% melee weapon damage and increases movement speed by 30% for 3 sec. Strider Kick shares its cooldown with Aimed Shot and Multi-Shot. |
| **Lightning Reflexes** | 5/5 | changed | Increases your Agility by 15%. |
| **Lacerating Strikes** | 1/1 | **NEW** | Your Mongoose Bite also causes the target to Bleed for damage equal to 40% of the damage done by Mongoose Bite over 21 sec |

## Rank among our builds and the community simulator's

**4 of 6** for `melee-dps` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`survival-raid`](survival-raid.md) | ours: derived (simulator search) | 5/16/30 | 385 | +0.0% | 812 | -6.5% | 13 s |
| 2 | [`melee-survival-raid`](melee-survival-raid.md) | ours: hand draft | 5/11/35 | 381 | -1.2% | 850 | -2.1% | 35 s |
| 3 | [`opt-melee-dps-raid-dps`](opt-melee-dps-raid-dps.md) | ours: optimizer | 5/15/31 | 365 | -5.2% | 800 | -7.8% | 10 s |
| 4 | **[`survival-ml-parse`](survival-ml-parse.md)** | ours: derived (ML search) | 5/14/32 | 291 | -24.4% | 805 | -7.2% | 99 s |
| 5 | [`beast-survival-open-raid`](beast-survival-open-raid.md) | ours: derived (open search) | 16/11/24 | 283 | -26.5% | 868 | +0.0% | 113 s |
| 6 | *SV Melee* | community simulator | - | 251 | -35.0% | 740 | -14.7% | 115 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/melee.apl.json`), untuned. The rotation search of 2026-09-29 to 2026-10-05 (9 changes, `melee-dps-rotation-search.json`) tuned an earlier base that this entry no longer plays.
- **A fully buffed raid:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/melee.apl.json`), untuned. The rotation search of 2026-09-29 to 2026-11-10 (7 changes, `melee-dps-rotation-search.json`) tuned an earlier base that this entry no longer plays.

Before the pull: at -24s: cast Track Beasts; at -24s: cast Track Demons; at -24s: cast Track Dragonkin; at -24s: cast Track Elementals; at -24s: cast Track Giants; at -24s: cast Track Humanoids; at -24s: cast Track Undead; at -22s: cast Hunter's Mark; at -20s: cast Aspect of the Beast; at -19s: move to “Pull range” yd.

| # | Priority (the first line whose condition holds is cast) | [`survival-ml-parse`](survival-ml-parse.md) casts/min |
|---|---|---|
| 1 | if time into the fight ≥ 5s: use every other cooldown when ready | as ready |
| 2 | if number of targets ≥ 5: channel Volley | as ready |
| 3 | cast Raptor Strike | 3.7 |
| 4 | if not Hunter's Mark is on the target: cast Hunter's Mark | 0.7 |
| 5 | if Strider Kick is up and not Serpent Sting is on the target and mana % > 30%: move to “Shoot spot” yd | as ready |
| 6 | if unitDistance > “Melee range” and not Serpent Sting is on the target: cast Serpent Sting | 1.3 |
| 7 | if unitDistance > “Melee range” and mana % > 50%: keep Serpent Sting on up to 3 targets (refresh under 0ms) | 1.3 |
| 8 | if unitDistance > “Melee range”: cast Arcane Shot | 0.3 |
| 9 | if unitDistance > “Melee range”: cast Multi-Shot | 0.3 |
| 10 | if unitDistance > “Melee range” and not (Arcane Shot is in range and (“Windup close” or “Just shot”)): move to “Melee range” yd | as ready |
| 11 | if unitDistance > “Melee range”: wait inputDelay | as ready |
| 12 | cast Immolation Trap | 1.6 |
| 13 | cast Mongoose Bite | 4.7 |
| 14 | cast Strider Kick | 2.7 |
| 15 | cast Wing Clip | 9.6 |

Lines of the simulator's rotation these builds never cast: cast Explosive Trap (its condition never held in these fights); cast Summon Hawk (needs the Summon Hawk talent).

Damage by ability:

| Ability | [`survival-ml-parse`](survival-ml-parse.md) |
|---|---|
| Auto Attack | 50% |
| Immolation Trap | 12% |
| Serpent Sting | 9% |
| Mongoose Bite | 8% |
| Raptor Strike | 6% |
| Strider Kick | 4% |
| Auto Shot | 4% |
| Wing Clip | 2% |
| Lacerating Strikes | 2% |
| Arcane Shot | 1% |

## Notes

- In a full raid it does +2.3% over the training-dummy winner (990.2 vs 967.7 DPS, 100,000 fights, one seed, BiS gear).
- Search result: 5/11/35 at 990.3 ± 0.15 DPS over 100,000 fights; runner-up 5/11/35 (+0.00%; the winner takes Counterattack 1, Deflection 5, Deterrence 1, Survivalist 3; the runner-up Entrapment 5, Improved Tracking 5); 1,559 builds simulated; certificate: the neighbours ahead on the short run (of 340) did not hold on the longer one.
- Simulator numbers are the community's model of the beta (ElliotWood/Forever 40be98e with this project's patches), not in-game measurements; the talents are the simulator's answer for this gear and rotation.
- 2026-10-02 filler audit (raidsim/filler_audit.py, user question on zero-value fillers; 2026-10-02 user report on talents whose ability the rotation never casts: Counterattack, Deterrence was never cast here): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Counterattack -> Efficiency (mana); Deterrence -> Efficiency (mana); Survival Tactics -> Efficiency (mana). Net -0.00% on a third seed.

## Open questions (verify in the live game)

- A machine-searched Survival build: check it against the community's Survival builds at launch.

## Sources

- <https://github.com/ElliotWood/Forever>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
