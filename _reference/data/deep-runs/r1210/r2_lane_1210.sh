#!/usr/bin/env bash
# r2_lane_1210.sh (2026-12-10, the refresh's R2 on pin 14ebe8735; refresh-1210-plan.md, the Delegator's GO with its conditions a-g):
#   A. the checks every re-pin runs (repin-checklist "At the pin move"; spelldata_diff 9d41fb062 -> 14ebe8735);
#   B. the play check of all nine classes (written);
#   C. the page records of all nine classes (page_setting.py: True Pre-BiS sets, full raid, 10,000 fights, seeds 1 and 2), then
#      page_tiers.py right after (4l);
#   D. the preset gate (preset_gate_1210.py) and upstream parity in the worktree F:/wow-forever-gate at d256fefc;
#   E. the warlock entries' research races (run.py warlock --all --write, 3,000 fights), for the demon-keeping picks against the
#      sacrifice builds.
# Writes records only: no build, no page, no render. Each job through gm.sh: full power unless Wow.exe runs at its launch (then gaming
# mode). Markers deep-runs/r1210/mk/, one log a job, the lane log deep-runs/r1210/lane.log. Resume: run again.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
O=$L/r1210
M=$O/mk
R=_reference/data/raidsim
W=F:/wow-forever-gate
mkdir -p $M
say() { echo "=== $(date +%F_%H:%M:%S) $*" >> $O/lane.log; }
job() {   # job <marker> <dir> <python args...>
  local mk=$1 dir=$2; shift 2
  [ -e $M/$mk ] && return 0
  local r=0 p=BelowNormal mode=full
  if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow.exe; then r=4; p=Idle; mode=gaming; fi
  say "start $mk ($mode)"
  bash -c 'W=$(cat /proc/$$/winpid 2>/dev/null); [ -n "$W" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "F:/wow-forever/_reference/data/deep-runs/throttle.ps1" -ProcId "$W" -Reserve "$1" -Priority "$2" 1>&2; cd "$3" || exit 1; shift 3; exec python -u "$@"' _ "$r" "$p" "$dir" "$@" > $O/$mk.log 2>&1; local rc=$?
  say "$mk rc=$rc"
  [ $rc -eq 0 ] && touch $M/$mk
  return $rc
}
say "lane start (HEAD $(git rev-parse --short HEAD), sim $(git -C ~/.wow-forever-tools/wowsims-forever rev-parse --short HEAD))"
# A. checks
job chk-spec F:/wow-forever $R/spec_check.py --all-checkouts || say "WARNING spec_check"
job chk-config F:/wow-forever $R/config_check.py || say "WARNING config_check"
job chk-options F:/wow-forever $R/options_check.py --write || say "WARNING options_check"
job chk-gear F:/wow-forever $R/gear_check.py --quiet || say "WARNING gear_check"
job chk-apl F:/wow-forever $R/apl_validate.py --all-talents --write || say "WARNING apl_validate"
job chk-flags F:/wow-forever $R/flags_bench.py --build --write || say "WARNING flags_bench"
job chk-stats F:/wow-forever $R/stats_bench.py --build || say "WARNING stats_bench"
job chk-value F:/wow-forever $R/sim_value_audit.py --write || say "WARNING sim_value_audit"
job chk-spelldiff F:/wow-forever $R/spelldata_diff.py 9d41fb062cec6ed1998a20ab24d83f02e7c7772e 14ebe873517b589d00a5c90f7911e1a527eb0bae --write || say "WARNING spelldata_diff"
job chk-gap F:/wow-forever _reference/data/client_gap.py --write || say "WARNING client_gap"
job chk-hand F:/wow-forever -c "import sys; sys.path[:0]=['$R']; import apl_opt as A; u=A.hand_priced_unlisted(); print('hand_priced_unlisted:', u); sys.exit(1 if u else 0)" || say "WARNING hand_priced_unlisted not empty"
job chk-guides F:/wow-forever _reference/data/guides.py --check --write || say "WARNING guides check"
say "checks done"
# B. play check
for c in mage hunter rogue priest shaman druid paladin warrior warlock; do
  job play-$c F:/wow-forever $R/play_check.py $c --write || say "WARNING play_check $c"
done
say "play check done"
# C. page records, then page_tiers
for c in druid warrior hunter mage paladin priest rogue shaman warlock; do
  job page-$c F:/wow-forever $R/page_setting.py $c || say "WARNING page_setting $c"
done
job tiers F:/wow-forever $R/page_tiers.py druid hunter mage paladin priest rogue shaman warlock warrior || say "WARNING page_tiers"
say "page records and tiers done"
# D. preset gate and parity
job gate-race F:/wow-forever $L/preset_gate_1210.py --race || say "WARNING gate race"
job gate-report F:/wow-forever $L/preset_gate_1210.py --report || say "WARNING gate report"
mkdir -p $W/$L
cp $L/siml_upstream_race.py $L/warlock_upstream_race.py $L/tank_upstream_race.py $W/$L/
job up-mage $W $R/upstream_race.py mage || say "WARNING parity mage"
job up-druid $W $R/upstream_race.py druid || say "WARNING parity druid"
job siml $W $L/siml_upstream_race.py --fights 10000 || say "WARNING parity siml"
job warlock-shards $W $L/warlock_upstream_race.py --shards 32 --out $R/warlock-upstream-race-shards.json || say "WARNING parity warlock"
for t in druid paladin warrior; do
  job tank-$t $W $L/tank_upstream_race.py $t || say "WARNING parity tank $t"
done
job parity-report F:/wow-forever $L/parity_report_1210.py $W/$R || say "WARNING parity report"
# E. warlock research races
job warlock-all F:/wow-forever $R/run.py warlock --all --write || say "WARNING run.py warlock --all"
say "LANE DONE: Claude reads the records and reports to the Delegator"
