#!/usr/bin/env bash
# raid_1208.sh (2026-12-08, the December re-pin's stage C, raid half; _reference/repin-1207-plan.md section 3, the Delegator's design).
# Waits for play_check_1208.sh to finish, then:
#   1. the page records of every class on the new pin 9d41fb062 (page_setting.py: each pick in its True Pre-BiS set, full raid, 10,000
#      fights, seeds 1 and 2; tanks by tank value);
#   2. the preset gate (preset_gate_1208.py --race, --report: deep-runs/preset-gate-1208.md);
#   3. upstream parity in a worktree at HEAD (F:/wow-forever-gate), so the main tree's parity records are never touched: upstream_race.py
#      mage and druid, siml_upstream_race.py, warlock_upstream_race.py --shards 32, the three tank races; parity_report_1208.py;
#   4. the warlocks' page records with upstream's demon rule (WOW_FOREVER_DEMON_SWING_CUT=1) in the same worktree, for the Delegator's
#      both-ways numbers (Affliction and Demonology).
# Writes no build and no page. Gaming mode by default (Idle, mask 255) while the game is open. One log per job
# (deep-runs/r1208-<job>.log), the lane log deep-runs/raid-1208.log, markers deep-runs/r1208/. Resume: run again.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
M=$L/r1208
LOG=$L/raid-1208.log
W=F:/wow-forever-gate
mkdir -p $M
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-4}" -Priority "${PRIORITY:-Idle}" >> $LOG 2>&1
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
run() {   # run <marker> <dir> <python args...>
  local mk=$1 dir=$2; shift 2
  [ -e $M/$mk ] && return 0
  say "start $mk"
  ( cd "$dir" && python -u "$@" ) > $L/r1208-$mk.log 2>&1; local rc=$?
  say "$mk rc=$rc"
  [ $rc -eq 0 ] && touch $M/$mk
  return $rc
}
say "lane start (HEAD $(git rev-parse --short HEAD)); waiting for the play check"
until grep -q DONE $L/repin-1207/play-progress-1208.log 2>/dev/null; do sleep 60; done
say "play check done"
# 1. page records
for c in druid warrior hunter mage paladin priest rogue shaman warlock; do
  run page-$c F:/wow-forever _reference/data/raidsim/page_setting.py $c || say "WARNING: page_setting $c failed"
done
# 2. preset gate
run gate-race F:/wow-forever $L/preset_gate_1208.py --race || say "WARNING: gate race failed"
run gate-report F:/wow-forever $L/preset_gate_1208.py --report || say "WARNING: gate report failed"
# 3. parity
if [ ! -d $W ]; then
  git worktree add --detach $W HEAD >> $LOG 2>&1 || { say "ERROR: worktree"; exit 1; }
fi
mkdir -p $W/$L
cp $L/siml_upstream_race.py $L/warlock_upstream_race.py $L/tank_upstream_race.py $W/$L/
run up-mage $W _reference/data/raidsim/upstream_race.py mage || say "WARNING: parity mage failed"
run up-druid $W _reference/data/raidsim/upstream_race.py druid || say "WARNING: parity druid failed"
run siml $W $L/siml_upstream_race.py --fights 10000 || say "WARNING: parity siml failed"
run warlock-shards $W $L/warlock_upstream_race.py --shards 32 --out _reference/data/raidsim/warlock-upstream-race-shards.json || say "WARNING: parity warlock failed"
for t in druid paladin warrior; do
  run tank-$t $W $L/tank_upstream_race.py $t || say "WARNING: parity tank $t failed"
done
run parity-report F:/wow-forever $L/parity_report_1208.py $W/_reference/data/raidsim || say "WARNING: parity report failed"
# 4. warlocks with upstream's demon rule
export WOW_FOREVER_DEMON_SWING_CUT=1
run page-warlock-cut $W _reference/data/raidsim/page_setting.py warlock || say "WARNING: page_setting warlock (demon cut) failed"
unset WOW_FOREVER_DEMON_SWING_CUT
say "lane done: Claude reads the page records, preset-gate-1208.md, parity-1208.md and the warlocks both ways, and reports to the Delegator"
