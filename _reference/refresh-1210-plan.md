# Refresh after the raids opened: patches and raid content (DRAFT, 2026-12-10, for the Delegator)

The user (2026-12-09, through the Delegator): "After we're done make sure to do another refresh if any new patches and all the new raid
stuff". Nothing here has launched. Stage D (Hunter's Mark, the hunter render, 962eef98) is done. Push line: 962eef98, the user's.

## 1. Facts (read only, 2026-12-10)

**Simulator.** Upstream head 32522a2d (2026-12-10) is 53 commits past our pin 9d41fb062. Changes that move numbers:
- [DB] items to client 71346 with the hotfixes to push 114916:
  - pet swings -17%: Hunter and Warlock Pet Scaling's auto attack cut was 20%, push 114915/114916;
  - the Tier 1 4-piece stats and the Shadow 5-piece (Shadow Word: Death);
  - three new items (Cap of the Scarlet Savant, Leggings of Arcana, Breastplate of Bloodthirst);
  - the Ahn'Qiraj glove and cloak formulas get sources.
- [DB] enchants with no phase-1 source are Unknown. The pre-raid sets of mage and warrior, the Protection paladin's gloves and the
  caster cloaks change their enchants.
- Class and core:
  - [Druid] Maul is queued before the first Bear swing, and the Bear presets are new;
  - [Core] every-hit main-hand procs no longer hear landings that deal no damage;
  - [Mage] [Shaman] the caster Tier 1 4-piece deals no physical damage against Elementals;
  - [Mage] Frost's prepull bolt lands after the pull;
  - Touch of the Grave reads its rows (a racial: ours run with racials off);
  - trap timeline rows.
- UI and stat-weight code (the EP dialog), not numbers.
- The two new raid zones, Hyjal Summit (16597) and The Barrow Deeps (16871), are in its database, but no item lists a drop from either.
- The Tier 1 set bonuses are coded per class (hunter: Wildstalker Armor, set 2101), but no Tier 1 piece is in the item database.
  Wowhead and the fan guides agree that raid items are hidden until someone loots them.

**Client.** The newest Forever build on wago.tools is 1.60.1.71346 (2026-12-09 00:58). Our talent and spell text is 71309's. The game
cache (2026-12-09 22:28) is 71346, newest push 114950. Upstream carries pushes to 114916. Above that, in the cache:
- 114921: item 22268;
- 114930: Enrage;
- 114932: one duration and one SpellMisc row;
- 114935 and 114945: spell 1334683 and three effects;
- 114947: one SpellMisc row.
Whose these are is not read yet (step R1).

**Raids in the game.** Opened 2026-12-09 (Blizzard's news post; the fan guides agree on sizes):
- The Barrow Deeps: 10 players, 8 bosses. The first five drop fragments of the Brooch of the Wardens, which opens the last three.
- Hyjal Summit: 20 players, 13 bosses.
- Onyxia's Lair: 40 players, Drakefire Amulet attunement.
- No attunement for the other two. Weekly resets. One site reports bosses locked in week one (not checked).
- Molten Core is still not in Forever. The summoned Abyssal lords count as raids ([[feedback-summoned-bosses-are-raids]]).

**What our lists assume.** True BiS takes phase-2 items only from Molten Core and Onyxia (gear_opt.later_phase), plus the world bosses
and the Abyssal lords; Molten Core's are out since 2026-11-30. Onyxia's quest rewards count unvetted. Neither new raid can enter a list
until its items are in a database with a source.

**The Watchers.** The guides (2026-12-09) put the reputation inside The Barrow Deeps: the Unsullied Owl Statuette is found in the raid,
and the bulk is expected from the raid. Brooch forging needs a standing not yet confirmed. No player standing is reported yet.
rep-attainable.json's row (Neutral, max 3) still stands. The 16 signet rings stay "rep_unattainable": True BiS only, marked.

**Live logs.** None public for the new raids yet. Two things wait on them:
- the demon swing: does a demon take Pet Scaling's cut, now 17%;
- Hunter's Mark rank 4 in a log.

**Class books.** Not seen in any source; the raids' loot is not public.

**Found in passing (stage D).**
- Push 114915 changed both Pet Scaling cuts, 20% to 17%. The raid pages print the pin's numbers, with a dated line on the hunter pages.
- The fight lab has no Pet Scaling cut at all: its pet swing follows EV-0071's level-30 log, from before the 2026-12-08 hotfix.
- Whether the cut reaches leveling pets (hunter, warlock) is an open question for the refresh, not a finding.

## 2. Plan, in blocks with stops

**R1. Facts, finished (read only). About 1 h of my work, no machine time.**
- Name the five pushes above 114916.
- Diff the client's 71346 tables against 71309 (SpellEffect, SpellMisc, Item and ItemSparse; wago CSVs, plus the cache's hotfixes):
  - what moved in talents and spells;
  - what live_spells would take.
