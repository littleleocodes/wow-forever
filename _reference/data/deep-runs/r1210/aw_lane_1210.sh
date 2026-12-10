#!/bin/bash
# GearCheck's raid points re-measured on pin 14ebe8735 with the pin and patch hash stored (2026-12-10, lesson 4t; the Delegator's (b)).
export PATH="/usr/bin:/mingw64/bin:$PATH"
D=/f/wow-forever/_reference/data/deep-runs/r1210
cd /f/wow-forever
for c in druid hunter mage paladin priest rogue shaman warlock warrior; do
  echo "=== $(date +%F_%H:%M) $c start" >> $D/aw.log
  python -u _reference/data/low_priority.py _reference/data/raidsim/addon_weights.py $c >> $D/aw-$c.log 2>&1
  echo "=== $(date +%F_%H:%M) $c rc=$?" >> $D/aw.log
done
echo "=== $(date +%F_%H:%M) aw done" >> $D/aw.log
