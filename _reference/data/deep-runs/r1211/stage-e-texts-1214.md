# Stage E texts owed (hand-kept, 2026-12-14)

The page and guide texts the Delegator has ordered for stage E, in one place. Each is written at render (E-lite or the full E) and checked
off here with its commit.

## From E-lite's reads

- (done in 7a029e98) **Combat daggers variant:** "dagger main hand, mace off hand", -4.6% against Combat.
- (done in 7a029e98) **Bear tank:** damage taken 414 -> 430 a second, threat about 12% higher.
- (done in 7a029e98) **Warrior tank True BiS:** drop "2nd best" from the words under the table.
- **second_none:** "not measured yet".
- **The Addons fallback rule:** as agreed with the Addons session.
- **Mongoose:** no caveat (it may cite "crit is one stat in Forever (Blizzard)").
- **Weapon oils:** "checked". **Sharpening stones:** "Kept (same item enchant as oils; not checked in game)". **Poisons:** unchecked.
- **Hunter consumables:** Flask of Distilled Wisdom moves from Marginal to Worth it on Survival and Beast Mastery/Survival (the quiver
  re-measure, 9bc3ff90).

## Known gaps from stage D (the Delegator, 2026-12-14)

- **Healers get no item_effects:** the healer lab plays no item effects, so a healer's effect item keeps its "*" (effect not counted).
- **Set pieces with another piece worn:** d_effects_1214 skips them (their set bonus would enter the number; GearCheck counts set
  bonuses apart). A set piece whose own effect is real (a proc on a set item) gets no effect value at that point and keeps its "*".
  The count of such items goes in the stop 4 report: item-effects.json's `skipped` reasons starting "a piece of".

## Footer (the Delegator, 2026-12-14)

- The client-gap footer names both builds plainly, e.g. "the spell text is on 1.60.1.71346 and the talent text on 1.60.1.71309; the
  live client is 1.60.1.71427 (2026-12-14)". Never "a balance patch": 41 of the 53 talent spells 71427 changed were hotfixes already
  live and already in the pin (rp-2-talent-diff-vs-pin.log). No per-talent change lines (retracted), except for a bucket-3 talent the
  reads show changed in a page's pick.
