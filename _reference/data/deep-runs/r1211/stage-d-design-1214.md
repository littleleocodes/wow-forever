# Stage D: design (2026-12-14; approved by the Delegator the same day with the readings corrected below; launches after the E-lite push)

**The Delegator's answer (2026-12-14):** approved. The page setting for all lists; four confirmed per slot (12,000 fights, seeds 1 and 2,
seed 3 on a swap); an effect within 2 SE of 0 stored with "noise": true (GearCheck counts it as 0, "effect too small to measure"); no
item_effects for healers (a known gap for the stage E texts: a healer's effect item keeps its "*"); stop 2 (a candidate 0.2% or more ahead
of a Best on both seeds) goes to the Delegator with its block, both seeds and its items, no adoption in D; fresh_gate with the new checks
(alts, effects, first) fatal at the end. Readings corrected in section 4.

**Code (2026-12-14):** `d_blocks.py` (blocks, set sha, the record's reader), `deep-runs/r1211/d_slots_1214.py` (the pass),
`deep-runs/r1211/d_effects_1214.py` (item_effects), `gear_tables.ranked_alts` and `carry_stale` (D first, only while its set is
unchanged; a held candidate never shown), `characters/addon_values.item_effects` (the export, only current points), `raidsim/fresh_gate.py`
(first, alts, effects), `d_blocks_tests.py` (22 cases), `deep-runs/d_lane_1214.sh` (the lane).

**One change to the item_effects method (section 2, step 1):** the reference is the slot's best item without an effect, by the point's
weights, not an empty slot: a whole weapon taken out breaks the stat weights' linear model. Empty only for a relic slot with no
effect-free relic. The stat difference between the item and the reference is what step 2 subtracts.

D starts the moment E-lite is pushed. Base: that push. D adds second and third choices and item effects. It changes no first choice
(section 5 says how that is held).

## 1. The one-slot pass: 2nd and 3rd choices

**Scope.** Every list block a page or GearCheck shows: 179 blocks.
- Damage, 31 specs x 5 blocks = 155: Easy Pre-BiS, True Pre-BiS, True BiS, and the no-PvP versions of the last two.
- Tanks, 3 x 3 = 9.
- Healers, 5 x 3 = 15.

The honor-rank variants print a line, not a table: no 2nd or 3rd for them.

**Method.** slot_pass_1127.one_list's candidates and races, in record-only mode (its --dry-run path: no adoption, no set file, no
make_lists.mark or redescribe). Per block and slot:
- Candidates:
  - the block's own pool (forced_slot_1201.OwnPool: its no-PvP and rank switches; Alliance only);
  - the top 20 by the set's weights, plus up to 5 with an item effect, plus up to 3 with hit when the set is under its cap;
  - the set's other items left out, unique keys honored, the slot's enchant by gear_tiers.item_enchant;
  - list_guard and wear_check on every variant;
  - weapons keep the set's setup.
- Damage, in the page setting (page_setting.page_config with the block's bag and target type, as forced_slot_1201 did; not the
  list-maker setting):
  - pre-screen at 1,000 fights, seed 1;
  - those within 1.0% go to 3,000;
  - the best four per slot go to 12,000 fights on seeds 1 and 2, all on the same fights;
  - seed 3 when the 2nd and 3rd swap between the seeds.
- Tanks: tank value against the tank's reference; the same steps with the -0.3% screen line.
- Healers: slot_pass_heal_1127's method, record-only. Capacity screen on 200 seeds paired with the shown set, the best four per slot
  verified on heal_gear's 1,000 verify seeds.

