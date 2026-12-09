# December changes: re-pin preparation (DRAFT, 2026-12-07, for the Delegator)

Nothing here is adopted. No page, pick, gear set, rules file or pushed file has changed. Done this morning, read only: client table
captures, a read of the game's own hotfix cache, upstream's spell-store diff, and a dry build of our patched bench on upstream's head in a
side worktree, with smoke races there. Logs: `_reference/data/deep-runs/repin-1207/` (git-ignored).

## 1. What is live, from data

Three sources, all read 2026-12-07 between 08:30 and 09:40:
- **Client files** 1.60.1.71139 and 71309 from wago.tools (`~/.wow-forever-tools/wago/cap-1207/`).
  - Wago's CSVs hold no hotfixes: our 71139 SpellEffect of 11-30 is byte-identical to today's.
- **The game's hotfix cache** on this PC: `D:/World of Warcraft/_forever_/Cache/ADB/enUS/DBCache.bin`.
  - Build 71309, last written 2026-12-07 07:09, 1,003 pushes. The newest is **114715**.
  - Read by a scratch script, `dbcache.py`, after upstream's `tools/db2tool/wdc/hotfix.go`.
- **Upstream's spell store**, diffed from our pin 496baf7f1 (2026-12-04 10:04) to head 97ea16a79 (2026-12-07).
  - It is built from the game cache plus raidbots' hotfix file, up to push 114715 (a04bfc5, 2026-12-05).
  - The hunter pushes 114529, 114553 and 114597 came in by d847055 (2026-12-04 20:15).

**The 12-04 versus 12-07 question.** Every change of the tuning post that has a number in data is already live, in pushes up to 114715.
- Upstream, a04bfc5: "Build 71309 holds the class tuning of 2026-12-04 in its game files, with hotfixes up to push 114715".
- The cache's newest push is 114715. So at 07:09 today nothing of a Monday batch was live.
- Whatever "Part 2" holds is not in any data yet.
- The signal for it is a push above 114715, in the cache after a login or in an upstream "[DB]" commit.

| Change (notes) | In data? | Where |
|---|---|---|
| Stamina 15 health a point above 20 (12-01) | not visible (server rule) | our pin has it (HealthPerStamina 15, EV-0245); our fight lab since 12-04 (`tables.HEALTH_PER_STAMINA`) |
| Food, bandages, healing potions +25%; drinks +25% mana (12-01) | **seen**, 71309 files | Drink per-tick mana 42/104/174/249/332/489/800 -> 53/130/218/311/415/611/1000; 25 Food rows, 21 First Aid rows (rank 1 11 -> 14), 7 Healing Potion rows |
| Enemy damage +10% (50+ dungeons), +20% outdoors (12-01) | not visible | the ExpectedStat rows of push 114504 equal the 71309 file: a server multiplier |
| Mage: FFB double Arcane Blast, Clearcasting ranks, back-to-back Pyroblast, FoF per Blizzard wave, Frigid Power dispellable (12-01) | not visible (server mechanics) | see section 2 |
| Windfury Totem AP applies to its attack (12-01) | not visible | upstream recounts Windfury Totem rolls (afcfa86, push 114313) |
| Don Julio's / Don Rodrigo's Band (12-01) | **seen**, 71309 | Rodrigo's AllowableClass -1136 -> -1 (all classes); both share LimitCategory 722 (unique-equipped together) |
| Magician's Cord usable by priests and warlocks (12-01) | not seen in ItemSparse | a class restriction elsewhere, or a server rule |
| Blackthorne's Ward (12-01) | **seen**, 71309 (aura 13 -> 14) | |
| Relentless Strikes, Shadow Focus (12-03, 12-01) | **seen**, 71309 | aura type and class mask rows |
| Eye for an Eye, Sanctified Judgements, Dire Maul Tribute (12-03) | not visible | |
| Tier 1 set bonuses redesigned | **seen**: in the 71309 files, and as push 114670 on 71139 | our pin is the merge of upstream's tier-1 hotfix (#1384, 114670): already simulated. Mage 5pc rows: Arcane Power -60 s, Combustion +1 charge, Fingers of Frost +5 |
| Hunter, 12-04 (Arcane Shot, Mark 143 -> 90, Trueshot 100 -> 90, Lone Wolf 15%, Volley 30 s, Hawk, Strider Kick) | **seen**, hotfix 114529/114553/114597 | upstream d847055 (after our pin) |
| Rogue tuning (Eviscerate, Garrote, Rupture, poisons, Mutilate, Hemorrhage, Aggression 10/20/30, Boot Knife) | **seen**, hotfix data | upstream a04bfc5; Boot Knife's discount is new code there |
| Rogue Death Mark cap +50% | not found in the store diff | **the knob stays off until the row is seen** (Delegator, 2026-12-07); check after the text pull |
| Paladin (Righteous Fury 80%, Improved RF 4/8/12, Seal/Judgement of Fury, Holy Shield, Holy Shock, Oath of Light) | **seen**, hotfix data | a04bfc5 |
| Priest Shadow Weaving 3%, Improved Mind Flay | **seen**, hotfix data | **18/35%**, not the 18/25% of the notes' reading. Data wins (Delegator, 2026-12-07); the difference is recorded here |
| Shaman Call of Thunder, Lightning Mastery 2 min, Maelstrom Weapon hit and Lightning Bolt damage | **seen**, hotfix data | MW's new effects 4 and 5 are new code upstream |
| Druid Lacerate 20%, Natural Reaction, Thick Hide | **seen**, hotfix data | |
| Druid threat (Maul 1.2, Lacerate 1.5 / 2.3, Primal Bite 2.1) | not in game files | upstream measured them (EV-0268, EV-0034) |

