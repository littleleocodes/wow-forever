#!/usr/bin/env bash
# rp3_lane_1214.sh (2026-12-14, re-pin step 3 on 3e9640d89; r1211/step3-design-1214.md, the Delegator: "the full option on all four",
# then the measured stamp "approved ... Launch"). Steps:
#   A. the five phase-1 enchants' lists (rp3_enchants_1214.py; stops on one in no list); the fingerprint moved with the enchant rule for
#      the live raids, so every set the guard passes is re-stamped (restamp_1214c.py, th_restamp_1214c.py; none to make again);
#   B. the scope (rp3_scope_1214.py --reset: the database diff 9774cb963 -> 3e9640d89; 27 make_lists states cleared);
#   C. Elemental Focus Band out of the research set (rp3_efb_1214.py --write);
#   D. the damage lists: True Pre-BiS (paladin, warrior), the Fury two-hander variant, True BiS (every class: only the cleared states
#      run), keep-on-tie after each make (WOW_FOREVER_BEFORE_DIR = the snapshot of the pushed sets), the versions (nopvp, rank) of both
#      halves; hunter_bags after the makes;
#   E. the healers: heal_gear --fresh --tiers bis for the four touched specs, heal_values at the three lists, guard 2
#      (heal_guard2_1214.py), heal_values again for the lists guard 2 changed;
#   F. the tanks: tank_gear warrior druid paladin, every list, --fresh-standard; the tank report;
#   G. the checks: guard_pass --stamp, record_file_check, remake gains and gains check (prebis, bis), the measured stamp of every damage
#      set (rp3_stamp_1214.py: stops on a refusal), the page records of paladin and warrior (their True Pre-BiS sets were remade), the
#      signature verdicts, the pick table and picks_compare.
# Stops at its end for stop 3; nothing is rendered or pushed. Log r1211/rp3-lane.log, one log a step (r1211/rp3-<tag>.log), markers
# r1211/rp3mk/. Resume: run again.   bash _reference/data/deep-runs/r1211/rp3_lane_1214.sh
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET WOW_FOREVER_PUSHED_DIR WOW_FOREVER_CARRY WOW_FOREVER_D_DIR
cd F:/wow-forever || exit 1
. _reference/data/deep-runs/r1211/self_mode_1211.sh
D=_reference/data; R=$D/raidsim; L=$D/deep-runs; W=$L/r1211; M=$W/rp3mk; H=$D/heallab
B=F:/wow-forever/_reference/data/deep-runs/r1211/before-rp3
export WOW_FOREVER_BEFORE_DIR=$B/tiers
export WOW_FOREVER_PAGE_PICKS=F:/wow-forever/_reference/data/deep-runs/r1211/page-picks-1211.json
say() { echo "=== $(date +%F_%H:%M:%S) $*" >> $W/rp3-lane.log; }
# each step takes its mode from the game's state at its start (rp2_lane_1214.sh's job): Wow.exe running -> Idle, 10 CPUs kept free
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  local r=0 p=BelowNormal mode=full
  if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow.exe; then r=10; p=Idle; mode=gaming; fi
  say "start $tag ($mode)"
  bash -c 'P=$(cat /proc/$$/winpid 2>/dev/null); [ -n "$P" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "F:/wow-forever/_reference/data/deep-runs/throttle.ps1" -ProcId "$P" -Reserve "$1" -Priority "$2" 1>&2; shift 2; exec python -u "$@"' _ "$r" "$p" "$@" < /dev/null > $W/rp3-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
