#!/usr/bin/env bash
# rerace_1209.sh (2026-12-09, stage D; the Delegator's GO): a confirmation run after the Hunter's Mark patch's removal changed the bench's
# patch hash (76602d6e -> 29cb4409): page_setting.py, then play_check.py --write, for the eight non-hunter classes. Every number should
# reproduce exactly; nothing is adopted, no render. Records before: deep-runs/r1209/rerace-before/. Each job is launched through gm.sh:
# full power (BelowNormal, mask 4095) unless Wow.exe runs at its launch, then gaming mode (Idle, mask 255).
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs/r1209
step() { echo "$(date +%F_%H:%M:%S) $*" >> $L/rerace-progress.log; }
job() {   # job <log> <python args...>
  local log=$1; shift
  if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow.exe; then
    RESERVE_CPUS=4 PRIORITY=Idle bash _reference/data/deep-runs/gm.sh python -u "$@" > $L/$log 2>&1; local rc=$?; step "$log gaming rc=$rc"
  else
    RESERVE_CPUS=0 PRIORITY=BelowNormal bash _reference/data/deep-runs/gm.sh python -u "$@" > $L/$log 2>&1; local rc=$?; step "$log full rc=$rc"
  fi
}
step start
for c in druid warrior mage paladin priest rogue shaman warlock; do
  job rerace-page-$c.log _reference/data/raidsim/page_setting.py $c
done
step "pages done"
for c in mage rogue priest shaman druid paladin warrior warlock; do
  job rerace-play-$c.log _reference/data/raidsim/play_check.py $c --write
done
step DONE
