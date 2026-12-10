#!/usr/bin/env bash
# render_1209b.sh (2026-12-09, stage D): the hunter render after the Hunter's Mark patch was retired (a1918cb1) and the eight-class confirmation run (231e2424). A copy of render_1209.sh (stage C):
# the full regen, then guides --check and page_lint. Full power by default (BelowNormal, all CPUs;
# RESERVE_CPUS / PRIORITY override). The committed market cache is swapped in for the render (the working copy holds a character refresh's newer one) and put
# back after. No push, no add-on files.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
D=_reference/data
LOG=$D/deep-runs/r1209/render-b.log
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$D/deep-runs/throttle.ps1" -ProcId "$WINPID" \
  -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $LOG 2>&1
MC=$D/characters/cache/market-110.json
SAVE=$D/deep-runs/r1209/market-110.working.json
cp "$MC" "$SAVE" && git show HEAD:$MC > "$MC"
echo "=== $(date +%F_%H:%M) market cache: committed copy in, working copy saved" >> $LOG
# 2026-12-09 (the Delegator's read, E30): the full regen step, not a hand-picked subset: the first copy of this script left out
# signature_audit (every leveling signature line read "not checked") and the research renderers (27 research pages dated 2026-12-01)
for s in "raidsim/ml_builds.py --rank" "rebuild.py --steps regen" "guides.py --check --write" "page_lint.py --write"; do
  echo "##### $(date +%F_%H:%M) $s" >> $LOG
  python -u $D/$s < /dev/null >> $LOG 2>&1
  echo "=== $(date +%F_%H:%M) $s rc=$?" >> $LOG
done
cp "$SAVE" "$MC" && echo "=== $(date +%F_%H:%M) market cache: working copy back" >> $LOG
echo "=== render done" >> $LOG
