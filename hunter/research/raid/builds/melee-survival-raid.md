# Melee Survival — Lone Wolf (dual wield, raid) — 5/11/35

*[Hunter](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 5/11/35 (Beast Mastery / Marksmanship / Survival) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

Forever's melee hunter for raids, built around traps: Survival's melee package (Predator's Edge with dual wield, Savage Strikes, Expose Prey, Lacerating Strikes, Strider Kick, Lightning Reflexes, Improved Tracking, Surefooted, Resourcefulness) plus the trap talents (Survivalist's Discipline, Clever Traps, Survival Tactics) for an Immolation Trap every 18 s under the boss, with Marksmanship's Lethal Attacks, Careful Aim and Lone Wolf, and Deadly Aspects for the Aspect of the Beast haste proc. The most popular hunter build on talentsforever.com (2026-09-28); the simulator's talent search from our previous draft found the same trap talents and nothing better.

## Point allocation

### Beast Mastery (5)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Deadly Aspects** | 5/5 | **NEW** | While Aspect of the Hawk is active, Auto Shot has a 10% chance of increasing ranged attack speed by 30% for 12 sec. While Aspect of the Beast is active, all melee auto attacks have a 10% chance of increasing melee attack speed by 30% for 12 sec. |

### Marksmanship (11)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Lethal Attacks** | 5/5 | **NEW** | Increases your critical strike chance with all attacks by 5%. |
| **Careful Aim** | 5/5 | **NEW** | Increases your Attack Power by 100% of your Intellect. |
| **Lone Wolf** | 1/1 | **NEW** | You deal 15% increased damage with all attacks while you do not have an active pet. |

### Survival (35)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Improved Tracking** | 5/5 | **NEW** | While tracking Beasts, Demons, Dragonkin, Elementals, Giants, Humanoids, or Undead, all damage you deal to the tracked creature type is increased by 5%. |
| **Savage Strikes** | 2/2 | changed | Increases the critical strike chance of all your melee abilities by 4%. |
| **Survivalist** | 3/5 | changed | Increases your total Health by 6%. |
| **Clever Traps** | 2/2 | unchanged | Increases the duration of Freezing and Frost trap effects by 30% and the damage of Immolation and Explosive trap effects by 30%. |
| **Surefooted** | 3/3 | changed | Increases your hit chance by 3% and reduces the duration of movement impairing effects on you by 30%. |
| **Survival Tactics** | 2/2 | **NEW** | Increases your chance to hit with your Trap and Feign Death abilities by 10%. |
| **Predator's Edge** | 5/5 | **NEW** | Increases your melee ability critical strike damage by 30% and your Off Hand weapon damage by 50%. |
| **Resourcefulness** | 2/2 | **NEW** | Reduces the Mana cost of your Trap and melee abilities by 60%, and grants your melee and ranged ability Critical Strikes a 100% chance to allow 50% of your Mana Regeneration to continue while casting for 30 sec. |
| **Expose Prey** | 2/2 | **NEW** | Grants your melee and ranged attacks against enemies afflicted by Hunter's Mark a 10% chance to allow an activation of Mongoose Bite. Lasts 10 sec. |
| **Survivalist's Discipline** | 2/2 | **NEW** | Reduces the cooldown of your Trap and Deterrence abilities by 40%. |
| **Strider Kick** | 1/1 | **NEW** | A powerful kick that deals 100% melee weapon damage and increases movement speed by 30% for 3 sec. Strider Kick shares its cooldown with Aimed Shot and Multi-Shot. |
| **Lightning Reflexes** | 5/5 | changed | Increases your Agility by 15%. |
| **Lacerating Strikes** | 1/1 | **NEW** | Your Mongoose Bite also causes the target to Bleed for damage equal to 40% of the damage done by Mongoose Bite over 21 sec |

## Core talents (priority order)

1. **Predator's Edge** — +30% melee critical damage and +50% off-hand weapon damage: the reason to dual-wield; the biggest single multiplier of the build.
2. **Lone Wolf** — +20% on every attack with no pet; a melee hunter fights beside the mob anyway, so the pet's threat matters less than the damage.
3. **Expose Prey** — Attacks against a marked target activate Mongoose Bite (10% chance at 2/2): Mongoose Bite every few seconds instead of only after a dodge, and Lacerating Strikes needs it.
4. **Survivalist's Discipline** — -40% trap cooldown: Immolation Trap every 18 s instead of 30 s. The largest single move of the talent search (+4.3% on the dummy).
5. **Clever Traps** — +30% Immolation and Explosive Trap damage (+3.1% on the dummy in the talent search).
6. **Survival Tactics** — +10% chance to hit with traps: a trap that misses a level-63 boss is 18 s of nothing (+1.1% on the dummy).
7. **Lacerating Strikes** — Every Mongoose Bite also bleeds for 40% of its damage over 21 s: the 31-point capstone of the melee tree.
8. **Lethal Attacks** — +5% critical strike chance with all attacks, doubled in value by Predator's Edge's crit damage.
9. **Savage Strikes** — +4% crit on Raptor Strike, Mongoose Bite, Counterattack and Strider Kick.
10. **Deadly Aspects** — Under Aspect of the Beast every melee swing has a 10% chance of +30% attack speed for 12 s.
11. **Strider Kick** — 100% weapon damage every 8 s for a trivial mana cost, plus a sprint.
12. **Improved Tracking** — +5% damage against the tracked creature type: every raid boss is a beast, demon, dragon, elemental, giant, humanoid or undead.
13. **Lightning Reflexes** — +15% Agility: attack power and crit.
14. **Resourcefulness** — -60% mana on traps and melee abilities and regen on crits: the build never runs out of mana, which is why Efficiency measures zero.
15. **Careful Aim** — Attack power from Intellect.

## Flex points

| Pts | Default | Alternatives | Why |
|---|---|---|---|
| 3 | Survivalist | Deflection, Efficiency | Survival points on the way to the deeper talents: +6% health. Efficiency measures zero here (Resourcefulness already covers the mana), Deflection needs the boss to attack you. |
| 3 | Surefooted | Survivalist | +3% hit against a level-63 boss. |

## Rank among our builds and the community simulator's

**2 of 6** for `melee-dps` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`survival-raid`](survival-raid.md) | ours: derived (simulator search) | 5/16/30 | 385 | +0.0% | 812 | -6.5% | 13 s |
| 2 | **[`melee-survival-raid`](melee-survival-raid.md)** | ours: hand draft | 5/11/35 | 381 | -1.2% | 850 | -2.1% | 35 s |
| 3 | [`opt-melee-dps-raid-dps`](opt-melee-dps-raid-dps.md) | ours: optimizer | 5/15/31 | 365 | -5.2% | 800 | -7.8% | 10 s |
| 4 | [`survival-ml-parse`](survival-ml-parse.md) | ours: derived (ML search) | 5/14/32 | 291 | -24.4% | 805 | -7.2% | 99 s |
| 5 | [`beast-survival-open-raid`](beast-survival-open-raid.md) | ours: derived (open search) | 16/11/24 | 283 | -26.5% | 868 | +0.0% | 113 s |
| 6 | *SV Melee* | community simulator | - | 251 | -35.0% | 740 | -14.7% | 115 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/melee.apl.json`), untuned. The rotation search of 2026-09-29 to 2026-10-05 (9 changes, `melee-dps-rotation-search.json`) tuned an earlier base that this entry no longer plays.
- **A fully buffed raid:** the entry's base rotation (`_reference/data/raidsim/apls/hunter/upstream/melee.apl.json`), untuned. The rotation search of 2026-09-29 to 2026-11-10 (7 changes, `melee-dps-rotation-search.json`) tuned an earlier base that this entry no longer plays.

Before the pull: at -24s: cast Track Beasts; at -24s: cast Track Demons; at -24s: cast Track Dragonkin; at -24s: cast Track Elementals; at -24s: cast Track Giants; at -24s: cast Track Humanoids; at -24s: cast Track Undead; at -22s: cast Hunter's Mark; at -20s: cast Aspect of the Beast; at -19s: move to “Pull range” yd.

| # | Priority (the first line whose condition holds is cast) | [`melee-survival-raid`](melee-survival-raid.md) casts/min |
|---|---|---|
| 1 | if time into the fight ≥ 5s: use every other cooldown when ready | as ready |
| 2 | if number of targets ≥ 5: channel Volley | as ready |
| 3 | cast Raptor Strike | 6.7 |
| 4 | if not Hunter's Mark is on the target: cast Hunter's Mark | 0.7 |
| 5 | if Strider Kick is up and not Serpent Sting is on the target and mana % > 30%: move to “Shoot spot” yd | as ready |
| 6 | if unitDistance > “Melee range” and not Serpent Sting is on the target: cast Serpent Sting | 2.2 |
| 7 | if unitDistance > “Melee range” and mana % > 50%: keep Serpent Sting on up to 3 targets (refresh under 0ms) | 2.2 |
| 8 | if unitDistance > “Melee range”: cast Arcane Shot | 0.4 |
| 9 | if unitDistance > “Melee range”: cast Multi-Shot | 0.3 |
| 10 | if unitDistance > “Melee range” and not (Arcane Shot is in range and (“Windup close” or “Just shot”)): move to “Melee range” yd | as ready |
| 11 | if unitDistance > “Melee range”: wait inputDelay | as ready |
| 12 | cast Immolation Trap | 2.8 |
| 13 | cast Mongoose Bite | 5.9 |
| 14 | cast Strider Kick | 5.1 |
| 15 | cast Wing Clip | 17.5 |

Lines of the simulator's rotation these builds never cast: cast Explosive Trap (its condition never held in these fights); cast Summon Hawk (needs the Summon Hawk talent).

Damage by ability:

| Ability | [`melee-survival-raid`](melee-survival-raid.md) |
|---|---|
| Auto Attack | 36% |
| Immolation Trap | 17% |
| Serpent Sting | 12% |
| Raptor Strike | 9% |
| Mongoose Bite | 8% |
| Strider Kick | 6% |
| Auto Shot | 5% |
| Wing Clip | 3% |
| Lacerating Strikes | 2% |
| Arcane Shot | 1% |

## Notes

- Adopted 2026-09-29 (user request): the talentsforever.com #1 hunter build (5/11/35) beat the previous draft by +8.7% on the training dummy (380.1 vs 349.9) and +4.6% in the raid setting (791.7 vs 757.2) with the trap rotation, on two independent seeds (community simulator 40be98e). raidsim/talent_opt.py from both builds, dummy and raid: from the old draft it took exactly Survivalist's Discipline, Clever Traps and Survival Tactics (it paid with Deadly Aspects, which the simulator scores at zero because it lacks the melee haste proc); from this build no move wins. The old draft is kept as raidsim/candidates/cand-melee-dps-hand-2026-09-29.json.
- Rotation: dual wield two fast one-handers; Aspect of the Beast on; Hunter's Mark and Serpent Sting from range on the pull, then Mongoose Bite when active, Strider Kick on cooldown, Raptor Strike on the next swing, and Immolation Trap under the boss whenever it is off cooldown (fire traps share a cooldown; Explosive Trap instead on packs).
- No pet: Lone Wolf's +20% beats the pet's damage once the hunter melees (the model's raid pet share is 12%, the break-even 16.7%). Beast Mastery's pet talents are absent for that reason.
- The community simulator plays this build on our own melee rotation (raidsim/specs.json melee-dps); it models only Aspect of the Hawk, so Aspect of the Beast's attack power and Deadly Aspects' haste are missing and the DPS is a lower bound. The fight lab's melee rotation has no traps yet, so the leveling numbers leave the trap talents at zero.
- 2026-09-29 filler audit, undone 2026-10-06: it had moved Improved Tracking 5 -> Deflection because the simulator measured Improved Tracking at 0, but that was the bench's blind spot: its target had no creature type, and Improved Tracking is +5% damage against every raid creature type but Mechanical (the bench's target is an Elemental since 2026-10-06; it reads +4.9% in a full raid now). The 5 points are back in Improved Tracking.
- 2026-10-15: the 70291 machine-learning search (ElliotWood/Forever 2ce8265 with this project's patches, ml_pipeline.py --fresh) confirms this build for Survival: its full-raid winner is +0.02% against it, under the 0.5% bar for a new build.

## Open questions (verify in the live game)

- Whether traps can be placed in combat and trigger at once under a boss, as the simulator assumes.
- Fire traps sharing one cooldown (the user's reading, and the simulator's model): with separate cooldowns Explosive Trap adds about 5% more on the dummy.
- Survival Tactics' +10% trap hit: whether traps can miss a boss at all.
- Expose Prey's proc rate against a marked target (5%/rank per attack assumed) decides how often Mongoose Bite is available; check the actual rate in the beta.
- Whether Aspect of the Beast (+110 melee attack power) and the Deadly Aspects melee haste proc work as the tooltips read.
- Lacerating Strikes: 40% of Mongoose Bite over 21 s; whether the bleed can crit or stack.

## Sources

- <https://talentsforever.com/hunter/60/5-005005001-500230230250222151-6>
- <https://warcraftforever.games/talents/hunter>
- <beta client 1.60.1.70009 tooltips (_reference/data/forever-talents/hunter.json)>
- <hunter/raid/raidsim/melee-dps.md>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
