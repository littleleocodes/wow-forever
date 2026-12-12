#!/usr/bin/env bash
# The confirm run (2026-12-12, the Delegator's decisions of 03:13, 03:14 and 03:16, option (i)): every main list whose set differs from its
# pushed counterpart made again with the enchant confirm step and the keep-on-tie rule (the others re-stamped, restamp_1211.py --differ),
# the checks, then the no-PvP and rank versions with --carry, the carried sets' checks and the report. Log r1211/stage-c.log, markers
# r1211/sa/4-*. Resume: run again. Nothing is pushed; pages are untouched.
#   bash _reference/data/deep-runs/stage_c_1212.sh
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
export WOW_FOREVER_PAGE_PICKS=F:/wow-forever/_reference/data/deep-runs/r1211/page-picks-1211.json
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET
cd F:/wow-forever || exit 1
R=_reference/data/raidsim; L=_reference/data/deep-runs; W=$L/r1211; M=$W/sa
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/stage-c.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/sc-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
mkdir -p $M; touch $M/running
FP=$(python -c "import sys; sys.path.insert(0, '$R'); import maker_fp; print(maker_fp.fingerprint())")
say "start, confirm step and keep-on-tie: $FP"
[ -f $W/remake-gains-1211-stageA.json ] || cp $W/remake-gains-1211.json $W/remake-gains-1211-stageA.json
for x in carried-effects-1211 carry-spot-1211; do [ -f $W/$x-stageA.json ] || cp $W/$x.json $W/$x-stageA.json; done
run 4-tests $W/confirm_tests_1212.py F:/wow-forever/_reference/data/deep-runs/r1211/ct-tmp --no-make || stop "confirm tests"
run 4-restamp $W/restamp_1211.py 6b2899eac663 --differ --write || stop "restamp --differ"
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run 4-mains-$c $R/make_lists.py $c --only prebis --phases lists || stop "lists ($c)"
done
run 4-variant-daggers $R/make_lists.py rogue --variant rogue:daggers --phases lists --fresh || stop "variant rogue:daggers"
run 4-guard-pass $L/guard_pass_1124.py --stamp || stop "guard pass"
run 4-record-file $W/record_file_check_1211.py || stop "record against file (after the mains)"
run 4-gains $L/remake_gains_1211.py || stop "the gains against the pushed counterparts"
run 4-gains-check $L/gains_check_1211.py || stop "gains check: a main set below its pushed counterpart on both seeds"
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run 4-versions-$c $R/make_lists.py $c --only prebis --carry --phases nopvp,rank || stop "versions ($c)"
done
run 4-record-file-v $W/record_file_check_1211.py || stop "record against file (after the versions)"
run 4-carried-effects $W/carried_effects_1211.py || stop "the carried sets against the effect trinkets"
run 4-spot $W/carry_spot_1211.py || stop "the carried sets' spot test"
run 4-report $W/confirm_report_1212.py || stop "the report"
rm -f $M/running
say "confirm run done"
