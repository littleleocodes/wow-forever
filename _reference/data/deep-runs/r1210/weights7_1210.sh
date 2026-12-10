#!/usr/bin/env bash
# The other seven classes' leveling stat weights (2026-12-10, the Delegator: "run them now, after the push and the Fire comparison, at full
# power while the game is closed ... Same method as hunter and warlock today. Store the lab date and the table knobs in each point").
# stat_weights_all.py redoes every pick whose file lacks the current lab fingerprint (27 of 36; hunter and warlock stamped by
# stamp_lab_1210.py), then gearcheck_moves reports what moved. Resume: the same command (done picks are skipped by their stamp).
# Log r1210/weights7.log; full power (BelowNormal, all CPUs) unless RESERVE_CPUS/PRIORITY say otherwise.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
R=$L/r1210
LOG=$R/weights7.log
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $LOG 2>&1
echo "=== $(date +%F_%H:%M) start" >> $LOG
python -u _reference/data/characters/stat_weights_all.py druid mage paladin priest rogue shaman warrior --jobs 12 >> $LOG 2>&1
rc=$?
echo "=== $(date +%F_%H:%M) stat_weights_all rc=$rc" >> $LOG
[ $rc -eq 0 ] || { echo "=== STOP: stat_weights_all failed" >> $LOG; exit 1; }
echo "=== $(date +%F_%H:%M) done" >> $LOG
