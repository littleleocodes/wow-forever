# Re-pin 9774cb963 -> 3e9640d89, then stage D (plan, 2026-12-14)

The Delegator's decision of 2026-12-14 (the user's 11-29 rule: stay on the pin through the push, then re-pin once and in order):
re-pin to 3e9640d89, or the upstream head when step 1 starts if the commits past it are data only, then D. D is not split: #1423's roll
model and the aura timing touch every set, Easy Pre-BiS included, and fresh_gate would mark an Easy D made on the old pin stale by
sim.commit. The upstream read behind it: `repin-notes-1214.md`.

## 0. The E-lite push first

The rankings fix, the Delegator's read and its word; `push_step_1214.sh <commit>`. Nothing of the re-pin goes into that push. Step 1
starts from the pushed commit.

## 1. Pin test, in a worktree (about 2-3 h)

- `raidsim/repin_rehearsal.py` on the new commit in a worktree. The patched bench is built under another name, so the main bench and
  every race fingerprint stay as they are until the swap.
- Patches: the Seal of Fury patch's anchor (`judgementDamage.Roll(sim)`) is gone, so the patch is rewritten against the new
  judgement code. Every other patch is applied and checked with `git apply --check`.
- Checks: apl_validate --all-talents, spec_check, options_check, flags_bench and flags-check, gear_check, and the database's item
  count and source kinds against the old pin (the 2026-11-05 lesson), plus one bench row per standard set for missing_gear.
- The three converted hunter rotations (mm-raid, mm-lonewolf-raid, bm-raid) are converted again from the new upstream files. Their
  casts are read in the play check (e: converted against fresh).
- upstream_fresh for the new head.
- Client data to 1.60.1.71427: refresh_forever_talents.py, build_forever_spells.py, a live_spells pull, module_lint and
  sim_value_audit, with every row acted on.
- **Stop 1 to the Delegator:** the checks' results, the new Seal of Fury patch diff, the three hunter rotations' casts, the client data
  at 71427, the real hours so far and what's left. This plan comes with it.

## 2. Parity, preset gate, play check, signature audits (about 3-4 h)

- The pin is set in setup.py and in sim_info.OFFICIAL_COMMITS with its client build; the bench is swapped in by rename.
- upstream_race, siml_upstream_race (Arms' new preset with Enrage and Reckless Swings), warlock_upstream_race. Then the preset gate on
  every pick (0.5%, two seeds), play_check --write, and the signature audits (raid and leveling).
- The Arms entry keeps our own rotation by rule; the gate races upstream's new Arms rotation against it.
- **Stop 2 to the Delegator:** any pick that fails, or falls more than 0.5% behind a preset; the Arms preset gate with the new upstream
  rotation. Nothing is remade before stop 2.

## 3. Scoped remakes (about 12-18 h)

Every remake follows the usual holds: keep on a tie, the first-choice guard, a 0.5% bar.
- The 23 True BiS sets and the 4 True Pre-BiS sets (Destiny) the proc rates, new procs and phase moves touch (counts in
  repin-notes-1214.md), and the tank lane: every tank value moves with the boss's swing coefficient (0.00052 -> 0.00102) and the
  unavoidable shield spikes.
- heal_gear on the touched healer lists (the 21 items moving to phase 1 and enchant 2504), with guard 2's current-stat weights
  (heal-weights-check-1214.md). Druid Easy Pre-BiS's 11 slots are named there first.
- Every other set is restamped through the guard: nothing remade, and its record dated to the new pin.
- Molten Core items leaving the pool: no tier list holds one. The 14 standard p1opt sets that do are the old setting, not on pages, and
  are noted, not remade.
- hunter_bags after every make; picks_compare against the pushed pick table.
- **Stop 3 to the Delegator:** pick and list changes, picks_compare against the pushed table, hours so far and left.

## 4. Render and gates (about 4-5 h)

page-tiers, weights, addon_values, heal_values, the guide export and Levels, the texts (stage_e_texts), render_1214.sh, the guides check,
then fresh_gate, page_lint and currency_check --pages --fatal. The client-gap line goes away once the data are on 71427 and the pin
is the head.
- **Stop 4 before the push**, as for E-lite. Push only on the Delegator's word, through push_step.

## 5. Stage D

`bash _reference/data/deep-runs/d_lane_1214.sh <the pushed re-pin commit>`.

## Watcher and estimates

- The game will be open some evenings: the watcher (stage_a_watch_1211.ps1, mem_floor_1211.ps1) switches to low power while Wow.exe
  runs. Hours are stated at each stop: real hours so far, and what's left.
- Total estimate at full power: 21-30 h. The spread is in step 3.

## After stop 1 (the Delegator's decisions, 2026-12-14)

- Stop 1 sent 15:03 (971c0b89). Conditions 1 (Seal of Fury, below-20 ratio reproduced) and 2 (reagents: 10 ids, 165/165 effects, the
  craft-of-the-effect candidate for the 15 scroll-only enchants; 4467eeb9) accepted.
- Client 71427's talent tables (talent_client_diff 71309 -> 71427, 53 spells): 41 already carry their 71427 values in the pin's spell
  store and in our talent text (hotfix pushes the client build only bakes in), 1 tooltip only (Strider Kick), 11 Forever-id spells of 7
  talents in neither simulator commit nor our data (bucket 3: Enrage, Mortal Strike, Berserk, Bloom, Moonkin Form, Frenzy, Arcane
  Wrath; Strider Kick checked with them). rp-2-talent-diff-vs-pin.log. The staged spell pull's 21 ranks (Power Word: Shield, Mana
  Shield, Drain Life, Rupture) are in upstream's head, not the pin.
