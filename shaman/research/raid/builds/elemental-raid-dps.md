# Elemental — Lightning Overload / Elemental Fury (simulator winner adopted 2026-09-26) — 29/22/0

*[Shaman](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 29/22/0 (Elemental / Enhancement / Restoration) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |
| **Based on** | Classic baseline `elemental-raid-dps` |

## Summary

Allocation adopted on 2026-09-26 from `cand-elemental-dps-r1`, the best build in the community simulator (+5.4% DPS vs the previous draft with the simulator's gear, rotation and buffs; the previous draft is kept under raid/raidsim/candidates/). Core talents are ranked by the simulator's removal cost. Previous summary: Lightning Mastery and Elemental Mastery are gone; in their place Elemental Alacrity (-0.5s casts est.), Lightning Overload (9% est. chance for a free half-damage duplicate), Call of Thunder as a 1-point crit talent (removed in build 70425), a 5-rank Elemental Fury and the Lava Burst capstone (Fire nuke, +20% with Flame Shock up). Restoration supplies Tidal Focus (5% hit), Mindfulness, Water Shield and Mana Tide.

## Point allocation

### Elemental (29)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Concussion** | 5/5 | changed | Increases the damage done by your Lightning Bolt, Chain Lightning, and Earth Shock spells by 5%. |
| **Convection** | 5/5 | changed | Reduces the mana cost of your Shock, Lightning Bolt, and Chain Lightning spells by 10%. |
| **Call of Flame** | 3/3 | changed | Increases the damage done by your Fire Totems and by your Flame Shock and Fire Nova spells by 15%, as well as increases the duration of your Flame Shock spell by 9 sec. |
| **Elemental Alacrity** | 3/3 | **NEW** | Reduces the cast time of your Lightning Bolt and Chain Lightning spells by 0.50 sec. |
| **Reverberation** | 2/5 | changed | Reduces the cooldown of your Shock spells by 0.4 sec. |
| **Elemental Focus** | 1/1 | moved | Gives you a 10% chance to enter a Clearcasting state after casting any Fire, Frost, or Nature damage spell. The Clearcasting state reduces the mana cost of your next damage spell by 100%. |
| **Eye of the Storm** | 2/3 | changed | Gives your Lightning Bolt and Chain Lightning spells a 47% chance to not lose casting time when you take damage. |
| **Call of Thunder** | 1/1 | changed | Increases the critical strike chance of your Lightning Bolt and Chain Lightning spells by 5% and reduces their Mana cost by 50%. |
| **Lightning Overload** | 3/3 | **NEW** | Gives your Lightning Bolt and Chain Lightning spells a 30% chance to cast a second, similar spell on the same target at no additional cost that causes half damage and no threat. |
| **Elemental Fury** | 4/5 | changed | Increases the critical strike damage bonus of your Searing and Magma Totems and your Fire, Frost, and Nature spells by 80%. |

### Enhancement (22)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Ancestral Knowledge** | 5/5 | changed | Increases your Intellect by 10%. |
| **Earth's Grasp** | 2/2 | moved | Increases the health of your Stoneclaw Totem by 50% and the radius of your Earthbind Totem by 20%. |
| **Thundering Strikes** | 5/5 | changed | Improves your chance to get a critical strike with all spells and attacks by 5%. |
| **Anticipation** | 3/3 | changed | Increases your chance to dodge by an additional 6%. |
| **Shamanistic Focus** | 1/1 | **NEW** | Reduces the mana cost of your Shock and Lightning Shield spells by 45%. |
| **Toughness** | 4/5 | changed | Increases your Stamina by 8%. |
| **Mental Quickness** | 2/2 | **NEW** | Increases your spell damage and healing by up to 30% of your Intellect. |

### Restoration (0)

*No points.*

## Core talents (priority order)

1. **Elemental Alacrity** — New: -0.17s/rank (est. 0.5s) on Lightning Bolt/Chain Lightning/Lava Burst — the Lightning Mastery replacement (weaker). Raid sim (2026-09-26): removing it costs +18% DPS.
2. **Mental Quickness** — Raid sim (2026-09-26): removing it costs +11% DPS.
3. **Elemental Fury** — Now 5 ranks; +100% crit damage at max (est.). Raid sim (2026-09-26): removing it costs +9% DPS.
4. **Concussion** — +5% Lightning/Earth Shock damage. Raid sim (2026-09-26): removing it costs +4% DPS.
5. **Thundering Strikes** — Raid sim (2026-09-26): removing it costs +4% DPS.
6. **Call of Flame** — +15% Flame Shock/Lava Burst/fire totems (est.). Raid sim (2026-09-26): removing it costs +3% DPS.
7. **Lightning Overload** — New: 3%/rank (est. 9%) chance for a free extra Lightning Bolt/Chain Lightning. Raid sim (2026-09-26): removing it costs +3% DPS.
8. **Shamanistic Focus** — Raid sim (2026-09-26): removing it costs +3% DPS.

## Flex points

| Pts | Default | Alternatives | Why |
|---|---|---|---|
| 2 | Earth's Grasp | any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |
| 3 | Toughness | Improved Lightning Shield, any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |
| 2 | Anticipation | Guardian Totems, any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |
| 1 | Anticipation | Elemental Weapons, any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |
| 1 | Toughness | Stormstrike, any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |

## Rank among our builds and the community simulator's

**6 of 7** for `elemental-dps` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`opt-elemental-dps-raid-dps`](opt-elemental-dps-raid-dps.md) | ours: optimizer | 31/11/9 | 617 | +0.0% | 736 | -0.1% | 0 s |
| 2 | [`elemental-ml-raid`](elemental-ml-raid.md) | ours: derived (ML search) | 32/11/8 | 617 | -0.1% | 736 | +0.0% | 0 s |
| 3 | *Standard* | community simulator | - | 617 | -0.1% | 736 | -0.1% | 0 s |
| 4 | *Default* | community simulator | - | 617 | -0.1% | - | - | 0 s |
| 5 | *Mana Tide* | community simulator | - | 606 | -1.8% | 715 | -2.9% | 0 s |
| 6 | **[`elemental-raid-dps`](elemental-raid-dps.md)** | ours: hand draft | 29/22/0 | 602 | -2.5% | 733 | -0.5% | 0 s |
| 7 | [`elemental-raid`](elemental-raid.md) | ours: generated | 30/8/13 | 594 | -3.8% | 711 | -3.4% | 0 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 7 passes, the last 2026-10-03, 4 changes to the base rotation; third-seed check: deep: Elemental (dummy) 423 -> 441 DPS (+4.2%), deep: Elemental (raid) 423 -> 441 DPS (+4.2%), deep: Hybrid Elemental/Enhancement (dummy) 426 -> 438 DPS (+2.7%), opt-elemental-dps-raid-dps 423 -> 440 DPS (+3.8%), sim preset: Elemental 31/6/14 416 -> 435 DPS (+4.6%), elemental-raid-dps 426 -> 437 DPS (+2.6%)):
  1. always rank 2 instead of rank 4: cast Lightning Bolt (+5.2%, pass 1)
  2. only with 20s or more of the fight left: if number of targets = 1 and not Searing Totem is on the target: cast Searing Totem (+0.5%, pass 1)
  3. always rank 8 instead of rank 10: if mana ≥ (time left in the fight × 35): cast Lightning Bolt (+0.3%, pass 1)
  4. always rank 7 instead of rank 8: if mana ≥ (time left in the fight × 35): cast Lightning Bolt + threshold 35 -> 26.25: if mana ≥ (time left in the fight × 35): cast Lightning Bolt (+0.2%, pass 1)
