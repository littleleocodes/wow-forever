#!/usr/bin/env bash
# r4_step2_1210.sh (2026-12-10, refresh R4 step 2; the Delegator's GO of 2026-12-10 ~06:00): after the knob-on commit 82cd325f (client
# 71346 text, PET_SCALING_CUT 0.17), the leveling work of the three classes the table moved, then the checks and the duel lab.
#   1. rules_retune.py --continued-only on every hunter and warlock rotation and the paladin's prot-leveling, on the page picks
#      (the 12-08 lane's builds; installs only at 0.3%, the saved rules kept in r1210/m2/pre);
#   2. the open records from the 20-60 race on (refresh_keys.py, fl_open_search.py; the one-tree records too);
#   3. open_builds.py dry and the races and reports per class; raid_path_leveling (dry) for the paladin;
#   4. own_rotation_race, validate, level_guides --measure (hunter warlock paladin), the forced runs, the leveling play check;
#   5. community_eval.py --fresh --lab (every class: the field warlock moved), stat_weights_all.py hunter warlock --fresh.
# Writes no build and renders no page: pick changes and rule installs go to the Delegator first. Full power (BelowNormal, mask 4095)
# unless RESERVE_CPUS/PRIORITY say otherwise. Log r1210/r4s2.log (steps), r4s2-<lane>.log (output); markers r1210/m2/.
# Resume: the same command. Stop: Stop-Process the bash processes running this script and their python children.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
R=$L/r1210
M=$R/m2
LOG=$R/r4s2.log
FL=_reference/data/fightlab
D=_reference/data
LEVELS=20,25,30,35,40,45,50,55,60
mkdir -p $M/pre
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $LOG 2>&1
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
run() {   # run <marker> <log> <command...>: skipped when the marker exists; the marker is written on rc=0; returns rc
  local mk=$1 lg=$2; shift 2
  if [ -e "$M/$mk" ]; then return 0; fi
  echo "##### $(date +%F_%H:%M) $mk: $*" >> "$R/$lg"
  "$@" >> "$R/$lg" 2>&1; local rc=$?
  say "$mk rc=$rc"
  [ $rc -eq 0 ] && touch "$M/$mk"
  return $rc
}
tune() {      # tune <lane log> <class> <rotation> <page pick>
  [ -e $M/pre/$2-$3.json ] || cp $FL/rotations/$2-$3.json $M/pre/
  run tune-$2-$3 $1 python -u $FL/rules_retune.py $2 $3 $4 --jobs 3 --continued-only --levels $LEVELS || { say "STOP: rules_retune $2 $3 failed"; return 1; }
}
refresh() {   # refresh <lane log> <class> <rotations...>
  local lg=$1 c=$2; shift 2
  run keys-$c $lg python -u $L/refresh_keys.py $c.json "$@" || { say "STOP: refresh_keys $c failed"; return 1; }
  for r in "$@"; do run open-$c-$r $lg python -u $FL/fl_open_search.py $c --rotation $r --jobs 3 || { say "STOP: open $c $r failed"; return 1; }; done
}
refresh_pure() {   # refresh_pure <lane log> <class> <tree> <tree slug> <rotation>
  local lg=$1 c=$2 tree=$3 slug=$4 r=$5
  [ -e $FL/open/pure/$c-$slug.json ] || { say "no one-tree record $c-$slug: skipped"; return 0; }
  run keys-$c-$slug $lg python -u $L/refresh_keys.py pure/$c-$slug.json $r || { say "STOP: refresh_keys pure $c-$slug failed"; return 1; }
  run open-$c-$slug $lg python -u $FL/fl_open_search.py $c --tree "$tree" --rotation $r --jobs 3 || { say "STOP: open $c $slug failed"; return 1; }
}
finish() {    # finish <lane log> <class>
  run builds-dry-$2 $1 python -u $D/open_builds.py $2 --only leveling || { say "STOP: open_builds (dry) $2 failed"; return 1; }
  run race-$2 $1 python -u $D/rebuild.py $2 --steps race,report || { say "STOP: race $2 failed"; return 1; }
  say "class $2 done"
}
hunter() { local lg=r4s2-a.log
  tune $lg hunter bm-leveling beast-mastery-open-leveling || return 1
  tune $lg hunter mm-raid marksmanship-open-leveling || return 1
  tune $lg hunter melee-dps survival-open-leveling || return 1
  refresh $lg hunter bm-leveling mm-raid melee-dps || return 1
  refresh_pure $lg hunter "Beast Mastery" beast-mastery bm-leveling || return 1
  refresh_pure $lg hunter Survival survival melee-dps || return 1
  finish $lg hunter; }