- RETRACTED: the per-talent "balance patch" lines on the pages, and the hold for an upstream 71427 import. Both rested on reading the
  71309 -> 71427 table diff as new tuning; it is mostly tuning already live and already in the pin.
- Switch now to 3e9640d89 in stop 1's order, then step 2 and stop 2. Bucket 3 is read at stop 2 (one Wowhead Forever read each, 20 s
  apart, stop on a non-200): the live tooltip's numbers, the Forever id, whether a pick or list build holds it, whether the simulator's
  hand code matches. Step 3's remakes wait for the Delegator's answer on bucket 3.
- Honest-pages push: the footer correction only (both builds named plainly, no "balance patch"), plus a line only for a bucket-3 talent
  the reads show changed in a page's pick.

## Bucket 3 reads (2026-12-14 15:4x; Wowhead Forever, one tab, one read each 20 s apart, every read 200)

| talent | Forever id | live tooltip (numbers) | page picks that hold it | simulator against the live text |
|---|---|---|---|---|
| Enrage | 12317 (buff 12880) | 30% chance, 2/4/6/8/10% Physical damage, 12 sec | leveling Arms 5/5, Fury 5/5 (no raid pick) | curve 2/4/6/8/10, 30% (25% on non-physical spells: its EV-0050), 12 s: matches |
| Mortal Strike | 12294 | weapon damage plus 85, healing -50% for 10 sec, 30 Rage, 6 sec cooldown | raid Arms, leveling Arms | 85, -50, 10 s, cost 300 (rage x10), 6 s: matches |
| Frenzy | 19621 (buff 19615) | pet 20/40/60/80/100% on a crit, 30% attack speed for 8 sec | raid Beast Mastery 5/5 and Beast/Marks 2/5, leveling Beast Mastery 5/5 | curve 20-100, 19615 melee haste 30, 8 s: matches |
| Berserk | 417141 | Primal Bite 3 targets, no cooldown, +100% crit on combo builders, fear immunity, 15 sec, 3 min | none | no hand code in the simulator (no pick holds it) |
| Moonkin Form | 24858 (24905) | +10% Arcane and Nature, Omen +100%, item armor +360%, 3% crit to the party/raid | raid and leveling Balance | 24905: 10% (school mask 72), 360% armor; Omen +100% parsed; 3% crit as the raid buff: matches |
| Bloom | 1328621 | 100% of Spirit on expiry, 50% when dispelled | raid healer and leveling Restoration | simulator: an empty stub (healers are not simulated there); our healer lab reads 100% from the text; the 50% on dispel is not modelled (no dispels in the lab) |
| Arcane Wrath | 1326079 (rank 1) | 122 to 146 Arcane at 60, +5% of maximum mana as spell damage, 3.5 s, 6 s cd | raid Arcane and Arcane/Frost, leveling Arcane | 120 +/- 12 rolled + level gain 14 (max level 35) = 122-146; 5% of max mana as spell damage: matches |
| Strider Kick | 1317257 | 100% weapon damage, +30% speed 3 sec, 8 sec cooldown, shares its cooldown with Aimed Shot and Multi-Shot | raid Survival and Beast-Survival, leveling Survival | category 2 with Aimed Shot and Multi-Shot (SharedCD on the category timer, resolve_spell.go): shares; the raid picks cast both (19.2 kicks and 1 Multi-Shot a fight, play check at HEAD); the fight lab shares it too (hunter.STRIDER_SHARED) |

Result: no bucket-3 talent differs live from the simulator in a pick; the honest-pages draft is the footer only.

## Step 3 additions
- The Delegator, 2026-12-14 15:5x: swap Elemental Focus Band (20682, an Abyssal lord's drop) out of the standard set
  shaman-elemental-phase_1.p1opt.gear.json in step 3's remakes, not before (research races only; no page, list or guide holds it).

## No separate honest-pages push (the Delegator, 2026-12-14 16:1x)
- Bucket 3 accepted: all eight match the live text; Strider Kick's shared cooldown is modelled in the simulator and the fight lab.
- No honest-pages push of its own. c9a48936's footer ("the spell text ... is on 1.60.1.71427") is true only once the re-pin's numbers are
  on the pages; the pushed pages already name spells 71346, talents 71309, live 71427. c9a48936 rides the re-pin push, with the pages it
  describes (rendered in step 4).
- GearCheck 0.11.1 installed (16:0x, the user's word, 53/53 byte-equal).
