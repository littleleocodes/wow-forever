#!/usr/bin/env bash
# psw_hunter_1210.sh (2026-12-10, stage D, the Delegator's question: does the Hunter's Mark fix move GearCheck's hunter raid values?):
# page_stat_weights.py --all for the hunter on the bench without the mark patch; the record before is in r1209/render-b-before/.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
D=_reference/data
LOG=$D/deep-runs/r1209/psw-hunter.log
if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow.exe; then R=4; P=Idle; else R=0; P=BelowNormal; fi
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$D/deep-runs/throttle.ps1" -ProcId "$WINPID" -Reserve $R -Priority $P >> $LOG 2>&1
python -u $D/raidsim/page_stat_weights.py hunter --all < /dev/null >> $LOG 2>&1
echo "=== $(date +%F_%H:%M) rc=$?" >> $LOG