warlock() { local lg=r4s2-b.log
  tune $lg warlock affliction-leveling affliction-open-leveling || return 1
  tune $lg warlock demonology-leveling demonology-open-leveling || return 1
  tune $lg warlock destruction-leveling destruction-open-leveling || return 1
  refresh $lg warlock affliction-leveling demonology-leveling destruction-leveling || return 1
  refresh_pure $lg warlock Demonology demonology demonology-leveling || return 1
  refresh_pure $lg warlock Destruction destruction destruction-leveling || return 1
  finish $lg warlock; }
paladin() { local lg=r4s2-c.log   # Seal of Fury (71346): Protection only; the other paladin picks are bit-identical
  tune $lg paladin prot-leveling protection-open-leveling || return 1
  refresh $lg paladin prot-leveling || return 1
  finish $lg paladin; }

pf=$(python -m pyflakes $D/*.py $FL/*.py $D/duellab/*.py $D/characters/*.py $L/*.py 2>&1 | grep -E "undefined name|invalid syntax|SyntaxError|unexpected indent|unindent")
if [ -n "$pf" ]; then say "STOP: pyflakes: $(echo "$pf" | head -5 | paste -sd ';')"; exit 1; fi
say "r4_step2 start at $(git rev-parse --short HEAD) (PET_SCALING_CUT $(python -c "import sys; sys.path.insert(0, '$FL'); import tables; print(tables.PET_SCALING_CUT)"))"
( hunter || say "lane A stopped"; say "lane A done" ) &
( warlock || say "lane B stopped"; say "lane B done" ) &
( paladin || say "lane C stopped"; say "lane C done" ) &
wait
grep -q "STOP:" $LOG && { say "STOP: a class lane failed (see above); the common steps did not run"; exit 1; }
say "lanes done; rules the tunes changed: $(for f in $M/pre/*.json; do cmp -s $f $FL/rotations/$(basename $f) || printf '%s ' $(basename $f .json); done)"

run lev-path-dry r4s2-tail.log python -u $D/raid_path_leveling.py paladin || { say "STOP: raid_path_leveling (dry) failed"; exit 1; }
run own-rotation r4s2-tail.log python -u $FL/own_rotation_race.py --jobs 12 || { say "STOP: own_rotation_race failed"; exit 1; }
run validate r4s2-tail.log python -u $D/validate_builds.py || { say "STOP: validate_builds failed"; exit 1; }
run measure r4s2-tail.log python -u $D/level_guides.py hunter warlock paladin --measure --jobs 12 || { say "STOP: level_guides --measure failed"; exit 1; }
run forced-a r4s2-tail.log python -u $L/forced_lg_1121.py a || { say "STOP: forced runs a failed"; exit 1; }
run forced-b r4s2-tail.log python -u $L/forced_lg_1121.py b || { say "STOP: forced runs b failed"; exit 1; }
run play-check r4s2-tail.log python -u $FL/play_check.py --write --jobs 12 || { say "STOP: the leveling play check failed"; exit 1; }
run community r4s2-tail.log python -u $D/duellab/community_eval.py --fresh --lab --workers 12 || { say "STOP: community_eval failed"; exit 1; }
run weights r4s2-tail.log python -u $D/characters/stat_weights_all.py hunter warlock --fresh --jobs 12 || { say "STOP: stat_weights_all failed"; exit 1; }
say "all done: Claude reads the dry runs, the rule installs, the guides' measures, the play check and the duel note before any render"
