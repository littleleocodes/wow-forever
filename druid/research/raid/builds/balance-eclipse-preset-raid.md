# Balance — Raid (the simulator's Moonkin, Eclipse) — 38/0/13

*[Druid](../../../README.md) · [Raids: training dummy, raid and parse](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 38/0/13 (Balance / Feral Combat / Restoration) |
| **Role** | DPS — Raid |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The official simulator's Moonkin preset of 2026-11-30 (32/0/19 with **Eclipse** 3 and 5 points of Improved Wrath, now **Starlight Wrath**; 38/0/13 since client 1.60.1.71139's Balance rework, repaired), the Balance raid pick from 2026-11-30 to 2026-12-04 by "simulator build first" (the audit session's ruling of 2026-11-30, (d2) b) and since then the alternative to balance-moonkin-sim-raid (873.4 against 878.8 on pin 496baf7f1; it keeps Improved Starfire 2 and Overgrowth 2). Its numbers of 2026-11-30, pin 03b1a2c1e: in the page setting (the Balance True Pre-BiS list set, full raid, 180 +- 15 s) it reads 828.2 / 827.8 DPS on seeds 1 and 2 under the simulator's own Balance rotation, +6.9% over the old pick balance-moonkin-raid (774.8), and +6.3% under the old tuned rotation too: the gain is the talents. It weaves **Wrath** (25 casts a fight) between **Starfire** (44) for Eclipse, keeps **Moonfire** and **Insect Swarm** up and is never out of mana; the old pick, without Eclipse, casts no Starfire under this rotation. The simulator's model of the beta, not an in-game measurement.

## Point allocation

### Balance (38)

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
| **Eclipse** | 3/3 | **NEW** | Increases the critical strike chance of your Wrath spell by 20%, and your Wrath spell reduces the cast time of your next 2 Starfire spells by 0.50 sec. Stores up to 4 charges. Lasts 15 sec. |
| **Nature's Grace** | 1/1 | changed | All non-periodic spell criticals grace you with a blessing of nature, increasing your spellcasting speed and reducing your global cooldown by 10% for 3 sec. |
| **Overgrowth** | 2/2 | **NEW** | Increases the maximum number of targets you may have affected by Entangling Roots by 2. |
| **Moonkin Form** | 1/1 | changed | Shapeshift into Moonkin Form, increasing Arcane and Nature damage done by 10%, Omen of Clarity's chance to trigger by 100%, Armor contribution from items by 360%, and all party or raid members within 45 yards have their Critical Strike chance increased by 3%. Also protects the caster from Polymorph effects and prevents the use of healing spells.  The act of shapeshifting frees the caster of Polymorph and Movement Impairing effects. |

### Feral Combat (0)

*No points.*

### Restoration (13)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Nature's Focus** | 5/5 | changed | Gives your Arcane and Nature spells a 70% chance to not lose casting time when you take damage. |
| **Naturalist** | 5/5 | **NEW** | Reduces the cast time of your Healing Touch and Wild Growth spells by 0.5 sec and increases all damage you deal by 10%. |
| **Reflection** | 3/3 | changed | Allows 50% of your Mana regeneration to continue while casting. |

## Rank among our builds and the community simulator's

**4 of 6** for `balance-dps` by training-dummy DPS in the community simulator (wowsims/forever 14ebe87 (client 71346)); full ranking and the other builds' rotations: [raid README](../README.md), [raid rotations](../rotation.md).

| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |
|---|---|---|---|---|---|---|---|---|
| 1 | [`balance-moonkin-sim-raid`](balance-moonkin-sim-raid.md) | ours: derived (simulator preset) | 34/0/17 | 641 | +0.0% | - | - | 35 s |
| 2 | *Moonkin* | community simulator | - | 641 | +0.0% | 726 | +0.0% | 35 s |
| 3 | *Default* | community simulator | - | 641 | +0.0% | - | - | 35 s |
| 4 | **[`balance-eclipse-preset-raid`](balance-eclipse-preset-raid.md)** | ours: derived (simulator preset) | 38/0/13 | 623 | -2.8% | - | - | 41 s |
| 5 | [`opt-balance-dps-raid-dps`](opt-balance-dps-raid-dps.md) | ours: optimizer | 36/0/15 | 620 | -3.4% | 689 | -5.0% | 20 s |
| 6 | [`balance-moonkin-raid`](balance-moonkin-raid.md) | ours: hand draft | 33/0/18 | 578 | -9.9% | 689 | -5.0% | 32 s |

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

| # | Priority (the first line whose condition holds is cast) | [`balance-eclipse-preset-raid`](balance-eclipse-preset-raid.md) casts/min |
|---|---|---|
| 1 | use every other cooldown when ready | as ready |
| 2 | if mana % ≤ 30%: cast Innervate | 0.3 |
| 3 | if time left in the fight ≥ 10s: keep Insect Swarm on up to 1 targets (refresh under 0ms) | 3.3 |
| 4 | keep Moonfire on up to 1 targets (refresh under 0ms) | 3.1 |
| 5 | if Eclipse is known and stacks of Eclipse on you < 2: cast Wrath | 12.7 |
| 6 | cast Starfire | 10.5 |
| 7 | if mana % < 15%: cast Starfire | 10.5 |
| 8 | cast Wrath | 12.7 |

Damage by ability:

| Ability | [`balance-eclipse-preset-raid`](balance-eclipse-preset-raid.md) |
|---|---|
| Starfire | 44% |
| Wrath | 27% |
| Insect Swarm | 15% |
| Moonfire | 14% |

## Notes

- 2026-11-30: the simulator's build, the Balance raid pick by "simulator build first"; signature PASS (core 100% of own damage against the 70% floor; Starfire and Moonfire cast), play check without a failure (Hurricane's condition never holds on one target; Moonkin Form booked under another id; Nature's Focus the tier gate for Naturalist): deep-runs/balance-checks-1130.json. Differs from balance-moonkin-raid by Eclipse 3, Improved Wrath 5, Genesis 5 -> 2 and Heart of the Wild 5 -> 0.
- 2026-12-04 (repair_builds.py, client build 1.60.1.71139 trees): 38/0/13 -> 38/0/13; Improved Wrath -> Starlight Wrath (renamed); Improved Moonfire -> Moon and Stars (renamed); Improved Starfire 5 -> 2 (rank cap); Moonfury 5 gone; +1 Genesis (tier gating for Moonkin Form); +1 Genesis (back into Balance); +1 Genesis (back into Balance); +1 Improved Entangling Roots (back into Balance); +1 Improved Entangling Roots (back into Balance); +1 Improved Entangling Roots (back into Balance); +1 Overgrowth (back into Balance); +1 Overgrowth (back into Balance) (refill: the balance-dps model, raid-dps).

## Open questions (verify in the live game)

- Eclipse's trigger and Wrath's weave in Forever: check the rotation's Wrath-Starfire alternation against a combat log at launch.

## Sources

- <https://github.com/wowsims/forever (ui/specs/druid/balance/presets.ts: Moonkin)>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
