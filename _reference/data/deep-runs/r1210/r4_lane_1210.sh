#!/bin/bash
export PATH="/usr/bin:/mingw64/bin:$PATH"
D=/f/wow-forever/_reference/data/deep-runs/r1210
O=$D/r4
mkdir -p $O
run() {   # tree cut seed name
  echo "=== $(date +%F_%H:%M) $4 start" >> $D/r4.log
  (cd "$1" && python -u _reference/data/low_priority.py _reference/data/deep-runs/r1210/r4_cut_1210.py $2 $O/$4.json --seed $3 --fights 8000 --jobs 12) >> $D/r4-$4.log 2>&1
  echo "=== $(date +%F_%H:%M) $4 rc=$?" >> $D/r4.log
}
run /f/wow-forever-gate 0 1 before-s1
run /f/wow-forever 0 1 knob0-s1
run /f/wow-forever 0.17 1 cut17-s1
run /f/wow-forever 0 2 knob0-s2
run /f/wow-forever 0.17 2 cut17-s2
echo "=== $(date +%F_%H:%M) lane done" >> $D/r4.log
