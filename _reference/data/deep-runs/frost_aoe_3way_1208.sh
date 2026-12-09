#!/usr/bin/env bash
# frost_aoe_3way_1208.sh (2026-12-08, the December re-pin's stage C; the Delegator's condition of 2026-12-07): the Frost AoE rows three
# ways, an old lab gap shown apart from the December changes: knobs off (IMP_BLIZZARD_CHILL and FOF_PER_WAVE False), the chill only,
# the chill and one Fingers of Frost roll a wave (the default since 2026-12-08). The AoE variant's build in pulls of 4, levels 30-60,
# 2,000 fights, seeds 1 and 2; every other knob as committed (the December ones on). Output deep-runs/repin-1207/frost-aoe-3way/.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
O=_reference/data/deep-runs/repin-1207/frost-aoe-3way
mkdir -p $O
H="python -u _reference/data/deep-runs/repin-1207/knob_harness.py fight"
A="-- mage --spec frost-aoe --build opt-frost-aoe-leveling-aoe --levels 30,40,50,60 --fights 2000 --set MOBS_PER_PULL=4"
for s in 1 2; do
  $H mage.IMP_BLIZZARD_CHILL=False mage.FOF_PER_WAVE=False $A --seed $s > $O/off-seed$s.txt 2>&1
  $H mage.IMP_BLIZZARD_CHILL=True mage.FOF_PER_WAVE=False $A --seed $s > $O/chill-seed$s.txt 2>&1
  $H mage.IMP_BLIZZARD_CHILL=True mage.FOF_PER_WAVE=True $A --seed $s > $O/both-seed$s.txt 2>&1
done
echo DONE > $O/DONE