## 2. Change to test

"Pin" = already in our simulator pin; "post-pin" = upstream after it (the re-pin brings it).

**The dry build.**
- Worktree `wowsims-forever-d1207` at 97ea16a: every patch and all 16 edits apply, and the bench builds.
- Our two paladin edits (Holy Strike, Seal of Fury below-20 ranks) sit in files upstream changed. Their anchors still match.
- `spec_check` is clean (36 entries); `options_check` finds no new gap.

**Smoke races** (pin against head; full raid, 1,000 fights, seed 1, our rotations and sets, nothing written):

| Class | Change (whole entry) |
|---|---|
| Rogue | +12 to +25%; Subtlety's order flips: subtlety-ml 1048 over the hybrid 1013 (was 840 under 847) |
| Priest (Shadow) | +10.6% |
| Shaman | Enhancement +4 to +8%; Elemental +0.3 to +0.9% |
| Druid | bear presets +17% DPS (Lacerate); Balance 0.0% |
| Hunter | -4 to -10%; Beast-Survival -9.5% against Survival -4.4%: the hybrid's lead shrinks from 4.3% to -0.4% |
| Paladin | Protection -7% DPS; Retribution within ±0.5% |
| Warrior (Fury) | within 0.3% |
| Mage, warlock (Affliction) | **bit-identical** |

