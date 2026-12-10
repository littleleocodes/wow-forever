#!/bin/bash
# GearCheck's tank values re-measured on pin 14ebe8735 with the pin and patch hash stored (2026-12-10, the Delegator's (4)): the three
# tank picks x two gear points, the 2026-12-01 arguments (the defaults, 10,000 fights). Waits for the raid points' lane; the R4 lane waits for this.
export PATH="/usr/bin:/mingw64/bin:$PATH"
D=/f/wow-forever/_reference/data/deep-runs/r1210
cd /f/wow-forever
until grep -q "aw done" $D/aw.log 2>/dev/null; do sleep 60; done
tw() {   # name args...
  echo "=== $(date +%F_%H:%M) $1 start" >> $D/tank.log
  n=$1; shift
  python -u _reference/data/low_priority.py _reference/data/characters/tank_weights.py "$@" --iterations 10000 >> $D/tank-$n.log 2>&1
  echo "=== $(date +%F_%H:%M) $n rc=$?" >> $D/tank.log
}
tw druid-true druid feral-bear-tank feral-combat-bear-preset-tank "Feral Combat" --gear _reference/data/raidsim/gear_sets/forever/tiers/druid-feral-combat-tank-prebis.gear.json --out druid-tank.json
tw druid-easy druid feral-bear-tank feral-combat-bear-preset-tank "Feral Combat" --gear _reference/data/raidsim/gear_sets/forever/tiers/druid-feral-combat-tank-dungeon.gear.json --out druid-tank-easy.json
tw paladin-true paladin prot-tank prot-tank Protection --gear _reference/data/raidsim/gear_sets/forever/tiers/paladin-protection-prebis.gear.json --out paladin-tank.json
tw paladin-easy paladin prot-tank prot-tank Protection --gear _reference/data/raidsim/gear_sets/forever/tiers/paladin-protection-dungeon.gear.json --out paladin-tank-easy.json
tw warrior-true warrior prot-tank protection-ml-tank Protection --gear _reference/data/raidsim/gear_sets/forever/tiers/warrior-protection-prebis.gear.json --out warrior-tank.json
tw warrior-easy warrior prot-tank protection-ml-tank Protection --gear _reference/data/raidsim/gear_sets/forever/tiers/warrior-protection-dungeon.gear.json --out warrior-tank-easy.json
echo "=== $(date +%F_%H:%M) tank done" >> $D/tank.log
bash $D/r4b_lane_1210.sh
