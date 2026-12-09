# Balance — Leveling (open talent search) — 36/0/15

*[Druid](../../../README.md) · [Leveling and solo play](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 36/0/15 (Balance / Feral Combat / Restoration) |
| **Role** | DPS — Leveling |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71309 (2026-12-08 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

The Balance leveling build the open leveling search found on 2026-11-22: every legal 51-point build with no tree rule, searched at level 60 in the fight lab (this project's solo leveling simulator: same-level mobs, eating, drinking and deaths included) playing the balance-dps rotation, the winner picked by a race at levels 20-60 among the level-60 finalists (fightlab/fl_open_search.py); the talent order is the stats model's (balance-dps). +0.5% faster per kill than balance-open-leveling, the fastest of our leveling builds in that race.

## Point allocation

### Balance (36)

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
| **Vengeance** | 5/5 | changed | Increases the critical strike damage bonus of your Arcane and Nature spells by 100%. |
| **Eclipse** | 3/3 | **NEW** | Increases the critical strike chance of your Wrath spell by 20%, and your Wrath spell reduces the cast time of your next 2 Starfire spells by 0.50 sec. Stores up to 4 charges. Lasts 15 sec. |
| **Nature's Grace** | 1/1 | changed | All non-periodic spell criticals grace you with a blessing of nature, increasing your spellcasting speed and reducing your global cooldown by 10% for 3 sec. |
| **Overgrowth** | 1/2 | **NEW** | Increases the maximum number of targets you may have affected by Entangling Roots by 1. |
| **Moonkin Form** | 1/1 | changed | Shapeshift into Moonkin Form, increasing Arcane and Nature damage done by 10%, Omen of Clarity's chance to trigger by 100%, Armor contribution from items by 360%, and all party or raid members within 45 yards have their Critical Strike chance increased by 3%. Also protects the caster from Polymorph effects and prevents the use of healing spells.  The act of shapeshifting frees the caster of Polymorph and Movement Impairing effects. |

### Feral Combat (0)

*No points.*

### Restoration (15)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Heart of the Wild** | 1/5 | changed | Increases your Intellect by 2%. In addition, while in Bear Form or Dire Bear Form your Stamina is increased by 4% and while in Cat Form your Strength is increased by 2%. |
| **Nature's Focus** | 5/5 | changed | Gives your Arcane and Nature spells a 70% chance to not lose casting time when you take damage. |
| **Natural Shapeshifter** | 1/3 | moved | Reduces the mana cost of all shapeshifting by 10%. |
| **Naturalist** | 5/5 | **NEW** | Reduces the cast time of your Healing Touch and Wild Growth spells by 0.5 sec and increases all damage you deal by 10%. |
| **Reflection** | 3/3 | changed | Allows 50% of your Mana regeneration to continue while casting. |

## Leveling order

| Levels | Tree | Talent | Pts | Running total |
|---|---|---|---|---|
| 10-14 | Balance | Starlight Wrath | 5 | 5/0/0 |
| 15-16 | Balance | Moon and Stars | 2 | 7/0/0 |
| 17-19 | Balance | Moonglow | 3 | 10/0/0 |
| 20-21 | Balance | Nature's Majesty | 2 | 12/0/0 |
| 22 | Balance | Nature's Splendor | 1 | 13/0/0 |
| 23-24 | Balance | Improved Entangling Roots | 2 | 15/0/0 |
| 25-29 | Balance | Vengeance | 5 | 20/0/0 |
| 30-32 | Balance | Eclipse | 3 | 23/0/0 |
| 33 | Balance | Nature's Grace | 1 | 24/0/0 |
| 34-35 | Balance | Improved Starfire | 2 | 26/0/0 |
| 36 | Balance | Improved Entangling Roots | 1 | 27/0/0 |
| 37-39 | Balance | Genesis | 3 | 30/0/0 |
| 40 | Balance | Moonkin Form | 1 | 31/0/0 |
| 41 | Restoration | Heart of the Wild | 1 | 31/0/1 |
| 42-45 | Restoration | Nature's Focus | 4 | 31/0/5 |
| 46 | Restoration | Reflection | 1 | 31/0/6 |
| 47-51 | Restoration | Naturalist | 5 | 31/0/11 |
| 52-53 | Restoration | Reflection | 2 | 31/0/13 |
| 54-55 | Balance | Genesis | 2 | 33/0/13 |
| 56-57 | Balance | Nature's Reach | 2 | 35/0/13 |
| 58 | Balance | Overgrowth | 1 | 36/0/13 |
| 59 | Restoration | Nature's Focus | 1 | 36/0/14 |
| 60 | Restoration | Natural Shapeshifter | 1 | 36/0/15 |

## Core talents (priority order)

1. **Moonglow** — +2.7 s per kill at level 60 without it (removal, 3,000 fights).
2. **Naturalist** — +1.9 s per kill at level 60 without it (removal, 3,000 fights).
3. **Improved Starfire** — +1.6 s per kill at level 60 without it (removal, 3,000 fights).
4. **Nature's Focus** — +1.6 s per kill at level 60 without it (removal, 3,000 fights).
5. **Reflection** — +1.6 s per kill at level 60 without it (removal, 3,000 fights).
6. **Moonkin Form** — +1.3 s per kill at level 60 without it (removal, 3,000 fights).

## Leveling rotation

Not simulated in the fight lab; the class's leveling priority is on the [leveling rotation page](../rotation.md).

## Notes

- 2026-11-21: leveling filler pass (fightlab/fl_filler_pass.py, 1500 fights a level): points that measured nothing, or held a tier open, moved: Gift of Nature to Insect Swarm at 60 (no loss: +0.1% seed 3, +0.1% seed 4, level-weighted time per kill); Insect Swarm to Heart of the Wild at 60 (tie-break: -0.1% seed 3, -0.1% seed 4, level-weighted time per kill). Earlier: 2026-11-21: undone from the leveling filler pass: Gift of Nature back at 60 (it held Heart of the Wild). Its value is one the fight lab cannot see (the stats model's kinds, scorer/kinds.json: travel, control, escape), so the lab's times, a gain or a tie, do not weigh it against the talent that took its point (the audit session's ruling). 2026-11-21: leveling filler pass (fightlab/fl_filler_pass.py, 1500 fights a level): points that measured nothing, or held a tier open, moved: Gift of Nature to Heart of the Wild at 60 (no loss: -0.1% seed 3, +0.0% seed 4, level-weighted time per kill). Earlier: 2026-11-21: undone from the leveling filler pass: Natural Shapeshifter back at 59 (it held Genesis). Its value is one the fight lab cannot see (the stats model's kinds, scorer/kinds.json: travel, control, escape), so the lab's times, a gain or a tie, do not weigh it against the talent that took its point (the audit session's ruling). 2026-11-20: leveling filler pass (fightlab/fl_filler_pass.py, 1500 fights a level): points that measured nothing, or held a tier open, moved: Bloom to Genesis at 59 (tie-break: -0.0% seed 3, -0.1% seed 4, level-weighted time per kill); Heart of the Wild to Gift of Nature at 60 (no loss: +0.0% seed 3, +0.0% seed 4, level-weighted time per kill). Earlier: 2026-11-18: leveling filler pass (fightlab/fl_filler_pass.py, 1500 fights a level): points that measured nothing, or held a tier open, moved: Ferocity to Genesis at 56 (no loss: -0.1% seed 3, +0.0% seed 4, level-weighted time per kill). Earlier: 2026-11-17: leveling filler pass (fightlab/fl_filler_pass.py, 1500 fights a level): points that measured nothing, or held a tier open, moved: Genesis to Vengeance at 55 (tie-break: -0.2% seed 3, -0.2% seed 4, level-weighted time per kill); Ferocity to Vengeance at 58 (tie-break: -0.1% seed 3, -0.1% seed 4, level-weighted time per kill); Ferocity to Vengeance at 57 (tie-break: -0.1% seed 3, -0.1% seed 4, level-weighted time per kill); Subtlety to Heart of the Wild at 60 (no loss: -0.0% seed 3, +0.0% seed 4, level-weighted time per kill); Natural Shapeshifter to Bloom at 59 (no loss: +0.0% seed 3, +0.0% seed 4, level-weighted time per kill).
- Race at levels 20-60 (seed 3, 3,000 fights per level; level-weighted seconds per kill, lower is faster): this build 31.40; balance-open-leveling 31.57, opt-balance-dps-leveling-st 32.19. The search simulated 49,461 builds.
- Fight-lab numbers are a model of the beta (the assumptions in fightlab/tables.py), not in-game measurements.
- 2026-12-04 (repair_builds.py, client build 1.60.1.71139 trees): 36/0/15 -> 36/0/15; Improved Wrath -> Starlight Wrath (renamed); Improved Moonfire -> Moon and Stars (renamed); Improved Starfire 5 -> 2 (rank cap); Moonfury 5 gone; +1 Improved Entangling Roots (tier gating for Moonkin Form); +1 Improved Entangling Roots (tier gating for Moonkin Form); +1 Improved Entangling Roots (tier gating for Moonkin Form); +1 Genesis (back into Balance); +1 Genesis (back into Balance); +1 Nature's Reach (back into Balance); +1 Nature's Reach (back into Balance); +1 Overgrowth (back into Balance); order dropped (order_repair.py) (refill: the balance-dps model, leveling-st).
- 2026-12-04 (order_repair.py, page audit C1): the order lost in the 2026-10-03 repair is the fastest of three the fight lab raced (the balance-dps rotation, seed 3, 3000 fights per level, levels 20-60 weighted by level): stats model 28.9 s per kill; own tree first 29.4 s; own tree last 30.3 s.

## Open questions (verify in the live game)

- An open-search Balance leveling build: check it while leveling at launch.

## Sources

- <https://talentsforever.com/druid>
- <https://talentsforever.com/druid/60/5332200105501351--51531-12>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