| Change | What of ours it touches | Upstream | Ours to do | Test after the re-pin |
|---|---|---|---|---|
| Stamina 15 | fight and duel lab health, tank weights, GearCheck leveling values | pin | done 12-04 | lab regression with the value at 10 reproduces the lab before (existing) |
| Food, drink, bandage +25% | fight lab downtime (`drink_rate`, `food_rate`, `bandage_heal`); tuned rest lines; RestCue thresholds; by-level guides' between-fights lines; `leveling-steps.json`; planner kill times; GearCheck leveling values | n/a (no downtime in the sim) | a knob, 1.0 = the lab before; better, read the rates from 71309's Drink and Food rows | knob off is bit-identical (mage regression); **new**: a unit check that the rates equal the client rows |
| Outdoor enemy damage +20% (dungeons 50+ +10%) | every leveling number (`MOB_DMG_MULT` 1.0 today); duel lab no | n/a | a knob at 1.2 outdoors. No measurement exists: none in upstream's 257 evidence files, and no combat log on this PC. In C it goes on at 1.2, sourced to Blizzard's note of 2026-12-01 and labelled "from the notes, not measured" where the leveling pages state their assumptions | bit-identical when off; a sensitivity row at 1.0 / 1.2. The in-game check is below |
| Mage: Pyroblast and Heating Up | — | the sim consumes every stack (EV-0005) | none: the lab does the same (`mage.py` 911) | — |
| Mage: Clearcasting at lower ranks or twice | sim, fight lab | pin rolls by spell-level share (5781a85, 12-01) | lab rolls at any rank. **The knob stays off** (Delegator, 2026-12-07) unless evidence shows what "lower ranks" means | `force_run` count of Clearcasting a rank, once a knob exists |
| Mage: FoF once per Blizzard wave | fight lab AoE variant (frost-aoe), Arcea's Frost AoE | the sim rolls per landed hit (same on one target) | lab knob, roll once per tick | frost-aoe re-run; single target stays bit-identical |
| Mage: Frostfire Bolt's double Arcane Blast | frostfire-raid | pin; smoke 0.0% | none expected | play check, frostfire-raid casts |
| Frigid Power dispellable | duel lab (Purge, Dispel Magic) | n/a | duel: the buff as Magic | duel matrix, mage rows |
| Tier 1 bonuses | True BiS lists when raids open; GearCheck sets | pin (114670) | none now (the gear re-make waits) | `gear_check.py`; play check reads the set's casts |
| Don bands, Magician's Cord, Treant's Bane, Blackhand Doomsaw, Chained Essence of Eranikus, Arcanite Dragonling, Enchant Boots - Speed | gear pools, the class rule, unique-equipped | post-pin (item procs, 3119daa / 38d97c4 DB) | pool: Rodrigo's Band for all classes | **new**: a guard that no set holds both Don bands (LimitCategory 722) |
| Hunter 12-04 | sim; presets (3118b3f) and rotations (b68c1a5 turret, f17764d no swings in Volley); fight lab text; lab code; duel lab | post-pin | text pull (`live_spells.py`); two lab knobs: Volley 30 s, Strider Kick's shared 8/6 s | parity and preset gate (the presets moved); play check; `force_run` on Strider Kick |
| Rogue tuning | sim (a04bfc5; Mutilate main hand first 69cd847; Sub rotation and set da5bd57 / 8bf5bd4; AP shares be54daa) | post-pin | text pull; lab Boot Knife discount (code), Death Mark cap (`DEATH_MARK_STORE` cap) | preset gate (Hemo Seal Fate preset 1011 against combat-swords-raid 831); play check; rogue leveling re-tune |
| Paladin tuning | sim; healer lab (Holy Shock, Oath of Light via text); lab prot-leveling Seal of Fury absorb | post-pin (+ 8feaa09 Holy Strike under Seal of the Crusader, fe62325 Judgement of Command) | text pull; our edits apply | tank lane re-run; heal_values |
| Priest Shadow Weaving, Improved Mind Flay | sim, fight lab and duel (tooltip) | post-pin | text pull | lab regex reads 3% and 18/35 (`module_lint`) |
| Shaman | sim (new MW code); lab MW (hit and Lightning Bolt damage a stack: new code), Call of Thunder cost (text) | post-pin; f033e2b Elemental defaults | lab code behind a knob | `module_lint`; Enhancement leveling re-tune |
| Druid | sim threat and Lacerate; tank weights; lab Lacerate (text); e844d95 new Balance default rotation | post-pin | text pull | tank lane; Balance preset race |
| Talent text for all of these | stats model, fight lab, guides, pages | — | `live_spells.py --pull 2026-12-07-live-71309` and talentsforever's newer export, if any | `validate_builds`, `module_lint`, `guides --check` |

