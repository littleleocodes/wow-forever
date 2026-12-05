#!/usr/bin/env bash
# render_1204b.sh (2026-12-04, the narrow re-pin, part 2b): the one re-render after the user's three answers (Feral kept under the
# leveling stability rule, Affliction-Demonology adopted, Balance's dead-only pass moved nothing). Gaming mode (Idle, 4 CPUs left
# free). The committed market cache is swapped in for the render (the working copy holds a character refresh's newer one) and put
# back after. No push, no add-on files.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
D=_reference/data
LOG=$D/deep-runs/p2b1204/render.log
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$D/deep-runs/throttle.ps1" -ProcId "$WINPID" \
  -Reserve "${RESERVE_CPUS:-4}" -Priority "${PRIORITY:-Idle}" >> $LOG 2>&1
MC=$D/characters/cache/market-110.json
SAVE=$D/deep-runs/p2b1204/market-110.working.json
cp "$MC" "$SAVE" && git show HEAD:$MC > "$MC"
echo "=== $(date +%F_%H:%M) market cache: committed copy in, working copy saved" >> $LOG
for s in "render_builds.py" "raidsim/ml_builds.py --rank" "render_modes.py" "render_tier_list.py" "guides.py --check --write" "page_lint.py --write"; do
  echo "##### $(date +%F_%H:%M) $s" >> $LOG
  python -u $D/$s < /dev/null >> $LOG 2>&1
  echo "=== $(date +%F_%H:%M) $s rc=$?" >> $LOG
done
cp "$SAVE" "$MC" && echo "=== $(date +%F_%H:%M) market cache: working copy back" >> $LOG
echo "=== render done" >> $LOG
