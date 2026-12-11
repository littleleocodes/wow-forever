#!/usr/bin/env bash
# GearCheck's files made again after the second leveling gear point (2026-12-10, the Delegator: "the second commit must also carry the nine
# classes' leveling data files made again, with their check vectors computed on the new values (both gear points)").
# Waits for weights_best_1210.sh's "done" line (a STOP there stops this too), then:
#   1. addon_values.py: forever-gear-values.json (its own test, unit, placement, piercing and talent vectors from its own math) and,
#      through rest_cues.py, forever-rest-cues.json
#   2. addon_levels.py <class> --write for all nine classes: forever-gear-leveling-<class>.json, check vectors scored on step 1's values
#   3. levels_diff_1210.py and standard/best moves: r1210/levels-diff-1210.txt
# Nothing here is hand-edited. Log r1210/addon-files.log.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
R=$L/r1210
LOG=$R/addon-files.log
C=_reference/data/characters
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
# CPU mode before each step (2026-12-10 20:35, the Delegator): low power (Idle, mask 3 = RESERVE 10) while Wow.exe runs, else full power
# (BelowNormal, mask 4095); set on this shell, which every python step inherits at spawn.
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
cpu_mode() {
  [ -n "$WINPID" ] || return 0
  if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi "wow.exe"; then r=10; pr=Idle; else r=0; pr=BelowNormal; fi
  powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve $r -Priority $pr >> $LOG 2>&1
}
say "waiting for the second-point run"
while true; do
  grep -qE "^=== [0-9_:-]+ done$" $R/weights-best.log 2>/dev/null && break
  grep -q "STOP" $R/weights-best.log 2>/dev/null && { say "STOP: the second-point run stopped"; exit 1; }
  sleep 120
done
say "second-point run done; addon_values"
cpu_mode
python -u $C/addon_values.py >> $LOG 2>&1 || { say "STOP: addon_values failed"; exit 1; }
for c in druid hunter mage paladin priest rogue shaman warlock warrior; do
  cpu_mode
  python -u $C/addon_levels.py $c --write >> $LOG 2>&1 || { say "STOP: addon_levels $c failed"; exit 1; }
  say "addon_levels $c done"
done
cpu_mode
python -u $R/levels_diff_1210.py > $R/levels-diff-1210.txt 2>> $LOG || { say "STOP: levels_diff failed"; exit 1; }
say "done"
