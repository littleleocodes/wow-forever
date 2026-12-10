# Balance — Moonkin / Nature's Grace (simulator winner adopted 2026-09-26) — 33/0/18

*[Druid](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 33/0/18 (Balance / Feral Combat / Restoration) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |
| **Based on** | Classic baseline `balance-moonkin-raid` |

## Summary

Allocation adopted on 2026-09-26 from `opt-balance-dps-raid-dps`, the best build in the community simulator (+6.3% DPS vs the previous draft with the simulator's gear, rotation and buffs; the previous draft is kept under raid/raidsim/candidates/). Core talents are ranked by the simulator's removal cost. Previous summary: Balance finally has enough good talents to go deep: Genesis, Moonglow, Nature's Majesty (crit), Nature's Reach (hit), Nature's Splendor, Balance of Nature (alternate Arcane/Nature for +5%), Insect Swarm, Vengeance, Improved Starfire, Nature's Grace, Eclipse (Wrath makes Starfire faster), Moonfury and Moonkin Form (now a 45-yard aura). Restoration only for Nature's Focus.

## Point allocation

### Balance (33)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Genesis** | 5/5 | **NEW** | Increases the periodic damage and healing done by your spells and abilities by 10%. |
| **Starlight Wrath** | 5/5 | changed | Reduces the cast time of your Wrath and Starfire spells by 0.5 sec and the Mana cost of your Wrath spell by 50%. |
| **Moon and Stars** | 2/2 | changed | Increases the damage and critical strike chance of your Moonfire spell by 10% and gives your Starfire spell a 100% chance not to lose casting time from taking damage. |
| **Moonglow** | 3/3 | changed | Reduces the Mana cost of your damaging spells by 25%. |
| **Nature's Majesty** | 2/2 | **NEW** | Increases your critical strike chance with spells and melee attacks by 4%. |
| **Nature's Reach** | 2/2 | changed | Increases the range of your offensive Balance spells by 20% and improves your chance to hit by 4%. |
| **Improved Entangling Roots** | 3/3 | changed | Increases the damage done by your Entangling Roots spell by 75%, and its victims can take up to 75% more damage without interrupting the effect. |
| **Nature's Splendor** | 1/1 | **NEW** | Increases the duration of your Moonfire and Rejuvenation spells by 3 sec, your Regrowth spell by 6 sec, and your Insect Swarm spell by 2 sec. |
| **Improved Starfire** | 2/2 | changed | Your Starfire spell has a 15% chance to stun its target for 3 sec. |
| **Insect Swarm** | 1/1 | changed | The enemy target is swarmed by insects, decreasing their chance to hit with attacks by 2% and causing 48 Nature damage over 12 sec. |
| **Vengeance** | 5/5 | changed | Increases the critical strike damage bonus of your Arcane and Nature spells by 100%. |
| **Nature's Grace** | 1/1 | changed | All non-periodic spell criticals grace you with a blessing of nature, increasing your spellcasting speed and reducing your global cooldown by 10% for 3 sec. |
| **Moonkin Form** | 1/1 | changed | Shapeshift into Moonkin Form, increasing Arcane and Nature damage done by 10%, Omen of Clarity's chance to trigger by 100%, Armor contribution from items by 360%, and all party or raid members within 45 yards have their Critical Strike chance increased by 3%. Also protects the caster from Polymorph effects and prevents the use of healing spells.  The act of shapeshifting frees the caster of Polymorph and Movement Impairing effects. |

### Feral Combat (0)

*No points.*

### Restoration (18)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Heart of the Wild** | 5/5 | changed | Increases your Intellect by 10%. In addition, while in Bear Form or Dire Bear Form your Stamina is increased by 20% and while in Cat Form your Strength is increased by 10%. |
| **Nature's Focus** | 5/5 | changed | Gives your Arcane and Nature spells a 70% chance to not lose casting time when you take damage. |
| **Naturalist** | 5/5 | **NEW** | Reduces the cast time of your Healing Touch and Wild Growth spells by 0.5 sec and increases all damage you deal by 10%. |
| **Reflection** | 3/3 | changed | Allows 50% of your Mana regeneration to continue while casting. |

## Core talents (priority order)

1. **Improved Starfire** — -0.5s Starfire (est.) and stun procs. Raid sim (2026-09-26): removing it costs +11% DPS.
2. **Vengeance** — +100% crit damage on Arcane/Nature (est.). Raid sim (2026-09-26): removing it costs +11% DPS.
3. **Insect Swarm** — DoT and -2% hit on the target. Raid sim (2026-09-26): removing it costs +8% DPS.
4. **Naturalist** — Raid sim (2026-09-26): removing it costs +5% DPS.
5. **Nature's Reach** — +4% spell hit (est.). Raid sim (2026-09-26): removing it costs +4% DPS.
6. **Nature's Majesty** — +4% crit (est.). Raid sim (2026-09-26): removing it costs +4% DPS.

## Flex points

| Pts | Default | Alternatives | Why |
|---|---|---|---|
| 1 | Moonkin Form | any utility talent legal at that tier | Measures +0.4% DPS in the community simulator (noise): these points are free to move. |
| 5 | Nature's Focus | any utility talent legal at that tier | Measures +0.0% DPS in the community simulator (noise): these points are free to move. |

## Rank among our builds and the community simulator's

**6 of 6** for `balance-dps` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`balance-moonkin-sim-raid`](balance-moonkin-sim-raid.md) | ours: derived (simulator preset) | 34/0/17 | 641 | +0.0% | - | - | 35 s |
| 2 | *Moonkin* | community simulator | - | 641 | +0.0% | 726 | +0.0% | 35 s |
| 3 | *Default* | community simulator | - | 641 | +0.0% | - | - | 35 s |
| 4 | [`balance-eclipse-preset-raid`](balance-eclipse-preset-raid.md) | ours: derived (simulator preset) | 38/0/13 | 623 | -2.8% | - | - | 41 s |
| 5 | [`opt-balance-dps-raid-dps`](opt-balance-dps-raid-dps.md) | ours: optimizer | 36/0/15 | 620 | -3.4% | 689 | -5.0% | 20 s |
| 6 | **[`balance-moonkin-raid`](balance-moonkin-raid.md)** | ours: hand draft | 33/0/18 | 578 | -9.9% | 689 | -5.0% | 32 s |

## Rotation (community simulator, training dummy)

- **The training dummy:** our tuned rotation (`raidsim/apl_opt.py`, 2026-09-28, 5 passes, the last 2026-10-01, 6 changes to the base rotation; third-seed check: ml: Balance 516 -> 535 DPS (+3.8%), sim preset: Balance 475 -> 485 DPS (+2.1%)):
  1. move down below 'keep Insect Swarm on up to 1 targets (refresh under 0ms)': keep Moonfire on up to 1 targets (refresh under 0ms) (+1.8%, pass 1)
  2. rank 3 below 15% mana, above: cast Starfire (+0.7%, pass 1)
  3. always rank 1 instead of rank 3: if mana % < 15%: cast Starfire (+0.5%, pass 1)
  4. move down below 'cast Starfire': if mana % < 15%: cast Starfire (+0.3%, pass 1)
  5. only with 10s or more of the fight left: keep Insect Swarm on up to 1 targets (refresh under 0ms) (+0.2%, pass 2)
  6. insert at the end: cast Wrath (+0.2%, pass 5)
- **A fully buffed raid:** our tuned rotation (`raidsim/apl_opt.py`, 2026-10-01, 7 passes, the last 2026-11-01, 5 changes to the base rotation; third-seed check: balance-moonkin-raid 526 -> 645 DPS (+22.7%), sim preset: Moonkin 677 -> 631 DPS (-6.9%)):
  1. move down below 'keep Insect Swarm on up to 1 targets (refresh under 0ms)': keep Moonfire on up to 1 targets (refresh under 0ms) (+0.3%, pass 1)
  2. move to the top: keep Insect Swarm on up to 1 targets (refresh under 0ms) (+0.2%, pass 3)
  3. move to the top: keep Moonfire on up to 1 targets (refresh under 0ms) (+0.5%, pass 4)
  4. threshold 30% -> 10%: if mana % ≤ 30%: cast Innervate (+0.2%, pass 5)
  1. the raid rotation replaced by the simulator's own Balance rotation (ui/specs/druid/balance/apls/default.apl.json at the pin 03b1a2c1e, last changed upstream in b90e2b958; trainer ranks: no change), copied to apls/druid/upstream/balance-default.apl.json (gain not re-measured, pass 7)

Before the pull: at -10s: activate Moonkin Form.

| # | Priority (the first line whose condition holds is cast) | [`balance-moonkin-raid`](balance-moonkin-raid.md) casts/min |
|---|---|---|
| 1 | use every other cooldown when ready | as ready |
| 2 | if mana % ≤ 30%: cast Innervate | 0.3 |
| 3 | if time left in the fight ≥ 10s: keep Insect Swarm on up to 1 targets (refresh under 0ms) | 3.3 |
| 4 | keep Moonfire on up to 1 targets (refresh under 0ms) | 3.2 |
| 5 | if Eclipse is known and stacks of Eclipse on you < 2: cast Wrath | 5.3 |
| 6 | cast Starfire | 12.7 |
| 7 | if mana % < 15%: cast Starfire | 12.7 |
| 8 | cast Wrath | 5.3 |

Damage by ability:

| Ability | [`balance-moonkin-raid`](balance-moonkin-raid.md) |
|---|---|
| Starfire | 57% |
| Insect Swarm | 17% |
| Moonfire | 16% |
| Wrath | 10% |

## Notes

- 2026-11-21: flex entries removed for Moonglow (3), Heart of the Wild (2), Heart of the Wild (2): they said the points measured +0.0% and were free to move, but the raid play check of 2026-11-20 measures these talents as live (their removal changes the full-raid DPS); a point is free only when its removal leaves the DPS the same.
- Adopted from the community simulator on 2026-09-26: opt-balance-dps-raid-dps beat the previous draft by +6.3% DPS; the rationale below predates the adoption where it names talents no longer taken.
- Rotation hypothesis: Insect Swarm + Moonfire up, then Wrath -> Starfire x2 (Eclipse) alternating Nature/Arcane for Balance of Nature.
- Beta client 1.60.1.69893 removed Balance of Nature (5 points): re-spent as Improved Entangling Roots 3 + Overgrowth 2 (control utility; the optimizer build says where the model would put them).
- 2026-09-27 scenario audit: Swiftmend 1 -> Heart of the Wild 1. Swiftmend is an instant heal that consumes a Rejuvenation or Regrowth: a Moonkin in a raid casts neither. Heart of the Wild's Intellect is mana and spell crit (scorer +0.2 points; the simulator does not separate a single rank).
- 2026-09-29 filler audit (raidsim/filler_audit.py, user question on zero-value fillers): points the simulator measures at 0 moved, one at a time, to talents that help in a real raid (interrupt protection, threat, mana, range, survival; the simulator cannot see these, so the order is our judgment) or that gain DPS: Subtlety -> Heart of the Wild (+0.4% DPS); Subtlety -> Heart of the Wild (+0.4% DPS). Net +0.84% on a third seed.
- 2026-10-15: the 70291 machine-learning search (ElliotWood/Forever 2ce8265 with this project's patches, ml_pipeline.py --fresh) confirms this build for Balance: its full-raid winner is +0.00% against it, under the 0.5% bar for a new build.
- 2026-10-30 (repair_builds.py, client build 1.60.1.70707 trees): 33/5/13 -> 33/0/18;  (refill: the balance-dps model, raid-dps).
- 2026-12-04 (repair_builds.py, client build 1.60.1.71139 trees): 33/0/18 -> 33/0/18; Improved Moonfire -> Moon and Stars (renamed); Improved Starfire 5 -> 2 (rank cap); Moonfury 5 gone; +1 Starlight Wrath (tier gating for Moonkin Form); +1 Starlight Wrath (tier gating for Moonkin Form); +1 Starlight Wrath (tier gating for Moonkin Form); +1 Starlight Wrath (tier gating for Moonkin Form); +1 Starlight Wrath (tier gating for Moonkin Form); +1 Improved Entangling Roots (tier gating for Moonkin Form); +1 Improved Entangling Roots (back into Balance); +1 Improved Entangling Roots (back into Balance) (refill: the balance-dps model, raid-dps).

## Open questions (verify in the live game)

- Moonfury per-rank value; Eclipse charge behaviour; whether Moonkin's crit aura stacks with Leader of the Pack (demo says exclusive).

## Sources

- <https://warcraftforever.games/talents/druid>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
