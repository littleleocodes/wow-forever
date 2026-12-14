# Step 3 on pin 3e9640d89: how it runs (draft for the Delegator, 2026-12-14 17:0x)

The plan (repin-plan-1214.md section 3, "a go, as planned") names what is remade. This note gives the mechanism for each part and
the choices the plan leaves open (marked **choice**). Lane: r1211/rp3_lane_1214.sh, markers r1211/rp3mk/, one log per step. It stops
at its end for stop 3. Nothing is rendered or pushed.

## 0. Snapshot and scope

- Before anything is made, a snapshot of every tier set and record goes to r1211/before-rp3/. This is the first-choice guard and
  keep-on-tie's "before", exported as WOW_FOREVER_BEFORE_DIR as in stage B.
- The scope comes from the database diff, pin -> head (scratch sets23.py, written to r1211/rp3-scope.json):
  - 23 True BiS sets with a substantive change: proc rate, new hand-coded effect, phase move, area bonus. Sets with a new source
    only are left out.
    - 18 damage sets: hunter BM, Beast/Marks, Beast/Survival, Survival; mage Fire, Frost, Arcane/Frost, Fire/Frost; paladin
      Holy/Ret, Prot/Ret, Retribution; priest Shadow; rogue Assassination/Combat; shaman Elemental; warlock Affliction,
      Destruction, Aff/Destro; warrior Arms.
    - 4 healer sets: druid Restoration, priest Discipline, priest Holy, shaman Restoration.
    - 1 tank set: druid feral tank.
  - 4 True Pre-BiS sets (Destiny): paladin Retribution, Prot/Ret; warrior Arms; the Fury two-hander variant.
- Easy Pre-BiS: 0 of 39 touched, nothing made.

## 1. Damage lists

- How the remakes run: make_lists' state (make-lists-state.json) is current for every spec, because maker_fp and the raid
  fingerprint do not include the pin.
  - The lane deletes exactly these state entries, each recorded in rp3-scope.json: `true@bis` for the 18 specs; `true@prebis` for
    Ret, Prot/Ret and Arms; `true` for the Fury two-hander variant.
  - It then runs `make_lists.py <class> --only bis|prebis --phases lists` with no --fresh. Only the deleted steps run, so Easy is not
    remade by --only prebis.
  - Each make keeps the usual holds: keep on tie, the first-choice guard, a 0.5% bar.
- The 5 phase-1 enchants (2504, 7659, 7660, 7663, 7664) enter as candidates through the pool rules on the new database.
  - A check step before the makes prints the ENCHANT_KINDS class each one lands in, per tier, and stops if any is out of every tier.
  - **Choice:** Enchant Weapon - Spell Power (2504) now drops in Hyjal Summit and The Barrow Deeps, so by the rules it is True BiS
    only, not True Pre-BiS. I would take that as it falls.
- Versions (-nopvp, -rank) of the remade specs: `make_lists.py <class> --only bis|prebis --carry --phases nopvp,rank`, the stage-B
  form. A version whose main kept its set is carried.
- **Choice:** versions touched while their main is not remade (Arcane bis-nopvp, Combat / Assassination-Subtlety bis-nopvp,
  Elemental prebis-nopvp holding Hand of Edward the Odd, Elemental/Enhancement bis-nopvp). My proposal is to list them in stop 3,
  not remake them: they are not page lists. The other way is to remake them with the versions phase, about 1 h more.
- After every make: hunter_bags. Then guard_pass --stamp, record_file_check, remake_gains / gains_check against the pushed
  counterparts, and picks_compare against the pushed pick table.

## 2. Healers (the 4 touched True BiS lists, and guard 2)

- **Choice (mechanism).** heal_gear.py has no current-weights mode. My proposal, keeping heal_gear's code unchanged:
  - (a) `heal_gear.py --fresh --tiers bis` for the 4 touched specs only (`--spec`). This is the stage-B command with the new
    database.
  - (b) Guard 2: a new step, heal_guard2_1214.py. For each healer list where heal-weights-check-1214.json's choose() with the
    current-set weights differs from the file, druid Restoration Easy's 11 slots first:
    - build the candidate set;
    - race capacity, candidate against the current file, on the same seeds (2 seeds, the heal-lab budget of heal_gear's confirm);
    - take the candidate only when it is 0.5% ahead on both seeds, else keep (keep-on-tie);
    - re-run the list guard before writing;
    - record per list: the named slots, both capacities, the verdict.
  - This touches every healer list guard 2 names (Easy, True Pre-BiS, True BiS), not only the 4 touched by the pin. That is how I
    read "heal_gear with guard 2's slots".

## 3. Tanks

- **Choice (scope).** The boss's swing coefficient (0.00052 -> 0.00102) and the unavoidable shield spikes move every tank value.
  My proposal: `tank_gear.py warrior druid paladin --tiers dungeon,prebis,bis --fresh-standard`, which re-measures the reference
  and the standard set. The stage-B envs apply (BEFORE_DIR = the snapshot, PUSHED_DIR = r1211/before/tiers).
  - Then the tank report (tank_report_1212.py).
  - The other way: only the druid's True BiS set (the one the diff names) plus a re-measure. That is cheaper, but the swing change
    is not item-specific.
- The paladin tank's lists are included because the reference moves too.

## 4. The rest

- Elemental Focus Band out of shaman-elemental-phase_1.p1opt.gear.json:
  - gear_opt's per-slot pick for that ring slot from the standard set's legal pool, by the entry's weights;
  - raced on seeds 1 / 2 against the set with the slot empty and against the old ring (for the record);
  - written with a note. Research races only.
- Every set not remade: re-stamped through the list guard with the pin in its record (`pin: 3e9640d89`, date). A set the guard
  refuses stops the lane: it is made again, never stamped.
- The 4 hunter raid guides: cast lists from the play check's full-raid run on the new rotations (rp_hunter_casts_1214.py), then
  `guides.py --stamp hunter --mode raid`. The cast lists go in stop 3.
- Then stop 3:
  - pick and list changes;
  - picks_compare;
  - the healer and tank verdicts;
  - the 5 enchants' fates;
  - hours.

## Estimate

Stage B's times scaled to the scope:

| Part | Time |
|---|---|
| Damage True BiS, 18 specs | about 7-9 h |
| True Pre-BiS, 4 sets | about 1 h |
| Versions | about 2 h |
| Healers (a) | about 3 h |
| Healers, guard 2 | about 2 h |
| Tanks, all tiers | about 2 h |
| Checks | about 1 h |

Total about 18-20 h, at the top of the plan's 12-18 h because of the tank and guard-2 choices. With the cheaper tank scope and
versions listed rather than remade: about 15 h.
