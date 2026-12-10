# Enhancement — Stormstrike / Maelstrom Weapon (simulator winner adopted 2026-09-27) — 11/31/9

*[Shaman](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 11/31/9 (Elemental / Enhancement / Restoration) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |
| **Based on** | Classic baseline `enhancement-raid-support` |

## Summary

Allocation adopted on 2026-09-27 from `opt-enhancement-dps-raid-dps`, the best build in the community simulator (+2.8% DPS vs the previous draft with the simulator's gear, rotation and buffs; the previous draft is kept under raid/raidsim/candidates/). Core talents are ranked by the simulator's removal cost. Previous summary: Improved Weapon Totems, Enhancing Totems and Weapon Mastery are gone, so Enhancement stops being a totem-support spec and becomes a melee DPS: Stormstrike at 16 points, Flurry, Mental Dexterity (AP from Intellect), Elemental Weapons, Spirit Weapons (parry + threat control), Mental Quickness, Improved Stormstrike, Maelstrom Weapon (instant Lightning Bolts) and the Rage of the Farseer capstone (+30% attack and cast speed). Concussion/Reverberation for shocks, Tidal Focus for hit.

## Point allocation

### Elemental (11)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Concussion** | 2/5 | changed | Increases the damage done by your Lightning Bolt, Chain Lightning, and Earth Shock spells by 2%. |
| **Convection** | 5/5 | changed | Reduces the mana cost of your Shock, Lightning Bolt, and Chain Lightning spells by 10%. |
| **Elemental Devastation** | 3/3 | changed | Your Critical Strikes with direct damage spells increase your chance to get a Critical Strike with melee attacks by 9% for 10 sec. |
| **Elemental Focus** | 1/1 | moved | Gives you a 10% chance to enter a Clearcasting state after casting any Fire, Frost, or Nature damage spell. The Clearcasting state reduces the mana cost of your next damage spell by 100%. |

### Enhancement (31)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Ancestral Knowledge** | 5/5 | changed | Increases your Intellect by 10%. |
| **Thundering Strikes** | 5/5 | changed | Improves your chance to get a critical strike with all spells and attacks by 5%. |
| **Mental Dexterity** | 3/3 | **NEW** | Increases your Attack Power by an amount equal to 100% of your Intellect. |
| **Elemental Weapons** | 3/3 | moved | Increases the melee attack power bonus of your Rockbiter Weapon by 20%, your Windfury Weapon effect by 40% and increases the damage caused by your Flametongue Weapon and Frostbrand Weapon by 15%. |
| **Shamanistic Focus** | 1/1 | **NEW** | Reduces the mana cost of your Shock and Lightning Shield spells by 45%. |
| **Flurry** | 5/5 | changed | Increases your attack speed by 30% for your next 3 swings after dealing a melee critical strike. |
| **Stormstrike** | 1/1 | changed | Instantly strike for 100% weapon damage and increase the damage you deal to the target with your next Lightning Bolt, Chain Lightning, or Earth Shock spell by 20% for 12 sec. |
| **Mental Quickness** | 2/2 | **NEW** | Increases your spell damage and healing by up to 30% of your Intellect. |
| **Maelstrom Weapon** | 5/5 | **NEW** | Increases your chance to hit with spells by 9% and when you deal damage with a melee attack, you have a chance (based on weapon speed) to reduce the cast time and Mana cost of your next Lightning Bolt spell by 20% and to increase its damage by 15%. Stacks up to 5 times. Lasts 30 sec. Activates about 10 times per minute. |
| **Rage of the Farseer** | 1/1 | **NEW** | Increases your attack speed by 30% for 25 sec. |

### Restoration (9)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Tidal Focus** | 5/5 | changed | Reduces the Mana cost of your healing spells by 5% and improves your chance to hit by 5%. |
| **Totemic Focus** | 4/5 | changed | Reduces the Mana cost of your totems and any spells that summon or move them by 20%. |

## Core talents (priority order)

1. **Maelstrom Weapon** — New: melee hits stack -4%/rank cast time and mana on the next Lightning Bolt (5 stacks) — instant Lightning Bolts between swings. Raid sim (2026-09-27): the simulator's rotation reads this talent's own proc, so its removal run breaks the rotation and is not its value.
2. **Stormstrike** — Now the 16-point talent: weapon strike + 20% Nature damage taken for 12s. Raid sim (2026-09-27): removing it costs +19% DPS.
3. **Flurry** — Haste after crits (demo rank 1 = 5%); requires Mental Dexterity 3. Raid sim (2026-09-27): removing it costs +10% DPS.
4. **Thundering Strikes** — +5% crit with all spells and attacks. Raid sim (2026-09-27): removing it costs +5% DPS.
5. **Shamanistic Focus** — -45% shock/Lightning Shield mana. Raid sim (2026-09-27): removing it costs +5% DPS.
6. **Rage of the Farseer** — Capstone: +30% melee and casting speed for 25s every 3 minutes. Raid sim (2026-09-27): removing it costs +4% DPS.
7. **Mental Dexterity** — New: attack power from Intellect (33%/rank read). Raid sim (2026-09-27): removing it costs +4% DPS.
8. **Convection** — Raid sim (2026-09-27): removing it costs +3% DPS.

## Rank among our builds and the community simulator's

**7 of 7** for `enhancement-dps` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`enhancement-open-raid`](enhancement-open-raid.md) | ours: derived (open search) | 18/31/2 | 527 | +0.0% | 730 | +0.0% | 0 s |
| 2 | *Standard* | community simulator | - | 524 | -0.6% | 727 | -0.5% | 0 s |
| 3 | *Default* | community simulator | - | 524 | -0.6% | - | - | 0 s |
| 4 | [`enhancement-ml-raid`](enhancement-ml-raid.md) | ours: derived (ML search) | 17/31/3 | 511 | -3.1% | 719 | -1.5% | 0 s |
| 5 | [`opt-enhancement-dps-raid-dps`](opt-enhancement-dps-raid-dps.md) | ours: optimizer | 14/31/6 | 508 | -3.7% | 688 | -5.9% | 1 s |
| 6 | [`elemental-enhancement-ml-raid`](elemental-enhancement-ml-raid.md) | ours: derived (ML search) | 17/29/5 | 500 | -5.2% | 719 | -1.6% | 0 s |
| 7 | **[`enhancement-raid-dps`](enhancement-raid-dps.md)** | ours: hand draft | 11/31/9 | 479 | -9.1% | 659 | -9.8% | 0 s |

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

| # | Priority (the first line whose condition holds is cast) | [`enhancement-raid-dps`](enhancement-raid-dps.md) casts/min |
|---|---|---|
| 1 | if time left on the totem ≤ 0s: cast Strength of Earth Totem | 0.3 |
| 2 | if time left on the totem ≤ 0s: cast Grace of Air Totem | 0.3 |
| 3 | use every other cooldown when ready | as ready |
| 4 | cast Stormstrike | 7.4 |
| 5 | if stacks of Maelstrom Weapon on you ≥ 3.75: cast Lightning Bolt | 4.4 |
| 6 | if time left on the totem ≤ 0s and time left in the fight ≥ 20s: cast Searing Totem | 1.3 |
| 7 | if not Flame Shock is on the target: cast Flame Shock | 4.4 |
| 8 | cast Earth Shock | 4.9 |
| 9 | if number of targets = 1 and time left on the totem ≤ 0s: cast Searing Totem | 1.3 |

Damage by ability:

| Ability | [`enhancement-raid-dps`](enhancement-raid-dps.md) |
|---|---|
| Lightning Bolt | 22% |
| Auto Attack | 19% |
| Earth Shock | 14% |
| Windfury Weapon | 13% |
| Flame Shock | 12% |
| Stormstrike | 8% |
| Searing Totem | 5% |
| Item and consumable procs | 3% |
| Dragonbreath Chili | 2% |
| Demonic Rune | 2% |

## Notes

- 2026-11-21: flex entries removed for Concussion (2): they said the points measured +0.0% and were free to move, but the raid play check of 2026-11-20 measures these talents as live (their removal changes the full-raid DPS); a point is free only when its removal leaves the DPS the same.
- Adopted from the community simulator on 2026-09-27: `opt-enhancement-dps-raid-dps` beat the previous draft by +2.8% DPS; the rationale below predates the adoption where it names talents no longer taken.
- Two-Handed Axes and Maces is no longer a talent — check whether shamans can still use two-handers baseline; this build assumes dual wield or a two-hander with Windfury either way.
- Windfury Totem can no longer be improved — the melee-group support reason for bringing an Enhancement shaman is gone; the spec must stand on its own DPS.
- Beta client: Tidal Mastery is a tier-4 talent now, so the Restoration dip is Totemic Focus 5 (tier 1) plus Tidal Focus 5.
- 2026-09-27 scenario audit: Improved Stormstrike 2 -> Elemental Devastation 2. Improved Stormstrike resets Stormstrike when you dodge or parry and adds regen while casting: behind a raid boss you are never attacked, and the simulator measures 0.0%. Elemental Devastation turns Flame Shock and Earth Shock crits into +9% melee crit for 10 s (simulator +3.1% on the optimizer build).
- 2026-10-16 (repair_builds.py, client build 70425 trees): 11/31/9 -> 11/31/9; +1 Tidal Focus (tier gating for Totemic Focus); -1 Totemic Focus (over 51) (refill: the enhancement-dps model, raid-dps).

## Open questions (verify in the live game)

- Dual wield for shamans (implied by Predator's Edge-style talents elsewhere, not confirmed here).
- Maelstrom Weapon proc rate; Mental Dexterity/Quickness scaling at max rank.
- Flurry max rank (5% at rank 1).

## Sources

- <https://warcraftforever.games/talents/shaman>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
