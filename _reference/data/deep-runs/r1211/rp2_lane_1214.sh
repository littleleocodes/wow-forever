#!/usr/bin/env bash
# rp2_lane_1214.sh (2026-12-14, re-pin step 2 on 3e9640d89; repin-plan-1214.md, the Delegator: "Switch now to 3e9640d89 ... Then step 2
# (parity, preset gate, play check, signature audits) and stop 2 to me"). After the switch commit 761e9637 (rp_switch_1214.sh ran the
# re-pin checks already: spec, options, gear, apl_validate, flags, sim values, client gap). On the r2_lane_1210.sh pattern:
#   A. the checks left: config_check, stats_bench, spelldata_diff 9774cb963 -> 3e9640d89, hand_priced_unlisted, guides --check;
#   B. the play check of all nine classes (written);
#   C. the page records of all nine classes (page_setting.py: True Pre-BiS sets, full raid, 10,000 fights, seeds 1 and 2); page_tiers
#      waits for step 4 (the step-3 remakes move the sets);
#   D. the signature verdicts stored again (sig_store_1201.py), on C's records;
#   E. the preset gate (preset_gate_1214.py, against the pushed pick table of fe5996ea) and upstream parity in a fresh worktree at HEAD
#      (F:/wow-forever-gate-1214; upstream_race mage and druid, siml_upstream_race with Arms' new preset and rotation, the hunter and the
#      paladin, warlock_upstream_race --shards 32, the three tanks), then parity_report_1214.py.
# Writes records only: no set, no build, no page. Markers r1211/rp2mk/, one log a job (r1211/rp2-<job>.log), lane log r1211/rp2-lane.log.
# Each job at full power unless Wow.exe runs at its start (then Idle, 4 CPUs kept free). Resume: run again.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
O=$L/r1211
M=$O/rp2mk
R=_reference/data/raidsim
W=F:/wow-forever-gate-1214
mkdir -p $M
say() { echo "=== $(date +%F_%H:%M:%S) $*" >> $O/rp2-lane.log; }
job() {   # job <marker> <dir> <python args...>
  local mk=$1 dir=$2; shift 2
  [ -e $M/$mk ] && return 0
  local r=0 p=BelowNormal mode=full
  if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow.exe; then r=4; p=Idle; mode=gaming; fi
  say "start $mk ($mode)"
  bash -c 'W=$(cat /proc/$$/winpid 2>/dev/null); [ -n "$W" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "F:/wow-forever/_reference/data/deep-runs/throttle.ps1" -ProcId "$W" -Reserve "$1" -Priority "$2" 1>&2; cd "$3" || exit 1; shift 3; exec python -u "$@"' _ "$r" "$p" "$dir" "$@" < /dev/null > $O/rp2-$mk.log 2>&1; local rc=$?
  say "$mk rc=$rc"
  [ $rc -eq 0 ] && touch $M/$mk
  return $rc
}
say "lane start (HEAD $(git rev-parse --short HEAD), sim $(git -C ~/.wow-forever-tools/wowsims-forever rev-parse --short HEAD))"
# A. checks
job chk-config F:/wow-forever $R/config_check.py || say "WARNING config_check"
job chk-stats F:/wow-forever $R/stats_bench.py --build || say "WARNING stats_bench"
job chk-spelldiff F:/wow-forever $R/spelldata_diff.py 9774cb96397cddfccfc6b421bbf4c022c0110050 3e9640d89ed44931b70a16ec22a73e01122b3093 --write || say "WARNING spelldata_diff"
job chk-hand F:/wow-forever -c "import sys; sys.path[:0]=['$R']; import apl_opt as A; u=A.hand_priced_unlisted(); print('hand_priced_unlisted:', u); sys.exit(1 if u else 0)" || say "WARNING hand_priced_unlisted not empty"
job chk-guides F:/wow-forever _reference/data/guides.py --check --write || say "WARNING guides check"
say "checks done"
# B. play check
for c in mage hunter rogue priest shaman druid paladin warrior warlock; do
  job play-$c F:/wow-forever $R/play_check.py $c --write || say "WARNING play_check $c"
done
say "play check done"
# C. page records
for c in druid warrior hunter mage paladin priest rogue shaman warlock; do
  job page-$c F:/wow-forever $R/page_setting.py $c || say "WARNING page_setting $c"
done
say "page records done"
# D. signature verdicts
job sig F:/wow-forever $L/sig_store_1201.py || say "WARNING signature verdicts"
# E. preset gate and parity
job gate-race F:/wow-forever $L/preset_gate_1214.py --race || say "WARNING gate race"
job gate-report F:/wow-forever $L/preset_gate_1214.py --report || say "WARNING gate report"
if [ ! -d $W ]; then
  git worktree add --detach $W HEAD >> $O/rp2-lane.log 2>&1 || { say "ERROR: worktree"; exit 1; }
fi
mkdir -p $W/$L
cp $L/siml_upstream_race.py $L/warlock_upstream_race.py $L/tank_upstream_race.py $W/$L/
job up-mage $W $R/upstream_race.py mage || say "WARNING parity mage"
job up-druid $W $R/upstream_race.py druid || say "WARNING parity druid"
job siml $W $L/siml_upstream_race.py --fights 10000 || say "WARNING parity siml"
job warlock-shards $W $L/warlock_upstream_race.py --shards 32 --out $R/warlock-upstream-race-shards.json || say "WARNING parity warlock"
for t in druid paladin warrior; do
  job tank-$t $W $L/tank_upstream_race.py $t || say "WARNING parity tank $t"
done
job parity-report F:/wow-forever $L/parity_report_1214.py $W/$R || say "WARNING parity report"
say "LANE DONE: Claude reads the records and reports stop 2 to the Delegator"
