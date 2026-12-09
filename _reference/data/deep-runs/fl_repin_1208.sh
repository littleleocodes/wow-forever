#!/usr/bin/env bash
# fl_repin_1208.sh (2026-12-08, the December re-pin's stage C, leveling half; _reference/repin-1207-plan.md section 3, the Delegator's
# design of 2026-12-07). The fight lab's December knobs are on since this date (tables.OUTDOOR_DMG_MULT 1.2 "from the notes, not
# measured", REST_ITEMS_MULT 1.25, hunter VOLLEY_CD 30 and STRIDER_SHARED, mage FOF_PER_WAVE and IMP_BLIZZARD_CHILL, rogue
# BOOT_KNIFE_DISCOUNT 10 and the Death Mark cap x 1.5 by rank, shaman MW_1204) with the talent export of 2026-12-05 and the live pull
# 2026-12-08-live-71309 (Mutilate, Garrote, Eviscerate, Rupture, poisons, Hunter's Mark, Arcane Shot, Holy Shock, Lacerate ...):
# outdoor damage, food and drink touch every class.
#   1. rules_retune.py for every rotation on its page pick, continued from the saved rules (--continued-only), levels 20-60 by five;
#   2. every open record from the 20-60 race on (refresh_keys.py, fl_open_search.py), one-tree records too;
#   3. the races and reports, the by-level measures, the Frostfire cost table, the own-rotation race, the forced runs, the leveling
#      play check.
# Writes no build: open_builds.py and raid_path_leveling.py run without --write (pick changes go to the Delegator first, then under the
# leveling stability rule). Gaming mode by default (Idle, mask 255: RESERVE_CPUS=4, PRIORITY=Idle) while the game is open; the lane's
# processes go to full power (BelowNormal, mask 4095) by throttle.ps1 when it closes. Log deep-runs/repin-fl-1208.log (steps),
# repin-fl-1208-<lane>.log (output); markers deep-runs/fr1208/. Resume: the same command. Stop: Stop-Process the bash processes running
# this script and their python children.
#   bash _reference/data/deep-runs/fl_repin_1208.sh
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
M=$L/fr1208
LOG=$L/repin-fl-1208.log
FL=_reference/data/fightlab
D=_reference/data
LEVELS=20,25,30,35,40,45,50,55,60
mkdir -p $M/pre
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-4}" -Priority "${PRIORITY:-Idle}" >> $LOG 2>&1
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
run() {   # run <marker> <log> <command...>: skipped when the marker exists; the marker is written on rc=0; returns rc
  local mk=$1 lg=$2; shift 2
  if [ -e "$M/$mk" ]; then return 0; fi
  echo "##### $(date +%F_%H:%M) $mk: $*" >> "$L/$lg"
  "$@" >> "$L/$lg" 2>&1; local rc=$?
  say "$mk rc=$rc"
  [ $rc -eq 0 ] && touch "$M/$mk"
  return $rc
}
tune() {      # tune <lane log> <class> <rotation> <page pick> [--fresh-too]
  [ -e $M/pre/$2-$3.json ] || cp $FL/rotations/$2-$3.json $M/pre/
  local how="--continued-only"; [ "$5" = "--fresh-too" ] && how=""
  run tune-$2-$3 $1 python -u $FL/rules_retune.py $2 $3 $4 --jobs 3 $how --levels $LEVELS || say "WARNING: rules_retune $2 $3 failed; its saved rules stay"
}
refresh() {   # refresh <lane log> <class> <rotations...>: the class record from the 20-60 race on
  local lg=$1 c=$2; shift 2
  run keys-$c $lg python -u $L/refresh_keys.py $c.json "$@" || { say "WARNING: refresh_keys $c failed"; return 1; }
  for r in "$@"; do run open-$c-$r $lg python -u $FL/fl_open_search.py $c --rotation $r --jobs 3 || say "WARNING: open $c $r failed"; done
}
refresh_pure() {   # refresh_pure <lane log> <class> <tree> <tree slug> <rotation>: a one-tree record from the 20-60 race on
  local lg=$1 c=$2 tree=$3 slug=$4 r=$5
  [ -e $FL/open/pure/$c-$slug.json ] || { say "no one-tree record $c-$slug: skipped"; return 0; }
  run keys-$c-$slug $lg python -u $L/refresh_keys.py pure/$c-$slug.json $r || { say "WARNING: refresh_keys pure $c-$slug failed"; return 1; }
  run open-$c-$slug $lg python -u $FL/fl_open_search.py $c --tree "$tree" --rotation $r --jobs 3 || say "WARNING: open $c $slug failed"
}
finish() {    # finish <lane log> <class>: what open_builds would write (no --write), the races and reports
  run builds-dry-$2 $1 python -u $D/open_builds.py $2 --only leveling || say "WARNING: open_builds (dry) $2 failed"
  run race-$2 $1 python -u $D/rebuild.py $2 --steps race,report || say "WARNING: race $2 failed"
  say "class $2 done"
}
mage() { local lg=repin-fl-1208-a.log
  tune $lg mage arcane-leveling arcane-open-leveling
  tune $lg mage fire-leveling fire-open-leveling
  tune $lg mage frost-leveling frost-open-leveling
  tune $lg mage barrage-frost-leveling arcane-frost-open-leveling
  tune $lg mage frostfire-leveling frostfire-open-leveling
  refresh $lg mage arcane-leveling fire-leveling frost-leveling barrage-frost-leveling frostfire-leveling
  finish $lg mage; }
druid() { local lg=repin-fl-1208-a.log
  tune $lg druid balance-dps balance-open-leveling
  tune $lg druid feral-cat-dps feral-combat-open-leveling
  refresh $lg druid balance-dps feral-cat-dps
  finish $lg druid; }
