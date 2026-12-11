#!/usr/bin/env bash
# Stage A of the combined gear run (2026-12-11; gear-run-plan-1211.md, the Delegator's agreement and its narrowed stage A): the damage specs'
# Easy and True Pre-BiS main lists made again in full on the pin (Fire first, then mage, paladin and the rest), the guards, the version
# sets (carried by make_lists.carried's checks, else made in full), the weapon variants, the carried sets' spot test.
# Log deep-runs/r1211/stage-a.log, one log per step, markers deep-runs/r1211/sa/. Resume: run again.
#   bash _reference/data/deep-runs/stage_a_1211.sh      (the game watcher runs beside it: stage_a_watch_1211.ps1)
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
export WOW_FOREVER_PAGE_PICKS=F:/wow-forever/_reference/data/deep-runs/r1211/page-picks-1211.json   # the pushed pages' picks (make_lists.page_picks)
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET
cd F:/wow-forever || exit 1
L=_reference/data/deep-runs; R=_reference/data/raidsim; W=$L/r1211; M=$W/sa
mkdir -p $M
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/stage-a.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/sa-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
touch $M/running
say "start: pin $(git -C $HOME/.wow-forever-tools/wowsims-forever rev-parse --short HEAD), $(python -c "import sys; sys.path.insert(0, '$R'); import gear_lists, maker_fp; print(gear_lists.RULES, maker_fp.fingerprint())")"
ls $WOW_FOREVER_BEFORE_DIR/mage-fire-prebis.gear.json > /dev/null 2>&1 || stop "the pushed sets' snapshot is missing"
run rule-tests $R/list_rule_tests.py || stop "list_rule_tests"
run mains-fire $R/make_lists.py mage --spec Fire --only prebis --phases lists || stop "lists (Fire)"
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run mains-$c $R/make_lists.py $c --only prebis --phases lists || stop "lists ($c)"
done
run variant-daggers $R/make_lists.py rogue --variant rogue:daggers --phases lists || stop "variant rogue:daggers"
run variant-2h $R/make_lists.py warrior --variant warrior:2h --phases lists || stop "variant warrior:2h"
run guard-pass $L/guard_pass_1124.py --stamp || stop "guard pass"
run gains $L/remake_gains_1211.py || stop "the gains against the pushed sets"
run gains-check $L/gains_check_1211.py || stop "gains check: a main set below its pushed set on both seeds"
for c in mage paladin hunter rogue warlock druid shaman priest warrior; do
  run versions-$c $R/make_lists.py $c --only prebis --carry --phases nopvp,sides,rank || stop "versions ($c)"
done
run spot $W/carry_spot_1211.py || stop "the carried sets' spot test"
rm -f $M/running
say "all done"
