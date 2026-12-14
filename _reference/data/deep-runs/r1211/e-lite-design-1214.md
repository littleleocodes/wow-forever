# E-lite: design draft (2026-12-14, for the Delegator's answer; nothing launched)

Order agreed: E-lite now, then D (2nd and 3rd choices, item_effects), then the full E. Base: pages-1211 at 9fef4517 (stage B, local).
What is not pushed yet: stage A (71e59900, 74512e45 and earlier local commits) and stage B. E-lite publishes both.

## 1. What E-lite publishes

- **Lists**: every main (Easy, True Pre-BiS from stage A; True BiS from stage B: 14 replaced, 16 refused, 1 the same), their versions
  (no-PvP, rank, carried Feral Combat bis-rank as recorded), the healers' and tanks' True BiS, Alliance only (the 124 pushed faction
  files removed in the same commit).
- **Page records** (`page_setting.py --stale`, every class): 26 entries are stale today, all from stage A's True Pre-BiS changes (16
  sets differ from origin/main: Balance, bear, BM/Survival, Marksmanship, Survival, Fire/Frost, Holy/Ret, Retribution, Combat daggers,
  Assassination/Subtlety, Elemental, Ele/Enh (an enchant only), Demonology, Destruction, Arms, Protection warrior). B does not move a page
  number: the pages rank in True Pre-BiS.
- **Then**: tiers (`ml_builds.py --rank`), signature verdicts, play check (raid picks), `page_stat_weights.py` for the picks whose set
  changed, GearCheck values (`addon_values.py`, with heal_values keeping `w` and `pct_per_unit`), the guide export (`addon_guide.py`)
  and Levels files, render (`render_modes.py`, `page_lint.py --pushed`), the stage E texts.
- **Gates**: lists-final (0 items of the wrong list, faction or profession), layout gate, play check, the fatal checks of section 4,
  `--list-stale` empty before render.

## 2. Where D's 2nd and 3rd choices are missing

The carry rule already in gear_tables (12-12, your interim export): a slot whose Best is the pushed page's item keeps its 2nd and 3rd;
a slot whose Best changed reads "not measured again yet", and the table carries CARRY_NOTE once. Pages: on (WOW_FOREVER_CARRY with
the pushed gear-links.json).

Gap found: the guide export (`addon_guide.py`, line 668) takes `ranked_alts` with no carry check, so GearCheck would show an old 2nd
next to a new 1st. E-lite: the same `carry_stale` test there; such a slot gets `second_none = "not measured again"` (a new value of a
field the add-on already reads) and no `third`. Count reported; the value agreed with Addons before export.

Consumables gains are covered by the same rule (`cons_stale`, "measured in the earlier set"), but see section 5: I propose to
re-measure instead, so no page carries that mark.

## 3. The weapon-variant notes (re-raced 02:21-02:23, read-only for the pages)

Both percents are page numbers in **True Pre-BiS** (the page setting), not True BiS: the variants have no True BiS list, and the mains
they compare with are True Pre-BiS too. B changed neither.

- **Fury two-hander**: arms-2h-raid, fury-open-raid 970.11 (969.44 / 970.78), against dual-wield 992.69 (its set unchanged since
  12-10 apart from the rules line; same pin, so the same number): **-2.3% stands**.
- **Combat daggers**: **not raced: the layout gate stopped it.** Stage A's daggers set (rogue:daggers) took Persuader (a mace,
  22384) in the off hand for Distracting Dagger (18392). The variant's own definition allows it (weapon-variants.json: off_types null,
  "any one-handed weapon"), the gate does not (layout_gate.FAMILY["daggers"]: both hands daggers). Two rulings of 2026-11-30 disagree;
  the pushed set satisfied both by chance. The ML record's keep_on_tie race puts the new set at 989.7 / 989.3 (+0.7% over the pushed
  982.4 / 983.0), so the note would read about -4.6% against Combat's 1037.3, not -5.3%.
  Your choice:
  (a) the gate follows the variant (main hand only, as for swords); the page line already says what the set holds ("dagger main hand,
      mace off hand"). Then the two-seed race, about 2 min. **My recommendation**: Backstab and Ambush need the main hand only.
  (b) the variant follows the gate (off_types [2]); remake rogue:daggers (about 15 min), guard, then the race.

## 4. Fatal checks: E-lite or the full E

E-lite carries (they guard what it publishes):
- every item on any guide-export list (1st, 2nd, 3rd, every spec) is in its class's Levels file (Bonecreeper Stylus 13938), counts
  before and after;
- the Levels files' first choices against the lists (Addons' count 447/651 Easy, 357/635 TPB, 354/635 True BiS), before and after;
- vendors: Alliance only (the lists are Alliance only): the export names the Alliance vendor; a fatal check that no exported vendor is
  Horde-only. No per-side fields, so none for Addons to read;
- the currency cost for the Tarnished Undermine Reals items (no copper price where the vendor sells for currency);
- the Levels Horde removal (457 items, accepted for E) and `unavailable_items` (Rockfury Bracers and the lords' items) with their marks;
- heal_values keeps `w` and `pct_per_unit` (byte-equal guard on the other fields).

The full E keeps: placement below the Easy point, a use-effect trinket's worth, Intellect's value by the player's own Intellect,
item_effects (D's export), and the quest-chain steps (waiting for the user's word on the chain picture).

## 5. Consumables

The counts a night do not depend on gear (durations and the clean night). The gains and their groups (Core, Worth it, Marginal) do:
all 35 were measured on 12-11/12 in the **pushed** True Pre-BiS sets (cons_measure_1211.py reads origin/main). 15 pages sit on a set
stage A changed (the 16 above without the daggers variant, which has no consumables section of its own). The whole first pass took 47
minutes; these 15 take about 25 at full power. E-lite re-measures them in the new sets (the tool takes the working tree's set and
entry), regroups, and no page carries "measured in the earlier set". The one-hour elixir counts (431ce7b2) stay.

## 6. The warrior tank's True BiS

The made set trades threat for damage taken: tank value 1.295 against the pushed set's 1.193 (threat 1,596 against 1,801 a second,
damage taken 189 against 240; two seeds). Under the True BiS table, the proposed words:

> This set takes about a fifth less damage than the earlier one (189 against 240 a second) and holds about a tenth less threat (1,596
> against 1,801). If your damage dealers outpace your threat, keep the higher-threat pieces: the 2nd best in each slot says what it
> gives up.

The bear's set gains both (threat 2,788 against 2,485, taken 430 against 414): no such line.

## 7. Time and stops

Full power (game closed), machine time: page records 45-60 min, play check about 1 h, consumables 25 min, stat weights for the
changed picks about 1 h, GearCheck values and guide export with the checks 30 min, render, lint and texts 30 min: **about 4-5 h**;
code for the carry in the export and the fatal checks about 2 h of my time first. Low power (the game open, mask 3): about 2.5x, 10-12 h.

Stops:
1. after the page records: any page pick that changes, with sizes (one that alters what the user plays goes to the user);
2. a play-check failure;
3. each fatal check's count before its fix;
4. before render: the diff summary and the cast lists for your read;
5. the push, on your word, of the commit you name.
