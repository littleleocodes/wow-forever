# Re-pin checklist (hand-kept; started 2026-12-03 for the move from 03b1a2c1e to upstream's head)

The order and estimates are the plan sent to the delegator on 2026-12-03 (steps 0 to 7); this file is the list of named checks that
plan carries, so none is left to memory (search-improvements 3m). Tick each with its date, the commit it was read at and the result.
Candidate head: wowsims/forever 9fdf463ea (2026-12-03 20:29 -0500; 970 commits after the pin, 678 without merges), items on client
1.60.1.71139 with the hotfixes as of 2026-12-03. A later head (after the raids of 2026-12-09) replaces it; redo the reads then.

## Before the pin moves (step 1, the client data)

- [ ] wago.tools tables at 1.60.1.71139 (its newest wowf build on 2026-12-03); TraitTree and the talent rows; `refresh_forever_talents.py`.
      Check first whether talentsforever's export carries the Balance rework (push 114344): Improved Wrath -> Starlight Wrath,
      Improved Moonfire -> Moon and Stars, Improved Starfire 5 -> 2 ranks, Moonfury removed, Dreamstate. The head's simulator refuses
      our Balance builds and the bear's ("talents unknown to the simulator: Improved Wrath, Improved Moonfire, Moonfury").
- [ ] `live_spells.py` pull at 71139, `hotfix_text.py` for every Blizzard hotfix date since 2026-11-23 (row 3k: the hotfix list too,
      not only the client tables), `build_forever_spells.py`, `effects.py`, `render_trees.py`, `validate_builds.py`, `render_builds.py`.
- [ ] Repair every build the new trees break (Balance first); `fightlab/module_lint.py --write` and act on every row; `guides.py --check`.
- [ ] Stamina gives 15 health above 20 (hotfix of 2026-12-01, upstream f56d0f214): the fight lab and the healer lab follow
      (`tables.STAT_FIRST_20` and the health per Stamina), tanks first.

## At the pin move (step 2)

- [ ] Merge the `repin-prep` branch (F:/wow-forever-prep). Hash-movers: lf_bytes (every race fingerprint, signature verdict, play-check
      record, page-setting sha, add-on rotation sha), the below-20 patch (a new bench binary: every cfg_fingerprint), every change to
      gear_tiers / gear_opt / gear_lists / make_lists or the pool data (maker_fp: every list set reads as made under another fingerprint).
- [ ] `setup.py --update`, the pin in `setup.py`, `sim_info.OFFICIAL_COMMITS` with its client build, `apl_validate.py --all-talents --write`
      (act on every warning the record lacks), `spec_check.py --all-checkouts`, `config_check.py`, `options_check.py --write` (one new
      open row on 2026-12-03: shaman classOptions.name), `gear_check.py`, `flags_bench.py --build --write`, `stats_bench.py --build`,
      `sim_value_audit.py --write`, `spelldata_diff.py`, `client_gap.py --write`.
- [ ] Regression baseline current: `fightlab/regression.py` prints IDENTICAL. When it differs, bisect to the commit (a worktree) and re-record (`--update`) only for an intended move that commit names, with a note naming it; a move nobody can name is a stop. A commit that turns on a fight-lab table or mechanic knob re-records it in the same commit (search-improvements 4u; 2026-12-10).
- [ ] **Before the combined gear run** (the Delegator, 2026-12-10): lesson 4w's tool fix in: a per-class lab date (data_build.captured(cls): the talent capture, the class's newest live pull, the date a knob that moves the class went on) in every leveling freshness test (render_modes.current_record and report dates, own_rotation_race, open_builds, level_guides' measured records) and the table knobs in fl_signature.build_fingerprint; with 4v (open_builds dates a one-tree record by its newest rotation, fixed in R4's commit). Until then a knob-on commit drops the moved classes' own-rotation rows and re-checks their signature verdicts by hand. The leveling stat weights carry a lab fingerprint since 2026-12-10 (stat_weights.lab_fingerprint: code, table knobs, rules, data, the build; stat_weights_all redoes a mismatch, addon_values refuses one). The warlock's demon: the last Voidwalker-against-Imp comparison is the A/B of 2026-11-20 (IMP_FROM; the Imp 22-93% slower); the pet cut (0.8-1.4%) did not justify a re-run (the Delegator, 2026-12-10): repeat it in this run if a pet number moves again.
- [ ] `deep-runs/track_lines_1203.py --write` after the head's hunter rotations are converted (upstream e26d635da: Improved Tracking only
      while Track is up). Rehearsed 2026-12-03: Survival, Lone Wolf back to the pin's numbers. Then flags_bench: every Track id "rotation".