- **A fully buffed raid:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 18 passes, the last 2026-11-17, 13 changes to the base rotation; third-seed check: elemental-ml-raid 764 -> 772 DPS (+1.1%), sim preset: Standard 763 -> 771 DPS (+1.0%), elemental-raid-dps 760 -> 759 DPS (-0.2%), opt-elemental-dps-raid-dps 763 -> 769 DPS (+0.8%), elemental-raid 744 -> 746 DPS (+0.3%)):
  1. only with 10s or more of the fight left: if number of targets = 1 and not Searing Totem is on the target: cast Searing Totem (+0.5%, pass 1)
  2. always rank 2 instead of rank 4: cast Lightning Bolt (+0.4%, pass 1)
  3. threshold 100 -> 200: if (Clearcasting is up or number of targets ≥ 2 or mana ≥ (time left in the fight × 100)): cast Chain Lightning (+0.2%, pass 2)
  4. drop the condition: if mana ≥ (time left in the fight × 35): cast Lightning Bolt (+1.4%, pass 8)
  5. threshold 0s -> 1s: if number of targets = 1 and time left on the totem ≤ 0s and time left in the fight ≥ 10s: cast Searing Totem (+0.2%, pass 9)
  6. insert in the middle: if mana % < 80%: cast ResourcePotion (+0.2%, pass 9)
  7. move down below 'if not Flame Shock is on the target: cast Flame Shock': use every other cooldown when ready (+0.2%, pass 9)
  8. drop 'Clearcasting is up' from the condition: if (Clearcasting is up or number of targets ≥ 2 or mana ≥ (time left in the fight × 200)): cast Chain Lightning (+0.3%, pass 10)
  9. insert in the middle: cast Lava Burst (+0.3%, pass 11)
  10. threshold 1s -> 2s: if number of targets = 1 and time left on the totem ≤ 1s and time left in the fight ≥ 10s: cast Searing Totem (+0.2%, pass 11)
  11. threshold 200 -> 100: if (number of targets ≥ 2 or mana ≥ (time left in the fight × 200)): cast Chain Lightning (+1.0%, pass 13)
  12. threshold 100 -> 50: if (number of targets ≥ 2 or mana ≥ (time left in the fight × 100)): cast Chain Lightning (+2.2%, pass 13)
  hand. drop the last line: cast Lightning Bolt rank 8 (10392), the out-of-mana fallback after the unconditional rank 10 (gain not re-measured, pass 18)

