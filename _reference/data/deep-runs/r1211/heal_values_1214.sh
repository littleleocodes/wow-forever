#!/bin/bash
# heal_values_1214.sh (the Delegator, 2026-12-14): the healer stat values again in the current sets (stage A/B remade them; the records
# were from 2026-12-01, so addon_values left 8 of 10 heal points without output fields). Both records in parallel, 6 jobs each, game
# closed (full power). Then addon_values, the guide export and the Levels files are made again by hand.
export PATH="/usr/bin:/bin:$PATH"
cd F:/wow-forever || exit 1
export PYTHONIOENCODING=utf-8
L=_reference/data/deep-runs/r1211
echo "=== $(date +%F_%H:%M) heal values start" | tee $L/hv-1214-prebis.log $L/hv-1214-easy.log
python -u _reference/data/heallab/heal_values.py --tier prebis --jobs 6 >> $L/hv-1214-prebis.log 2>&1 &
P1=$!
python -u _reference/data/heallab/heal_values.py --tier dungeon --record heal-values-easy.json --jobs 6 >> $L/hv-1214-easy.log 2>&1 &
P2=$!
wait $P1; R1=$?
echo "=== $(date +%F_%H:%M) prebis rc=$R1" >> $L/hv-1214-prebis.log
wait $P2; R2=$?
echo "=== $(date +%F_%H:%M) easy rc=$R2" >> $L/hv-1214-easy.log
echo "prebis rc=$R1 easy rc=$R2"
[ $R1 -eq 0 ] && [ $R2 -eq 0 ]
