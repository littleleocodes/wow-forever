# Handoff — continuing this project in a Claude Code cloud session (updated 2026-10-17)

> **2026-11-19: the audit session.** A fresh local session for the full audit the user asked for reads [`_reference/audit-brief-1119.md`](_reference/audit-brief-1119.md) first: the Ice Barrier miss, the failure patterns, the measured checks, the running gear night and how to work next to the lane session. This page's cloud notes and its 2026-10-17 state are older.

This knowledge base was built in local Claude Code sessions on Windows (project in `F:\wow-forever`, simulator tools in
`%USERPROFILE%\.wow-forever-tools`) and moved to GitHub on 2026-09-28 so the work can continue in Claude Code cloud sessions.
Read `CLAUDE.md` (the conventions, loaded automatically) and `_reference/README.md` (the top-level `README.md` is the player
index), then this page; the current work is the 70425 re-run (`_reference/rerun-70425.md`: plan, state and the after-re-pin
checklist), then the work list `_reference/page-audit.md`; the read-only audit of 2026-10-17 is `_reference/audit-2026-10-17.md`.

## Start of every cloud session

1. **Only if the task needs the raid simulator** (`raidsim/run.py`, `apl_opt.py`, `talent_opt.py`, `calibrate.py`, `rebuild.py`
   with the raid step): `python _reference/data/cloud_setup.py` (add `--classic` for the Classic-era checks). It pip-installs
   `requirements.txt` (numpy, scikit-learn), builds the official wowsims/forever simulator (github.com/wowsims/forever) at the pinned
   commit **09e7398** (client 1.60.1.70450; `raidsim/setup.py` GAMES) with our patches and the `foreverbench` tool under
   `~/.wow-forever-tools/wowsims-forever`, and runs the checks. Until 2026-10-18 it built the ElliotWood/Forever fork (b7083fa, deleted
   that night; `_reference/sim-port.md`): every raid number on the pages is still the fork's until the raid re-run. It takes several minutes: run it in the background (or
   with the 10-minute timeout) and read its output. The container is thrown away after the session, so the tools are rebuilt
   each session that needs them.
2. Everything else (fight lab, scorer, healer lab, renderers, validation) needs only Python 3 and numpy:
   `python -m pip install -r requirements.txt`.
3. **Commit and push before the session ends**: files left in the container are lost. Commit to a branch and open a pull
   request, or push to `main` if the user says so.

Cloud notes:

- Linux paths and tools: the scripts handle both platforms (the bench is `foreverbench` there, `foreverbench.exe` on Windows).
  `raidsim/setup.py` uses the container's Go (with `GOTOOLCHAIN=auto` the Go module proxy supplies the version the simulator's
  `go.mod` asks for) because go.dev is not on the default network allowlist, and falls back to the `grpcio-tools` protoc if the
  GitHub release download is blocked.
- Network: the default "Trusted" access reaches GitHub, the Go module proxy and PyPI, which is enough for `cloud_setup.py`. The
  data sites (talentsforever.com, warcraftforever.games, thewowdb.com, wago.tools, wowforevertalents.com) are not on it: the beta
  data refresh (`refresh_forever_talents.py --fetch`, `check_beta_build.py`) and the talentsforever comparison below need the
  cloud environment's network access set to Full, or Custom with those domains.
- Long jobs: shell commands stop at 10 minutes. Run `rebuild.py`, `apl_opt.py --all`, `talent_opt.py` and big races in the
  background and poll their logs. Timings from the local machine (12 threads): full raid step with `--jobs 3` about 20 minutes,
  a rotation pass over every entry about 2 hours, a talent search 1 to 5 minutes, regen about 15 minutes.
- The repository stores LF line endings (`.gitattributes`). The local sessions' notes are in `_reference/notes/` (below).
- **Fresh checkouts read every raid entry as "Being checked"** (2026-11-23, open until the next re-pin): the play check's and the
  races' fingerprints (run.play_fingerprint, run.cfg_fingerprint) hash the raw bytes of the rotation and gear files, and the local
  machine's working tree holds those files with CRLF (written on Windows, or checked out before `.gitattributes`): all 35 raid entries
  have at least one such input. A fresh LF checkout therefore sees every play check as stale, and the raid pages a regen writes there
  say "Being checked". Do not regenerate pages or re-write those files in a cloud session to "fix" it. The fix, agreed with the audit
  session for the next re-pin when every play check runs again: hash files with CRLF read as LF, write rotation and gear files with LF.

## Re-make after 2026-12-09 (waits for the user's word)

