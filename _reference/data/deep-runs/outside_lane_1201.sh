#!/usr/bin/env bash
# The outside sites' races (2026-12-01; read-only). Log deep-runs/or-1201.log.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_WEAPON_FAMILY
cd F:/wow-forever || exit 1
L=_reference/data/deep-runs
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $L/or-1201.log 2>&1
echo "=== $(date +%Y-%m-%d_%H:%M) start" >> $L/or-1201.log
python -u $L/outside_race_1201.py < /dev/null >> $L/or-1201.log 2>&1
echo "rc=$?" >> $L/or-1201.log