rogue() { local lg=repin-fl-1208-a.log
  tune $lg rogue combat-swords-raid combat-open-leveling
  tune $lg rogue combat-daggers-raid assassination-open-leveling
  tune $lg rogue subtlety-leveling subtlety-open-leveling
  refresh $lg rogue combat-swords-raid combat-daggers-raid subtlety-leveling
  refresh_pure $lg rogue Assassination assassination combat-daggers-raid
  refresh_pure $lg rogue Subtlety subtlety subtlety-leveling
  finish $lg rogue; }
warlock() { local lg=repin-fl-1208-b.log
  tune $lg warlock affliction-leveling affliction-open-leveling
  tune $lg warlock demonology-leveling demonology-open-leveling
  tune $lg warlock destruction-leveling destruction-open-leveling
  refresh $lg warlock affliction-leveling demonology-leveling destruction-leveling
  refresh_pure $lg warlock Demonology demonology demonology-leveling
  refresh_pure $lg warlock Destruction destruction destruction-leveling
  finish $lg warlock; }
hunter() { local lg=repin-fl-1208-b.log   # Volley 30 s, Strider Kick's shared cooldown, Arcane Shot, Hunter's Mark
  tune $lg hunter bm-leveling beast-mastery-open-leveling
  tune $lg hunter mm-raid marksmanship-open-leveling
  tune $lg hunter melee-dps survival-open-leveling
  refresh $lg hunter bm-leveling mm-raid melee-dps
  refresh_pure $lg hunter "Beast Mastery" beast-mastery bm-leveling
  refresh_pure $lg hunter Survival survival melee-dps
  finish $lg hunter; }
warrior() { local lg=repin-fl-1208-b.log
  tune $lg warrior arms-2h-raid arms-open-leveling
  tune $lg warrior fury-dw-raid fury-open-leveling
  tune $lg warrior prot-leveling protection-leveling
  refresh $lg warrior arms-2h-raid fury-dw-raid prot-leveling
  finish $lg warrior; }
paladin() { local lg=repin-fl-1208-c.log
  tune $lg paladin holy-leveling holy-leveling
  tune $lg paladin ret-dps leveling-retribution
  tune $lg paladin prot-leveling protection-open-leveling
  refresh $lg paladin holy-leveling prot-leveling ret-dps
  finish $lg paladin; }
priest() { local lg=repin-fl-1208-c.log
  tune $lg priest discipline-leveling discipline-leveling
  tune $lg priest holy-leveling smite-open-leveling
  tune $lg priest shadow-dps shadow-open-leveling
  refresh $lg priest discipline-leveling holy-leveling shadow-dps
  finish $lg priest; }
shaman() { local lg=repin-fl-1208-c.log   # Maelstrom Weapon's hit and bolt damage, Call of Thunder's cost
  tune $lg shaman elemental-dps elemental-open-leveling
  tune $lg shaman enhancement-dps enhancement-open-leveling
  refresh $lg shaman elemental-dps enhancement-dps
  refresh_pure $lg shaman Elemental elemental elemental-dps
  finish $lg shaman; }

pf=$(python -m pyflakes $D/*.py $FL/*.py $D/raidsim/*.py $D/heallab/*.py $D/duellab/*.py $D/scorer/*.py $L/*.py 2>&1 | grep -E "undefined name|invalid syntax|SyntaxError|unexpected indent|unindent")
if [ -n "$pf" ]; then say "STOP: pyflakes: $(echo "$pf" | head -5 | paste -sd ';')"; exit 1; fi
say "pyflakes: no undefined names or syntax errors"
say "fl_repin_1208 start (tables OUTDOOR_DMG_MULT REST_ITEMS_MULT: $(python -c "import sys; sys.path.insert(0, '_reference/data/fightlab'); import tables; print(tables.OUTDOOR_DMG_MULT, tables.REST_ITEMS_MULT)"))"
( druid; mage; rogue; say "lane A done" ) &
( warlock; hunter; warrior; say "lane B done" ) &
( paladin; priest; shaman; say "lane C done" ) &
wait
say "lanes done; rules the tunes changed: $(for f in $M/pre/*.json; do cmp -s $f $FL/rotations/$(basename $f) || printf '%s ' $(basename $f .json); done)"

ALL="druid hunter mage paladin priest rogue shaman warlock warrior"
run lev-path-dry tail-repin-fl-1208.log python -u $D/raid_path_leveling.py paladin shaman priest druid warrior || say "WARNING: raid_path_leveling (dry) failed"
run own-rotation tail-repin-fl-1208.log python -u $FL/own_rotation_race.py --jobs 10 || say "WARNING: own_rotation_race failed"
run validate tail-repin-fl-1208.log python -u $D/validate_builds.py || { say "STOP: validate_builds failed (tail-repin-fl-1208.log)"; exit 1; }
run ffb-choice tail-repin-fl-1208.log python -u $FL/frostfire_choice.py --jobs 10 || say "WARNING: frostfire_choice failed"
run measure tail-repin-fl-1208.log python -u $D/level_guides.py $ALL --measure --jobs 10 || say "WARNING: level_guides --measure failed"
run forced-a tail-repin-fl-1208.log python -u $L/forced_lg_1121.py a || say "WARNING: forced runs a failed"
run forced-b tail-repin-fl-1208.log python -u $L/forced_lg_1121.py b || say "WARNING: forced runs b failed"
run play-check tail-repin-fl-1208.log python -u $FL/play_check.py --write --jobs 10 || say "WARNING: the leveling play check failed"
say "all done: Claude reads the dry runs (picks that would change), the texts (rest lines, the guides' between-fight lines) and the play check"
