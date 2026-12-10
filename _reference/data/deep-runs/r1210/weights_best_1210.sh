#!/usr/bin/env bash
# The second leveling gear point (2026-12-10, the Delegator: "(a). Queue the second leveling gear point straight after the seven-class run:
# forever_base.py, then stat_weights_all.py --base best for all nine classes, full power while the game is closed, gaming mode if Wow.exe
# appears, no budget cut"). Waits for weights7_1210.sh's "done" line (a STOP there stops this too), then:
#   1. forever_base.py for all nine classes (it reads the standard leveling weights just made) -> weights/forever-base.json
#   2. base_diff_1210.py: forever-base.json against the 2026-11-23 file -> r1210/forever-base-diff-1210.txt (a finding, not a stop)
#   3. stat_weights_all.py --base best, all nine (every best file is unstamped, so every one is measured)
# Resume: the same command (markers in r1210/mb/). Log r1210/weights-best.log.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
R=$L/r1210
M=$R/mb
LOG=$R/weights-best.log
mkdir -p $M
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $LOG 2>&1
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
say "waiting for the seven-class run"
while true; do
  grep -q "^=== .* done$" $R/weights7.log 2>/dev/null && break
  grep -q "STOP" $R/weights7.log 2>/dev/null && { say "STOP: the seven-class run stopped"; exit 1; }
  sleep 120
done
say "seven-class run done; starting"
powershell -NoProfile -ExecutionPolicy Bypass -File "$R/game_watch_1210.ps1" -Match "data/characters/" -Log "$R/game-watch-1210.log" &
if [ ! -e $M/base ]; then
  [ -e $M/forever-base.before.json ] || cp _reference/data/characters/weights/forever-base.json $M/forever-base.before.json
  python -u _reference/data/characters/forever_base.py --jobs 12 >> $LOG 2>&1 || { say "STOP: forever_base failed"; exit 1; }
  touch $M/base; say "forever_base done"
fi
if [ ! -e $M/diff ]; then
  python -u $R/base_diff_1210.py > $R/forever-base-diff-1210.txt 2>> $LOG || { say "STOP: base_diff failed"; exit 1; }
  touch $M/diff; say "forever-base diff written"
fi
python -u _reference/data/characters/stat_weights_all.py --base best --jobs 12 >> $LOG 2>&1 || { say "STOP: stat_weights_all --base best failed"; exit 1; }
say "done"
