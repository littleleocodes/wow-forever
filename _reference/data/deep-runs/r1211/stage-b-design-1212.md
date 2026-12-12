# Stage B: True BiS, design for the Delegator (2026-12-12)

Nothing here is launched. Stage B makes every spec's True BiS list (the raid lists) on the frozen pin (9774cb963), after stage T and
the grouped-confirm remakes, with the same tools and guards as the confirm run.

## 1. What goes in: the raid rule and its sources

- The rule stands as agreed on 2026-12-11: an item is in True BiS only with a counted Forever drop (raidsim/raid-sources.json, read
  from Wowhead Forever's boss and item pages); a name on a drop list with no count is "listed, not seen yet" and stays out. Molten
  Core stays out. Easy and True Pre-BiS stay raid-free.
- The file is from 2026-12-11: Hyjal Summit 193 items seen and 122 listed but not seen, The Barrow Deeps 54 seen, Onyxia 35 seen.
  Three days of raiding later, more are seen. **Proposed: read the sources again before B starts** (the same pages, one per 20 s,
  Chrome under the standing yes for list reads; about 1 h with the file), then freeze them for B.
- **The raid-materials question** (the Delegator, 03:45: how a raid-material craft is shown to be obtainable now; the warrior's Shoulders
  of Glory). 97 crafts take Malleable Essence of Nature (274030, disenchanted from Hyjal Summit and Barrow Deeps items). What counts
  today (the Delegator's rule of 2026-12-11, raid_sources_1211.py and essence_crafts_1211.py):
  - the Essence: listed in the user's auction history (the add-on's database, read-only) or a counted disenchant source on Wowhead
    Forever. Seen: 36 listings on 2026-12-11, 63 at 11:32 on 2026-12-12 (essence-crafts-1212.json).
  - the recipe: one of these four.
    - A pattern with a counted drop (7, Wowhead Forever).
    - A vendor's pattern whose condition is met now. Aisarra Nightmeadow sells all 72 Tier 1 patterns for 6 or 8 Essence. The client
      sets no faction and only skill 300 (ItemSparse 71346). Wowhead's condition: the legs need "Friendly with Guardians of Hyjal" and
      the quest "Friendly Advice"; the gloves, shoulders and boots need further, unnamed progress with Guardians of Hyjal and a slot
      specialization.
    - A trainer recipe.
    - The crafted item itself listed in the auction history (someone has made it).
  - a kill log: none is used (we have none).
  - Today: 43 of the 97 pass (the 18 legs, the relics, the weapons and the other crafts). 54 do not: the 18 gloves, 18 shoulders and
    18 boots, whose standing is unread and none of which has been listed (re-read 2026-12-12 11:32: still none; the legs,
    relics and weapons rose from 1-30 to 9-57 listings each). Shoulders of Glory is one of them.
  - Proposal: keep the rule. Before B starts, re-read the auction history (essence_crafts_1211.py) and the vendor's conditions
    (Wowhead, one page); a piece listed since, or a standing named and reachable now, lets that slot's 18 in. The tanks' True BiS
    then uses whatever the refreshed rule admits; with today's answer the warrior's base takes Highlander's Plate Spaulders (0.7% less).
  Onyxia's two crafts (Scale of Onyxia: the cloak and the breastplate) follow Onyxia's counted kills. Molten Core's 28 crafts stay out
  with the raid.

## 2. The lists

- Damage specs (31) and the healers (5): True BiS main per spec, then its versions (-nopvp, -rank) with --carry, as stage A did for
  Easy and True Pre-BiS. Today's set files: 39 bis, 31 bis-rank, 31 bis-nopvp.
- The tanks' True BiS (warrior, bear; the paladin's True BiS set passes today's guard): tank_gear.py --tiers bis, then the confirm step
  and keep-on-tie on tank value as stage T did for Easy and True Pre-BiS (stage T: all four replaced their base, no failed check). The
  bases by tank_base_1212.py's rule (the pushed set, each refused item swapped for the page's Alliance alternative, guard- and
  wear-checked, measured against the pushed set for the record):
  - warrior: Outrider's Chain Leggings -> Sentinel's Chain Leggings; Shoulders of Glory -> Highlander's Plate Spaulders, unless the
    refreshed raid-material rule admits the shoulders (then they stay);
  - bear: Thrall's Resolve -> Protector's Band; Rune of the Guard Captain -> Cleansed Vilebranch Medallion (as in its True Pre-BiS).
- The holds: the confirm step (per slot and, after today's change, per same-enchant group, plus the joint check that reports) and
  keep-on-tie on every main, 12,000 fights, seeds 1 and 2, bar 0.2% on the mean.

## 3. The 20 True BiS sets with Horde-only items: a named check

The 20 (bis and bis-rank: Outrider's leggings, Premier High Warlord's weapons) cannot be kept as they are: today's guard refuses them.
- Their keep-on-tie counterpart is the pushed set repaired: each Horde-only item swapped for the same slot's Alliance item the page
  names (Sentinel's Chain Leggings for Outrider's; the Grand Marshal's weapon of the same kind for the Premier High Warlord's), as
  tank_base_1212.py did for the tanks; a base with no Alliance item named on the page takes the slot from the new main and says so.
- The named check, fatal before B's report: (1) the 20 are listed by file at the start with their Horde item; (2) after B, 0 of them
  hold a Horde-only item (GT.list_guard on every bis and bis-rank file); (3) for each, the report row says base, new main, kept or
  replaced, with both seeds.

## 4. Keep-on-tie counterparts for B

- The counterpart of each True BiS main: the pushed -alliance set where one was pushed, else the pushed main (GT.counterpart), from
  the snapshot r1211/before/tiers; the snapshot pre-check (every origin/main set file except -horde present with the same items and
  enchants) runs fatal at B's start.
- A counterpart today's rules refuse for a reason other than a Horde-only item (a raid item not seen, the 30-minute rule, a later
  raid): refused, the new main stands, the report names the rule (as Feral Easy today).
- A counterpart holding a raid item that the refreshed sources still list as not seen: refused for that reason.

## 5. Stops and report

- Stops: any pick that changes in its new set; a failing guard; a remake whose main drops under its pushed counterpart on both seeds
  (the gains check).
- Report: per list, old row and new row, kept/replaced/refused/same; the confirm rows (per slot, groups, joint check); the 20;
  the consumables to measure again at E (only True Pre-BiS sets feed them, so B moves none).

## 6. Time to GitHub (estimates)

Full power (game closed) and low power (mask 3, game open; about 3-4 times slower):

| Step | Full power | Low power |
|---|---|---|
| Stage T end (started 10:54) and the group remakes | 1-1.5 h | |
| Sources read again (Chrome, alongside) | 1 h | 1 h |
| B: 36 True BiS mains (about 5 min each), versions with --carry, tanks' True BiS, checks | 7-9 h | 25-30 h |
| D: 2nd and 3rd choices (the one-slot pass, healers, tanks), item effects | 10-11 h | 35-40 h |
| E: page records, tiers, play check, GearCheck values, render, guide, gates | 4 h | 12 h |

With B starting about 13:00 and the game open from about 19:00 EST tonight to late night: B ends early Sunday 12-13, D on Sunday
evening if the game stays closed during the day, E and the push Monday 2026-12-14. Each night with the game open adds about a day.