- [ ] The official rotations re-converted from the head's `.siml` files (Balance's, Shadow's and Elemental's now in `defaults.siml`; the
      feral `adaptive.apl.siml`; the hunter's `*.apl.siml`): play_check.SIM_ROTATIONS's Balance yardstick moves from the vendored pin file
      (`raidsim/presets/wowsims-03b1a2c/`) to the converted head rotation. The converter lists every condition naming something the
      entry's builds lack and every hidden line; parity and the play check's c2 run the official side under both condition rules
      (row 3x). `shadow_checks_1130.py` and `cat_sub_parity_1120.py` name deleted upstream files (testing.build.json, adaptive.apl.json).
- [ ] **At every pin move, however small** (the Delegator, 2026-12-14, after E-lite's stop 2): re-convert the upstream rotations and
      re-run the parity races. The move from 14ebe87 to 9774cb9 (2026-12-11) changed upstream's `ui/specs/hunter/dps/apls/turret.apl.siml`
      and nothing re-converted it, so Lone Wolf's raid rotation and the Marksmanship parity race stayed on the old pin's file until the
      play check's rule (e) failed on it (2026-12-14), and the pick table then read Marksmanship from the wrong entry (-14.68%).
      Steps: `git -C <checkout> diff --stat <old pin> <new pin> -- ui/specs` (every rotation source that moved); the converters for
      them (`deep-runs/siml_upstream_race.py --copy-only` for the hunter and paladin SIML builds; the others name their converter in the
      file's last commit); LF endings after a converter writes on Windows (siml_upstream_race writes CRLF); then
      `deep-runs/r1211/upstream_fresh_1214.py` must print DIFFERS 0. It compares every copy under `apls/*/upstream/`, which rule (e)
      does not: (e) reaches only an entry's own raid and dummy rotation. Its "no source found" rows (10 on 2026-12-14: Balance, the bear,
      Protection paladin and warrior, Shadow, Smite, Combat configurable, both shaman, aff-wrack) are covered only by the ui/specs diff.
      Then the parity races of every entry whose official rotation moved (`siml_upstream_race.py <entries>`,
      `warlock_upstream_race.py`, `upstream_race.py`), the page records those entries hold (`page_setting.py <class> --stale`), the
      play check, the pick table and `picks_compare` (a row whose number moves 1% or more, or whose entry changes, counts as a change).
- [ ] **Every page push saves its pick table** (the Delegator, 2026-12-14): `deep-runs/r1211/push_step_1214.sh <commit>` builds the table
      from the commit's own page records in a throwaway worktree (`save_pushed_picks_1214.py`) into
      `deep-runs/r1211/pushed-picks/pick-table-<commit>.json` before it pushes, and `picks_compare_1214.py` reads the table of
      origin/main's head and fails when it is missing. Until then it read m1208's table of 2026-12-08, older than the pushes of
      2026-12-10/11, and reported five page numbers already pushed as moves of the E-lite lane. A push made another way (by hand) runs
      `save_pushed_picks_1214.py <commit>` itself, before the push.

## Named checks in the new pin's code (row 3m; each read before its pages are pushed)

Pointers found at the head 9fdf463ea on 2026-12-03; not yet read to a verdict.
- [ ] Fury's Cleave and Heroic Strike with Unbridled Wrath and Flurry (hotfix 2026-11-16): sim/warrior/talents_fury.go registerUnbridledWrath.
- [ ] Flurry keeping its stacks on Windfury Totem attacks (2026-11-17): sim/core/buffs/drivers.go (windfuryTotemStrike, IsWindfuryTotemStrike);
      the shaman's test TestFlurrySpendsOnSwingsAndWindfuryStrikes covers Windfury Weapon, not the totem.
- [ ] Windfury Totem respecting armor (2026-11-16): sim/core/buffs/drivers.go.
- [ ] Demonic Aegis no longer snapshotting (2026-11-20): sim/warlock/armors.go.
- [ ] Judgement's refresh and Oath of Light at 60 min (2026-11-25): upstream 456c2a825 sets Oath of Light to 60 min; Judgement's refresh unread.
- [ ] Chain Lightning consuming Clearcasting with 5 Maelstrom stacks (2026-11-25): sim/shaman/shaman.go maelstromReadyAura,
      talents_elemental.go clearcastingBuff.
- [ ] Not established, assumed (2026-12-03, the Delegator's finding 3): the below-20 rank penalty on the target's flat school bonus
      (Judgement of the Crusader). Our patch cuts it like the rank's own spell power (0ae4f8b3), the conservative reading. Blizzard's rule
      is not documented; CMaNGOS-Classic does the same (Unit::SpellDamageBonusTaken -> SpellBonusWithCoeffs(..., donePart=false), whose
      benefit term carries CalculateLevelPenalty). A combat log of a low-rank Smite or Holy Strike on a Crusader-judged target would settle it.
- [ ] Before any run that may cast a low rank: apl_opt.hand_priced_unlisted() on the new pin's checkout is empty (a new class file reading
      spell power by hand closes the low ranks again until it is wrapped or listed in HAND_PRICED_OK).

- [ ] Preset coverage (the Delegator, after finding 12): every simulator preset is raced in at least one damage entry (its own presets
      after preset_names, or a gated row the layout gate admits), so the "ahead of or on par with the simulator builds" rule keeps full
      coverage. Pin, branch code, 2026-12-03: 38 presets, 0 raced nowhere. Re-check on the new pin's presets and in the pick table's
      presets block.

## specs.json evidence re-reads (row 3o)

- [ ] Every `buffs_off_notes` and `not_measured_notes` entry against the new code and the hotfix list (written 2026-12-03: Trueshot Aura,
      the Moonkin aura and Leader of the Pack are still set by the class itself at the pin and the head).
- [ ] Murder's 30% raid share names Classic's raids; re-derive it from Forever's raid bosses once the raids of 2026-12-09 are known.

## Items and gear (step 5; row 3l)

The head's item database against the pin, 2026-12-03: 7,422 -> 7,424 items, none removed; 174 changed outside their sources; quest sources
1,137 -> 1,414 (QuestieDB reward links), items with no source 2,270 -> 1,809. Our 385 set files hold 490 items, all present; 13 changed:

| Item | Set files | Change at the head |
|---|---|---|
| Don Julio's Band 19325 | 112 | unique -> limitCategory 722 (shared with Don Rodrigo's Band) |
| Don Rodrigo's Band 21563 | 8 | limitCategory 722; class allowlist removed (more classes may wear it) |
| Felstriker 12590 | 19 | 0.55 -> 0.5 PPM; the buff applies at the proccing hit |
| Spiritcaller Leggings 273932 | 6 | Strength 16 -> 18, Agility 14 -> 12, Intellect 15 -> 14, Expertise 12 -> 0, +11 healing and spell damage |
| Second Wind 11819 | 5 | gated to an area type (Mountainous) |
| The Immovable Object 19321 | 4 | block value 79 -> 66 |
| Warpwood Bracers 270124 | 3 | +9 health every 5 s |
| Hand of Edward the Odd 2243 | 2 | 1.0 -> 1.15 PPM |
| Stormpike Insignia Rank 6 17904 | 2 | +30 health every 5 s |
| Mark of Tyranny 13966 | 1 | gated to Strongholds/Cities |
| Grovekeeper Leggings 273896 | 1 | Expertise 15 -> Agility 15 |
| Ring of Nature's Cycles 275740 | 1 | +9 health every 5 s |
| Evergreen Shield 279262 | 1 | block value 58 -> 44 |