- Wowhead Forever:
  - which Barrow Deeps, Hyjal and Onyxia items exist with drop counts (the page script);
  - Tier 1 pieces and set ids.
- Sends: the list, and whether R3 can start.

**R2. Re-pin to upstream's head (or newer that day). About 6-8 machine-hours.**
Stop R2 (to you before any page): every pick change, every parity break in an entry holding a pick, every number that moves more than
0.5%. A pick change that alters what the user plays goes to the user. Rollback: the pin and the bench are one commit each.
1. Rehearsal in a worktree (raidsim/repin_rehearsal.py): the patched bench builds, each patch applies, and the patch set's hash is
   recorded. About 30 min.
2. The pin (setup.py --update, GAMES commit, sim_info.OFFICIAL_COMMITS with client 71346). Then the re-pin checklist (section 3).
   About 3 h.
3. Every class, in order:
   - page records (page_setting.py);
   - page_tiers.py;
   - the play check;
   - raid races and environments (run.py --all, --env environments) for the research rows;
   - parity and the preset gate (upstream_race.py, siml_upstream_race.py, preset_gate);
   - the signature verdicts.
   About 4-5 h.
4. What it can adopt:
   - the pin's numbers;
   - upstream's new presets as page builds, under "simulator build first", only through you.
   Nothing else. No gear sets change in R2: the standard and list sets stay as they are. The enchant moves of upstream's own presets
   reach us only where an entry uses an upstream preset set.

**R3. The raid content. Waits for data, and the full gear re-make waits for the user's word (separate stop).**
R3a. As soon as a database (upstream's or Wowhead Forever's) lists items of The Barrow Deeps or Hyjal Summit with a source:
- the pool rule:
  - gear_opt.later_phase takes phase-2 items from the two raids (and Onyxia) into True BiS, as raid items;
  - Easy and True Pre-BiS stay raid-free;