mkdir -p $M; touch $M/running
[ "$(git -C $HOME/.wow-forever-tools/wowsims-forever rev-parse --short=9 HEAD)" = "3e9640d89" ] || stop "the simulator is not at 3e9640d89"
say "start, step 3: HEAD $(git rev-parse --short HEAD), maker_fp $(python -c "import sys; sys.path.insert(0, '$R'); import maker_fp; print(maker_fp.fingerprint())")"
# the snapshot: the pushed sets and records (the working tree's tier sets equal origin/main's at the start; checked)
if [ ! -f $M/0-snapshot ]; then
  [ -z "$(git status --porcelain -- $R/gear_sets/forever/tiers $R/ml $R/tank-gear.json $H/heal-gear.json)" ] || stop "sets or records differ from HEAD before the snapshot"
  [ -z "$(git diff --name-only origin/main -- $R/gear_sets/forever/tiers)" ] || stop "the tier sets differ from origin/main before the snapshot"
  rm -rf "${B:?}"; mkdir -p $B/tiers $B/ml
  cp $R/gear_sets/forever/tiers/*.gear.json $B/tiers/ && cp $R/ml/*.json $B/ml/ && cp $R/tank-gear.json $H/heal-gear.json $B/ || stop "snapshot"
  touch $M/0-snapshot; say "snapshot: $(ls $B/tiers | wc -l) sets"
fi
# A. enchants and the re-stamp
run 1-enchants $W/rp3_enchants_1214.py || stop "an enchant is in no list (rp3-enchants-1214.json)"
run 1-restamp $W/restamp_1214c.py 5c270dda37ad --write || stop "restamp"
python -c "import json; a = json.load(open('$W/restamp-1214c.json'))['again']; print(a); raise SystemExit(1 if a else 0)" >> $W/rp3-lane.log 2>&1 || stop "the restamp leaves lists to make again"
run 1-th-restamp $W/th_restamp_1214c.py --write || stop "tank and healer restamp"
# B. the scope
run 2-scope $W/rp3_scope_1214.py $W/rp3-db/db_old.json $W/rp3-db/db_new.json --reset || stop "scope"
# C. the band
run 3-efb $W/rp3_efb_1214.py --write || stop "Elemental Focus Band"
# D. damage lists
run 4-prebis-paladin $R/make_lists.py paladin --only prebis --phases lists || stop "True Pre-BiS (paladin)"
run 4-prebis-warrior $R/make_lists.py warrior --only prebis --phases lists || stop "True Pre-BiS (warrior)"
run 4-variant-2h $R/make_lists.py --variant warrior:2h --phases lists || stop "the Fury two-hander variant"
for c in mage paladin hunter rogue warlock shaman priest warrior druid; do
  run 4-bis-$c $R/make_lists.py $c --only bis --phases lists || stop "True BiS ($c)"
done
run 4-bags $L/hunter_bags_1130.py || stop "hunter bags (mains)"
for c in paladin warrior shaman; do
  run 5-vprebis-$c $R/make_lists.py $c --only prebis --phases nopvp,rank || stop "True Pre-BiS versions ($c)"
done
for c in mage paladin hunter rogue warlock shaman priest warrior; do
  run 5-vbis-$c $R/make_lists.py $c --only bis --phases nopvp,rank || stop "True BiS versions ($c)"
done
run 5-bags $L/hunter_bags_1130.py || stop "hunter bags (versions)"
# E. healers
run 6-heal-druid $H/heal_gear.py druid --spec Restoration --fresh --tiers bis || stop "healer True BiS (druid)"
run 6-heal-priest $H/heal_gear.py priest --spec Holy --spec Discipline --fresh --tiers bis || stop "healer True BiS (priest)"
run 6-heal-shaman $H/heal_gear.py shaman --spec Restoration --fresh --tiers bis || stop "healer True BiS (shaman)"
run 6-hv-prebis $H/heal_values.py --tier prebis --jobs 6 || stop "heal values (True Pre-BiS)"
run 6-hv-easy $H/heal_values.py --tier dungeon --record heal-values-easy.json --jobs 6 || stop "heal values (Easy)"
run 6-hv-bis $H/heal_values.py --tier bis --record heal-values-bis-1214.json --jobs 6 || stop "heal values (True BiS)"
run 6-guard2 $W/heal_guard2_1214.py --jobs 6 || stop "guard 2"
if [ ! -f $M/6-remeasure ]; then
  for ct in $(python -c "import json; print(' '.join(f'{c}:{t}' for c, t in json.load(open('$W/heal-guard2-1214.json')).get('remeasure') or []))"); do
    c=${ct%%:*}; t=${ct##*:}
    case $t in prebis) rec=heal-values.json;; dungeon) rec=heal-values-easy.json;; bis) rec=heal-values-bis-1214.json;; esac
    run 6-rm-$c-$t $H/heal_values.py $c --tier $t --record $rec --jobs 6 || stop "heal values again ($c $t)"
  done
  touch $M/6-remeasure
fi
# F. tanks
if [ ! -f $M/7-tanks ]; then
  ( export WOW_FOREVER_PUSHED_DIR=$B/tiers
    for c in warrior druid paladin; do
      run 7-tank-$c $R/tank_gear.py $c --tiers dungeon,prebis,bis --fresh-standard || exit 1
    done ) || stop "the tanks"
  touch $M/7-tanks
fi
( export WOW_FOREVER_TANK_TIERS=dungeon,prebis,bis WOW_FOREVER_TANK_REPORT=tank-report-rp3; run 7-tank-report $W/tank_report_1212.py ) || stop "the tank report"
# G. checks
run 8-guard-pass $L/guard_pass_1124.py --stamp || stop "guard pass"
run 8-record-file $W/record_file_check_1211.py || stop "record against file"
( export WOW_FOREVER_GAINS_TIERS=prebis,bis WOW_FOREVER_GAINS_FILE=remake-gains-rp3.json
  run 8-gains $L/remake_gains_1211.py && run 8-gains-check $L/gains_check_1211.py ) || stop "gains: a main set below its pushed counterpart on both seeds"
run 8-stamp $W/rp3_stamp_1214.py || stop "the measured stamp (refused sets or a failure: rp3-stamp-1214.json)"
for c in paladin warrior; do
  run 8-page-$c $R/page_setting.py $c || stop "page records ($c)"
done
run 8-sig $L/sig_store_1201.py || stop "signature verdicts"
( export WOW_FOREVER_PICK_TABLE_OUT=F:/wow-forever/_reference/data/deep-runs/r1211/e1; run 8-picks $L/d2f_pick_table_1201.py ) || stop "pick table"
python -u $W/picks_compare_1214.py > $W/rp3-8-compare.log 2>&1; say "8-compare rc=$? ($(head -1 $W/rp3-8-compare.log))"
rm -f $M/running
say "LANE DONE: stop 3 (Claude reads the records, the hunter guides' casts, and reports)"
