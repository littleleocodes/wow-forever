# Fire mage: our raid pick against the official simulator's Fire preset (2026-12-10)

The user's question, relayed by the Delegator: "How does our Fire mage build and gear list and talents and rotation compare to WoWSims.com?"
This is read-only: nothing was adopted or written to a page, list or rotation.

## Setup

- The page setting is `page_setting.page_config`: a full raid, 180 s fights (±15 s), execute phases, a Beast target, and our entry's consumables.
- 10,000 fights a cell, on seeds 1 and 2.
- Simulator pin 14ebe8735 (client 1.60.1.71346). Racials off.
- Script: `fire_vs_preset_1210.py` (`--race`, `--extra` for the imbue scrolls, `--pool`). Record: `fire-vs-preset-1210.json`.
- Their rotation is `ui/specs/mage/dps/apls/deepFire.apl.json` at the pin. It was converted fresh with trainer ranks, and the conversion equals our committed copy.

| | Talents | Rotation | Gear |
|---|---|---|---|
| Ours (page) | `0502052001002-55500001230123031-003` | `raidsim/apls/mage/fire-raid-raid.apl.json` | True Pre-BiS, `tiers/mage-fire-prebis.gear.json` |
| Theirs ("Fire" build) | `0502052001001-55500001230133031-003` | deepFire | `preraidFire.gear.json`, plus Scroll of Imbue Greater Flame |

## 1. The 2x2x2 table (DPS, seed 1 / seed 2)

Our consumables, no imbue scroll:

| Talents | Rotation | Our gear | Their gear |
|---|---|---|---|
| ours | ours | **945.08 / 945.19** | 935.65 / 935.02 |
| ours | deepFire | 943.01 / 942.25 | 933.79 / 932.92 |
| preset | ours | 944.85 / 944.58 | 935.06 / 934.52 |
| preset | deepFire | 942.30 / 941.36 | 932.33 / 931.85 |

Their whole Fire build is their talents, deepFire, their gear and the Greater Flame scroll they ship with it. It does **944.43 / 943.95**.
Our page pick does 945.08 / 945.19, which is +0.07% / +0.13%. **The two are level**, inside the 0.5% bar.

- **Rotation:** ours is +0.22% / +0.31% ahead of deepFire in our gear, and +0.20% / +0.23% in theirs.
- **Talents:** ours and the preset tie, +0.02% / +0.06% for ours. They are within 0.1% in every cell.
- **Gear without the scroll:** our set is +1.0% / +1.1% ahead of theirs.
- **Gear with the scroll:** the scroll is a consumable that works on staves only. On their staff it closes that gap and more (next section).

## 2. Gear

Their preraidFire set differs from our True Pre-BiS Fire set in only two places:

- **Weapon:** their Elemental Mage Staff (Spellblasting) against our Sageblade (Revelation) plus Tome of Fiery Arcana (Wisdom).
- **Trinkets:** the same two trinkets, in swapped slots.

Every other slot holds the same item and enchant, and every item of their set is in our True Pre-BiS pool (`--pool`).

Single swaps, with our talents and our rotation:

| Variant | s1 | s2 | Against our set |
|---|---|---|---|
| our set (page) | 945.08 | 945.19 | — |
| our set, their trinket order | 945.42 | 945.48 | +0.04% / +0.03% |
| our set, their staff | 936.22 | 936.31 | −0.94% / −0.94% |
| our set, their staff + Scroll of Imbue Greater Flame | 948.34 | 948.44 | **+0.34% / +0.34%** |
| our set, our Sageblade + Scroll of Imbue Spark | 945.08 | 945.19 | ±0 (bit-identical) |
| their set + Greater Flame, our talents and rotation | 947.77 | 947.13 | +0.28% / +0.20% |

The preset's talents give the same picture: with their staff and the scroll, 947.58 / 948.00.

What the swaps show:

- **The scroll is the whole difference.** Scroll of Imbue Greater Flame (277500, a mage scroll for staves, +20 Fire power, a second main-hand imbue next to Wizard Oil) is what their Fire build carries. None of our mage entries has a scroll.
  - On their staff it is worth +1.3%.
  - The staff with the scroll beats our sword and tome by 0.34% on both seeds. That is under the 0.5% bar, so it is **not a finding**, and no list changes.
  - Scroll of Imbue Spark fits a one-hand sword like our Sageblade, but changes nothing for a caster: the run is bit-identical.
- **A lead, not measured:** the mage imbue scrolls (Greater Flame, Greater Frost, Precision, Spellbreak) are a consumable choice that no mage entry, gear list or GearCheck value considers. Every one of them needs a staff, so they could change the weapon choice on staff-capable lists. This belongs in the combined gear run.

## 3. Rotation, line by line

Both rotations are the same list apart from four lines. Ours was re-based on deepFire on 2026-10-31, at 54ceac638 (pass 11 of `mage/research/raid/raidsim/fire-raid-rotation-search.json`, +2.8%). The other six priority lines and the Evocation group are identical.

