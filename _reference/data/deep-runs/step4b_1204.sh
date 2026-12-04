#!/usr/bin/env bash
# step4b_1204.sh (2026-12-04, the narrow re-pin; the Delegator's answers on STOP B part 1): after step4_1204.sh's last check,
# (1) the exact filler pass on the simulator's Moonkin build (moonkin_fillers_1204.py, read-only), (2) Arcane's raid rotation re-tuned by
# apl_opt in a scratch worktree (F:/wow-forever-s4b, detached at HEAD; nothing in the main tree or specs.json is written), (3) the page-
# setting races (step4b_races_1204.py). Nothing is adopted. Log deep-runs/step4b-1204.log, output step4b-out-1204.log, markers s4b-1204/.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
M=$L/s4b-1204
LOG=$L/step4b-1204.log
OUT=$L/step4b-out-1204.log
WT=F:/wow-forever-s4b
mkdir -p $M
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $LOG 2>&1
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
say "waiting for step 4"
until grep -q "step 4 done" $L/step4-1204.log 2>/dev/null; do sleep 60; done
say "start"
if [ ! -e $M/moonkin ]; then
  python -u $L/moonkin_fillers_1204.py < /dev/null >> $OUT 2>&1 && touch $M/moonkin; say "moonkin filler pass rc=$?"
fi
if [ ! -e $M/arcane ]; then
  [ -d $WT ] || git worktree add --detach $WT HEAD >> $OUT 2>&1
  (cd $WT && python -u _reference/data/raidsim/apl_opt.py mage --spec arcane-dps --setting raid --write < /dev/null) >> $OUT 2>&1 && touch $M/arcane
  say "arcane apl_opt in the worktree rc=$?"
fi
if [ ! -e $M/races ]; then
  python -u $L/step4b_races_1204.py < /dev/null >> $OUT 2>&1 && touch $M/races; say "races rc=$?"
fi
say "step 4b done: Claude reads step4b-races-1204.json"