**An in-game check for the outdoor damage** (cheap, one session):
- Type `/combatlog`, then let 10 or more same-level outdoor mobs of one kind hit you, wearing the same gear throughout.
- Type `/combatlog` again to stop.
- We compare the average melee hit with the lab's model for that mob (Classic's damage after your armor). About 1.2x supports the knob.

**Tool findings** (new tests, not yet written):
- **The second-batch signal (DONE 2026-12-07: `hotfix_cache.py`, in `client_gap.py`).** `client_gap.py` should read the hotfix cache's newest push and upstream's store stamp. It should flag the
  gap when the cache is ahead. Today both stand at 114715.
- **client_gap's commit count was wrong (fixed 2026-12-07: counted along master's first-parent line)** on our shallow clone: it says "30553 commits ahead". The real figure is 54 merged changes
  (`--first-parent`).
- **A tuned-rows check.** After the text pull, assert that each tuned rank of the list shows its new number in `forever-spells/`.
  Done by hand for B (2026-12-07, below); the assertion is for C, after the pull and the export are applied.

### B, results (2026-12-07)

- **Text pull, archived, not applied:** `deep-runs/repin-1207/pull/2026-12-07-live-71309/`, moved out of `raw/` so that no
  `build_forever_spells.py` run and no `client_gap.py` picks it up before C (C moves it back into `raw/`). 1,752 ranks: 70 take live
  numbers, 38 refused, 56 not taken.
  - Taken, all from the 12-04 tuning: Arcane Shot (-30%), Hunter's Mark (143 -> 90 at rank 4), Trueshot Aura (100 -> 90), Lacerate
    (10 -> 20% weapon a stack), Eviscerate, Garrote (+17%), Rupture, Instant Poison (+20%), Deadly Poison (+33%), Holy Shield (-18%),
    Holy Shock (+20%), Seal of Fury, Righteous Fury (33 -> 80%).
  - Refused wrongly: Mutilate 1-3 (90% -> 100% weapon, 36 -> 44 flat, poisoned 20 -> 50%). The strike guard read the new 100 as the
    old 90 over 90%, so it refused a real change. No harm in C: talentsforever's 12-05 export carries the same text, and an export
    number wins over the pull. Open for the tool: the guard should not fire when the percent itself changed.
  - Not taken, correctly: Oath of Light (Wowhead shows 0: a server value), Summon Hawk (a talent switch in the formula).
  - **Death Mark's cap row is seen:** every rank's live tooltip ends "... * 1.5 ] damage cap". The Delegator's condition was "off
    until the row is seen", so the knob exists now (`rogue.DEATH_MARK_CAP_MULT`, 1.0 off). On at 1.5 it changes nothing on the
    Subtlety pick at 40 and 60 (400 fights): the lab's cap uses rank 4's constants at every level and never binds. That gap is older
    than this work; rank 1 is 63 + 102 a point.
