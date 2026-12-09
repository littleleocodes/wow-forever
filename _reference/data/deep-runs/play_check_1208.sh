#!/usr/bin/env bash
# play_check_1208.sh (2026-12-08, the December re-pin's stage C, raid half): the play check of all nine classes on the new pin 9d41fb062,
# written (raidsim/play-check.json). One log a class: deep-runs/repin-1207/play_check-1208-<class>.log; progress in
# deep-runs/repin-1207/play-progress-1208.log. Run through gm.sh (gaming mode) while the game is open.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs/repin-1207
step() { echo "$(date +%F_%H:%M:%S) $*" >> $L/play-progress-1208.log; }
step start
for c in mage hunter rogue priest shaman druid paladin warrior warlock; do
  python -u _reference/data/raidsim/play_check.py $c --write > $L/play_check-1208-$c.log 2>&1; step "play_check $c exit $?"
done
step DONE
