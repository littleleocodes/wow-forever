#!/usr/bin/env bash
# page_runs_1204.sh (2026-12-04, the narrow re-pin's step 3): every class's page records on the new pin 496baf7f1 (page_setting.py:
# every damage entry and the tanks, each pick in its True Pre-BiS set, full raid, 10,000 fights, seeds 1 and 2). The leveling lane
# (fl_repin_1204.sh) runs beside it. Log deep-runs/page-runs-1204.log; markers deep-runs/pr1204/. Resume: the same command.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
M=$L/pr1204
LOG=$L/page-runs-1204.log
mkdir -p $M
for c in druid warrior hunter mage paladin priest rogue shaman warlock; do
  [ -e $M/page-$c ] && continue
  echo "##### $(date +%F_%H:%M) page_setting $c" >> $LOG
  python -u _reference/data/raidsim/page_setting.py $c >> $LOG 2>&1; rc=$?
  echo "=== $(date +%F_%H:%M) page-$c rc=$rc" >> $LOG
  [ $rc -eq 0 ] && touch $M/page-$c
done
echo "=== $(date +%F_%H:%M) page runs done" >> $LOG