- **Talent export:** talentsforever.com's `data.json` was generated on 2026-12-05 (archived, `deep-runs/repin-1207/tf/data.json`).
  20 talents differ from ours, every one tagged `hotfix: 2026-12-04`:
  - Paladin: Oath of Light, Holy Shock, Improved Righteous Fury, Holy Shield.
  - Hunter: Summon Hawk, Lone Wolf, Trueshot Aura, Strider Kick.
  - Rogue: Mutilate, Aggression, Dual Wield Specialization, Hemorrhage, Boot Knife.
  - Priest: Improved Mind Flay (18/35), Shadow Weaving.
  - Shaman: Call of Thunder, Maelstrom Weapon (hit 1/3/5/7/9%, Lightning Bolt +3/6/9/12/15% a stack: the knob's numbers).
  - Druid: Thick Hide, Lacerate, Natural Reaction.
  C applies it with `refresh_forever_talents.py` before the pull.
- **Lab knobs**, all off by default. Off, every run is bit-identical: the files before the knobs were rebuilt into
  `deep-runs/repin-1207/before/` and the same ten runs compared byte for byte (`knobs/before` against `knobs/after`), plus the mage
  regression (IDENTICAL). On, compared with off (same seeds; 300-400 fights; levels as listed):

  | Knob | Run | On against off |
  |---|---|---|
  | `tables.REST_ITEMS_MULT` 1.25 | Frost mage 30 / 60 | time per kill 32.9 -> 32.2 s, 26.0 -> 25.7 s |
  | `tables.OUTDOOR_DMG_MULT` 1.2 (melee and caster bolts) | Arms 30 / 60 | 23.2 -> 23.8 s, 26.8 -> 27.3 s |
  | `hunter.VOLLEY_CD` 30 | Beast Mastery AoE pick, 3-mob pulls, 40 / 60 | 30.6 -> 33.7 s; 61.2 -> 44.0 s at 60 (deaths 26.5 -> 10.3 per 100): the AoE rules had channelled Volley until the hunter died. A re-tune fixes it |
  | `hunter.STRIDER_SHARED` | melee Survival pick | no change: the leveling melee rotation casts neither Aimed Shot nor Multi-Shot |
  | `shaman.MW_1204` | Enhancement pick 40 / 60 | 25.3 -> 25.2 s, 26.8 -> 26.2 s |
  | `rogue.BOOT_KNIFE_DISCOUNT` 10 | Subtlety pick 40 / 60 | 22.1 -> 21.7 s, 21.3 -> 20.9 s |
  | `rogue.DEATH_MARK_CAP_MULT` 1.5 | Subtlety pick | no change (above) |
  | `mage.FOF_PER_WAVE` | Frost AoE pick, 4-mob pulls | no change alone: see the next row |
  | `mage.IMP_BLIZZARD_CHILL` (new) | Frost AoE pick 40 / 60 | 30.2 -> 24.4 s, 21.0 -> 18.9 s; with `FOF_PER_WAVE` 24.7 and 19.0 s |
  | `pvp_mage.FRIGID_DISPELLABLE` | duel, Frost against Enhancement / Shadow | 9.0 -> 9.5% won (Purge); against Shadow no change: 0% won both ways |

  **A gap from before, found while testing FoF per wave:** the fight lab never modelled Improved Blizzard. Blizzard's ticks chilled
  nothing, so the talent measured 0 (`frost-aoe.md`: +0.0%). Frostbite and Fingers of Frost never rolled on a Blizzard either, which
  is why the per-wave knob could not fire. `mage.IMP_BLIZZARD_CHILL` adds the chill: each tick chills the target and every mob in the
  area, 15/25/40% for 1.5 s. It is off by default; C turns it on with `FOF_PER_WAVE`. The AoE pick (which takes the talent) is 10-19%
  faster per kill with it.
  No Clearcasting knob (the Delegator: no evidence of what "lower ranks" means).
  **The Delegator's answers (2026-12-07, design, not the user's word):**
  - Improved Blizzard's chill and FoF per wave both go on in C, on three conditions:
    - The sources stand next to the knob (done in `mage.py`): Improved Blizzard's text (client 71309, the 12-05 export) adds a Chill
      effect to Blizzard. Frostbite and Fingers of Frost act on "your Chill effects". Blizzard's own live 71309 tooltip names no slow,
      so without the talent it is no Chill effect, and the lab models it that way.
    - The pick-change list shows the Frost AoE rows three ways (knobs off; chill only; chill and per wave), as an old gap apart from
      the December changes.
    - Arcea's Frost AoE lines move only through the dry refresh.
  - Death Mark's cap by rank: small, so it goes into C (`rogue.DEATH_MARK_CAP_BY_RANK`; off is bit-identical: the Subtlety pick's
    runs and the mage regression). The base and per-point numbers come from each rank's own text: rank 1 at 40, 63 + 102 a point;
    rank 2, 98 + 158; rank 3, 138 + 217; rank 4, 156 + 245.
    - On (100 fights), the cap binds on 75 of 1,062 stores at 40 and 48 of 1,216 at 60.
    - Time per kill is unchanged to 0.1 s at 40, 48, 56 and 60, with and without x 1.5: most of a large store dies with its mob
      before the 6 s run out.
    - The cap path is live: at x 0.01 the pick goes 22.1 -> 26.6 s at 40.
