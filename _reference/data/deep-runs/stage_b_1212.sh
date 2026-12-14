#!/usr/bin/env bash
# Stage B of the combined gear run (2026-12-12, r1211/stage-b-design-1212.md, approved by the Delegator at 11:44): every spec's True BiS list
# on the frozen pin with the sources read again that day (raidsim/raid-sources.json, frozen for the lane: its fingerprint is checked at the
# start and at the end), the confirm step and keep-on-tie on every damage main, the healers' True BiS (heal_gear.py --tiers bis), the
# warrior's and bear's True BiS on tank value against their bases (tank_base_bis_1212.py), the checks, the no-PvP and rank versions with
# --carry, the named check of the 22 pushed True BiS sets with a Horde-only item, the reports. Stops at its end; nothing is pushed.
# Log r1211/stage-b.log, one log per step (sb-<tag>.log), markers r1211/sa/6-*. Resume: run again.
#   bash _reference/data/deep-runs/stage_b_1212.sh      (mem_floor_1211.ps1 and stage_a_watch_1211.ps1 beside it)
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
export WOW_FOREVER_PAGE_PICKS=F:/wow-forever/_reference/data/deep-runs/r1211/page-picks-1211.json
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET WOW_FOREVER_PUSHED_DIR
cd F:/wow-forever || exit 1
. _reference/data/deep-runs/r1211/self_mode_1211.sh   # the game's state sets the lane's own mode before any python starts
R=_reference/data/raidsim; L=_reference/data/deep-runs; W=$L/r1211; M=$W/sa; H=_reference/data/heallab
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/stage-b.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/sb-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
[ -f $M/5g-addendum ] || { say "STOP: the grouped confirm has not ended (sa/5g-addendum missing)"; exit 1; }
mkdir -p $M; touch $M/running
F0=32a73c8b3223
FP=$(python -c "import sys; sys.path.insert(0, '$R'); import maker_fp; print(maker_fp.fingerprint())")
RFP=$(python -c "import sys; sys.path.insert(0, '$R'); import maker_fp; print(maker_fp.raid_fingerprint())")
[ -f $M/6-raidfp ] || echo $RFP > $M/6-raidfp
[ "$(cat $M/6-raidfp)" = "$RFP" ] || stop "raid-sources.json changed while the lane ran ($(cat $M/6-raidfp) -> $RFP): the sources are frozen for B"
grep -q '"read": "2026-12-12"' $R/raid-sources.json || stop "raid-sources.json is not the re-read of 2026-12-12"
say "start, stage B: code $F0 -> $FP, raid sources $RFP, pin $(git -C $HOME/.wow-forever-tools/wowsims-forever rev-parse --short HEAD)"
python -u $W/snapshot_check_1212.py >> $W/sb-snapshot.log 2>&1 || stop "the snapshot misses a pushed set (r1211/snapshot-check-1212.json)"
say "snapshot check passed"
[ -f $W/restamp-1211-stageA.json ] || stop "restamp-1211-stageA.json missing"
run 6-tests $W/group_tests_1212.py || stop "group tests"
run 6-tests-old $W/confirm_tests_1212.py F:/wow-forever/_reference/data/deep-runs/r1211/bt-tmp --no-make || stop "confirm tests"
rm -rf F:/wow-forever/_reference/data/deep-runs/r1211/bt-tmp
if [ ! -f $M/6-restamp ]; then
  run 6-restamp $W/restamp_1211.py $F0 --write || stop "restamp"
  mv $W/restamp-1211.json $W/restamp-1212b.json; cp $W/restamp-1211-stageA.json $W/restamp-1211.json
fi
python -c "import json; a = json.load(open('$W/restamp-1212b.json'))['again']; print(a); raise SystemExit(1 if a else 0)" >> $W/stage-b.log 2>&1 || stop "the restamp leaves lists to make again (restamp-1212b.json)"
run 6-horde-start $W/bis_horde_check_1212.py --start || stop "the named check's start list"
# the damage specs' True BiS mains (Fire first, then mage, paladin and the rest)
run 6-mains-fire $R/make_lists.py mage --spec Fire --only bis --phases lists || stop "True BiS (Fire)"
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run 6-mains-$c $R/make_lists.py $c --only bis --phases lists || stop "True BiS ($c)"
done
# the healers' True BiS (their Easy and True Pre-BiS pass today's guard and stay)
run 6-healers $H/heal_gear.py --fresh --tiers bis || stop "the healers' True BiS"
# the tanks' True BiS against their bases (the paladin's pushed True BiS passes today's guard and stays)
run 6-tank-bases $W/tank_base_bis_1212.py || stop "the tanks' True BiS bases"
if [ ! -f $M/6-tanks ]; then
  ( export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before-tank/tiers \
           WOW_FOREVER_PUSHED_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
    run 6-warrior $R/tank_gear.py warrior --tiers bis || exit 1
    run 6-druid $R/tank_gear.py druid --tiers bis || exit 1 ) || stop "the tanks' True BiS"
  touch $M/6-tanks
fi
( export WOW_FOREVER_TANK_TIERS=bis WOW_FOREVER_TANK_REPORT=tank-report-1212b; run 6-tank-report $W/tank_report_1212.py ) || stop "the tank checks"
# the checks after the mains
run 6-guard-pass $L/guard_pass_1124.py --stamp || stop "guard pass"
run 6-record-file $W/record_file_check_1211.py || stop "record against file (after the mains)"
export WOW_FOREVER_GAINS_TIERS=bis WOW_FOREVER_GAINS_FILE=remake-gains-1212b.json
run 6-gains $L/remake_gains_1211.py || stop "the gains against the pushed counterparts"
run 6-gains-check $L/gains_check_1211.py || stop "gains check: a main set below its pushed counterpart on both seeds"
unset WOW_FOREVER_GAINS_TIERS WOW_FOREVER_GAINS_FILE
# the versions
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run 6-versions-$c $R/make_lists.py $c --only bis --carry --phases nopvp,rank || stop "versions ($c)"
done
run 6-record-file-v $W/record_file_check_1211.py || stop "record against file (after the versions)"
run 6-carried-effects $W/carried_effects_1211.py || stop "the carried sets against the effect trinkets"
run 6-horde-end $W/bis_horde_check_1212.py --end || stop "the named check: a True BiS set holds a Horde-only item"
[ "$(python -c "import sys; sys.path.insert(0, '$R'); import maker_fp; print(maker_fp.raid_fingerprint())")" = "$(cat $M/6-raidfp)" ] || stop "raid-sources.json changed during the lane"
run 6-report $W/stage_b_report_1212.py || stop "the report"
rm -f $M/running
say "stage B done"
