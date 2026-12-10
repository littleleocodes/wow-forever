#!/bin/bash
# Started by tank_lane_1210.sh after the tank values (tank.log: "tank done").
# R4 step 1, the 71346 text part (2026-12-10, the Delegator's answer a): the leveling picks of the four classes the live pull touches,
# on the 71309 text (main tree) and the 71346 text (worktree F:/wow-forever-r4text, pull applied there only), pet cut 0 and 0.17, seeds 1-2.
export PATH="/usr/bin:/mingw64/bin:$PATH"
D=/f/wow-forever/_reference/data/deep-runs/r1210
O=$D/r4
mkdir -p $O
until grep -q "tank done" $D/tank.log 2>/dev/null; do sleep 60; done
run() {   # tree cut seed name classes
  if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow; then J=8; else J=12; fi
  echo "=== $(date +%F_%H:%M) $4 start (jobs $J)" >> $D/r4.log
  (cd "$1" && python -u _reference/data/low_priority.py _reference/data/deep-runs/r1210/r4_cut_1210.py $2 $O/$4.json --seed $3 --fights 8000 --jobs $J --classes $5) >> $D/r4-$4.log 2>&1
  echo "=== $(date +%F_%H:%M) $4 rc=$?" >> $D/r4.log
}
for s in 1 2; do
  run /f/wow-forever 0 $s base71309-pr-s$s paladin,rogue
  run /f/wow-forever-r4text 0 $s text71346-pr-s$s paladin,rogue
  run /f/wow-forever-r4text 0 $s text71346-hw-s$s hunter,warlock
  run /f/wow-forever-r4text 0.17 $s both-hw-s$s hunter,warlock
done
duel() {   # cut seed name
  if tasklist //FI "IMAGENAME eq Wow.exe" 2>/dev/null | grep -qi wow; then J=8; else J=12; fi
  echo "=== $(date +%F_%H:%M) $3 start (workers $J)" >> $D/r4.log
  (cd /f/wow-forever && python -u _reference/data/low_priority.py _reference/data/deep-runs/r1210/r4_duel_1210.py $1 $O/$3.json --n 400 --seed $2 --workers $J) >> $D/r4-$3.log 2>&1
  echo "=== $(date +%F_%H:%M) $3 rc=$?" >> $D/r4.log
}
for s in 1 2; do duel 0 $s duel-cut0-s$s; duel 0.17 $s duel-cut17-s$s; done
echo "=== $(date +%F_%H:%M) r4b done" >> $D/r4.log