- **Dry checks at upstream 97ea16a79** (the side worktree; records not written, logs in `deep-runs/repin-1207/`):
  - `flags_bench`: built and run. Its one unknown (Read Leyline, 1259705) is in the committed record already.
  - `apl_validate --all-talents`: no new warning against `apl-validate-all-talents.json`. The only differences are spacing in one
    message and the Arcane entry's old raid file, which the entry no longer lists.
  - `play_check` of all nine classes: see the logs.
- **Unique-equipped guard:** all 385 gear sets were read against the head's database (`limitCategory`, `unique`). None holds two
  items of one group, so no set holds both Don bands. `gear_opt.unique_keys` already keeps it so when a set is made; no new code.

## 3. Order of work, with estimates (mine)

**A. Done this morning (read only).** Captures, store diff, dry build, spec and option checks, 34 smoke runs.

**B. Ready now, nothing adopted.** About a day of my work, little machine time:
1. The text pull, archived under `raw/` and not applied. About 1 h.
2. The lab knobs above, each off by default and checked bit-identical: food and drink, outdoor damage, FoF wave, Volley, Strider Kick,
   Maelstrom Weapon, Boot Knife, Death Mark cap, Frigid Power. About 4-6 h.
3. In the side worktree: `flags_bench`, `apl_validate --all-talents` and `play_check` for all nine classes, with records kept in
   deep-runs (not committed). About 2-3 h.
4. The three tool fixes above. About 1 h.

**C. The adopting run, after your answer and the second batch.** About 1.5-2 days of machine time:
- Re-pin. Then the steps after a simulator update: `apl_validate --write`, `spec_check`, `gear_check`, `options_check`, flags, and
  the play check of every class. About 3 h.
- Raid races and environments (`run.py --all`). About 3-4 h.
- Parity and the preset gate: the hunter, rogue and Balance presets moved. About 2 h.
- Leveling: the knobs on, `rules_retune` for every rotation, then the 20-60 races under the stability rule. Food, drink and outdoor
  damage touch all nine classes. About 10-14 h, overnight.
- `level_guides --measure`, `rest_cues` and `addon_values` (message Addons), regen, `page_lint`, the Arcea and Tara refreshes.

**Stale once adopted:**
- raid pages, rankings and tiers: rogue, hunter, Shadow, Enhancement, Protection paladin, bear;
- every leveling page (downtime and enemy damage);
- GearCheck's values and rest cues;
- PvP pages: rogue, hunter, priest, shaman, paladin;
- both planner pages.

**D. Waits for 2026-12-09.** The class books, reachable reputations, live logs, and the gear re-make list in HANDOFF.md. Tier 1 enters
True BiS only when the raids open.
- Added in C (2026-12-08, the Delegator):
  - The demon swing switch (`WOW_FOREVER_DEMON_SWING_CUT`; demons without Pet Scaling's -20% by default, as the game does now): re-check at
    every new push and in the live logs; flip it when the fix is live.
  - Pushes 114837-114867 (cache of 2026-12-08 18:49), live and in no simulator: the Tier 1 Balance 5-piece (Insect Swarm) and Hunter
    5-piece (Aimed and Multi-Shot) effects, Revelation (1323419), Symbol of Life and Divinity, the aura options of Iceblade Hacker,
    Warblade of Caer Darrow, Dreadfrost Saber and Defias Juggernaut, Moonsilver Blade. Named on the affected pages.
  - Elemental Focus Band and Wavefront Necklace (the Abyssal lords): upstream dates them phase 2 at 9d41fb0, so 41 True BiS sets break
    the list rule: for the re-make.
  - Added 2026-12-09 (the Delegator; read-only, nothing adopts from it): Blizzard's profession hotfixes of 2026-12-08 (reputation
    recipes' crafting costs cut, reputation gains raised, required levels raised to the skill tier; Craftsman's Writs one-time quests;
    two new one-time quests). When the client data hold the pushes: every recipe whose reagents or amounts changed since the
    2026-12-01 store (old -> new, per profession), marked reputation or writ craft, and whether any touch Arcea's Tailoring and
    Enchanting plans or the gold-recipes draft (arcea-gold-recipes-1207.md). If the client is still 71309 with no newer push cached,
    say so (the Delegator asks the user to open the game once). No page or To-do change without the Delegator's answer.

