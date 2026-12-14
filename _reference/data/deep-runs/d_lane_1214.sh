#!/usr/bin/env bash
# Stage D (2026-12-14, the Delegator's approval of r1211/stage-d-design-1214.md): launched right after the E-lite push, with the pushed
# commit as its argument. Steps: the freshness gate (all of it: lists-final passes after E-lite), D's snapshot (the first-choice guard),
# the one-slot pass for damage, tanks and healers (d_slots_1214.py: record only, stop 2 held in d1214/stop2.json), item_effects
# (d_effects_1214.py), then the gate again with D's checks on (first, alts; effects comes with the export). Nothing rendered, exported,
# committed or pushed: stop 3 (the item_effects shape with Addons) and stop 4 (before render) are the Delegator's.
# Log r1211/d-lane.log, step logs r1211/d-<tag>.log, markers r1211/sd/. Resume: run again (each step resumes per block).
#   bash _reference/data/deep-runs/d_lane_1214.sh <the pushed E-lite commit>   (mem_floor_1211.ps1 and stage_a_watch_1211.ps1 beside it)
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET WOW_FOREVER_PUSHED_DIR WOW_FOREVER_CARRY WOW_FOREVER_BEFORE_DIR
unset WOW_FOREVER_D_DIR WOW_FOREVER_D_SMOKE
cd F:/wow-forever || exit 1
. _reference/data/deep-runs/r1211/self_mode_1211.sh
D=_reference/data; R=$D/raidsim; L=$D/deep-runs; W=$L/r1211; M=$W/sd
mkdir -p $M
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/d-lane.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/d-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
c=${1:?"the pushed E-lite commit"}
git fetch -q origin || { echo "fetch failed"; exit 1; }
git merge-base --is-ancestor "$c" origin/main || { echo "STOP: $c is not on origin/main"; exit 1; }
[ "$(git rev-parse HEAD)" = "$(git rev-parse "$c")" ] || [ -f $M/d-snap ] || { echo "STOP: HEAD is not $c (D starts from the push)"; exit 1; }
[ -f $M/running ] && { say "STOP: another D lane holds r1211/sd/running"; exit 1; }
touch $M/running
say "start, stage D from $c"
run d-gate0 $R/fresh_gate.py --commit "$c" || stop "the freshness gate before D (d-d-gate0.log)"
run d-snap $W/d_slots_1214.py --snapshot || stop "D's snapshot (d-d-snap.log)"
run d-dps $W/d_slots_1214.py --part dps || stop "the damage blocks (d-d-dps.log): the control, a bench failure or a moved set"
run d-tank $W/d_slots_1214.py --part tank || stop "the tank blocks (d-d-tank.log)"
run d-heal $W/d_slots_1214.py --part heal --jobs 6 || stop "the healer blocks (d-d-heal.log)"
run d-fx $W/d_effects_1214.py || stop "item_effects (d-d-fx.log)"
run d-gate1 $R/fresh_gate.py --skip pushed || stop "the freshness gate with D's checks (d-d-gate1.log)"
say "done: stop 2 held $(python -c "import json,pathlib;p=pathlib.Path('$D/deep-runs/d1214/stop2.json');print(len(json.load(open(p))) if p.exists() else 0)"); next: stop 3 (item_effects shape) and stop 4 (before render)"
rm -f $M/running
