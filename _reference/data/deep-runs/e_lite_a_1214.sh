#!/usr/bin/env bash
# E-lite, part A (2026-12-14, r1211/e-lite-design-1214.md, approved by the Delegator 02:4x with fixes): stage A's and B's sets into the
# page records. Every class's stale page entries (page_setting.py --stale; the dagger entry was raced by hand at 02:4x after the gate
# fix), the list of stale records must be empty, the signature verdicts stored again (sig_store_1201.py), the play check of every class,
# the pick table from today's records (r1211/e1/) and its comparison with the pushed pages (picks_compare_1214.py). Ends at stop 1:
# nothing is rendered, nothing pushed. Log r1211/e-lite.log, one log per step (el-<tag>.log), markers r1211/sa/7-*. Resume: run again.
#   bash _reference/data/deep-runs/e_lite_a_1214.sh      (mem_floor_1211.ps1 and stage_a_watch_1211.ps1 beside it)
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET WOW_FOREVER_PUSHED_DIR WOW_FOREVER_CARRY
cd F:/wow-forever || exit 1
. _reference/data/deep-runs/r1211/self_mode_1211.sh
R=_reference/data/raidsim; L=_reference/data/deep-runs; W=$L/r1211; M=$W/sa
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/e-lite.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/el-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
mkdir -p $M $W/e1; touch $M/running
say "start, E-lite part A: HEAD $(git rev-parse --short HEAD), pin $(git -C $HOME/.wow-forever-tools/wowsims-forever rev-parse --short HEAD)"
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run 7-page-$c $R/page_setting.py $c --stale || stop "page records ($c)"
done
run 7-stale $R/page_setting.py --list-stale || stop "stale page records are left (el-7-stale.log)"
run 7-sig $L/sig_store_1201.py || stop "signature verdicts"
run 7-play $R/play_check.py --write || stop "play check (stop 2)"
export WOW_FOREVER_PICK_TABLE_OUT=F:/wow-forever/_reference/data/deep-runs/r1211/e1
run 7-picks $L/d2f_pick_table_1201.py || stop "pick table"
unset WOW_FOREVER_PICK_TABLE_OUT
python -u $W/picks_compare_1214.py > $W/el-7-compare.log 2>&1; rc=$?
say "7-compare rc=$rc ($(head -1 $W/el-7-compare.log))"
[ $rc -eq 0 ] && touch $M/7-compare
say "E-lite part A done: stop 1"
rm -f $M/running
