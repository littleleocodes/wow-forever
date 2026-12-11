# The combined gear run: plan (2026-12-11, for the Delegator's answer)

Nothing here has been launched. Read so far (read only): upstream fetched to 3f7c259bc, a rehearsal in a scratch worktree, two Wowhead
zone pages and Onyxia's page, today's list rules run on the new database.

## What the database has

- Upstream's head (3f7c259bc, 2026-12-11 12:58 +0100): 7,836 items against 7,429 at our pin: 407 new, none removed, 3 changed (proc rates).
- The 407: 108 Tier 1 pieces (18 sets of 6, so the 5-piece bonuses can be worn), 2 quest relics (Idol of Shifting Tides, Totem of Charged
  Flames: in all three lists), 297 other raid items.
- Upstream gives 10 of the 407 a source. Wowhead's zone pages now list both raids' loot (Barrow Deeps had none on 2026-12-10): of the 297,
  123 drop in Hyjal Summit, 45 in The Barrow Deeps, 17 from Onyxia, 1 in Molten Core (out); **111 have no source on the pages read**.
- Today's list rules under that database: 0 raid items leak into any list (378 have no source at all, and an unsourced item is in none).
  So the re-pin alone adds no raid item to True BiS: the sources do.

## 1. The re-pin

- To: upstream's head when stage A starts (tonight, if you agree), then frozen for the whole run.
- Rehearsal at 3f7c259bc: every patch copied, every edit applied, the bench built. 22 entries (all classes, the 3 tanks) raced on both
  benches, full raid, 1,000 fights, the entries' own sets: **22 of 22 bit-identical**. Classes moved only in: every rank of the hunter's
  shots (the low-rank rule must be read again: hand_priced_unlisted), item effects, Holy Power (below).
- Cost: about 3 h at full power (play checks 35 min, page records and tiers 25 min, gates and parity 55 min, checks and reads the rest);
  about 10-12 h in gaming mode. No pick is expected to move by it.

**A finding that does move a page: Holy Power.** Upstream's EV-0290 (merged today): combat logs, 32 paladins, 1,512 critical heals: a 5/5
critical heal is 175% of a normal one, not 225%; none near 225%. Our healer lab has had 225% since 2026-10-31 and the Holy guide says
"225% instead of 150%". Holy paladin's capacity, talents, gear weights and lists rest on it. The fix is one line; then the Holy check
(filler pass, two-move check, heal-choice tune), about 2-3 h. It goes before Holy's lists. **Stop: the result to you before the page.**

## 2. Sources

- Where: Wowhead Forever's boss pages (about 22 bosses: drop and kill counts), the Tier 1 tokens (about 12), then the item pages of the
  111. One page per 20 s: about 50 min of reading, plus 1 h for the facts file. Upstream cannot give them (397 of its 407 new
  rows carry no source).
- Rule proposed: an item is in True BiS when its boss has a kill with loot seen on Wowhead and the item a drop count of 1 or more; a name
  on a drop list with no count is "listed, not seen yet" and stays out, as the Abyssal lords' items do. Easy and True Pre-BiS stay
  raid-free. Molten Core stays out. The Watchers' rings only on a reported standing.
- Unknown after it: most of the 111 (they enter at the next pass, when players loot them); where the Tier 1 tokens
  are turned in, and which class each is for.

## 3. Effects the simulator does not play

24 of the 407 have one. 10 matter for a list: 7 damage procs (Wyr'raendor, Yjn'raathma, Secare'alas, Amalgamation Splitter, Soulrip
Staff, Prism of Duality, Hexcalibur), the Spirit of Eskhandar 4-piece, and 2 healer weapons (Taldramir, Twisted Bough of the World Tree).
The other 14 are movement, control or defence.
- The lists: the item competes on its stats; the cell says "its proc is not simulated, so it is undervalued"; where its stats alone come
  within 1% of Best it is named as a possible Best. No proc rate of ours is invented.
- The reverse trap: bonuses against a creature type (Old Gloomlurker Eye's +35 against Elementals; our bench's target is an Elemental).
  The existing mark (type_conditioned) must be proven on the new items before the first make.

## 4. The run

39 specs: 31 damage, 3 tanks, 5 healers. One run, the pages pushed once at its end. Order inside it, so that a raid hotfix cannot force a
second run of the part it does not touch:

| Stage | What | Machine time, full power (estimate) | Gaming mode |
|---|---|---|---|
| A | Easy and True Pre-BiS, every spec (no raid item in them; the raid pages' numbers come from True Pre-BiS) | 14-16 h | about 3 days |
| B | True BiS, every spec | 9-11 h | about 2 days |
| C | no-PvP, faction sides (now in no-PvP too), without the profession, rank variants, inside A and B per list | in A and B | |
| D | 2nd and 3rd choices: the one-slot pass, the healers' 230 slots and the tanks' | 10-11 h | about 2 days |
| E | page records, tiers, play check, GearCheck values, render, guide | 4 h | about 1 day |

About **38-42 h at full power: 2 days**, 3 with a fault found on the way (the last full make, 2026-11-25 to 11-28, needed 5 h 47 m for
the main lists, 14-18 h for the later phases, 7.5 h for the one-slot pass and 2.7 h for the healers', and was restarted several times).
Class order in every stage: Fire first, then mage, paladin, then the rest.

What it clears: S63 (one faction's items in the other's lists), S68 (the 33 lord rows, out until a kill is seen; the 64 Easy drops on
the live counts), S69 (the Horde's Trident), S70 (the Idol of the Dream competes; "without Enchanting" gets its own pick), the 2nd/3rd
columns for healers and tanks, no-PvP per faction, the mage's scrolls for staves (Greater Flame +0.34% with the staff on 2026-12-10).
Where no-PvP per faction shows in the guide: the pages at once; the guide needs the field you declined, so there 0.8.4 keeps its mark.

Guards, set before the first make: every list's pushed set races as a known candidate (no set falls below it on both seeds); the
simulator's own sets and the outside lists too; 0 items of the wrong list, faction or profession (lists-final); then the play check.

Stops to you: (1) Holy paladin; (2) after stage A and after B: each class's changes, with sizes; (3) any pick that changes in its new
set, and any that alters what the user plays goes to the user; (4) any failing guard. Pages, guide and push at the end, on your word.

## 5. Today, and what waits

Can start today, none of it done twice if upstream moves:
- the sources read and the facts file (kept apart until the pin, so no list changes);
- Holy Power in the healer lab and Holy's check (our own model);
- the code: no-PvP by faction, scrolls as a staff choice, the kill rule, lesson 4w's freshness test, the split of True BiS from True
  Pre-BiS (pick_tiers has it, make_lists needs the flag); tests on it;
- stage A, once the pin is set and the code is in: tonight, if you agree to pin today's head.
Waits: stage B, for the sources (tonight or 2026-12-12). Waiting for a calm upstream is not worth it: it merged about ten requests in the last
day, and the day's 407 items moved none of our numbers. Instead the pin is frozen and a script compares upstream's item rows every
morning: only an item in one of our sets, or one whose stats changed and that competes for one, sends its specs back.