| Line | Ours | deepFire | Source and measured value |
|---|---|---|---|
| Ice Barrier (pre-pull at −2 s, refresh when Frigid Power < 2 s) | yes, guarded by "Ice Barrier is known" | no | Added to every mage rotation on 2026-11-20 (1e8bb79c). The Fire build has no Ice Barrier, so it is never cast and the line is inert. |
| Major Mana Potion at the top | yes | no explicit line (their potion goes through "autocast other cooldowns") | Rotation search pass 13 (2026-11-01): +0.41% / +0.33% |
| Scorch to keep Fire Vulnerability: allowed while Scorch is casting below 2 stacks | 2 | 4 | Pass 14 (2026-11-03): +0.19% / +0.18% |
| "If mana < Pyroblast's cost: Evocation group" at the top | dropped | yes | Pass 15: +0.37% / +0.37% (our group stays, unreferenced) |
| Pre-pull: use Headmaster's Charge (item 13937) | no | yes | Upstream b45e7bb25, 2026-12-01. Neither set holds the item, so the line is inert. |

- The pass gains are each pass's own measurement, in the gear of their day. Today the whole difference is +0.2-0.3% (section 1).
- **deepFire's history upstream** (GitHub commits on the file):
  - 86612da04 and aa960157c, 2026-10-24;
  - f4c8d9108, 10-27;
  - bae8dd0eb, 10-29;
  - 9d028f332, 10-30 ("evocate later");
  - b45e7bb25, **2026-12-01**: the Headmaster's Charge pre-pull, the only change since our re-base.
- **Re-based since?** No, and there is nothing to re-base onto: today's conversion equals our 10-31 base apart from the inert pre-pull line.
- **What each presses** (full raid, casts a fight, seed 1). Ours, against their whole build:
  - Fire Blast 29.8 / 29.9;
  - Fireball 18.4 / 18.5;
  - Scorch 17.6 / 17.6;
  - Pyroblast 15.4 / 14.9;
  - Arcane Blast 8.6 / 8.4;
  - Arcane Missiles 6.3 / 6.2;
  - Combustion 1 / 1;
  - Evocation 0 / 0.17.

## 4. Talents

Ours is `0502052001002-55500001230123031-003`. The preset's is `0502052001001-55500001230133031-003`. They differ by one point:

| Talents | Our set, our rotation | Their set, our rotation | Our set, deepFire |
|---|---|---|---|
| ours | 945.08 / 945.19 | 935.65 / 935.02 | 943.01 / 942.25 |
| preset | 944.85 / 944.58 | 935.06 / 934.52 | 942.30 / 941.36 |
| difference | +0.02% / +0.06% | +0.06% / +0.05% | +0.08% / +0.09% |

The point is a tie in both sets, both ways.

Their two "Skyborne" presets, with racials off:

| Talents | Rotation | Our set | Their set |
|---|---|---|---|
| Skyborne LT 180 `0502052011001-54500001230133031-003` | ours | 936.61 / 935.25 | 927.44 / 926.79 |
| Skyborne LT 180 | deepFire | 933.67 / 933.18 | 924.27 / 925.02 |
| Skyborne GT 180 `0502052001002-54500001230133031-003` | ours | 936.66 / 935.53 | 926.99 / 927.10 |
| Skyborne GT 180 | deepFire | 934.78 / 935.51 | 925.46 / 925.52 |

Both Skyborne presets run 0.9-1.1% behind ours in either set.
- Both take a point out of the second Fire talent (5 -> 4).
- LT 180 also moves an Arcane point.
- With racials off, nothing in our setting rewards those points.

## 5. Their site's settings against our page setting

| | Our page setting | Their Fire build's defaults |
|---|---|---|
| Fight | 180 s ±15 s, execute phases | 180 s ±5 s, execute at 20% / 35% |
| Raid buffs | full: every raid buff and debuff the simulator has, minus the spec's own | Arcane Intellect, Mark of the Wild, Fortitude, Prayer of Spirit, Moonkin Aura |
| Party and individual buffs | full | Mana Spring, 1 Mana Tide, Dark Inspiration 5, Blessing of Kings, Blessing of Wisdom, 1 Innervate |
| Debuffs | full | Curse of the Elements, Judgement of Wisdom |
| Consumables, in both | Flask of Supreme Power, Lobster Stew, Wizard Oil, Major Mana Potion, Greater Arcane Elixir, Greater Mageblood | the same |
| Consumables, only ours | Elixir of Fire Power, Elixir of the Mongoose, Cerebral Cortex Compound, Demonic Rune | — |
| Consumables, only theirs | — | Elixir of the Whale, Elixir of the Phalanx, Scroll of Imbue Greater Flame |
| Reaction time | 200 ms | 150-350 ms |
| Channel clip delay | 100 ms | 100-250 ms |
| Distance | 20 yd | 20 yd |
| Professions | Alchemy, Tailoring | Engineering, Tailoring |
| Race | Troll, racials off | the player's pick (racials on) |
| Target | Beast (the page target) | the encounter's default target |

The site's numbers for the same build will read lower than our pages: lighter buffs and debuffs, racials on. Every table above runs in our page setting, so all four combinations are compared on the same fights.

## Verdict

- **Overall:** our Fire page pick is level with the official simulator's Fire build (+0.07% / +0.13%).
- **Rotation:** ours is 0.2-0.3% ahead, from three tuned lines.
- **Talents:** they tie.
- **Gear:** their gear differs in the weapon only. Their staff plus the Greater Flame scroll beats our sword and tome by 0.34% on both seeds. That is under the bar, so nothing changes; the mage imbue scrolls go to the combined gear run as a lead.
- **Findings over 0.5% on both seeds:** none.
