#!/usr/bin/env bash
# The grouped confirm (2026-12-12, the Delegator's decisions of 10:55, 10:58 and 11:18): the confirm step races a same-enchant group as one
# change and joint-checks the refused changes (gear_tiers.confirm_enchants). The group screen refused 16 lists' groups: their records take
# the screen's rows (group_records_1212.py) and every list is re-stamped under the new fingerprint; Holy/Retribution True Pre-BiS, whose
# Focus pair cleared, is made again by the new code, twice (the second make must give the same file bytes), then the checks, its no-PvP
# and rank versions with --carry, the carried sets' check and the addendum. The carried sets' spot test is not run again: its pool and its
# five sets hold no Holy/Retribution list. Log r1211/stage-g.log, markers r1211/sa/5g-*. Resume: run again. Nothing is pushed.
#   bash _reference/data/deep-runs/stage_g_1212.sh
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
export WOW_FOREVER_PAGE_PICKS=F:/wow-forever/_reference/data/deep-runs/r1211/page-picks-1211.json
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET
cd F:/wow-forever || exit 1
R=_reference/data/raidsim; L=_reference/data/deep-runs; W=$L/r1211; M=$W/sa
SPEC="Hybrid Holy/Retribution"; SET=$R/gear_sets/forever/tiers/paladin-hybrid-holy-retribution-prebis.gear.json
F0=5b4a642763fd
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/stage-g.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/sg-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
mkdir -p $M; touch $M/running
FP=$(python -c "import sys; sys.path.insert(0, '$R'); import maker_fp; print(maker_fp.fingerprint())")
say "start, grouped confirm: $F0 -> $FP"
python -u $W/snapshot_check_1212.py >> $W/sg-snapshot.log 2>&1 || stop "the snapshot misses a pushed set (r1211/snapshot-check-1212.json)"
say "snapshot check passed"
for x in remake-gains-1211 carried-effects-1211 confirm-report-1212; do [ -f $W/$x-stageC.json ] || cp $W/$x.json $W/$x-stageC.json; done
[ -f $W/restamp-1211-stageA.json ] || cp $W/restamp-1211.json $W/restamp-1211-stageA.json
run 5g-tests $W/group_tests_1212.py || stop "group tests"
run 5g-tests-old $W/confirm_tests_1212.py F:/wow-forever/_reference/data/deep-runs/r1211/gt-tmp --no-make || stop "confirm tests"
rm -rf F:/wow-forever/_reference/data/deep-runs/r1211/gt-tmp
run 5g-records $W/group_records_1212.py --write || stop "the screen rows in the 16 records"
if [ ! -f $M/5g-restamp ]; then
  run 5g-restamp $W/restamp_1211.py $F0 --write || stop "restamp"
  mv $W/restamp-1211.json $W/restamp-1212g.json; cp $W/restamp-1211-stageA.json $W/restamp-1211.json
fi
python -c "import json; a = json.load(open('$W/restamp-1212g.json'))['again']; print(a); raise SystemExit(1 if a else 0)" >> $W/stage-g.log 2>&1 || stop "the restamp leaves lists to make again (restamp-1212g.json)"
unstamp() { python - <<EOF
import sys; sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
st = M.load_state(); k = "paladin|$SPEC|true@prebis"; st[k]["fp"] = None; M.save_state(st); print("unstamped", k)
EOF
}
if [ ! -f $M/5g-make1 ]; then unstamp >> $W/stage-g.log || stop "unstamp 1"; fi
run 5g-make1 $R/make_lists.py paladin --spec "$SPEC" --only prebis --phases lists || stop "Holy/Retribution True Pre-BiS (make 1)"
[ -f $W/holyret-make1-1212.gear.json ] || cp $SET $W/holyret-make1-1212.gear.json
if [ ! -f $M/5g-make2 ]; then unstamp >> $W/stage-g.log || stop "unstamp 2"; fi
run 5g-make2 $R/make_lists.py paladin --spec "$SPEC" --only prebis --phases lists || stop "Holy/Retribution True Pre-BiS (make 2)"
cmp $SET $W/holyret-make1-1212.gear.json || stop "the second make gives other bytes"
say "same bytes on a second make"
run 5g-guard-pass $L/guard_pass_1124.py --stamp || stop "guard pass"
run 5g-record-file $W/record_file_check_1211.py || stop "record against file (after the main)"
run 5g-gains $L/remake_gains_1211.py "paladin|$SPEC|prebis" || stop "the gains against the pushed counterpart"
run 5g-gains-check $L/gains_check_1211.py || stop "gains check: a main set below its pushed counterpart on both seeds"
run 5g-versions $R/make_lists.py paladin --spec "$SPEC" --only prebis --carry --phases nopvp,rank || stop "versions"
run 5g-record-file-v $W/record_file_check_1211.py || stop "record against file (after the versions)"
run 5g-carried-effects $W/carried_effects_1211.py || stop "the carried sets against the effect trinkets"
run 5g-addendum $W/group_addendum_1212.py || stop "the addendum"
rm -f $M/running
say "grouped confirm done"