Before the pull: at -2s: cast Lightning Bolt.

| # | Priority (the first line whose condition holds is cast) | [`elemental-raid-dps`](elemental-raid-dps.md) casts/min |
|---|---|---|
| 1 | if number of targets = 1 and time left on the totem ≤ 0s and time left in the fight ≥ 20s: cast Searing Totem | 1.1 |
| 2 | use every other cooldown when ready | as ready |
| 3 | if not Flame Shock is on the target: cast Flame Shock | 3.2 |
| 4 | if (Clearcasting is up or number of targets ≥ 2 or mana ≥ (time left in the fight × 100)): cast Chain Lightning | 3.4 |
| 5 | if mana ≥ (time left in the fight × 26.25): cast Lightning Bolt (rank 8) | 23.5 |
| 6 | cast Lightning Bolt (rank 8) | 23.5 |

Lines of the simulator's rotation these builds never cast: cast Magma Totem (its condition never held in these fights).

Damage by ability:

| Ability | [`elemental-raid-dps`](elemental-raid-dps.md) |
|---|---|
| Lightning Bolt | 68% |
| Flame Shock | 14% |
| Chain Lightning | 12% |
| Searing Totem | 4% |
| Demonic Rune | 2% |

## Notes

- 2026-11-21: flex entries removed for Reverberation (4): they said the points measured +0.0% and were free to move, but the raid play check of 2026-11-20 measures these talents as live (their removal changes the full-raid DPS); a point is free only when its removal leaves the DPS the same.
- Adopted from the community simulator on 2026-09-26: cand-elemental-dps-r1 beat the previous draft by +5.4% DPS; the rationale below predates the adoption where it names talents no longer taken.
- Rotation hypothesis: Flame Shock -> Lava Burst on cooldown -> Lightning Bolt filler; Chain Lightning on 2+ targets.
- Thundering Strikes (Enhancement tier 1) is now +5% crit with all spells — a 5/31/15 variant that drops Mana Tide for it is plausible.
- Beta client: Tidal Mastery moved to Restoration tier 4 and Totemic Focus to tier 1, so the 20 Restoration points are now Totemic Focus 5, Mindfulness 3, Tidal Focus 5, Natural Grace 1, Water Shield 1, Restorative Totems 4, Mana Tide Totem 1 (Restorative Totems replaces Tidal Mastery as the filler).
- 2026-09-29 filler audit (raidsim/filler_audit.py, user question on zero-value fillers): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Elemental Weapons -> Anticipation (survival); Guardian Totems -> Anticipation (survival); Guardian Totems -> Anticipation (survival); Improved Lightning Shield -> Toughness (survival); Improved Lightning Shield -> Toughness (survival); Improved Lightning Shield -> Toughness (survival). Net +0.00% on a third seed.
- 2026-10-02 filler audit (raidsim/filler_audit.py, user question on zero-value fillers; 2026-10-02 user report on talents whose ability the rotation never casts: Stormstrike was never cast here): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Reverberation -> Eye of the Storm (interrupt); Reverberation -> Eye of the Storm (interrupt); Stormstrike -> Toughness (survival). Net -0.13% on a third seed.
- 2026-10-15 (page audit C4): `spec: Elemental`: 29 Elemental points make it a hybrid by the point rule, but it is a Lightning Bolt caster played with Elemental's rotation (the elemental-dps entry), and in a full raid it is ahead of the 31/7/13 Elemental builds (515 against 508 DPS, the 2026-10-15 race-neutral environments run, commit 2ce8265).
- 2026-10-16 (repair_builds.py, client build 70425 trees): 29/22/0 -> 29/22/0; Call of Thunder 1 gone; +1 Lava Burst (tier gating for Elemental Fury) (refill: the elemental-dps model, raid-dps).
- 2026-11-03 (repair_builds.py, client build 1.60.1.70753 trees): 29/22/0 -> 29/22/0; Lava Burst 1 gone; +1 Call of Thunder (tier gating for Elemental Fury) (refill: the elemental-dps model, raid-dps).

## Open questions (verify in the live game)

- Elemental Alacrity total (0.5s vs. Classic Lightning Mastery's 1.0s) — Lightning Bolt may be a 2.5s cast.
- Lava Burst damage at 60 and whether it can crit for Elemental Fury.
- Whether Water Shield procs on spell crits (text says healing crits).

## Sources

- <https://warcraftforever.games/talents/shaman>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
