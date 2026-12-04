#!/usr/bin/env bash
# step3_tail_1204.sh (2026-12-04, the narrow re-pin's step 3 after the page records): waits for page_runs_1204.sh, then
#   the raid play check (every class, --write), the stale check, the pick table rebuilt with the flip list (flips are listed for STOP B,
#   never adopted: pick_flip_check_1204.py), page_tiers with the tanks, the Horde Tablet race (read-only), and upstream parity
#   (upstream_race mage and druid, siml_upstream_race, warlock_upstream_race).
# Stops before the hand-kept texts (page-texts.json's 12-04 pass) and the render: Claude does those. No push, no add-on files.
# Log deep-runs/step3-tail-1204.log (steps), step3-tail-out-1204.log (output); markers deep-runs/pr1204/.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
D=_reference/data
R=$D/raidsim
M=$L/pr1204
LOG=$L/step3-tail-1204.log
OUTL=$L/step3-tail-out-1204.log
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
run() {
  local mk=$1; shift
  if [ -e "$M/$mk" ]; then return 0; fi
  echo "##### $(date +%F_%H:%M) $mk: $*" >> $OUTL
  python -u "$@" < /dev/null >> $OUTL 2>&1; local rc=$?
  say "$mk rc=$rc"
  [ $rc -eq 0 ] && touch "$M/$mk"
  return $rc
}
say "waiting for the page records"
until grep -q "page runs done" $L/page-runs-1204.log 2>/dev/null; do sleep 120; done
n=$(ls $M/page-* 2>/dev/null | wc -l)
if [ "$n" -lt 9 ]; then say "STOP: only $n of 9 classes' page records finished (page-runs-1204.log)"; exit 1; fi
say "page records done (9 classes)"
run play-check $R/play_check.py --write || say "WARNING: the play check failed or found FAILs (read play-check.json)"
run stale $R/page_setting.py --list-stale || { say "STOP: page records still stale"; exit 1; }
[ -e $L/m1125/pick-table-1201.before-repin.json ] || cp $L/m1125/pick-table-1201.json $L/m1125/pick-table-1201.before-repin.json
[ -e $L/m1125/pick-table-1201.before-repin.md ] || cp $L/m1125/pick-table-1201.md $L/m1125/pick-table-1201.before-repin.md
run picks $L/d2f_pick_table_1201.py || { say "STOP: pick table"; exit 1; }
run flips $L/pick_flip_check_1204.py || say "WARNING: flip list failed"
run tiers $R/page_tiers.py || { say "STOP: page tiers"; exit 1; }
run horde $L/horde_tablet_1204.py || say "WARNING: Horde Tablet race failed"
run parity-mage $R/upstream_race.py mage || say "WARNING: parity mage failed"
run parity-druid $R/upstream_race.py druid || say "WARNING: parity druid failed"
run parity-siml $L/siml_upstream_race.py || say "WARNING: parity siml failed"
run parity-warlock $L/warlock_upstream_race.py || say "WARNING: parity warlock failed"
say "step 3 tail done: Claude reads the play check, the flips, the tiers, the Horde race and parity, then the texts and the render"
