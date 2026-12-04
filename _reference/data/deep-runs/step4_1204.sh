#!/usr/bin/env bash
# step4_1204.sh (2026-12-04, the narrow re-pin's step 4; the plan sent to the Delegator: "Pick checks: the preset gate and short checks
# for specs whose upstream build changed (Balance, Retribution, Shadow, SV Melee, Combat, hunters with the new pet rules) ... picks
# adopted only on your design answer"). The preset gate was read from the rebuilt pick table (no preset 0.5% above a pick; Balance has
# no pick). Here: raidsim/talent_opt.py --setting raid --rounds 2 from each pick (Balance: from the simulator's Moonkin build, the
# spec having no pick on 496baf7f1), the method of audit_raid_1120d.sh. Candidates go to deep-runs/m1125/step4/, never to a class's
# candidates folder; nothing is adopted, no build or page is written. A check keeping 0.5% or more reads ESCALATE in the log.
# Log deep-runs/step4-1204.log, output step4-out-1204.log; markers deep-runs/s4-1204/. Resume: the same command.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs
M=$L/s4-1204
C=$L/m1125/step4
LOG=$L/step4-1204.log
OUT=$L/step4-out-1204.log
R=_reference/data/raidsim
mkdir -p $M $C
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $LOG 2>&1
say() { echo "=== $(date +%F_%H:%M) $*" >> $LOG; }
check() {   # check <marker> <class> <entry> <start>
  local cand=$C/check-$2-$3.json
  if [ ! -e "$M/$1" ]; then
    echo "##### $(date +%F_%H:%M) $1: talent_opt $2 $3 from $4" >> $OUT
    python -u $R/talent_opt.py $2 --spec $3 --start "$4" --setting raid --rounds 2 --write $cand < /dev/null >> $OUT 2>&1; local rc=$?
    say "$1 rc=$rc"
    [ $rc -eq 0 ] && touch "$M/$1"
  fi
  python - "$cand" "$4" >> $LOG 2>&1 <<'PY'
import json, sys
try:
    c = json.load(open(sys.argv[1], encoding="utf-8"))
except Exception:
    sys.exit(0)
s = c.get("search") or {}
a, b = s.get("dps_start"), s.get("dps_end")
g = b / a - 1 if a and b else None
tag = "ESCALATE" if (g or 0) >= 0.005 else "confirmed"
print(f"=== short check {sys.argv[2]}: {tag} (third seed {a} -> {b}, {g if g is None else f'{g:+.2%}'}; {len(s.get('moves') or [])} move(s) kept)")
PY
}
say "start"
check balance druid balance-dps "sim preset: Moonkin"
check ret paladin ret-dps retribution-unsealed-wrath-raid
check shadow priest shadow-dps shadow-ml-raid
check bmsv hunter survival-pet-raid beast-survival-sv-melee-preset-raid
check combat rogue combat-swords-raid combat-venom-preset-raid
check bm hunter bm-raid beast-mastery-ml-raid
check bmmm hunter bm-raid beast-marks-ml-raid
check sv hunter survival-pet-raid survival-raptor-raid
say "step 4 done: Claude reads the checks (ESCALATE lines), then the STOP B read list"
