# Optimizer — Shadow leveling/raid: Shadow Word: Pain 28%, Mind Blast 27%, Mind Flay channel 30% (talent), wand 10%, Smite 5% before 20 (leveling-st) — 16/2/33

*[Priest](../../../README.md) · [Leveling and solo play](../README.md) · WoW: Forever — proposed*

| | |
|---|---|
| **Build** | 16/2/33 (Discipline / Holy / Shadow) |
| **Role** | DPS — Leveling |
| **Status** | Draft |
| **Data** | WoW: Forever beta client build 1.60.1.71139 (2026-12-04 snapshot in `_reference/data/forever-talents/`) — **subject to change before launch** |

## Summary

Produced by the stats model (`_reference/data/scorer/`) for spec model `shadow-dps` and profile `leveling-st`: score +54.6% (time-per-kill saved vs. no talents). Every number behind it is in the effect files (tooltip-parsed or hand-entered with its arithmetic); change those, not this build.

## Point allocation

### Discipline (16)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Twin Disciplines** | 5/5 | **NEW** | Increases the damage and healing of your instant cast spells by 5%. |
| **Wand Specialization** | 2/2 | changed | Increases your damage with Wands by 25%. |
| **Mental Strength** | 3/5 | changed | Increases your total Intellect by 6%. |
| **Inner Focus** | 1/1 | changed | When activated, reduces the Mana cost of your next spell by 100% and increases its critical effect chance by 25% if it is a non-periodic spell and capable of a critical effect. |
| **Meditation** | 3/3 | changed | Allows 50% of your Mana regeneration to continue while casting. |
| **Mental Agility** | 2/3 | changed | Reduces the mana cost of your Smite, Holy Fire, and instant cast spells by 7%. |

### Holy (2)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Twilight Focus** | 2/3 | **NEW** | Gives your spells a 47% chance to not lose casting time when you take damage. |

### Shadow (33)

| Talent | Pts | vs Classic | Effect at this rank |
|---|---|---|---|
| **Spirit Tap** | 5/5 | changed | Gives you a 100% chance to increase your Spirit by 100% for 15 sec after killing a non-trivial target or when an enemy afflicted by your Vampiric Embrace dies. For the duration, 50% of your Mana regeneration will continue while casting. |
| **Shadow Focus** | 5/5 | changed | Improves your chance to hit with Shadow spells by 5%. |
| **Blackout** | 5/5 | moved | Gives your Shadow damage spells a 10% chance to stun the target for 3 sec. |
| **Shadow Reach** | 2/2 | changed | Increases the range of your offensive Shadow spells by 20%. |
| **Improved Mind Blast** | 1/5 | changed | Reduces the cooldown of your Mind Blast spell by 0.5 sec. |
| **Mind Flay** | 1/1 | changed | Assault the target's mind with Shadow energy, causing 63 Shadow damage over 3 sec and slowing their movement speed by 50%. |
| **Improved Mind Flay** | 2/2 | **NEW** | Each instance of damage of Mind Flay deals 20% more damage than its previous instance of damage. |
| **Vampiric Embrace** | 1/1 | changed | Afflicts your target with Shadow energy that causes all party members to be healed for 10% of any Shadow spell damage you deal for 30 sec. You receive 100% increased healing on yourself from this effect. |
| **Shadow Weaving** | 3/3 | changed | Your Shadow damage spells have a 100% chance to increase the Shadow damage the target takes from you by 2% for 15 sec, stacking up to 5 times. |
| **Early Demise** | 2/2 | **NEW** | Increases Shadow Word: Death's critical strike chance on targets at or below 20% health by 30%. |
| **Darkness** | 5/5 | changed | Increases your Shadow damage done by 10%. |
| **Shadowform** | 1/1 | changed | Assume Shadowform, increasing your Shadow damage by 10%, reducing the Mana cost of all Shadow spells by 50%, increasing the critical strike damage bonus of your Shadow spells by 100%, and reducing Physical damage taken by you by 15%. However, you may not cast healing spells while in this form. |

## Leveling order

