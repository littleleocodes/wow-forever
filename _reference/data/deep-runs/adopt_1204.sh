#!/usr/bin/env bash
# adopt_1204.sh (2026-12-04, the narrow re-pin; the user's yes on STOP B part 2a, relayed by the Delegator: Balance's pick the
# simulator's Moonkin build with Nature's Focus moved, Arcane's raid rotation upstream's arcaneFireFill, Frost's 2 points moved):
# the touched entries' page records on 496baf7f1, the play check, the stored signature verdicts, the pick table, the flip list and the
# page tiers. Log deep-runs/adopt-1204.log, output adopt-out-1204.log, markers ad1204/. Resume: the same command.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
R=_reference/data/raidsim
M=$L/ad1204
LOG=$L/adopt-1204.log
OUTL=$L/adopt-out-1204.log
mkdir -p $M
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $LOG 2>&1
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
run() {
  local mk=$1; shift
  [ -e "$M/$mk" ] && return 0
  echo "##### $(date +%F_%H:%M) $mk: $*" >> $OUTL
  python -u "$@" < /dev/null >> $OUTL 2>&1; local rc=$?
  say "$mk rc=$rc"
  [ $rc -eq 0 ] && touch "$M/$mk"
  return $rc
}
say "start"
run page-druid $R/page_setting.py druid --entry balance-dps || { say "STOP: page druid"; exit 1; }
run page-mage $R/page_setting.py mage --entry arcane-dps frost-raid || { say "STOP: page mage"; exit 1; }
run play-druid $R/play_check.py druid --write || say "WARNING: play check druid"
run play-mage $R/play_check.py mage --write || say "WARNING: play check mage"
run stale $R/page_setting.py --list-stale || say "WARNING: stale page records (read adopt-out-1204.log)"
run sigs $L/sig_store_1201.py || say "WARNING: signature store"
run picks $L/d2f_pick_table_1201.py || { say "STOP: pick table"; exit 1; }
run flips $L/pick_flip_check_1204.py || say "WARNING: flip list failed"
run tiers $R/page_tiers.py || say "WARNING: page tiers"
say "adopt done: Claude reads the pick table, play-check.json, the tiers"
