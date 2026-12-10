#!/usr/bin/env bash
# render_1209c.sh (2026-12-09, stage D): the hunter render stopped at the raid self-check (page-tiers.json held the hunter tiers from before
# the Hunter's Mark patch was retired). page_tiers.py hunter, then render_1209b.sh again. Full power unless Wow.exe runs (gaming mode).
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
D=_reference/data
LOG=$D/deep-runs/r1209/page-tiers-hunter.log
if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow.exe; then export RESERVE_CPUS=4 PRIORITY=Idle; else export RESERVE_CPUS=0 PRIORITY=BelowNormal; fi
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$D/deep-runs/throttle.ps1" -ProcId "$WINPID" \
  -Reserve "$RESERVE_CPUS" -Priority "$PRIORITY" >> $LOG 2>&1
python -u $D/raidsim/page_tiers.py hunter < /dev/null >> $LOG 2>&1
echo "=== $(date +%F_%H:%M) page_tiers hunter rc=$?" >> $LOG
bash $D/deep-runs/render_1209b.sh
