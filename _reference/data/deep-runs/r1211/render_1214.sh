#!/bin/bash
# render_1214.sh (E-lite, 2026-12-14, after the Delegator's read of the page texts): the player pages with the carry (the 2nd and 3rd
# choices of slots whose Best did not change come from the pushed links), the tier list, the guide check and the page audit.
# One log per step (r1211/el-9-render-<step>.log). Nothing committed or pushed.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
cd F:/wow-forever || exit 1
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_CARRY="$(pwd -W)/_reference/data/deep-runs/r1211/carry-1214/carry.json"
D=_reference/data
L=$D/deep-runs/r1211
for s in "render_modes.py" "render_tier_list.py" "guides.py --check --write" "page_lint.py --write"; do
  tag=$(echo "$s" | cut -d' ' -f1 | sed 's/\.py//')
  echo "=== $(date +%F_%H:%M) $s"
  python -u $D/$s > $L/el-9-render-$tag.log 2>&1
  rc=$?
  echo "    rc=$rc"
  [ $rc -eq 0 ] || { echo "STOP: $s (el-9-render-$tag.log)"; exit 1; }
done
echo "=== $(date +%F_%H:%M) render done"
