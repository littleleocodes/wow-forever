#!/usr/bin/env bash
# E-lite, part B2 (2026-12-14, the Delegator's yes): after B1's gear fixes, the page records of the classes whose sets B1 made again
# (the tanks: warrior, paladin, druid; the healers: druid, shaman) are raced again where stale, the list of stale records must be
# empty for every class, the signature verdicts stored again, the play check of those classes, the pick table and its comparison with the
# pushed pages. Ends at stop 4 (with B1's gear part): nothing rendered, committed or pushed. Log r1211/e-lite.log, step logs
# el-<tag>.log, markers r1211/sa/9-*. Resume: run again.
#   bash _reference/data/deep-runs/e_lite_b2_1214.sh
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
# (2026-12-14, the Delegator) B2 needs B1's gear steps, not its lists-final, which waits for the 17 Wowhead reads (the NOTE in the log)
for t in 8-faction 8-versions 8-feedback 8-tank-warrior 8-tank-druid 8-tank-paladin 8-heal-druid 8-heal-shaman 8-heal-kot 8-th-guard 8-heal-stamp; do
  [ -f $M/$t ] || { say "STOP: B1's step $t has not passed"; exit 1; }
done
[ -f $M/running ] && { say "STOP: another lane holds r1211/sa/running"; exit 1; }
touch $M/running
say "start, E-lite part B2 (page records after B1)"
for c in warrior paladin druid shaman priest; do
  run 9-page-$c $R/page_setting.py $c --stale || stop "page records ($c)"
done
run 9-stale $R/page_setting.py --list-stale || stop "stale page records are left (el-9-stale.log)"
run 9-sig $L/sig_store_1201.py || stop "signature verdicts"
run 9-play $R/play_check.py warrior paladin druid shaman priest --write || stop "play check (stop 2)"
export WOW_FOREVER_PICK_TABLE_OUT=F:/wow-forever/_reference/data/deep-runs/r1211/e1
run 9-picks $L/d2f_pick_table_1201.py || stop "pick table"
unset WOW_FOREVER_PICK_TABLE_OUT
python -u $W/picks_compare_1214.py > $W/el-9-compare.log 2>&1; rc=$?
say "9-compare rc=$rc ($(head -1 $W/el-9-compare.log))"
[ $rc -eq 0 ] && touch $M/9-compare || stop "picks_compare flags rows (el-9-compare.log): to the Delegator with their causes, no consumables"
# (2026-12-14, the Delegator: B2 and the consumables re-measure run before the 17 Wowhead reads) the 16 pages whose set changed
run 9-cons $W/cons_elite_1214.py || stop "consumables re-measure (el-9-cons.log, r1211/cons-elite-1214.log)"
say "E-lite part B2 done: stop 4 (consumables in r1211/cons-elite-compare-1214.md; lists-final waits for the Wowhead reads)"
rm -f $M/running