| Levels | Tree | Talent | Pts | Running total |
|---|---|---|---|---|
| 10-14 | Shadow | Spirit Tap | 5 | 0/0/5 |
| 15-19 | Shadow | Shadow Focus | 5 | 0/0/10 |
| 20 | Shadow | Mind Flay | 1 | 0/0/11 |
| 21-22 | Discipline | Wand Specialization | 2 | 2/0/11 |
| 23-25 | Discipline | Twin Disciplines | 3 | 5/0/11 |
| 26-28 | Discipline | Mental Strength | 3 | 8/0/11 |
| 29-30 | Discipline | Twin Disciplines | 2 | 10/0/11 |
| 31-32 | Discipline | Mental Agility | 2 | 12/0/11 |
| 33-35 | Discipline | Meditation | 3 | 15/0/11 |
| 36 | Discipline | Inner Focus | 1 | 16/0/11 |
| 37-38 | Holy | Twilight Focus | 2 | 16/2/11 |
| 39-40 | Shadow | Shadow Reach | 2 | 16/2/13 |
| 41-43 | Shadow | Blackout | 3 | 16/2/16 |
| 44-46 | Shadow | Shadow Weaving | 3 | 16/2/19 |
| 47-48 | Shadow | Blackout | 2 | 16/2/21 |
| 49 | Shadow | Improved Mind Blast | 1 | 16/2/22 |
| 50 | Shadow | Vampiric Embrace | 1 | 16/2/23 |
| 51-52 | Shadow | Improved Mind Flay | 2 | 16/2/25 |
| 53-54 | Shadow | Early Demise | 2 | 16/2/27 |
| 55-57 | Shadow | Darkness | 3 | 16/2/30 |
| 58 | Shadow | Shadowform | 1 | 16/2/31 |
| 59-60 | Shadow | Darkness | 2 | 16/2/33 |

## Core talents (priority order)

1. **Shadowform** — Removing it costs 17.3 points of score in this model.
2. **Improved Mind Flay** — Removing it costs 2.9 points of score in this model.
3. **Darkness** — Removing it costs 2.7 points of score in this model.
4. **Shadow Weaving** — Removing it costs 2.0 points of score in this model.
5. **Mind Flay** — Removing it costs 1.4 points of score in this model.
6. **Spirit Tap** — Removing it costs 1.3 points of score in this model.
7. **Shadow Focus** — Removing it costs 1.3 points of score in this model.
8. **Early Demise** — Removing it costs 1.1 points of score in this model.

## Leveling rotation (fight lab)

Single-target leveling fights against normal mobs of your level: Power Word: Shield and Inner Fire before the pull, Mind Blast at 30 yd, Shadow Word: Pain, Mind Flay channels (50% slow) and Mind Blast on cooldown while the mob walks in and once it is on you (the shield stops pushback while it holds), Vampiric Embrace and Devouring Plague heal, Shadow Word: Death below 20%, wand to finish without overkill; Psychic Scream when health runs low. Between fights: 2 s loot, 6 s travel, Renew (not in Shadowform), conjured water below 35% mana, food below 65% health; a death costs 90 s.

**Tuned rules** (`fightlab/rotation_opt.py`, 2026-11-15, on top of the priority below): SHIELD_BELOW = 0.5; never cast Devouring Plague; never cast Smite; eat below 40% health; drink below 15% mana; WAND_BELOW = 0.3. Together +29.9% time per kill saved for `shadow-open-leveling` (level-weighted, a third seed of 3000 fights per level).

What this build casts per kill ([report](../fightlab/shadow-dps.md), all leveling builds: [leveling rotations](../rotation.md)):

| Ability | L20 casts/kill | L30 casts/kill | L40 casts/kill | L50 casts/kill | L60 casts/kill | Damage at L60 |
|---|---|---|---|---|---|---|
| Mind Flay | 2.1 | 2.3 | 3.0 | 2.7 | 2.6 | 46% |
| Mind Blast | 2.0 | 2.2 | 2.1 | 2.2 | 1.3 | 20% |
| Shadow Word: Pain | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 16% |
| Shadow Word: Death | 0.0 | 0.0 | 1.0 | 1.0 | 0.8 | 17% |
| Vampiric Embrace | 0.0 | 0.0 | 0.0 | 0.9 | 0.6 | 0% |
| Wand | 4.0 | 5.0 | 2.6 | 3.1 | 0.5 | 1% |
| Power Word: Shield | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0% |
| Psychic Scream | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0% |
| Flash Heal | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0% |

## Notes

- Report: priest/research/talents/forever/optimizer/shadow-dps-leveling-st.md
- 2026-11-06 (order_repair.py, page audit K5, user decision: a spec takes its signature talent as early as its tree allows): Mind Flay at 20 (was 50); the tree's points above it come forward in the order they had, every other point keeps its place in line. Not raced here.

## Open questions (verify in the live game)

- Hand-entered effect values (see the manual effect file) are the weakest inputs — verify the ones this build leans on.

## Sources

- <https://warcraftforever.games/talents/priest>

---
*Generated from `builds.json` by `_reference/data/render_builds.py` — edit the JSON, not this file.*