Items queued for the re-make once the raids are open; none of them starts before the user says so.
- **Enchant Weapon - Spell Power in five standard gear sets** (found 2026-12-06 in Arcea's end-game research; queued by the
  Delegator's ruling the same day). Its only source is Molten Core, which Forever lacks, yet it sits on the weapon of
  `raidsim/gear_sets/forever/druid-balance-p1.p1opt`, `mage-dps-p1.p1opt`, `priest-dps-p0.p1opt`, `shaman-elemental-phase_1.p1opt`
  and `warlock-dps-mc.p1opt` (`.gear.json`). No list or tier set (`tiers/`) carries it, so the pages' gear tables and True Pre-BiS
  numbers are clean; the standard sets drive the rotation searches and races. Give each a reachable enchant (the spec's True Pre-BiS
  list's own: Revelation for the warlock), then re-race the entries, re-run their play checks, and rewrite the warlock guide's line
  (`_reference/data/guides/warlock.json`: "The simulated weapon carries Enchant Weapon - Spell Power, so that line never fires"),
  re-checking the Revelation Shadow Bolt line it describes.
- Lesson of the same day (the Delegator's): a research file must not cite a source a refresh overwrites. Keep a dated copy of the
  armory snapshot a finding cites beside the report (Arcea's 12-05 quest list was overwritten before the Onyxia finding was checked).

## Parked: item effects for leveling (the user's yes of 2026-12-11; starts only on the Delegator's word)

The user, 2026-12-11 14:20: "I say yes to the leveling project but we keep it on the list of things to do for now. We have a bunch of
other things to run currently that are more important with all this new raids and content coming out." It starts after the combined
gear run and whatever raid work comes before it, on the Delegator's word.
- What: the fight lab plays no item effect today (neither does the healer lab), so GearCheck's leveling tooltip says "not counted" for
  procs and uses. Sizing of 2026-12-11 (`deep-runs/r1211/leveling_effects_count_1211.py`, `leveling-effects-1211.json`): 385 items of
  required level 10-59 (green to epic, out now, no raid drop) carry a proc or a use.
- Stage 1: damage on hit and damage procs while worn (214 items). Build one shared effect layer in the engine: on-hit rolls by procs per
  minute or chance, internal cooldowns, direct and periodic damage spells. Each class module needs a hook where it lands its own hits
  (spells, the hunter's ranged, pets). The rates come from the client (proc chance, internal cooldown) and the simulator's generator
  (procs per minute of chance-on-hit items); Classic's rate is a stated guess where neither has one.
- Stage 2: timed stat or damage buffs and uses (about 50 items), through the gear-bonus path, pressed when ready at the pull. Long
  cooldowns are fair because the lab's sessions carry cooldowns and rest between kills.
- Tests: the mage regression stays bit-identical with no item; one test per effect kind; the play check covers item casts.
- Measuring: each effect for the leveling picks that can wear it, every 5 levels from its own level to 60, 3,000 fights on two seeds
  (12,000 within 1% of the anchor), at both of the lab's gear points per level (standard gear and the level's best Forever set), as the
  stat values are, so GearCheck places it by the character's own gear. About two nights at full power; 2-3 working sessions to build.
- Export: `item_effects` (the raid key agreed with the Addons session on 2026-12-11) gains a `levels` block beside `lists`:
  levels = { "<level>": { points, se_points, pct, ref, anchor } } in the leveling values' unit, its final form settled with Addons when
  the work starts.
- Not counted for good: escapes, speed, most utility ("other" in the count), summons that only tank, random effects (Six Demon Bag).
  Heals, absorbs and stuns (a later stage 3) show only as less eating and fewer deaths, and are rougher.

## Where things stand (2026-10-17)

- **The 70425 re-run** (started 2026-10-16; plan, scope and checklist in `_reference/rerun-70425.md`). Talent and spellbook data are client
  1.60.1.70425 (captured 2026-10-16; client 70450 of 2026-10-17 changed no talents); 55 mage, priest, shaman and warlock builds repaired
  for the new trees (`repair_builds.py`). The simulator pin b7083fa turned out to carry pre-16-Oct spell data (audit finding 43), and
  upstream landed the four classes' new trees in client 70450 on 2026-10-17, so **every raid result waits for one re-pin** to upstream's
  latest; the hunter, paladin and druid raid confirm runs of 10-16/17 on b7083fa are to be redone after it.
- **The simulator moved** (2026-10-18, user decision, audit 2 row 1): the ElliotWood/Forever fork was deprecated and deleted; the "re-pin"
  above became a port to the official github.com/wowsims/forever (pin 09e7398, client 70450; web UI and share links wowsims.com/forever).
  State and open items: `_reference/sim-port.md` (the gear sets must be re-made from the official item database before any raid number
  means anything). The pages' raid numbers are still the fork's (2ce8265, and b7083fa for hunter, paladin and druid); the renderers say so
  from each record (`_reference/data/sim_info.py`).
- **Order of work** (user decision 2026-10-17: "Leveling first, re-pin later"): (1) the audit's fight-lab and healer-lab fixes (done
  2026-10-17 before resuming); (2) `bash _reference/data/deep-runs/sweep_70425_lev.sh` (git-ignored; markers in `deep-runs/s70425/`, log
  `deep-runs/sweep-70425.log`; resume with the same command): leveling rules re-tuned and certificates or open searches for every class
  the fixes touched, order repair, races and reports, the priest and shaman healer searches, regen; (3) the re-pin and all raid work
  (checklist in the plan).
- The beta's last full day is 2026-10-21; launch is 2026-11-04.

## Before the re-run (2026-10-15)

- **Data and simulator**: beta client 1.60.1.70291 (talents, spellbooks and client tables of 2026-10-08, `raw/2026-10-08-beta-70291/`;
  `_reference/data/data_build.py` names it everywhere), simulator ElliotWood/Forever **2ce8265** with this project's patches
  (`raidsim/patches/README.md`). The final races ran race-neutral (`WOW_FOREVER_NO_RACIALS=1`; `_reference/race-sweep.md` for players
  who want their race's share).
- **The 70291 sweep is done** (2026-10-09 to 2026-10-15 05:21, committed in 665a942; driver `_reference/data/deep-runs/sweep_70291.sh`,
  git-ignored):
  - P2: the open raid and leveling talent searches for every class, their winners written as `-open-raid` / `-open-leveling` builds
    (`open_builds.py`); leveling rules re-tuned from scratch after the 2026-10-09 module fixes (shaman, rogue, druid, warrior, priest,
    warlock, hunter), with races and reports.
  - P3: healer deep searches (priest `holy-ml-heal` +0.8%, `discipline-ml-heal` +5.9% over the hand drafts; paladin `holy-ml-heal`
    34/11/6; druid `restoration-ml-heal` 11/5/35; shaman Restoration confirms its pick) and tank deep searches (paladin
    `protection-ml-tank` +4.1%; warrior and druid confirm theirs).
  - P4: the machine-learning pipeline fresh for every damage spec on the new simulator: new hunter `beast-mastery-ml-raid` (31/20/0)
    and `beast-marks-ml-raid` (7/39/5, replaces `mm-hawk-raid`), rogue `daggers-split-ml-raid` (30/19/2), shaman
    `elemental-enhancement-ml-raid` (17/26/8, replaces `elemental-raid-dps`); every other spec's search confirms its pick. A hybrid's
    full-raid winner gets its own `<tier>-raid` gear sets (page audit B1).
  - P5: every entry re-raced (dummy and environments), winners tidied, rankings (`_reference/dps-rankings.md`), gear links, unused
    abilities, the own-rotation race, all pages regenerated.
  - P6: known positives 4 of 4 PASS (`_reference/search-check.md`); fight variety: every pick best or within 2% in every fight
    (`_reference/fight-variety.md`); link check clean.
- **What's next: the page audit** (`_reference/page-audit.md`, hand-kept, 272 findings of 2026-10-14 with a status each). Its order of
  work after the sweep: the data fixes C1-C7 (leveling builds that lost their orders in the 70170 repair, so the recommended warrior and
  druid leveling builds are wrong until re-raced; stale paladin Protection leveling numbers; removed talents in `core[]`; build names;
  hybrid names), the leveling re-races C1/C2 need, the renderer fixes B2-B18, the hand-kept text D1-D7 (guides that contradict the tuned
  rules or the builds, class overviews, adaptation notes, repo docs, orphan pages), the variant and sensitivity reports still on 70009
  (B14), then regen, and a last check of every page.
- **Tier list** (user request 2026-10-14, decisions F1-F3 in the audit): DPS by full-raid DPS, healers by healer-lab capacity, S/A/B/C at
  3/10/20% of the role's best; **no tank tiers** (tank value is relative to each class's own hand draft): the three tanks are listed with
  their numbers and a note that they are not comparable. A tier-list renderer does not exist yet.
- **Healer and tank gear** (decision F2, "real sets for both"): tanks get pre-BiS and BiS sets chosen in the simulator like the damage
  specs; healers get sets from healing stat weights measured in the healer lab (new tool needed: healers are in no community simulator);
  both pages then get the linked gear table the damage pages have (audit B4).
- **Still open from earlier**: the scorer's fight-lab and raid calibrations predate 70291 and the pet patches (they feed the stats
  model's orders, screening, respec plans and audits, not the page picks: `rebuild.py <classes> --steps calibrate,raid`); several
  generated audits were last run before 70291 (audit A8: race sweep, raid buff values, setting audit, scenario audit, PvP check); at the
  end of the beta: refresh to the final build, move the simulator pin, then `deep_class.py` per class (CLAUDE.md "Deep optimisation").

## Layout (since 2026-09-29; leveling and raid player pages only since 2026-10-04)

- `README.md` (top level): the player index, every class with its best leveling and raid spec (generated by `render_modes.py`).
- `<class>/README.md`: "Pick your spec" (a grid of specs x leveling / raid, ✅ recommended picks, 🔬 derived and ⚗ generated builds,
  "Hybrid builds") and "Which spec is best?" (leveling ranked by fight-lab time per kill, raid damage by full-raid DPS, healers and
  tanks listed), then the hand-written overview, then "Research files".
- `<class>/leveling|raid/<spec>.md`: one spec in one mode: build, talent-calculator link, talent order, what to press, why the rotation,
  gear (raid), numbers. Specs are the three trees plus named hybrids (`spec_modes.py`: 30+ points in a tree = that spec, else a hybrid;
  a build's `spec` field overrides; `HYBRID_NAMES`). No PvP player pages and no training-dummy numbers since 2026-10-04 (user decision);
  the PvP builds stay under `research/pvp/`.
- `<class>/research/`: everything behind the player pages (leveling/, raid/, pvp/, spells/, talents/).

## Work log, 2026-09-29 to 2026-10-09 (history: check against the code and CLAUDE.md before acting)

- `spec_builds.py` filled the 25 empty spec x mode slots with generated builds (tier draft, `generated`, ⚗ on the pages): PvP builds for
  every spec, Arcane / Subtlety / Affliction / Demonology / Destruction leveling, Beast Mastery raid (30/21/0, 469 dummy DPS, ties the
  22/29/0 Hawk build) and Elemental raid (31/7/13, 398, ties the 29/22/0 hybrid). Numbers in `_reference/data/spec-builds.json`.
- **Fair dummy vs raid comparison** (same day): the standard fight is now 180 s; the environments run adds a buff ladder (where each
  spec's raid gain comes from: mana, armor, physical, spell, rest) and DPS by fight length (1-6 minutes); the raid pipeline was re-run
  at 180 s (every hand draft stands). Player rotations are simplified to class spells in plain words (`simple_rotation.py`), leveling
  pages use hand-kept steps (`leveling-steps.json`). Open: re-run the rotation searches at 180 s (they were tuned at 120 s).
- **Filler audit** (same day): 30 raid builds moved zero-value points into useful talents or DPS gains (Frost Winter's Chill mage
  +8.8%, Mutilate rogue +6.0%, full-buffs hunter +5.3%, Frostfire +2.5%, Protection paladin +2.4%); rotation bugs fixed on the way
  (Fury dummy rotation had dropped Bloodthirst: +2.3%; Arms two-hander never cast Death Wish: +3.1%). Raid pipeline re-run at 180 s:
  every hand draft stands. Cloud note: the container is reclaimed when the session idles, which kills background jobs; long runs need
  resumable scripts (done markers) and scheduled check-ins (send_later) to keep the session awake.
- Candidates were not pruned: the fight-lab calibration fits jointly over every saved candidate (the fix for the optimizer's swings),
  so deleting them would change future fits. They sit under `research/`, out of a player's way.

- **Derived builds for every spec x mode** (2026-09-30, user request "each spec to have a leveling, raid and PvP spec that we can
  best derive from everything"; rule: a derived build replaces a hand draft only when 2%+ better, the hand draft stays as the
  alternative; see CLAUDE.md "Derived builds"). Records `_reference/data/derived-{leveling,raid,pvp}.json`.
  - New fight-lab rotations: Arcane, Subtlety, Demonology, Destruction, Holy/Discipline priest, Holy/Protection paladin, Protection
    warrior (engine shield block). Fixes found on the way: Ret's in-combat seal recast never registered (~0.5% per kill); Pandemic/Ruin
    crits were x2.5 instead of x2.0 (Affliction ~2.4% slower at 60); warlock and paladin fight-lab calibrations re-run after them.
  - Leveling: every spec has a leveling build; healer and tank specs get their own, compared on their page with the damage spec
    they could level as (Holy/Discipline priest about twice as slow as Shadow; Protection warrior +33% vs Arms, Protection paladin
    +17% and Holy paladin +4% vs Retribution). Their talent orders come from a borrowed damage model, so the healing/tanking points
    come late in the order: a real gap for players who want to heal or tank dungeons while leveling. Replaced a hand/optimizer build:
    Fire (+3.0%). Every other hand draft stands (searches found under 2%).
  - Raid: talent searches from each spec's best build (min 30 points in the tree; tanks keep their own tree points). Winners: Survival
    melee hunter (+3.3% over the hand draft), Combat daggers rogue (+5.7%), Enhancement (+3.1%); new Beast Mastery build (replaces the
    generated one). All others stand. Healers (healer lab pipeline, heal,adopt): every hand draft stands (best challenger +0.3%).
  - PvP: model + talentsforever.com pick rates; derived builds lead in 7 specs whose hand drafts the model scores 59-86% of its optimum
    (Frost, Arms, Marksmanship, Resto druid, Assassination, Elemental, Affliction); Shadow and Subtlety (borrowed model) keep theirs.
    This is the model grading itself: no simulator plays PvP.
  - Cloud: the container was reclaimed twice while the session sat idle between check-ins, killing the runs; the session then
    stayed in one turn, polling (scratchpad `derive/wait.sh`), and the runs finished.
  - Open: cross-spec raid rankings mix gear tiers (warlock MC set, Shadow pre-raid, paladin default, feral launch vs phase-1 BiS):
    equalize the gear and re-race. The new leveling specs have no PIPELINE entry, calibration or scorer model of their own.

- **Equal-tier raid gear** (2026-09-30, after the derivation): `raidsim/gear_opt.py` (see CLAUDE.md). The simulator's presets were
  not one tier; with one common phase-1 + Forever-launch pool every damage spec was re-geared and re-raced. Warriors +71-76%
  (their "p1" presets held caster and tank items), Retribution +51%, Shadow +31%, casters +13-22%, the rest 0-5%. Top of the dummy
  ranking now: Demonology 679, Frost/Arcane hybrid 640, Affliction 633, Shadow 632, the mages ~590. Raid talents re-searched in the
  new gear (same day: `rebuild.py --steps raid,adopt` for every class, then `derive_raid.py --fresh`): no build beat a hand draft by
  2% (largest +1.6%). The pages now apply the 2% rule themselves (`render_modes.DERIVED_BAR`): a derived build leads its slot only
  while it is 2%+ ahead of the best other build. Tank sets were not changed.

- **Healer and tank leveling = the raid build** (2026-09-30, user decision): `raid_path_leveling.py` levels each healing and tanking
  spec into its raid pick, in the fastest of three raced orders. Protection warrior and paladin level fastest own-tree-first (31 s per
  kill vs 38.5 s and 33 s for the next-best orders); healers differ by only 0-4% between orders. Level-weighted seconds per kill: Holy
  priest 45, Discipline 44.5, Holy paladin 35.5, Resto shaman 43, Resto druid 33, Protection paladin 31, Protection warrior 31.

- **Checks after the popular refresh** (2026-09-30): Retribution's #1 full-raid spot is not a bug (caster-geared Ret gains both the
  physical and the spell raid buffs, and Forever's Curse of the Elements covers Holy: beta tooltip "Magic damage taken"); its page
  carries a note (specs.json `numbers_note`) that the set leans on Forever launch items. Full-raid talent searches from the popular
  builds that beat ours: the community's #2 Arms build (37/14/0) does +13.9% in a full raid and ties on the dummy, now Arms's parse
  build `arms-community-parse`; Marksmanship and Enhancement: no gain (the searches ended on our builds). Open: why our
  dummy-picked Arms loses 14% in a full raid (raid-mode fit of the talents that pay off on a buffed, debuffed target).

- **Arms miss analyzed and the lesson applied** (2026-10-01): see CLAUDE.md "Why we missed the community's Arms build". Setting audit
  for every damage spec, prerequisite-chain moves in every simulator search, full-raid and dummy searches re-run for every damage
  entry: no other spec has a build 2%+ better than ours. Open: the leveling searches (`derive_leveling.py --fresh`) have not been
  re-run with the chain moves; the setting audit lists ~300 points worth <0.2% in both settings (mostly utility picks of the filler
  audit and tier fillers).

- **Rogue questions answered** (2026-10-01, user questions; no build changed): poisons are Instant on the main hand, Deadly on the
  off hand. In the full-raid setting the simulator stacks Windfury Totem with the main-hand poison (+2.3-2.5%; Classic would not
  allow that): open whether full-raid rogue runs should drop the main-hand poison when Windfury is up. Slice and Dice is the #1
  finisher (~7-8 casts per fight); Rupture loses (dummy -2 to -9%, raid 0 to -1.2%); Envenom does not exist in Forever; Thistle
  Tea is used once per fight. Gear is 6 Nightslayer + 2 Bloodfang (swords) or 6 Shadowcraft (daggers); Forever's Nightslayer
  bonuses are 3pc Vanish -30 s, 5pc +10 max energy, 8pc heal: no phase-1 set lengthens Slice and Dice (open: a source for any
  Forever +50% SnD set). **Venom** (31 Assassination; requires Mutilate; a finisher: +30% poison damage, +10% poison chance):
  from `assassination-seal-fate-raid` (30/19/2) with 2 Dual Wield Specialization -> Mutilate + Venom and Venom refreshed at 5
  combo points (best of 6 legal ways to add it x 4 rotation variants, 20,000 iterations, seed 1) it loses 6.9% on the dummy
  (379 vs 407) and 4.6% in a full raid (651 vs 682), ~3.7 casts per fight; consistent with `VERIFIED_UNUSED`. Not a full talent
  search around Venom (`talent_opt.py --keep Venom` with a Venom rotation would settle it).

- **Systematic search for every raid damage spec, pre-BiS and BiS rankings** (2026-10-01/02, local session; user request: "approach
  these classes and specs in a more systematic machine learning method ... find the absolute most optimal", "DPS ranking for Pre-bis
  as well as best in slot armor, similar to WoWSims", "make sure the system is allowed to use all spells"; the user chose all raid DPS
  specs and the two tiers). See CLAUDE.md "Systematic search". `raidsim/ml_pipeline.py` ran 26 specs (about 15 hours locally):
  per-spec gear tiers, a spell probe, a random-forest + genetic talent search, the rotations re-tuned on the winners, the final
  searches per tier and setting and a comparison race. Results (BiS gear, comparison race, 100,000 fights):
  - New raid picks (2%+ over the best hand draft, which stays as the alternative): **Frost mage** `frost-ml-raid` 21/0/30 (+13.7% over
    `frost-winters-chill-raid`: Arcane's mana and cooldown talents with 30 Frost points), **Destruction** `destruction-ml-raid` 10/11/30 in
    the Shadow Bolt rotation (+12.0% over `destruction-incinerate-raid`), **Beast-Marks** `beast-marks-ml-raid` (+2.6%), **Marksmanship**
    `marksmanship-ml-raid` (+2.4%), **Enhancement** `enhancement-ml-raid` (+2.0%; supersedes the derived `enhancement-raid`).
    `retribution-ml-raid` (+1.7%) is an alternative. Full-raid parse builds: Beast Mastery (+3.2% over the dummy winner in a full raid),
    Marksmanship (+4.6%), Survival (+2.3%), Enhancement (+3.1%); Arms's search ties `arms-community-parse`.
  - The other 20 specs: the search confirms the current pick (within 0.5%).
  - Rankings: `_reference/dps-rankings.md` (every spec, pre-BiS and phase-1 BiS, dummy and full raid, talents and gear), "## DPS by gear
    tier" in each research raid README, a tier block on every player raid page. BiS dummy top: Demonology 689, Frost 647, Arcane-Frost
    644, Affliction 642, Shadow Bolt hybrid 641, Shadow 634. A shareable HTML view was published as a private claude.ai artifact
    (https://claude.ai/artifact/1pQVMKZPb5NkU1jCPLdQSw; made from the records by a script outside the repository).
  - Spell probe: kept Summon Hawk (melee hunter), Holy Shock (Retribution builds that take it, +8%), Shadowform in the Smite rotation
    (Forever's Shadowform blocks only healing), Hemorrhage / Ghostly Strike / Mutilate in the rogue rotations, Blade Flurry and Cold Blood
    (Subtlety), Intimidation (Beast-Marks).
  - Rotations re-tuned on 22 entries (both settings), the entries' existing best builds protected: Frostfire +9-10%, Retribution full
    raid +7%, Marksmanship full raid +4-7%, Arms and Fury +3-4%, Frost, Fire, Arcane, BM, Survival, Feral, Subtlety, Demonology +0.5-2%.
  - Fixed on the way: `apl_opt.bench` sent the dummy rotation in raid-setting calls, so before 2026-10-01 `talent_opt.py --setting raid`,
    `fullraid_search.py` and `setting_audit.py`'s raid half ran full-raid builds on the dummy rotation; `gear_opt.py` kept current items
    outside its pool (the standard hunter and Retribution sets held Zul'Gurub Bloodvine pieces, Enhancement Sulfuras: re-geared;
    Rhok'delar now counts for hunters, Scourge Invasion drops never); the tier sets take the best-measured set; filelock.py for Windows.
  - After it: `rebuild.py --steps raid,adopt` (every hand draft and ML build stands; `bm-mm-raid` adopted the optimizer's build, +5.1%),
    the rotation-only entries raced with `run.py` (rebuild's raid step skips them), `rebuild.py --steps regen`. Checks: all builds valid,
    mage regression IDENTICAL, 3367 links 0 broken, Classic check 0 changed cases, scenario audit rewritten.
  - Open: re-run `raidsim/setting_audit.py --write` and `raidsim/fullraid_search.py` (their raid halves used the dummy rotation); the
    rotations of entries without a search winner (incinerate, fire-destro, mm-raid, combat-swords, arms-2h, Seal of Fury, Shockadin,
    Stormcaller, tanks) were not re-tuned. Of the user's deferred items (2026-10-01): the rotation re-tune at 180 s in the new gear is
    done for those 22 entries; the Venom question is answered (the probe tried Venom at 5 combo points at every rotation spot in
    builds holding it, dummy and raid: -0.08% to 0.00%, and the search over every legal Assassination build never takes it); the
    others (leveling searches with chain moves, the rogue main-hand poison under Windfury, equal gear for tanks and healers, stats
    models for the new leveling specs) stay open.

- **Never-cast ability talents fixed** (2026-10-02, user report: the new Frost build took Arcane Blast and never cast it): see CLAUDE.md
  "Talents whose ability is never cast". The filler audit moved those points in eight builds: Arcane Blast -> Improved Channeling or
  Frost Channeling in the three Frost builds (frost-winters-chill-raid also moved Ice Barrier to Presence of Mind, +1.1%), Blast Wave out of
  frostfire-raid, Riposte out of combat-swords-raid, Stormstrike out of elemental-raid-dps, Counterattack and Deterrence out of
  survival-ml-parse, Mutilate -> Improved Poisons (+0.7%) in assassination-mutilate-raid, renamed "Seal Fate / Vigor (formerly the
  Mutilate draft)" because the simulator's rotation never casts Mutilate (Backstab beats it; a launch question). Every remaining
  never-cast ability talent is automatic (Trueshot Aura, Demonic Sacrifice, Soul Link: the raid pages now tell the player to cast them
  before the pull), a prerequisite or defensive (`_reference/unused-abilities.md`).
  Same day: the 2026-10-01 rotation re-tune had protected only each entry's best builds, so the Frost rotation lost its Evocation line
  and the 1/13/37 Frost build fell from 591 to 554 DPS (out of mana). Repaired (Evocation below 5% mana: back to 591, no other Frost
  build moved), and apl_opt.py now protects every build an entry lists. Old vs new rotations raced for every build of the 22
  re-tuned entries: no other loss above 0.5% (the Survival parse build's dummy number, -4.6%, is not its setting; full raid +0.0%).

- **Shaman deep optimisation and raid-first pages** (2026-10-02/03, user requests): `raidsim/deep_opt.py shaman` and
  `heallab/deep_heal.py shaman` (see CLAUDE.md "Deep optimisation of one class"): Elemental 31/7/13 and Restoration 0/10/41 confirmed,
  Enhancement 19/32/0 (full raid, 801 DPS in BiS), the Elemental-Enhancement hybrid as a melee build in a raid (22/29/0); three cycles to
  converge, two-move checks clean, final races over 200,000 fights (healer: 400 seeds). Then the user decided the raid pages rank on the
  group setting: raid pages, recommendations, rankings and the ML builds use full-raid DPS, leveling stays solo, the dummy is the
  "alone" number (CLAUDE.md "What the pages rank on"); every entry re-raced with the raid casts recorded, `ml_builds.py --builds` wrote
  full-raid winners (new: Frostfire, Assassination, Combat, Enhancement, the Elemental-Enhancement hybrid, Demonology, Beast-Marks; the
  other 19 specs' searches confirm the current pick); five of the new ones (all but the two shaman builds) and the earlier
  `retribution-ml-raid` stay alternatives on the pages, less than 2% ahead in the standard phase-1 gear (the 2% rule). Open: the races, calibrations and adopt step still run on the dummy; the build-family matrix (each dip family with
  its own rotation, e.g. a Summon Hawk melee hunter) is designed (see the conversation) but not built.

- **Deep runs ready for every class** (2026-10-03, user request): `python -u _reference/data/deep_class.py <class>` runs a class's
  deep optimisation and everything after it (damage specs, every healer spec, the tank, builds, re-races, rankings, pages, link check);
  the same command resumes after a failure. New: `raidsim/deep_tank.py` (tanks on tank value), Discipline in `heallab/deep_heal.py`
  (per-spec records and reports), the Discipline priest and the Regrowth druid builds now have healer-lab capacities, gear links
  (`raidsim/gear_links.py`: Wowhead Forever items and simulator share links on the raid pages and the rankings). Every class passed a
  `--smoke` test (see CLAUDE.md "Deep optimisation of one class" for the procedure at the end of the beta and the time it takes: about
  five days of computing for the eight classes left, less in parallel cloud sessions). Not started: the real runs (the user decides when).

- **Open searches resumed 2026-10-06 ~17:30** (`bash _reference/data/run_open_searches.sh`, default order hunter, mage, paladin, shaman,
  warrior, rogue, druid, warlock, priest; logs `_reference/data/deep-runs/open-*.log`). Hunter complete (raid: the 16/11/24 Summon Hawk +
  Lone Wolf melee build +7.5%; leveling: melee with a pet +6.5%; both pass `raidsim/search_check.py`). Mage: Frost and Fire done (confirm
  our builds), Arcane running at the resume, then Frostfire and the leveling rotations. The paladin (raid and leveling) and warrior (raid)
  records of 2026-10-05 morning predate the safeguards of that afternoon (family polish, ability probe, finalists race), so they were moved
  to `.prev.json` (a warm restart: their winners seed the new search). Pause: stop it; resume: the same command, no `--fresh`.
- **Open winners as builds (2026-10-06):** `_reference/data/open_builds.py [classes] --write` (see CLAUDE.md "Open-search winners as
  builds"). Run it for each class once its searches are done (a class still running is skipped unless `--partial`), then validate, re-race
  the entries that got a build (`raidsim/run.py <class> --spec <entry> --write` and `--env environments --write`) and `rebuild.py <class>
  --steps regen`. Hunter done: `beast-survival-open-raid` (16/11/24, a new Beast-Survival hybrid, `spec_modes.HYBRID_NAMES`),
  `beast-survival-open-leveling` (19/8/24) and `beast-marks-open-leveling` (29/18/4); the other rotations confirm existing builds.
- **Bench target fix (2026-10-06):** the bench's target had no creature type, so Improved Tracking (+5% against every raid creature type
  but Mechanical) read 0 in every hunter run; the target is an Elemental now (CLAUDE.md "The bench's target is an Elemental"). Done the same
  day: the two 2026-09-29 filler audits that had moved the talent out of `melee-survival-raid` and `mm-lone-wolf-raid` undone, the three
  builds re-audited, the hunter's four entries re-raced, pages regenerated. The hunter's open-search entries were repaired on 2026-10-07
  by the synergy certificates and structural rankings (two leads with Improved Tracking found and re-searched, two entries confirmed), so
  the family search needs no re-run. **Queued for the hunter** (a waiter started 2026-10-07 ~07:30 runs it as soon as the open-search
  runner exits: `_reference/data/deep-runs/hunter_ml_after_queue.sh <runner bash PIDs>`, git-ignored, log
  `deep-runs/hunter-ml-after-queue.log`; after a PC restart run its commands by hand): `ml_pipeline.py hunter --fresh` (the BiS/pre-BiS
  rankings; then `ml_builds.py hunter --builds`, `--tidy-winners`, `--rank`, the entries re-raced, regen). The hunter's deep record
  (`raidsim/deep/hunter.json`, 2026-10-04) is stale too: redo it with the deep runs at the end of the beta. The fight lab (leveling)
  models the talent itself: nothing to redo there.
- **Search completeness work (night of 2026-10-06/07, user request: "how do we stop missing potentially good builds?"):** every missed
  build was a synergy package (see CLAUDE.md "Open-search safeguards" (7)-(8)). Landed: multi-rank proc talents as keystones, tier-chain
  moves, `raidsim/synergy.py` (the pairwise synergy certificate, run by family_search per entry after the values; standalone with
  `--fresh`), a result cache in `Sim.run`, batched polishing, `raidsim/structural.py` (the exhaustive structural ranking on a quadratic
  model fitted to the certificate's measurements: needs a record with `singles_all` etc., i.e. a certificate run after that code landed).
  First test (mage frostfire-raid): the certificate flagged Shatter + Fingers of Frost at once and polished it to 0/29/22 at 706 against
  691 for the search's winner; the user's own 0/29/22 build (a hand draft since 2026-10-06, `frostfire-fingers-of-frost-raid`, and a known
  positive) leads the mage at 707 DPS after the rotation re-tune. Post hoc on 2026-10-07: certificates and structural rankings on every
  hunter, mage and paladin raid entry (the hunter's Lone Wolf and Marksmanship entries re-searched from leads with Improved Tracking; all
  mage and paladin winners confirmed). The leveling counterpart `fightlab/fl_synergy.py` (same night) runs inside fl_open_search from the
  shaman on; post hoc for the hunter, mage and paladin leveling rotations (done 2026-10-07, every winner confirmed; the cross-rotation
  races moved the mage's Arcane-Frost, the hunter's Marksmanship and the paladin's Protection winners to sibling rotations).
  For a class searched without them: `synergy.py <class>`, `structural.py <class>`, `fl_synergy.py <class>`, then `open_builds.py <class>
  --write --race --regen`. The replacement bar is 0.5% since 2026-10-07 (was 2%). **Duplicate entries** (2026-10-07, user decision): the
  paladin's `seal-of-fury-raid` and `shockadin-raid` showcase entries were retired (removed from specs.json and the new-builds survey,
  their reports deleted; the 9/8/34 Retribution build the Shockadin entry found, `retribution-open-raid`, moved to `ret-dps`):
  Retribution's raid rotation had been replaced by the Seal of Fury one on 2026-10-05 and the Shockadin entry adopted it on 2026-10-07,
  so all three searched the same thing at 1.5 h a pass. `family_search` now skips an entry whose raid rotation (actions, notes stripped),
  gear, race, options, consumables and buff switches equal a finished entry's (`signature`, `same_as`: the twin's results copied) and
  `open_builds.py` skips retired or duplicate entries. **Queue order** (user decision 2026-10-07): the warlock runs last (its demon
  scaling is unresolved); the runner is restarted after the paladin with shaman, rogue, druid, warrior, priest, warlock (a watcher
  does it as soon as the paladin's leveling search ends; after a PC restart: `bash _reference/data/run_open_searches.sh shaman rogue
  druid warrior priest warlock`).
  **Self-audit 2026-10-07 afternoon (hunter bm-raid certificate re-tune):** one quick re-tune round (365 candidates, 6 protected builds,
  raid setting) took 2 h 17 min and kept nothing, because `apl_opt.search` ran every candidate on every listed build and averaged the
  score over all of them (a gain on the tuned build alone was diluted 6x). Fixed in apl_opt.py: candidates run on the tuning builds only
  (the `--tune` builds, else our best + the best preset + `tune_builds`); the other listed builds are `protect_only` and run only in the
  seed-2 confirmation, where no change may cost any of them 0.1% against the current rotation or the pass's start. Smoke test on the
  Frost mage (150 iterations, 2 rounds): 282 candidates on one build in 15 s, every build still checked and printed. The running hunter
  chain and every later re-tune (family_search `retune`, fl/raid cross-rotation polish, ml_pipeline's rotations step) pick it up as
  they spawn apl_opt.py afresh.
  **Self-audit 2026-10-07 afternoon (shaman elemental-dps leveling):** the level-60 winner 31/11/9 was 2.1% faster at 60 than
  opt-elemental-dps-leveling-st and 5.7% slower at 50 (0.9% slower at 20-60, so no build): level 60 is only a proxy for the pages' measure.
  New `fightlab/fl_levels.py` (hooked into fl_open_search after the race; CLAUDE.md "20-60 polish and order choice"): a hill climb on
  the weighted time per kill at levels 40-60 plus a race of the winner's three talent orders (the smoke test had own-tree-last 4% faster
  than the stats model's order for that shaman build). Running post hoc at below-normal priority for the mage, paladin and hunter
  (`_reference/data/deep-runs/levels-<class>.log`); the shaman's waiter runs it when its leveling search ends, then open_builds. The
  post-hoc runs are done for every finished class (hunter, mage, paladin, shaman; 2026-10-07 17:37, commits 1ddc590 to 37b03f8): every
  leveling pick got the build polish, the three-order race and the order polish, its builds were rewritten (`open_builds.py <class>
  --write --only leveling --regen`) and the pages regenerated. Gains over the hand drafts at 20-60: mage Frost 18/2/31 25.75 s (+2.0%),
  Arcane-Frost 28/1/22 30.73 s; shaman Elemental 31/11/9 37.28 s (+2.0%, own tree last), Enhancement 9/32/10 32.72 s (+2.6%, own tree
  first); paladin Prot-Ret 8/16/27 27.48 s, Retribution 11/8/32 27.83 s (+0.8%); hunter Beast-Survival 22/5/24 24.02 s (+9.2%),
  Beast-Marks 29/18/4 26.09 s (own tree first), the Marksmanship rotation's 33/13/5 at 26.54 s plays as Beast Mastery and stays under
  the bar (+0.47%). The order alone moved builds by up to 8% (own tree first against the stats model's order, mage Arcane) and the
  order polish won once (hunter 33/13/5: Efficiency earlier, Careful Aim later, -0.3%). From the rogue on, fl_open_search runs all of
  it in-loop. After any later post-hoc change: `open_builds.py <class> --write --only leveling --regen`.
  **PAUSED 2026-10-07 18:53 (user request: pause at a good point until they say):** the rogue's first raid entry finished (combat-swords-raid:
  18/33/0 at 746.6 DPS, +1.9% over opt-combat-swords-raid-raid-dps; rotation re-tuned on it, +0.15%; certificate and structural ranking
  confirm; record `families/rogue.json`, rotations and rotation-search record committed) and the runner was killed as the second entry's
  polish began. Nothing else of the rogue ran. **Resume** (when the user says so): `bash _reference/data/run_open_searches.sh rogue druid
  warrior priest warlock` (combat-swords-raid is skipped as done; combat-daggers-raid, assassination-raid, subtlety-raid, then the rogue's
  three leveling rotations, then the other classes), then restart the hunter ML waiter on the new runner's bash PID (`bash
  _reference/data/deep-runs/hunter_ml_after_queue.sh <pid>`; it was stopped so the pause would not start a three-hour job) and the
  per-class writer waiters (rogue raid: `open_builds.py rogue --write --only raid --race --regen` after "rogue raid ok" in
  open-searches.log; leveling likewise with `--only leveling --regen`).
  **Resumed 2026-10-07 19:3x** (user: "Resume the runs"): runner restarted with the same order; per-class writer waiters armed for rogue,
  druid, warrior, priest and warlock (each half: `open_builds.py <class> --write --only raid --race --regen` after "<class> raid ok",
  `--only leveling --regen` after "<class> leveling ok"; logs `deep-runs/<class>-post.log`). **The hunter ML pipeline is already
  running** (since 18:55, `ml_pipeline.py hunter --fresh`, PID 5028 at below-normal priority): the first waiter's child bash survived
  its stop (TaskStop ends the task's shell, not the `bash hunter_ml_after_queue.sh` it spawned; kill such trees with `taskkill //PID
  <pid> //T //F`) and fired when the pause killed the runner; its chain (ml_builds --builds, --tidy-winners, --rank, the hunter re-race,
  regen) was then killed at 21:10 (it took half the CPU from the rogue's polish: 2.5 min a pair against 1); its gear and spell-probe
  progress is committed, its partial rotation writes reverted. A fresh waiter (`hunter_ml_after_queue.sh 9320`, now without `--fresh`,
  so the pipeline resumes from its records) runs the chain when the runner exits; stop it only with `taskkill //PID <bash pid> //T //F`.
  **Self-audit 2026-10-07 night (the family polish, 80-118 min a rogue entry):** warm-starting each pair's climb from the sibling
  entries' polished families cut the builds by 80% in an A/B test (shaman Stormcaller, 8 pairs) with the same best family, but made 4 of
  8 families 5-9% worse, so it was not adopted; the sibling families are added to each search's starts instead (raid and leveling, from
  the next class on; the rogue's running processes have the old code).
  **Improvement log:** `_reference/search-improvements.md` (user request 2026-10-07): changes, rejected ideas, ranked open ideas; keep it current.
  **Each spec plays its own rotation (user decision 2026-10-08 ~07:50):** no page, writer or search step may move a build to another
  spec's rotation because it is faster (CLAUDE.md, Structure rules). Done the same morning: the raid cross-rotation step records a faster
  sibling but never adopts it (the warrior search restarted at 07:55 to load it); the pages dropped every sibling-rotation number (druid
  Balance had shown cat play, mage Arcane and Arcane-Frost Frost play, the rogue's Daggers split the swords rotation) and a stale generated
  record that showed the Frost rotation on the Arcane page (and the borrowed Affliction rotation on Demonology and Destruction); the writer
  re-wrote the leveling builds (paladin Prot-Ret from the Protection rotation instead of the Holy one; rogue Daggers split from the daggers
  rotation; the mage Fire rotation's Arcane-Frost winner is not written); four page builds were raced with their own rotation
  (`fightlab/own_rotation_race.py`: the hunter's two Marksmanship-point builds that played Beast Mastery, the rogue's two Assassination-
  point builds that played swords). The user confirmed the one exception (2026-10-08): "For leveling, you can use another spec if that
  healing spec doesn't have any viable leveling build": the Restoration druid and shaman keep leveling as Feral and Enhancement (LEVEL_AS).
  **Searches restricted to builds that may use the rotation (2026-10-08 ~18:30):** `ml_talents.Space.allow_trees` (set by family_search,
  synergy, structural and fl_open_search per entry or rotation): the open searches had run any split, so six searches' winners belonged
  to another spec and cannot be shown under the rule: priest Discipline and Holy leveling (a Shadow build), paladin Holy leveling
  (Prot-Ret), hunter Marksmanship leveling (a Beast Mastery build), mage Fire leveling (Arcane-Frost), rogue Assassination raid (Combat).
  The warlock runs restricted. **To do after the queue:** re-run those six restricted (remove each one's entry from its record, then
  `fl_open_search.py <class> --rotation <rot>` or `family_search.py rogue --entry assassination-raid`, then `open_builds.py <class> --write
  --only leveling|raid [--race] --regen`), about 6-7 hours.
  **PAUSED 2026-10-08 18:3x (user: "find a good stopping point and pause")** after the priest's Discipline leveling rotation (done and
  saved; its winner is a Shadow build, so nothing is written for Discipline until its restricted re-run). The Holy rotation was 10 minutes
  into its polish and starts over. Nothing is running: the runner, the priest search, the smoke tests and the hunter ML waiter were
  stopped (the warlock writer waiter may still be alive). **Resume:** (1) leveling smoke test of the restricted search: `python -u
  _reference/data/fightlab/fl_open_search.py priest --smoke --rotation discipline-leveling --jobs 4` (the raid one passed: warlock
  demonology-raid's winner 2/31/18 Demonology); (2) `bash _reference/data/run_open_searches.sh priest warlock`; (3) re-arm the writer
  waiters (priest: leveling half only, the raid half is written; warlock: both halves) and the hunter ML waiter on the runner script's
  own bash PID (the `usr/bin/bash.exe ... run_open_searches.sh` process: killing the outer wrapper leaves the script running).
  **Beta build 70291 and the full sweep (2026-10-08 night, user: "Do all of them. And do a fresh pull on any new beta changes and data
  as well as do a full search for any missing data ... like the warlock demon scaling and hunter pet"):** 70291 landed on 8 Oct (Impale needs
  3 Deep Wounds, Predatory Instincts -> Natural Instinct with Intellect to healing, Penance much weaker, Water Shield no cooldown, Reckoning
  1.5 s limit, Expose Prey 10 s, spell ranks rescaled) and the simulator fork moved 199 commits (2ce8265). Done: the warlock's 70205 search
  stopped; talents, spellbooks, effects and trees refreshed (`raw/2026-10-08-beta-70291`); the rename carried through 54 files; the
  simulator updated and pinned with every patch (the racial switch built in, off by default); `run.py SIM_RENAMES` maps the fork's old
  druid name; value audit clean. The fork's own code says "Forever's demons inherit nothing from the warlock" (sim/warlock/pets.go).
  **Plan, in order:** (1) re-baseline (`deep-runs/rebaseline_70291.sh`: every raid rotation re-tuned, every entry re-raced in every
  environment, fight-lab races and reports with the new spell ranks, own-rotation races, regen); (2) the open searches for every class
  with a warm start and the restricted search (`run_open_searches.sh --fresh hunter mage paladin shaman rogue druid warrior priest
  warlock`; covers the five owed restricted re-runs and the rotation re-tunes); (3) healer and tank deep searches (`deep_class.py
  <class> --steps heal,tank` for priest, paladin, druid and warrior); (4) the machine-learning pipeline for the gear tiers on the new item
  data; (5) the final race-neutral re-race (`WOW_FOREVER_NO_RACIALS=1`), rankings, gear links, pages; (6) safety checks (search_check,
  own-rotation audit, fight-lab regression, link check), the fight-variety check, weapon variants on the pages.
  **Running it (2026-10-08 23:2x):** `deep-runs/rebaseline_70291.sh` (rotation pass limited to the full-raid rotations, 8 rounds, no
  lookahead: a full pass in both settings would take about 5 hours, the quick one 1-2), then a waiter starts `deep-runs/sweep_70291.sh` (phases P2-P6; logs
  `deep-runs/sweep.log`). **Resume after any stop:** run `bash _reference/data/deep-runs/sweep_70291.sh` again: each open-search half
  starts fresh only once (marker `deep-runs/fresh-70291-<class>-<half>.started`), each phase is skipped once `deep-runs/sweep-p<N>.done`
  exists. Also new: weapon and stance variant builds (`spec_modes.RAID_ENTRY_VARIANT`), the fight-variety check
  (`raidsim/fight_variety.py`, bench `numTargets`), the runner's `--write`.
  **Pet data patched (2026-10-08 23:2x-23:3x):** a research pass found the demon percentages in the client's own UI (build 70291:
  Camelot/PaperDollFrame.lua WARLOCK_PET_BONUS, GlobalStrings) and confirmed the hunter pet shares there; forum logs and the Faster
  Attack passives show Forever does not normalize pet damage by attack speed. Patched (`patches/README.md`): `demon_scaling.go`
  (demon-keeping warlocks +3.6-4.2%, full raid) and `foreverPetHitSpeed` (hunters with a pet +3.0-3.9%); the simulator rebuilt
  (`setup.py --rebuild`; the main bench has `numTargets` now, `foreverbench-variety.exe` deleted). The re-baseline was stopped at
  the mage's Arcane rotation and restarted at 23:31 with `apl_opt --skip-commit 2ce8265` (Frost and Fire kept). The sweep's P4 now
  runs ml_pipeline's targets,gear,spells,talents,final (the final step needs the talents step's winner; it had listed
  targets,gear,final only). Raid spec pages got the weapon and stance line (`render_modes.variant_lines`).
  The fight lab follows the same pet rules (`tables.PET_SCALING`, `HUNTER_PET_SPEED`, engine pets with a spell power; hunter leveling
  4-11% faster per kill, warlock 2-5%); the mage regression baseline moved with 70291's spell ranks (identical before that commit and
  with or without the pet change). Open: the scorer's calibrations (fight lab and raid) predate 70291 and the pet patches for every
  class; they feed the stats model's talent orders, screening, respec plans and audits, not the page picks (`rebuild.py <classes>
  --steps calibrate,raid` when time allows).
  **Audit of 2026-10-09 00:20-00:45:** a background research pass (Blizzard's deep dives and beta notes, the 70291 client's
  GlobalStrings and ExpectedStat tables, the fork's code) found configuration and mechanic gaps; each claim was checked against the
  source, then fixed and committed (7fbff0c, 2ad4c51, 27389e5): Atiesh out of the full raid, enchants on 15 gear sets, the feral
  slots, oils, stones and Mighty Rage Potion, crit rage x2.0, Bear threat +50%, rage taken over the expected creature health, hit caps,
  the downranking penalty (simulator and healer lab), the Raptor Strike queue, and Forever's rage rules in the fight lab. The
  re-baseline was stopped at the warlock's entries and restarted at 00:42 for every entry (the bench before the audit is kept as
  `foreverbench-preaudit.exe`). Open items are listed in CLAUDE.md's audit note and the improvement log.
  Then (01:0x) stacked temporary enchants for rogues and warlocks: built with `raidsim/build_next_bench.py` and swapped in by rename while
  the rotation pass ran (`foreverbench-audit1.exe` is the binary before it; the running pass had loaded specs.json before the new keys,
  so its rogue and warlock rotations are tuned without the extra stones, which add flat stats only).
  **Racials (2026-10-08 05:2x):** the simulator applies more racials in Forever than Classic (Tauren +1% hit, Night Elf's Elune's Light
  +10% crit, Berserking, Blood Fury, weapon specializations), and the generic cooldown line casts the on-use ones, so stripping rotation
  lines would not remove them. Patch `patches/forever/sim/core/no_racials.go` (+ an edits.json insertion in racials.go) switches all of them
  off under `WOW_FOREVER_NO_RACIALS=1`; it compiles and works (test binary, deleted: Troll Frostfire -0.6%, Tauren Balance -1.1%, Troll
  melee hunter -0.3%). The clone's sources are patched; the bench binary is NOT rebuilt (not during the queue): run `setup.py --rebuild`
  after the queue, then the final re-race with the variable set. **Hunter post hoc done** (16:59, commit
  dc691b4): bm-raid's structural lead 27/19/5 held after the re-tune and re-search (903 DPS, +0.9%) -> `beast-marks-open-raid` replaces
  mm-hawk-raid; melee-dps 16/11/24 confirmed -> `beast-survival-open-raid` (1170 in a full raid, the class's best); the Marksmanship
  entries confirm mm-lone-wolf-raid. **Racials** (user question 2026-10-07): the raid sim runs each entry as the race its preset had (mage, priest,
  hunter Troll; warlock Gnome; rogue Dwarf; warrior Human but arms-battle Dwarf; paladin Human; shaman Troll but one entry Orc; druid
  Tauren), racial stats included; the only racial ability a tuned rotation casts is the Frostfire mage's Berserking (the warrior
  rotations' Blood Fury lines never fire for a Human); the fight lab and healer lab model no race. Planned for the post-run re-race: one
  race per class, racial casts stripped, a note on the raid pages pointing at `_reference/race-sweep.md`.
- **After the whole open-search run:** `open_builds.py --write` for every class, re-race every entry (`run.py --all --write`, `--env
  environments --write`: several entries' gear changed on 2026-10-06), `ml_builds.py --tidy-winners --rank`, `rebuild.py --steps regen`,
  `linkcheck.py`, then the ranking artifact.
- **Gear sets checked for unique-equipped duplicates (2026-10-06):** four sets held the same unique ring twice (neither picker checked
  uniqueness; both do now). Repaired: hunter melee and Survival BiS (Don Julio's Band), rogue Combat BiS (Quick Strike Ring), warrior Fury
  pre-BiS (Ferocious Watcher's Signet); the Enhancement sets' caster-ring stand-in replaced by Don Julio's Band; the hunter ranged (+2.5%)
  and Retribution (+4.8%) standard sets re-picked by gear_opt (optimize, then `--apply` in a separate call: combined with `--fresh` in one
  call it applies the old record, which once wrote a removed item into three sets; the apply path now refuses such records). The affected
  entries' numbers are stale until the next page pass re-races them.

## State on 2026-10-09 (history)

- **Data and simulator**: beta client 1.60.1.70291 (talents, spellbooks, the client tables in `raw/2026-10-08-beta-70291/`), simulator
  ElliotWood/Forever 2ce8265 with this project's patches (`raidsim/patches/README.md`: pet and demon scaling, the pet hit rule, the
  2026-10-09 audit's mechanics and configuration fixes, Atiesh out of the full raid). Every raid entry raced again on it (05:33).
- **The 70291 sweep** (`_reference/data/deep-runs/sweep_70291.sh`, git-ignored; resume with the same command, each phase skips what its
  records mark done): P2 open searches class by class (done: hunter raid, mage, paladin raid; then paladin leveling, shaman, rogue, druid,
  warrior, priest, warlock, hunter leveling last), P3 healer and tank deep searches, P4 the ML pipeline on the new simulator (refreshes
  the gear-tier tables, dated on the pages until then), P5 the race-neutral re-race (`WOW_FOREVER_NO_RACIALS=1`), P6 checks.
- **2026-10-09 day** (user request: "a full sweep of the entire project ... so that the pages make sense"): rotation guides on every
  spec page (`_reference/data/guides/`, `guides.py`); the rotation text simplifier rewritten from the class reviews; fight-lab and
  healer-lab bugs fixed in every class module by one agent per class (smoke-tested; `fightlab/module_lint.py` catches the mechanical
  kinds); raid rotations re-tuned on the right build (Frostfire +2.3%); the simulator's Feral Cat 9/35/7 preset adopted as the Feral
  raid pick (691 against 594 in a full raid); leveling steps and README sections rewritten for 70291 (every class but druid and hunter
  when this was written: their agents' drafts were still coming); research generators name the current build and commit.
- **Mage ranking** (user question 2026-10-09: why Arcane leads, not Frostfire): the simulator's 70291 update gave Arcane Missiles +15%
  per Arcane Blast stack (beta logs) and cut Ice Lance's coefficient (0.143 -> 0.10); Atiesh left the full raid (-4% to -6% for every
  mage, Frostfire most); the assumed downranking penalty weakened Frostfire's rank-2 fallback. With the re-tuned rotation Frostfire is
  2.5% behind Arcane (a tie on the pages); the open search confirmed the user's 0/29/22 as the best Frostfire build.
- **Open next**: re-tune each class's leveling rules from scratch after its module fixes, before its leveling half (`deep-runs/
  retune_leveling_rules.sh <class>`: rogue and shaman done or running, warrior, druid, priest, hunter to do); merge the druid and
  hunter drafts (steps, README sections); re-run fight-lab races and reports per class after its fixes (`rebuild.py <class> --steps
  race,report,regen`); the warrior's Revenge attack-power share (fitted at level 20) is the least certain fight-lab number.

## State on 2026-09-28 (history)

Everything below is generated and current as of this date; the pages are the source, not this summary.

- **Nine classes, three scenarios each** (leveling, raid, PvP): hand drafts and optimizer builds in each
  `<class>/talents/forever/proposed-builds.json`, rendered to `<class>/<scenario>/builds/`. Beta data: client build 1.60.1.70009.
- **Leveling**: the fight lab (`_reference/data/fightlab/`) with tuned rotation rules; `_reference/fightlab-summary.md`.
- **Raid DPS**: ranked on a boss-level training dummy with your own buffs and consumables (the user's method), raid column
  next to it, in the community simulator; tuned rotations per spec and setting; `_reference/raidsim-summary.md` and each
  `<class>/raid/README.md`. Healers: the healer lab; tanks: tank value in the raid setting.
- **New-builds survey** (the last request): `_reference/new-builds-survey.md` (every new Forever spell, its measured use, and
  the builds searched around new spells).
- **Checks at handoff**: all builds valid; fight-lab mage regression IDENTICAL; Classic check 0 changed cases; 2050 relative
  links, 0 broken (`_reference/data/linkcheck.py`).

Best raid DPS build per class (training dummy / fully buffed raid, community simulator 40be98e; hunter and warrior rows updated 2026-09-29, the others unchanged by the overnight audit):

| Class | Best on the training dummy | DPS | Best in a raid | DPS |
|---|---|---|---|---|
| Druid | `opt-balance-dps-raid-dps` | 462 | `opt-feral-cat-dps-raid-dps` | 566 |
| Hunter | `mm-hawk-raid` (Summon Hawk; rests on the simulator's hawk model) | 469 | `melee-survival-raid` (melee; our Aspect of the Beast patch, traps, Wing Clip) | 986 |
| Mage | `frost-fingers-of-frost-raid` | 588 | `frost-fingers-of-frost-raid` | 667 |
| Paladin | `opt-ret-dps-raid-dps` | 368 | `ret-full-buffs-raid` | 805 |
| Priest | `opt-shadow-dps-raid-dps` | 554 | `opt-shadow-dps-raid-dps` | 636 |
| Rogue | `opt-combat-daggers-raid-raid-dps` | 414 | `opt-combat-daggers-raid-raid-dps` | 742 |
| Shaman | `opt-enhancement-dps-raid-dps` | 415 | `opt-enhancement-dps-raid-dps` | 774 |
| Warlock | `demonology-pact-raid` (Demonic Pact) | 622 | `demonology-pact-raid` | 761 |
| Warrior | `opt-fury-dw-raid-raid-dps` | 256 | Arms in Battle Stance (`arms-battle-raid` 467; the simulator's Arms 39/12/0 preset on our Battle Stance rotation 476) | 476 |

### What the last local session did (2026-09-27/28)

- Raid rotation search (`raidsim/apl_opt.py`), leveling rule search (`fightlab/rotation_opt.py`), healer heal-choice search
  (`heallab/rotation_opt.py`); the search pool now also offers each cooldown on its own and every new Forever spell, and later
  passes accumulate in `<class>/raid/raidsim/<spec>-rotation-search.json`.
- Mana limit model (running out of mana is lost damage on the dummy), the simulator's presets compete in the raid step,
  re-seeding of zeroed fits.
- **Bench bug fixed**: the simulator only used a potion, Demonic Rune or Thistle Tea when they were in the lists its UI sends;
  our configs never were, so no raid number before 2026-09-28 includes them. Everything was re-run afterwards.
- Simulator talent search (`raidsim/talent_opt.py`) for builds without a scorer model; Frostfire Bolt implemented in the
  simulator by us (`raidsim/patches/`); the new-builds survey and its builds (`mm-hawk-raid`, `demonology-pact-raid`,
  `arcane-blast-raid`, `assassination-seal-fate-raid`, `subtlety-hemo-raid`, `smite-discipline-raid`,
  `destruction-incinerate-raid`, plus `frostfire-raid`); `raidsim/add_survey_builds.py` writes such builds from a config.

## Older open items (2026-09-28 to 2026-10-01; many done since: check before acting)

1. **Done 2026-09-28 (cloud session): popular builds on talentsforever.com vs ours.** The site exposes its popularity list as a
   static script, `https://talentsforever.com/popular.js` (top 5 level-60 builds per class; mage #1 is the user's 0/29/22).
   `popular_builds.py` archives and decodes it, `popular_race.py` races the 45 builds in the raid sim (dummy and raid), the tank
   and healer tools and the fight lab; report `_reference/popular-builds.md`. Re-run both after the site's list changes
   (`popular_builds.py --fetch`, then `popular_race.py`). The cloud session reached talentsforever.com with the default network.
   Outcome: no popular build beats our best of its class on the training dummy; in the raid setting only the popular Enhancement
   18/33/0 (+1.7%, Elemental damage talents instead of our Restoration mana talents; it loses 4.6% on the dummy, where mana runs
   short). The popular Marksmanship build is our `mm-lone-wolf-raid`. Nothing was adopted.
   **Pick rates** (2026-09-29): `popular_picks.py` + `popular_swaps.py`, report `_reference/popular-picks.md`. Consensus talents
   swapped into our ranked builds mostly tie or lose; three wins held on three independent seeds, all under the 2% adopt margin:
   Improved Judgement for Benediction in the Protection paladin (+1.8% tank value), Improved Stormstrike in the Enhancement
   leveling build (about -1% time per kill, levels 50-60), Arcane Impact in the older `frost-arcane-power-raid` (+1.2%; the best
   Frost builds already take it). Not testable with a one-talent swap (need a multi-point respec, e.g. `talent_opt.py` from our
   build): Improved Seals (Protection paladin), Berserk (Bear), Shadow Mastery (Shadow Bolt warlocks), Anger Management (Arms
   leveling), Last Stand (Protection warrior): the list is in the report. Lesson: the calibrations measure only talents a raced build
   holds, so consensus talents none of our builds take were never measured.
   **Melee hunter traps** (2026-09-29, user question): no rotation had cast Immolation or Explosive Trap (the rotation search only
   inserts new Forever spells and cooldowns; the fight lab does not model traps). Both melee rotations now end with Immolation
   Trap, Explosive Trap: +7.7% dummy / +3.8% raid with the simulator's shared 30 s trap cooldown, +12.6% / +6.4% if the cooldowns
   are separate (tested with a temporary simulator patch, not kept). The user reads it as fire traps sharing a cooldown with
   each other (frost with frost), as the simulator has it: no patch needed. To do: traps in the fight lab's hunter (leveling); a `trap` source in the melee
   scorer model; whether ranged builds can use traps at all (the boss must walk over them).
   **Melee hunter talents for the trap rotation** (2026-09-29): `melee-survival-raid` adopted the talentsforever.com #1 hunter build
   (5/11/35: Survivalist's Discipline, Clever Traps, Survival Tactics instead of Efficiency 4 and Survivalist 2): +8.7% dummy (380),
   +4.6% raid (792), two independent seeds; `talent_opt.py` from both builds in both settings agrees (candidates
   `hunter/raid/raidsim/candidates/cand-melee-dps-traps-*`). The scorer's `opt-melee-dps-*` builds still lack the trap talents
   because the melee model has no trap source; the fight lab has no traps, so `leveling-melee` is not re-optimized.
   **Lone Wolf vs pet, melee hunter** (2026-09-29, user question): leveling, the pet wins at every level. The fight lab's best
   Lone Wolf build (optimizer, Lone Wolf forced) is 19-47% slower per kill than the best pet build at 20-60 (longer fights and more
   downtime: the pet tanks), so `leveling-melee` keeps its pet. Raid: Lone Wolf wins, +6.8% dummy (380 vs 356) and +8.1% raid (792
   vs 733) against the best pet build the simulator's talent search found (Cat pet, temporary entry, not kept).
   **Simulator gaps audit** (2026-09-29, `_reference/sim-gaps.md`): abilities the simulator implements but no rotation cast, and
   talents it leaves unimplemented, for all nine classes. Found: hunter Arcane Shot (now in the mm-raid and mm-lonewolf-raid
   rotations: +1.8-4.8% dummy, +16.5-16.8% raid; `mm-lone-wolf-raid` is the best raid hunter at 887) and the melee traps. Patch
   candidates not done: Aspect of the Beast and the melee half of Deadly Aspects (melee hunter), warlock Bane of Doom. Root cause:
   `apl_opt.py`'s insertion pool offers only new Forever spells; widen it to every implemented damaging ability no rotation casts.
   Warrior Overpower and Rend are never castable (Berserker Stance only): part of the open Arms rotation item.
   **Overnight audit, 2026-09-29** (user request: "a full sweep so we never again miss a spell like the traps or Arcane Shot"; full record
   `_reference/sim-gaps.md`): the rotation search now offers every combat spell of the spellbook (dot- and aura-guarded variants, an end
   spot, no point-blank spells for ranged entries); every raid entry was swept (`--insert-only`). Kept: melee hunter Wing Clip (+7.5% /
   +10.8%), Subtlety Garrote after Vanish (+3.0% / +1.6%), tank cooldowns (Shield Wall, Barkskin), Rend for the Protection warrior;
   removed by hand: Blast Wave and Cone of Cold for the Fire mage (the simulator does not range-check them). Aspect of the Beast patch
   (melee hunter +12-13%). New `arms-battle-raid` (Arms in Battle Stance, stance dancing found by the search): best raid warrior. Raid
   pipeline re-run for all classes: every hand draft stands. Race sweep (`_reference/race-sweep.md`): no race beats ours by more than
   2.6% except Undead Fury (+4.5-4.9%); the entries keep their races (faction is the player's choice). Fight lab: melee hunter traps
   (-4.6% to -6.3% time per kill at 40-60), warlock Curse of the Elements (measured, off). New-player `START-HERE.md` pages and the
   reorganization proposal `_reference/organization-plan.md` (steps 2-6 await the user). Not done: the race sweep of `arms-battle-raid`
   (its report did not exist yet), Bane of Doom (no spell rows in the simulator), the Shockadin entry has no build.
2. **Raid-sim seed bug, fixed 2026-09-29** (see CLAUDE.md "Seeds in the raid sim"): the rotation and talent searches' seed-2
   confirmations shared about 15% of their iterations with seed 1 and the third-seed checks repeated seed 2. Every kept change
   still won on 17,000 fresh iterations, so the searches are not void, but the final checks were never independent. Worth
   re-running the third-seed check of each `*-rotation-search.json` and talent-search candidate with the fix (not done).
3. Model caveats to keep in mind: the Summon Hawk builds rest on the simulator's guess of the hawks' follow-up swings (the client
   does not describe them); Frostfire Bolt is our own implementation; talent searches are local and run on the dummy only.
4. From the notes in `_reference/notes/`: `abs_dps_factor` still 1.0 for most classes; Bastion / Focused Rage (tables vs notes);
   a druid AoE variant; healer gear from the item database; `professions/` not started; Improved Voidwalker needs a hand template
   in the warlock AoE model; Penance's healer sustain leaks into Shadow's mana limit; the heal-lab refit with the crit cap;
   enhancement leveling calibration; warlock `calibrate_levels`; Mutilate with swords; Arms APL; moonkin Wrath weaving.
5. **Spec x mode follow-ups** (2026-09-29): the generated builds are starting points. Weak ones: Arcane leveling and PvP (scored with
   the Frost leveling model; the fight lab plays Frost's priority list, so "Arcane leveling" is Arcane talents casting Frostbolt),
   Demonology and Destruction leveling (the Affliction leveling model and rotation), Survival PvP (the melee model). An Arcane fight-lab
   rotation and Demonology / Destruction leveling rotations would make those slots real. PvP stays unranked (no simulator plays PvP).
   The hand-written class overviews ("Roles and specs") predate the new builds in places (e.g. mage "Arcane not drafted yet").
6. Beta: the beta runs 2026-09-17 to 2026-10-21 (level cap 20, 30 later). When a new client build appears
   (`check_beta_build.py`), follow CLAUDE.md's "When a new beta build lands".

## Notes from the local sessions

`_reference/notes/` holds the notes the local Claude Code sessions kept for themselves (project layout, beta data sources,
fight lab, raid sim, scenario weights, rotations and the survey). They are dated background, written as the work happened:
check a note against the code before relying on it.

## Commands used most

```
python _reference/data/rebuild.py [classes] --jobs 3                  # everything (hours)
python _reference/data/rebuild.py --steps raid,adopt,regen --jobs 3   # the raid step for every scorer model, then the pages
python _reference/data/rebuild.py --steps regen                       # only the generated pages
python _reference/data/raidsim/apl_opt.py <class> --spec <entry> --write     # rotation search (or --all)
python _reference/data/raidsim/talent_opt.py <class> --spec <entry> --start <build id | candidate .json | "sim preset: X"> --write <candidate .json>
python _reference/data/raidsim/run.py <class> --spec <entry> --iterations 20000 --write      # race (+ --env environments)
python _reference/data/validate_builds.py && python _reference/data/render_builds.py
python _reference/data/fightlab/regression.py             # must print IDENTICAL
python _reference/data/scorer/classic_check.py            # Classic calibration cases
python _reference/data/scorer/scenario_audit.py --write
python _reference/data/scorer/pvp_check.py --write
python _reference/data/linkcheck.py
python -u _reference/data/deep_class.py <class>               # a class's deep searches, builds, races and pages
bash _reference/data/run_open_searches.sh [classes]           # the open searches (resume with the same command)
```