**Before 2026-12-09:** all of B, and C's raid half if the second batch is in data by the evening of 12-08. The leveling half can follow
on the same pin.

## 4. Timing

I agree: prepare now and re-pin once. One addition: set a cutoff.
- If no push above 114715 has appeared by the evening of 2026-12-08, re-pin to upstream's head then.
- Otherwise the raid pages open the raids showing December 4's world as it was before the tuning: rogues about 15% low, hunters about
  7% high.
- If the second batch lands later, it becomes the small re-pin the 12-09 re-checks bring anyway (live logs, class books).

## 5. Arcea (findings only; nothing of his changed)

- **The raid simulator.**
  - Mage numbers are bit-identical from the pin to upstream's head, Fire and Frost both.
  - The draft's Fire numbers (Pyroblast 14 a fight) stand. The Pyroblast and Heating Up fix closes a trick the tools never played: the sim
    and the lab both consume every stack.
- **Clearcasting.** The Fire draft holds Arcane Concentration 5 and casts top ranks (Fireball 10, Pyroblast 7 at 59). No change unless he
  downranks.
- **Fingers of Frost per Blizzard wave.**
  - His Deep Frost spec (PvP and solo) gets fewer Fingers of Frost charges from Blizzard in packs. Single target does not change.
  - The fight lab's AoE variant over-counts until the knob is in.
  - The Fire spec has no Fingers of Frost.
- **Frigid Power dispellable.** In PvP, Ice Barrier's Frost damage buff can be purged or dispelled now. The Deep Frost spec leans on Ice
  Barrier, so a priest or shaman can strip its damage part.
- **Health and rest.**
  - 15 health a Stamina point is already in his page since the 12-04 refresh.
  - Food and drink +25% shorten his rests. Outdoor damage +20% lengthens his eating. The net is unknown until the lab runs with both.
  - His RestCue thresholds may move.
  - Level-50+ dungeons hit 10% harder: Stratholme, Scholomance, Blackmaw Hold, The Shaper's Terrace. Nothing on his page models dungeon
    damage.
- **Manaflare 5pc.** Not on his page or in the dual-spec draft. Tier 1 comes from the raids opening on 2026-12-09.
  - For the Fire spec: Combustion gains a charge (until 4 crits).
  - For the Frost spec: Fingers of Frost +5 points.
  - Arcane Power's -60 s does nothing for either spec (neither takes it).
  - Our pin has carried the new bonus since 12-04.
- **The Reals row.** Magician's Cord (Undermine Reals) is now usable by priests and warlocks. Nothing changes for a mage.

### C: the shaman Elemental fallback line (the Delegator's answer, 2026-12-07)

The dry play check at head fails every Elemental build on priority[7], Lightning Bolt 10392: an OOM fallback rank after the unconditional
top rank. On the record it fired 0.08 times a fight; at head it never fires. In C:
- First confirm the cause by the cost per cast in the two logs. The likely cause: Call of Thunder's 12-04 50% cost cut on Lightning Bolt
  and Chain Lightning.
- Drop the line only if it never fires anywhere the page claims to cover:
  - every gear tier of the entry (Easy Pre-BiS has the least mana);
  - the longest fight length raced;
  - the mana buffs off, where an environment does that.
- Otherwise keep it, and let the play check accept a fallback-rank line with the reason written in the record.
- Either way, the reason goes into the pick-change list.
