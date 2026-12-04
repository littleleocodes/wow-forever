#!/usr/bin/env bash
# pvp_balance_1204.sh (2026-12-04, the narrow re-pin; the user's yes on STOP B): the Balance duel-lab re-run (pvp_balance_1204.py),
# the blind-spot check, its improved build and battleground version for Balance only, and the research pages. The PvP player pages
# come after Claude has read the results (render_pvp_pages.py's HOLD). Log deep-runs/pvpbal-1204.log, output pvpbal-out-1204.log.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
L=_reference/data/deep-runs
DL=_reference/data/duellab
M=$L/pb1204
LOG=$L/pvpbal-1204.log
OUTL=$L/pvpbal-out-1204.log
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
run search $L/pvp_balance_1204.py --workers 6 || { say "STOP: search"; exit 1; }
run check $DL/blind_spots.py druid:Balance --fresh --workers 6 || { say "STOP: blind spots"; exit 1; }
run improve $DL/blind_followups.py improve --workers 6 --only druid:Balance || say "WARNING: improve"
run battleground $DL/blind_followups.py battleground --workers 6 --only druid:Balance || say "WARNING: battleground"
run research $DL/render_pvp_research.py || say "WARNING: research pages"
say "pvp balance done: Claude reads the record and lifts the hold"
