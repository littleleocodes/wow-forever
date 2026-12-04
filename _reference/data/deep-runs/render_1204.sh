#!/usr/bin/env bash
# render_1204.sh (2026-12-04, the narrow re-pin): the raid side's local render after the texts. No push, no add-on files.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
D=_reference/data
LOG=$D/deep-runs/render-1204.log
for s in "raidsim/ml_builds.py --rank" "render_modes.py" "render_tier_list.py" "page_lint.py --write"; do
  echo "##### $(date +%F_%H:%M) $s" >> $LOG
  python -u $D/$s < /dev/null >> $LOG 2>&1
  echo "=== $(date +%F_%H:%M) $s rc=$?" >> $LOG
done
echo "=== render done" >> $LOG
