#!/usr/bin/env bash
# Stage A under the two rules of 2026-12-11 (the user: "Alliance only"; the Delegator: no use of 30 minutes or more): the mains that held
# such an item made again (the others re-stamped, restamp_1211.py), the checks, then the no-PvP and rank versions, the carried sets
# against every effect trinket and the spot test. Log r1211/stage-a.log, markers r1211/sa/3-*. Resume: run again.
#   bash _reference/data/deep-runs/stage_a3_1211.sh
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
export WOW_FOREVER_PAGE_PICKS=F:/wow-forever/_reference/data/deep-runs/r1211/page-picks-1211.json
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET
cd F:/wow-forever || exit 1
R=_reference/data/raidsim; L=_reference/data/deep-runs; W=$L/r1211; M=$W/sa
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/stage-a.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/sa-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
touch $M/running
say "start, Alliance only: $(python -c "import sys; sys.path.insert(0, '$R'); import maker_fp; print(maker_fp.fingerprint())")"
run 3-rule-tests $R/list_rule_tests.py || stop "list_rule_tests"
run 3-mains-fire $R/make_lists.py mage --spec Fire --only prebis --phases lists || stop "lists (Fire)"
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run 3-mains-$c $R/make_lists.py $c --only prebis --phases lists || stop "lists ($c)"
done
run 3-variant-daggers $R/make_lists.py rogue --variant rogue:daggers --phases lists --fresh || stop "variant rogue:daggers"
run 3-guard-pass $L/guard_pass_1124.py --stamp || stop "guard pass"
run 3-record-file $W/record_file_check_1211.py || stop "record against file (after the mains)"
run 3-gains $L/remake_gains_1211.py || stop "the gains against the pushed sets"
run 3-gains-check $L/gains_check_1211.py || stop "gains check: a main set below its pushed set on both seeds"
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run 3-versions-$c $R/make_lists.py $c --only prebis --carry --phases nopvp,rank || stop "versions ($c)"
done
run 3-record-file-v $W/record_file_check_1211.py || stop "record against file (after the versions)"
run 3-carried-effects $W/carried_effects_1211.py || stop "the carried sets against the effect trinkets"
run 3-spot $W/carry_spot_1211.py || stop "the carried sets' spot test"
rm -f $M/running
say "stage A done"