**Record.** Per block, deep-runs/d1214/slots-d.json holds:
- the set path, its content_sha (with the hunter's bag), the pin and the rotation sha;
- per slot, every candidate's gains by seed and its evidence label.

**Reader.** gear_tables.ranked_alts reads D's record first, ahead of the forced, exact, auction and 11-27 records. Only a block whose
content_sha equals the set on disk counts. The addon_guide export takes the same ranked_alts.

**How the carry rule ends.** When every block has a current D record:
- WOW_FOREVER_CARRY is left unset. carry_stale is then False everywhere, CARRY_NOTE and "not measured again yet" leave the pages, and
  the guide's second_none "not measured again" value goes.
- The fresh_gate "alts" check fails when any shown block lacks a D record whose content_sha matches its set. With carry off, that is
  the guard that a 2nd never sits beside a Best it was not raced against.
- The gear_tables carry code stays for the next remake.

## 2. item_effects

**Which items.**
- Every item with a simulator-modelled effect (effects_inventory "modelled": a proc, an on-use, or a conditional equip) that appears
  in any guide-export list (1st, 2nd, 3rd) or in the class's pool at the point's list. In practice:
  - trinkets, weapons, rings, necks, backs, relics;
  - plus the 7 effect-only relics (idols, librams, totems; levels_cover's "with item effects (full E)").
- Items whose effect upstream leaves to manual implementation ("skipped") get no number. They are listed as "not modelled", and
  GearCheck keeps its "not counted" line for them.

**How an effect becomes stat points.** At each gear point, in the point's set (the set addon_values reads):
1. Race the set with the slot holding the item against the set with the slot empty: 12,000 fights, seeds 1 and 2, the page
   setting, the same fights.
2. Subtract the item's stats at the point's weights: effect = delta - sum(w_stat x stat). Rings and trinkets use the slot whose
   current item is weaker by the weights.
3. Divide by the point's unit-stat weight to get points of the unit stat (attack power, spell power, or the tank's Stamina share).
4. Carry the error: the two seeds' gap plus the weights' standard errors (raidsim/weight-errors.json). An effect within 2 errors of 0
   is stored with "noise": true. GearCheck then reads it as 0 and says the effect is too small to measure.
5. On-use effects are measured as the rotation uses them ("use every other cooldown" or its own line). The record says which.

**Which gear points.** The points GearCheck already values:
- damage: True Pre-BiS and Easy Pre-BiS;
- tanks: tank value.

Not measured:
- healers (the healer lab plays no item effects);
- leveling (the fight lab plays none).

GearCheck keeps "not counted" there.

**What GearCheck reads.** Key `item_effects` in forever-gear-values.json (agreed with Addons on Dec 11 as "each effect's worth in
points of the unit stat"). Proposed shape, to clear with Addons through you before export:
```
"item_effects": {"<class>|<spec>[|tank]": {"<point label>": {"<item id>": {
   "points": 41.2, "se": 6.1, "noise": false, "kind": "proc|use|equip", "unit": "attack_power",
   "set_sha": "...", "pin": "9774cb963"}}}}
```
Items not modelled go in a top-level `item_effects_not_modelled: [ids]`.

The 7 relics: once they have numbers, the Levels export lets them in (levels_cover's RELIC reason goes), as a full E item.

## 3. Holds and gates

**At D's start:** fresh_gate passes. A snapshot is taken of:
- every list block's first-choice ids and every set file's content_sha;
- the page records' and the tier record's shas.

**At D's end, all fatal:**
- **first_choices_unchanged:** the snapshot against the disk. The fresh_gate "first" check fails on any difference.
- **fresh_gate with two new checks:**
  - "alts": every shown block's D record matches its set;
  - "effects": every item_effects point's set_sha and pin match the tier record and the disk.
- **gear_check --lists-final.**
- **page_lint --pushed.**
- **The guide export's checks:** Levels cover, vendors Alliance-only, and the rest from E-lite.

**Stops:**
1. **The control** after the first three blocks of each kind (damage, tank, healer). Dropped variants are screened at 3,000; one at
   the race line or better widens the window (as 11-27).
2. **Any candidate 0.2% or more ahead of the shown Best on both seeds** (a missed first choice). It is held and listed with its
   seeds; the page keeps its Best, and the slot shows the remaining candidates as 2nd and 3rd. Whether a make takes it is your call,
   and the user's if it changes what they play.
3. **The item_effects shape**, cleared with Addons through you before the export.
4. **Before render** (also the count of set pieces item_effects skipped because another piece of their set is worn, the Delegator's
   addition of 2026-12-14; the known gaps are listed in stage-e-texts-1214.md):
   - counts of slots whose 2nd or 3rd changed;
   - the end of the carry (stale slots before and after: 0);
   - each fatal check's count.
5. **The push**, on your word, of the commit you name.

## 4. What the full E then adds

- **Levels full-E shapes:**
  - dungeons with min/max levels (plus `levels_estimated`), zone and map;
  - a top-level `objects` (dungeon chests, the Gordok Tribute);
  - `basis` on drop sources only;
  - a vendor `cost` for currency items (Tarnished Undermine Reals);
  - npc `summon` for Hel'nurath and Darkreaver only.
- **Chains:**
  - the 8 Alliance chains, 28 steps, in each class's Levels file, in the shape Addons accepted;
  - check() fatal: total == len(steps); every step's quests in `quests`; `last` in the final step; every source's `chain` exists;
    `after` in that chain; every `kills` id in `npcs` with its dungeon;
  - Tier 0.5 summons as drop sources with `chain` + `after`;
  - `after` once the 5 reads settle it.
- **The summon field:** as above. No `summon` on the Tier 0.5 summons.
- **The five wings** (the Delegator's reading): the five NPCs that fell to "either wing" in Addons' preliminary dry run (Lord
  Hel'nurath, Isalien, Postmaster Malown, Jarien, Sothos). Addons places them in its own wing table in its full-E build. No wing field
  from us.
- **Neutral words for unnamed dungeon drops** (the Delegator's reading): Addons' wording in its reader; we export nothing for them
  ("a drop in Dire Maul (no single creature named)" was offered as a suggestion).
- **Everything at 60** (the Delegator's reading): an add-on change, the Everything view at 60 also offering the spec's list items, scored
  and sourced from the guide (Addons' ScoreListItem). Not every list item into the Levels files: PvP, raid, world-boss and chain items
  stay out of Levels as decided (chain rewards get their chain block). Our part: the guide export is complete.
- **Unavailable marks** (the Delegator, 2026-12-14, moved here from E-lite with both of its rules):
  - (a) a source is marked unavailable only where every item it gives is closed; otherwise only the item is marked;
  - (b) a post step after the Levels files writes `unavailable_items`, then one more guide export.
- **Kept from E-lite's design for the full E:**
  - placement below the Easy point;
  - Intellect's value by the player's own Intellect;
  - a use-effect trinket's worth, which is item_effects.

## 5. Where D could touch a first choice, and how it's held

- **The slot pass's adoption:** off (record-only mode). The first_choices_unchanged check is fatal.
- **A 2nd ahead of the Best:** within the 0.2% bar it reads "about the same". Beyond it, stop 2: held, not shown above the Best.
- **Enchants:** D keeps each slot's enchant; no pair_enchants.
- **item_effects:** they change GearCheck's in-game verdicts (an effect item can outrank a stat item on the player's screen), never
  the lists or the pages. Rows where GearCheck's order of a list's 1st and its 2nd would flip are counted at stop 4.
- **Page and tier records:** D writes neither. The snapshot shas guard them.

## 6. Estimates

Measured cost of the last record-only passes: about 1 minute a block with one round (slot-pass-main7: 7 blocks in 7 minutes). D's
confirmation of four per slot on two seeds costs more.

| Part | Full power (game closed) | Low power (game open, mask 3) |
|---|---|---|
| Damage, 155 blocks (about 3-4 min each) | 8-10 h | 28-35 h |
| Tanks, 9 blocks | 45 min | 2.5 h |
| Healers, 15 sets (about 10-12 min each) | 2.5-3 h | 9-10 h |
| item_effects (about 25-40 items a spec point) | 1.5-2 h | 5-7 h |
| Gates, guide export, render, lint | 1 h | 2 h |
| **Total** | **about 14-17 h** | **about 45-55 h** |

Code first, my time: about 2-3 h. That covers:
- record-only mode through the page setting;
- D's record and the ranked_alts reader;
- item_effects measuring and export;
- the alts, effects and first checks in fresh_gate, with tests.

The two parts run in the order damage, tanks, healers, item_effects, and are resumable per block.
