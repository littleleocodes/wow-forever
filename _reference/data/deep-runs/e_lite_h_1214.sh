#!/usr/bin/env bash
# E-lite, the hunter after stop 2 (2026-12-14, the Delegator's yes): upstream's turret.apl.siml moved between the pins 14ebe87 and
# 9774cb9 and our converted copy did not (re-converted by siml_upstream_race.py --copy-only before this lane; upstream_fresh_1214.py:
# DIFFERS 0 over all 32 copies). Here: the parity race the re-pin owed (mm-raid, mm-lonewolf-raid: ours and upstream's rotations x
# builds x option sets, full raid, 10,000 fights, seeds 1 and 2), the hunter's stale page records (Lone Wolf's raid rotation moved),
# the list of stale records, the signature verdicts, the hunter's play check, the pick table and picks_compare (1% / entry flag).
# A parity lead for upstream on the Marksmanship pick (0.5% on both seeds) is read by hand after the lane and goes to the Delegator.
# Log r1211/e-lite.log, step logs el-<tag>.log, markers r1211/sa/h-*. Resume: run again.
#   bash _reference/data/deep-runs/e_lite_h_1214.sh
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
say "start, E-lite hunter re-check after stop 2: pin $(git -C $HOME/.wow-forever-tools/wowsims-forever rev-parse --short HEAD)"
run h-fresh $W/upstream_fresh_1214.py || stop "an upstream copy still differs from a fresh conversion"
run h-parity $L/siml_upstream_race.py mm-raid mm-lonewolf-raid || stop "parity race"
run h-page $R/page_setting.py hunter --stale || stop "page records (hunter)"
run h-stale $R/page_setting.py --list-stale || stop "stale page records are left (el-h-stale.log)"
run h-sig $L/sig_store_1201.py || stop "signature verdicts"
run h-play $R/play_check.py hunter --write || stop "play check (hunter)"
export WOW_FOREVER_PICK_TABLE_OUT=F:/wow-forever/_reference/data/deep-runs/r1211/e1
run h-picks $L/d2f_pick_table_1201.py || stop "pick table"
unset WOW_FOREVER_PICK_TABLE_OUT
python -u $W/picks_compare_1214.py > $W/el-h-compare.log 2>&1; rc=$?
say "h-compare rc=$rc ($(head -1 $W/el-h-compare.log))"
say "E-lite hunter re-check done: read parity and the compare"
rm -f $M/running
