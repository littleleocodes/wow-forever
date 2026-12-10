#!/usr/bin/env bash
# aw_hunter_1210.sh (2026-12-10, stage D, the Delegator's question 1): GearCheck's hunter raid values (addon_weights.py) on the bench
# without the Hunter's Mark patch; the record before is in r1209/render-b-before/addon-weights.json. Measured, not committed.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
D=_reference/data
LOG=$D/deep-runs/r1209/aw-hunter.log
if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow.exe; then R=4; P=Idle; else R=0; P=BelowNormal; fi
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$D/deep-runs/throttle.ps1" -ProcId "$WINPID" -Reserve $R -Priority $P >> $LOG 2>&1
python -u $D/raidsim/addon_weights.py hunter < /dev/null >> $LOG 2>&1
echo "=== $(date +%F_%H:%M) rc=$?" >> $LOG