- the Tier 1 sets with their bonuses (the simulator's item_sets.go, the 12-08 and 12-09 hotfixes);
- The Watchers' rings move from rep_unattainable only when a player standing is reported.
About 2 h of code and checks; a dry list run per class, about 2 machine-hours. Stop R3a: the rule and a sample of lists, to you.
R3b. The full gear re-make, the step waiting for the user's word:
- every spec's three lists and their enchants;
- Marksmanship's lists made for the pet build;
- page records, page_tiers and the play check on the new sets;
- GearCheck's raid values (page_stat_weights --all, then addon_values);
- the render.
About 1.5-2 machine-days for nine classes (the 11-23 makes took about a day for the damage specs; the healers and tanks add half).
Stops:
- each class's list changes to you;
- picks that change in the new sets to you, and those that alter play to the user;
- Addons is messaged only after the user's push.

**R4. Leveling, only if R1 finds a change the fight lab reads.** Today, nothing is established; the pet cut is the open question.
When a change is real:
- the knob, bit-identical off;
- rules_retune for the rotations it touches;
- 20-60 races under the stability rule;
- level_guides --measure;
- rest_cues and addon_values.
About 6-14 h overnight, by how many classes it touches. Stop R4: pick changes to you, and to the user when play changes.

**R5. Live logs and class books, when they exist.**
- The demon swing switch: flip it when a log shows the cut on a demon.
- Hunter's Mark rank 4: check it in a log.
- The trainer-ranks assumption: re-check against the first logged kills.
These are read-only checks. Each finding is its own small run.

**Order:** R1 now, then R2. R3a starts when data exist, and R3b after the user's word, never before R2's pin. Then R4 if R1 calls for it.
R5 as the logs appear.

## 3. The re-pin checklist, as steps (CLAUDE.md's list plus the December lessons)

1. The rehearsal (repin_rehearsal.py) builds the patched bench on the new commit. Each edit in patches/forever/edits.json still
   applies, and none is now upstream's own (the Hunter's Mark lesson: read every patch against the new pin's spell data, R35).
2. setup.py --update; set GAMES[...]["commit"] and sim_info.OFFICIAL_COMMITS (with the client build).
3. Diff `sim/core/spelldata/spells_auto_gen.go` between the pins: curves, BasePoints and SPCoef. A hotfix push can be there and in no
   written note; take the ones our text lacks through hotfix_text.py.
4. raidsim/sim_value_audit.py --write. Act on every damage, crit, haste, stat or cost talent listed and not patched.
5. Read each of these and act on its warnings:
   - apl_validate.py --all-talents --write: act on every warning the committed record lacks. An id the update renamed drops its line
     silently.
   - flags_bench.py, then flags-check: no INTERNAL cast.
   - spec_check.py: every entry's `spec` fragment against the protos. Its warnings are fatal.
   - options_check.py --write: a new upstream default is a gap or a measured deliberate difference.
   - gear_check.py --pool: sets that hold items the database lacks. Compare the item count and the source kinds with the previous pin.
     Probe one bench row per standard set for missing_gear.
6. The play check (raidsim/play_check.py --write) for all nine classes. No page push until every raid pick passes and you have read the
   cast lists.
7. For every class whose page records moved: page_setting.py, then **page_tiers.py right after** (4l: the stage D render stopped on the
   hunter tiers because the mark lane ran page_setting only).
8. run.py --all --write and --env environments --write for the research rows. Then parity (upstream_race, siml_upstream_race,
   warlock_upstream_race) and the preset gate.
9. The signature verdicts (render_modes.raid_sig_check, stored by fingerprint) and fightlab/signature_audit.py for the leveling picks.
   render_modes refuses a leveling page with no current check (4k, c8e73167).
10. Guides:
    - guides.py --check --write;
    - a guide whose rotation file changed by an id only (14324 -> 14325) is confirmed with --stamp, after reading the diff;
    - a real rotation change means the guide text is re-read.
11. Texts:
    - stage_e_texts (page-texts.json) re-run;
    - the prose sweep: every old number of a moved pick, decimals included, at its source (guides/<class>.json, level-guides,
      spec_modes.py blurbs, the class READMEs' hand-kept parts, page-texts.json), with the race's date (4j; the hunter sweep script
      r1209/hunter_number_sweep_1210.py is the pattern).
12. The render is the full regen step, never a subset (4k): ml_builds --rank, rebuild.py --steps regen, guides --check, page_lint.
    Market cache: the committed copy in, the working copy back after.
13. After the render:
    - the changed-files check against a snapshot taken before (status and hashes);
    - files that differ only by the generated date (a render past midnight) restored to HEAD (4q, below);
    - any other non-target change is a finding before a commit.
14. Commit. You read the pages. The user pushes.
15. After the push:
    - leveling_incumbents.py --write and commit, when leveling pages moved;
    - GearCheck: page_stat_weights --all (or the classes that moved), then addon_values.py and rest_cues.py; message Addons;
    - Arcea's and Tara's refreshes when their pages moved.

## 4. Lessons to add to search-improvements.md with this plan

- 4q. A render that runs past midnight stamps the new date in every generated footer (280 files on 2026-12-10, 260 of them
  date-only). Before committing, compare against HEAD with the date put back, and restore the files that differ only by it.
- 4r. A rotation file changed by an aura or spell id alone (14324 -> 14325) shows its guide as "re-tuned since". Confirm the stamp after
  reading the diff; it is not a re-tune.

## 5. R1's findings (2026-12-10, read only)

**Upstream** moved again: head 14ebe8735 (2026-12-10 07:06), 55 commits past the pin (10 merges). The commits after 32522a2d are docs
and a test file. R2 pins the head as it stands at the rehearsal.

**Client tables 71346 against 71309** (wago CSVs, cap-1210):
- Every class-spell change is the December tuning that our 2026-12-08 live pull (raw/2026-12-08-live-71309) already took from Wowhead's
  live tooltips: rogue finishers, poisons and Garrote; Hunter's Mark, Arcane Shot and Trueshot Aura; Seal of Fury, Holy Shield and
  Holy Shock; Lacerate; Volley's 30 s category cooldown; Strider Kick; Maelstrom Weapon, Call of Thunder and Boot Knife.
- Items: no stat changes. 12 rows changed only binding or vendor prices (the bosses' quest trophies at a fifth of the price).
- New spells: encounter abilities (Onyxia's enrage timer, Frost Aura, Rootbound Agony and others) and "(DNT) Watchers Reputation
  + 700".
- A live_spells pull at 71346 belongs in R2 (CLAUDE.md, at every simulator update). It should take nothing for class spells beyond
  the pushes 114837-114916 that Wowhead shows.

**Pushes above upstream's carry** (cache 114950, 2026-12-09 22:28):
- none touches a player spell or a gear item;
- 114921: Draconic Infused Emblem (22268, General Drakkisath's drop, the Onyxia attunement chain);
- 114930: Enrage, the text re-issued unchanged;
- 114932: Onyxia's enrage timer;
- 114935 and 114945: Frost Aura (1334683) and two hidden encounter spells;
- 114947: Lunar Bombardment, one attribute bit, not a class spell;
- the rest: creature and creature-difficulty deletions.

**Raid items on Wowhead Forever** (public pages, Drops in... (Zone)):
- Hyjal Summit: 22 new items of item level 65 (one 75), from four bosses, all with live loot counts:
  - Bandalar, Summit Guardian (57 kills looted);
  - Old Gloomlurker;
  - Anara Chillwind;
  - Kathris, who also drops the first Tier 1 tokens (Corrupted Pauldrons of the Sentinel and of the Harbinger).
- The Barrow Deeps: no item listed under the zone yet.
- Onyxia's Lair: her loot exists on Wowhead Forever, reached by item, not by zone. Eskhandar's Collar 2 of 23, Sapphiron Drape 3 of
  23, Head of Onyxia 9 of 23.
- The upstream database (head) holds none of these items, Onyxia's included. R3a has nothing to read from the simulator yet. Adding
  Wowhead's items ourselves is a design question for the Delegator, not part of the plan.

**Pet Scaling's swing cut** (hotfix cache; upstream EV-0280, 2026-12-10):
- Hunter Pet Scaling (415429) took -20% at push 114672. Warlock Pet Scaling (416189) took -20% at 114854. Both went to -17% at 114915.
- Upstream's EV-0280 counts Warcraft Logs:
  - demons do take it: the Sayaad's median hit is 0.796 of the earlier one, the same 17 owners 0.795, Lash of Pain unchanged as the
    control;
  - hunter pets the same way.
  Upstream's head drops "a demon's swing does not take [it] in game yet". Our demon-swing patch (forever_demon_swing.go, default: no
  cut) reads against the new evidence: **a stop before the pin, condition b**.
  Recommendation: retire the patch at R2, so upstream's rule stands (the demon swings at -17%), and drop R5's demon-swing check.
- The fight lab (R4 question): it has no Pet Scaling cut. Its hunter pet swing was fitted to EV-0071, a level-30 log of 2026-10-20,
  before both cuts, and its demons have none either. Leveling pets are about 17% too strong in the lab's swings, if the cut applies
  below 60 (the spells carry no level; both counts are level 60: unconfirmed).
  This is a real change the lab reads, so R4 is called for. Its plan goes to the Delegator first.

**R2's rehearsal** (worktree ~/.wow-forever-tools/wowsims-forever-r1210 at 14ebe8735; deep-runs/r1209/rehearsal-1210.log): every
patch file copied and every edit applied, the bench built.
Read against the new code and spell store (`spells_auto_gen.go`, 9d41fb062..14ebe8735):
- Pet Scaling: both cuts at -17.
- Item and set effects:
  - Hunter Tier 1 5-piece adds Strider Kick;
  - Shadow 5-piece is now Shadow Word: Death;
  - druid Tier 1 flat modifier 3000 -> 4000;
  - Defias Juggernaut gains a 10 s ICD;
  - Lesser Deflection (an item's defense) 2 -> 5;
  - two new item effects.
- Hunter traps: Explosive Trap's ground effect is now its own triggered spell (1334709, 1334724, 1334727).
- Racials: Touch of the Grave reads its rows. Our no_racials guard still covers it (the check at the top of the racial effects).
- No upstream change touches the files or spells of our other patches: the absent rule, below-20 ranks, the pet rule, the paladin
  edits, spell_result and the APL values.
- **One difference: forever_demon_swing.go.** It still applies, but its premise is gone (section 5). Stop before the pin.
