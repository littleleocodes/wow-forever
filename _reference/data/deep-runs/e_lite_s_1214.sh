#!/usr/bin/env bash
# E-lite, the stale re-race before B1 (2026-12-14, the Delegator's yes after the hunter re-check): page_setting's stale test now also
# reads the simulator commit and the raid rotation's content (raidsim/page_stale_tests.py), and lists 13 records: 10 still on the old
# pin 14ebe87, Lone Wolf's on the old turret file, and two expected false positives (hunter melee-dps, survival-pet-raid: files
# rewritten byte-identical). Steps: the 8 classes' stale entries raced, the stale list must be empty (fatal), the signature verdicts, the
# play check of the 8 classes, the pick table, picks_compare (against origin/main's own table) and the before/after of the 13 records
# (stale_compare_1214.py). A flagged row (picks_compare: a pick, an entry or 1%; stale_compare: 1%, or 0.1% for the two false positives)
# stops for the Delegator. Log r1211/e-lite.log, step logs el-<tag>.log, markers r1211/sa/s-*. Resume: run again.
#   bash _reference/data/deep-runs/e_lite_s_1214.sh
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET WOW_FOREVER_PUSHED_DIR WOW_FOREVER_CARRY WOW_FOREVER_BEFORE_DIR
cd F:/wow-forever || exit 1
. _reference/data/deep-runs/r1211/self_mode_1211.sh
R=_reference/data/raidsim; L=_reference/data/deep-runs; W=$L/r1211; M=$W/sa
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/e-lite.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/el-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
[ -f $M/running ] && { say "STOP: another lane holds r1211/sa/running"; exit 1; }
touch $M/running
say "start, E-lite stale re-race (13 records): pin $(git -C $HOME/.wow-forever-tools/wowsims-forever rev-parse --short HEAD)"
run s-tests $R/page_stale_tests.py || stop "the stale test's own tests"
for c in druid hunter mage paladin priest rogue warlock warrior; do
  run s-page-$c $R/page_setting.py $c --stale || stop "page records ($c)"
done
run s-stale $R/page_setting.py --list-stale || stop "stale page records are left (el-s-stale.log)"
run s-sig $L/sig_store_1201.py || stop "signature verdicts"
run s-play $R/play_check.py druid hunter mage paladin priest rogue warlock warrior --write || stop "play check (stop 2)"
export WOW_FOREVER_PICK_TABLE_OUT=F:/wow-forever/_reference/data/deep-runs/r1211/e1
run s-picks $L/d2f_pick_table_1201.py || stop "pick table"
unset WOW_FOREVER_PICK_TABLE_OUT
python -u $W/stale_compare_1214.py > $W/el-s-before-after.log 2>&1; rc1=$?
say "s-before-after rc=$rc1 ($(head -1 $W/el-s-before-after.log))"
python -u $W/picks_compare_1214.py > $W/el-s-compare.log 2>&1; rc2=$?
say "s-compare rc=$rc2 ($(head -1 $W/el-s-compare.log))"
[ $rc1 -eq 0 ] && [ $rc2 -eq 0 ] || stop "a flagged row (el-s-before-after.log, el-s-compare.log): to the Delegator"
say "E-lite stale re-race done: B1 may start"
rm -f $M/running
