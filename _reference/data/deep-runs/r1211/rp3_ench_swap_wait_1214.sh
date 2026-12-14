#!/bin/bash
# Re-pin step 3, the enchant-only swap race (the Delegator, 2026-12-14 17:1x). It waits for the lane's step 6 (healer and tank lists: no
# damage ML record is written there, so no clash with the makes' record writes) and runs before step 8's measured stamp, which then
# measures the swapped files. Log r1211/rp3-ench-swap.log.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before-rp3/tiers
export WOW_FOREVER_PAGE_PICKS=F:/wow-forever/_reference/data/deep-runs/r1211/page-picks-1211.json
cd /f/wow-forever || exit 1
L=_reference/data/deep-runs/r1211/rp3-lane.log
until grep -q "start 6-heal-druid" "$L"; do
  if grep -q "start 8-" "$L"; then echo "$(date +%F_%T) step 8 began before the swap race: STOP" >> _reference/data/deep-runs/r1211/rp3-ench-swap.log; exit 2; fi
  sleep 60
done
echo "$(date +%F_%T) start rp3_ench_swap" >> _reference/data/deep-runs/r1211/rp3-ench-swap.log
python -u _reference/data/low_priority.py _reference/data/deep-runs/r1211/rp3_ench_swap_1214.py < /dev/null >> _reference/data/deep-runs/r1211/rp3-ench-swap.log 2>&1
rc=$?
echo "$(date +%F_%T) rp3_ench_swap rc=$rc" >> _reference/data/deep-runs/r1211/rp3-ench-swap.log
grep -q "rp3_ench_swap rc=0" _reference/data/deep-runs/r1211/rp3-ench-swap.log || exit 1
# step 8 must not start before the race ends: report if it did
grep -q "start 8-" "$L" && echo "$(date +%F_%T) WARNING: step 8 started while the swap race ran" >> _reference/data/deep-runs/r1211/rp3-ench-swap.log
exit $rc