Zarla's Snack Pouch 276744 and Dragon's Call 10847 (8 files each) are now simulated as guardians.
- [ ] Category 722: ASSUMPTION, quantity 1 (one ring of the two per set). The category is not in wago's ItemLimitCategory table at 71139;
      upstream's db.json sets it. gear_opt.unique_keys already reads one item per category; 0 of our files hold two. Read the two rings'
      Wowhead Forever tooltips for the unique-equipped line before any in-game question to the user. Write it into the eligibility notes.
      READ 2026-12-03 (Wowhead Forever, tooltip endpoint and item pages): neither ring's Forever tooltip carries a "Unique" or
      "Unique-Equipped" line. Don Julio's Band: Binds when picked up, Finger, +10 Stamina, Requires Level 55, Requires Stormpike Guard -
      Exalted and Frostwolf Clan - Exalted, 1% hit, 1% crit, +14 attack power. Don Rodrigo's Band: Binds when picked up, Finger, +6 Stamina,
      Requires Level 60, the same two reputations, 1% crit, spells pierce 5 resistance; no class line. The page's "unique" mentions are
      comments imported from Classic (2006). So the tooltip neither confirms nor refutes the category: the quantity-1 assumption stays
      (upstream's db.json is its only source), and the in-game check is "can one character wear both rings at once?".
      DECIDED 2026-12-03 (the Delegator): the assumption stays and the in-game check is not asked (the rings need levels 55 and 60 and both
      Exalted reputations, which the user's characters do not have); a combat log or a profile with both rings worn would settle it.
- [ ] Onyxia's three (Master's Robe 10254, Exalted Shield 14982, Holy War Sword 15221), READ 2026-12-03 on Wowhead Forever's item pages
      (dropped-by lists): 35, 18 and 51 creatures, none of them a Forever-only creature (no id from 200000 up). The rows spread over
      Molten Core, Blackwing Lair, Zul'Gurub, both Ahn'Qiraj, Naxxramas, Upper Blackrock Spire, Stratholme, Scholomance, Kazzak, Azuregos and
      the Dragons: Classic's world-drop table. Onyxia's row (1,321, 866 and 1,105 of 37,824 kills; classification 3) carries no location;
      the kill counts include Classic's (search-improvements 4d). The robe and the sword are also in Eternium Lockbox. No Forever-only
      source fact exists for any of them. All three are random-suffix items (db.json randomSuffixOptions 24, 34, 35; the tooltips read
      "<Random enchantment>"), which gear_opt.class_picker's fits refuses, so no maker can place them: keeping or dropping them changes no
      set. DECIDED 2026-12-03 (the Delegator): kept as they are, no ruling needed now; they are inert because no maker can place a
      random-suffix item. If the makers ever learn random suffixes, the source question comes back.
- [ ] Second Wind and Mark of Tyranny: an area-gated item may do nothing in a raid; read the gate before a make keeps them.
- [ ] Infernal Lasso 219345: still absent at the head (upstream's ItemDenyList, tools/database/overrides.go:285): stays out; nothing to do.
- [ ] The faction check: at the head, QuestieDB's links make gear_lists.faction_of read the Highborne Research Tablet as Alliance-only
      (quest 89053); Songstone of Ironforge, Magni's Will and Royal Seal of Eldre'Thalas still read "anyone's". The fallback to
      item-sources.json's side is a proposal waiting for the user (2026-12-03), as is splitting neutral lists by faction.

## The 66 list-rule rows under the head's database (read-only, 2026-12-03; gear_check --lists-final with WOW_FOREVER_SIM at the head)

66 set files, nine items. Each item had no source in the pin's database; the head's database gives it one. gear_lists.item_kinds reads
item-sources.json's facts only when the database has no source (`if not it.get("sources") and iid in ctx["added"]`), so at the head the
database row wins over our read of the live game.

| Rule broken | Item | Set files | Kinds at the pin (our facts) | Kinds at the head (the database's row) | Reading |
|---|---|---|---|---|---|
| not in Easy Pre-BiS | Robes of Dark Summons 280057 | 39 | dungeon_drop_easy: Impaan the Imprisoner, Blackmaw Hold, 33.5% | dungeon_drop, chance unknown | pool fault |
| not in Easy Pre-BiS | Zarla's Snack Pouch 276744 | 8 | dungeon_drop_easy: Blazeroar, Alcaz Prison, 32.9% | dungeon_drop, chance unknown | pool fault |
| not in Easy Pre-BiS | Heartflame Gauntlets 280028 | 7 | dungeon_drop_easy: Cinder and Vitrix, The Shaper's Terrace, 49.9% | dungeon_drop, chance unknown | pool fault |
| not in Easy Pre-BiS | Behemoth Bones 280065 | 4 | dungeon_drop_easy: Blackmaw Behemoth, 32.7% | dungeon_drop, chance unknown | pool fault |
| not in Easy Pre-BiS | Flameslash Crescent 280056 | 3 | dungeon_drop_easy: Impaan the Imprisoner, 30.9% | dungeon_drop, chance unknown | pool fault |
| not in Easy Pre-BiS | Blackmaw Chain Belt 280067 | 1 | dungeon_drop_easy: Blackmaw Behemoth, 29.1% | dungeon_drop, chance unknown | pool fault |
| not in Easy Pre-BiS | Lucky Shovelnose Tuft 280060 | 1 | dungeon_drop_easy: Bonesnout the Unbroken, 33.0% | dungeon_drop, chance unknown | pool fault |
| not in Easy Pre-BiS | Tuskblade Halberd 280059 | 1 | dungeon_drop_easy: Bonesnout the Unbroken, 32.4% | dungeon_drop, chance unknown | pool fault |
| Alliance only | Highborne Research Tablet 260205 | 12 (Horde sides) | quest, all three lists, faction read "anyone's" | quest 89053 "Your Final Reward", faction 1 | a real side, now seen |

- The eight drops: Blackmaw Hold, The Shaper's Terrace and Alcaz Prison are Forever's own 5-player dungeons (gear_tiers.DUNGEONS since
  2026-11-24). The Easy drop rule takes its chance from the Classic dump (dungeon_drops.csv), which has none of them, so the database's row
  reads "chance unknown" and the item drops to the True lists. Our facts carry Wowhead Forever's chance (29-50%). Not a change in the game:
  a pool fault of the Tablet's kind. Proposal for the re-pin (not done, needs a go): where the database's drop row has no chance and
  item-sources.json holds a drop fact for the same creature, take the fact's chance.
- The Tablet: our own fact says side 1 (Alliance) as well; the pin's pool read it as anyone's because the database had no row. At the head
  the Tablet flips by the database alone, so its 12 Horde files change in the re-make whether or not the faction fallback is approved; the
  fallback (still the user's) only decides Songstone of Ironforge, Magni's Will and Royal Seal of Eldre'Thalas.
- [ ] At the re-pin, before any make: the fix for the eight (or a ruling), then lists-final under the new pin shows 0 of these rows.

## Moved builds to read at STOP B (the smoke of 2026-12-03: full raid, 1,000 fights, seed 1, standard sets; noise under about 1%)

Hunters -4.8% to +7.9% (Track; pet focus, hawk crit, pet white crit), rogues +1% to +5%, Demonology +3%, Enhancement -1.4% to -2.5%,
the tanks -1.6% to -3%; upstream changed its own builds or rotations for Balance, Retribution, Shadow, SV Melee, Combat, Elemental, the
warlock's Wrack and Demonology, and the Protection warrior: the "simulator build first" re-checks (step 4).

## Faction fallback: the class-quest items (read 2026-12-04 for the re-make; the Delegator's doubt on a879156e)

Forever opens both classes to both factions (client CharBaseInfo, 1.60.1.71037: Paladin = Dwarf, Human, Undead; Shaman = Dwarf, Orc,
Tauren, Troll, Windshaper Skyborne), so a side read from a paladin or shaman class quest is Classic's class split unless a Forever record
says otherwise. Wowhead Forever's quest pages (Quick Facts):
- 18471 Royal Seal of Eldre'Thalas (shaman; the head database's classAllowlist [7]): quest 7505 "Frost Shock and You", Side: Horde, no
  class line, added 1.13.2 "Classic" (a Classic record), turned in inside Dire Maul. item-sources.json: side 2. Not established for Forever.
- 18472 Royal Seal of Eldre'Thalas (paladin; classAllowlist [2]): quest 7501 "The Light and How To Swing It", Side: Alliance, no class
  line, added 1.13.2 "Classic", turned in inside Dire Maul. item-sources.json: side 1. Not established for Forever.
- 18807 Helm of Latent Power: quest 7668 "The Darkreaver Menace", Side: Horde, Class: Shaman, added 1.13.2 "Classic"; giver Sagorne
  Creststrider in Orgrimmar (a Horde city: an Alliance shaman's route to it is not known). item-sources.json: side 2. Kind: a shaman class
  quest (Scholomance). Not established for Forever.
- 227935 Hammer of the Fallen Thane: quest 84332 "A Thane's Gratitude", **Side: Both**, Class: Paladin, added in patch 1.60.1 (a Forever
  record; the last of five parts, started and ended at a Mysterious Chest in the Eastern Plaguelands). item-sources.json: **side 1, wrong**
  by Wowhead's own Forever record. Kind: a paladin class quest chain made for Forever.
The Delegator's proposed rule (no side from a quest class-restricted to a class Forever opens to both factions, unless a Forever fact
confirms it) would leave all four neutral; the Hammer's own Forever record already says Both. For the re-make: where item-sources.json's
side 1 for 84332 comes from, and whether other Forever-made quests carry a side their Wowhead record contradicts.

## No-PvP answers owed at the re-make (2026-12-04; the GearCheck window's "Without PvP gear" switch, user-approved version 1)

Lists that hold a PvP item with no no-PvP answer (the window's status "not_made"), read from gear_tables' records on 2026-12-04. Each
needs at the re-make a no-PvP block (True Pre-BiS, True BiS) or a per-slot alternative with its gap (Easy Pre-BiS). The PvP items are
battleground rewards: Arathi Basin reputation (League of Arathor, The Defilers), Warsong Gulch vendors (Illiyana Moonblaze, Kelm
Hargunth), Alterac Valley vendors (Gaelden Hammersmith, Grunnda Wolfheart).
- True Pre-BiS / True BiS (7): the bear tank, both lists (shoulders, wrists, waist, feet, a ring, the main hand); Protection paladin,
  both (The Immovable Object); Protection warrior, both (shoulders, wrists, hands, legs, The Immovable Object); Combat daggers True
  Pre-BiS (Don Julio's Band). The tank lists were never made without PvP; the daggers variant's was not.
- Easy Pre-BiS (16, each with its Alliance and Horde blocks): Balance, Arms, Fury, Affliction, Affliction/Destruction,
  Elemental/Enhancement, the five rogue specs (Assassination, Combat, Subtlety, Assassination/Combat, Assassination/Subtlety: all the
  waist), Shadow (waist and Rune of Perfection), Discipline/Holy (waist), Feral Combat and the bear (Legionnaire's Band or Protector's
  Band), Protection warrior (Legionnaire's Band). The Easy waist lines the pages print (Frost and others) are the per-slot answers the
  rest lack.
- Only looks unanswered, to check: Theramore Gauntlets (Protection warrior True Pre-BiS) is marked PvP, but its source is Theramore
  Expeditionary Force reputation. If that faction is no battleground faction, the mark is wrong and the slot needs no answer.

## From STOP B part 1 (2026-12-04, the Delegator's answers)

- **Sunder Armor and Expose Armor** (upstream's EV-0256, at 496baf7f1 in sim/core/buffs/drivers.go): observed in game, not read from a
  tooltip or a note. Warcraft Logs, 279 reports on forever.warcraftlogs.com, 2026-11-26 to 12-04, client 1.60.1.71139 by report date:
  Expose Armor landed on a Sunder-stacked target 48 times in 10 reports and Sunder Armor came off in the same millisecond each time; no
  Sunder Armor apply, refresh or stack logs while Expose Armor is up (how many casts fell under it is not counted). The warrior guides
  say it as observed: "in Forever, Expose Armor removes Sunder Armor and stops it stacking (combat logs on client 71139)". Re-read the
  note at every re-pin; a later note that narrows it changes the guides.
- **Hunter melee-dps parity lead** (+5.37%, upstream's SV Melee option set): an artefact of the no-pet entry (petType PetNone, uptime 0;
  upstream's set has a Raptor at full uptime). No page uses melee-dps; the pet pages run in survival-pet-raid, where upstream's current
  SV Melee string and our copy (beast-survival-sv-melee-preset-raid) race the same to the cent (page setting, 10,000 fights, seeds 1-2).
  At the re-make: mark melee-dps a no-pet variant in the parity list (or retire it there).
- **Hammer of the Fallen Thane** (227935): item-sources.json has it Alliance only; Wowhead Forever's quest 84332 is Side: Both. Fix the
  fact with the re-make's data (above). The two Royal Seals and the Helm of Latent Power stay open to anyone, as not established.
- **Track lines**: the Beast Mastery pick (beast-mastery-ml-raid) takes no Improved Tracking, so its guide carries no Track sentence; the
  other four hunter raid guides do.
- **The exact filler pass and the raid-utility table** (STOP B part 2a): deep-runs/credited_fillers_1120.py moves a point by
  utility_tags' order, which does not read trash_tags.RAID_UTILITY or trash_use, so on the simulator's Moonkin build it moved Dreamstate
  (credited raid utility since 2026-12-04) into Improved Entangling Roots. At the re-make: the pass treats a talent the play check
  credits (trash value, RAID_UTILITY) as useful, never a free point to move.
- **Short checks in a hit-starved set** (STOP B part 2a): talent_opt's short checks run in the entry's standard gear; Retribution's is
  short of hit, so the check proposed 2 points Reverence -> Precision (+2.85% there, +0.20% / +0.50% in the page's True Pre-BiS set). At
  the re-make: run the short checks in the page setting (the pick's own list set), or re-race every escalation there before it counts.
- **The Horde Tablet swap's leftovers** (2026-12-04, horde_tablet_apply_1204.py; the user's yes on STOP B): 12 Horde blocks got Hand of
  Justice (10) or Adaptive Combat Assistant (the two Survival lists) in the Tablet's slot, their record blocks the slot's name, kinds
  and trinkets (an `edits` line each). gear_lists.marks today also gives five of them (the rogue Assassination, both Assassination
  hybrids, Subtlety and Fury Easy Horde blocks) a slot-16 "type_conditioned" mark (an Elemental bonus not counted) the records lack:
  left out of this one-slot write, and very likely missing from the other sides' blocks too. At the re-make: the marks come with the
  lists. The page-setting race behind the swap: deep-runs/m1125/horde-tablet-1204.json (-0.03% to -0.60% against the Tablet).
