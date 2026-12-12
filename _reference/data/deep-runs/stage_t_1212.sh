#!/usr/bin/env bash
# The tank stage (2026-12-12, the Delegator's decision of 03:45): the warrior's and the bear's Easy and True Pre-BiS sets made again with the
# confirm step and keep-on-tie on tank value against their bases (the pushed sets with the Horde-only items swapped for the pages' Alliance
# alternatives, tank_base_1212.py). Runs after the confirm run; stops at its end with the report. Log r1211/stage-t.log, markers r1211/sa/5-*.
#   bash _reference/data/deep-runs/stage_t_1212.sh
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before-tank/tiers
export WOW_FOREVER_PUSHED_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET
cd F:/wow-forever || exit 1
R=_reference/data/raidsim; W=_reference/data/deep-runs/r1211; M=$W/sa
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/stage-t.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/st-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
[ -f $M/4-report ] || { say "STOP: the confirm run has not ended (sa/4-report missing)"; exit 1; }
mkdir -p $M; touch $M/running
say "start, tank stage"
python -u $W/snapshot_check_1212.py >> $W/st-snapshot.log 2>&1 || stop "the snapshot misses a pushed set (r1211/snapshot-check-1212.json)"
say "snapshot check passed"
[ -f $W/tank-gear-before-1212.json ] || cp $R/tank-gear.json $W/tank-gear-before-1212.json
run 5-tests $W/tank_tests_1212.py F:/wow-forever/_reference/data/deep-runs/r1211/tt-tmp --no-smoke || stop "tank tests"
run 5-bases $W/tank_base_1212.py || stop "the bases"
run 5-warrior $R/tank_gear.py warrior --tiers dungeon,prebis || stop "the warrior's sets"
run 5-druid $R/tank_gear.py druid --tiers dungeon,prebis || stop "the bear's sets"
run 5-report $W/tank_report_1212.py || stop "the tank checks"
rm -f $M/running
say "tank stage done"
