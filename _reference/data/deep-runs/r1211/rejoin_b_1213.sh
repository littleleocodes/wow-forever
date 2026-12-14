#!/usr/bin/env bash
# rejoin_b_1213.sh (2026-12-13, the Delegator at 08:50 on the user's "full power" and "Continue"): stage B's launcher was reaped on
# 2026-12-12 at about 16:59 while its hunter step (make_lists.py hunter, pid 27456) ran on; the step was suspended at 17:01 and resumed
# today. This waits for that process, judges it as stage_b_1212.sh's run() would (rc 0 -> the marker sa/6-mains-hunter), and then runs
# stage_b_1212.sh again, which skips every finished step. A non-zero rc or a vanished process: no marker, and the relaunched script reruns
# the hunter step from its start. Log lines go to r1211/stage-b.log as the script's own.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
cd F:/wow-forever || exit 1
W=_reference/data/deep-runs/r1211; M=$W/sa
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/stage-b.log; }
rc=$(powershell -NoProfile -ExecutionPolicy Bypass -File F:/wow-forever/_reference/data/deep-runs/r1211/wait_pid_1213.ps1 -ProcId 27456 | tr -d '\r')
if [ "$rc" = "0" ]; then
  say "6-mains-hunter rc=0 (the resumed process of 2026-12-12, judged by rejoin_b_1213.sh)"; touch $M/6-mains-hunter
else
  say "6-mains-hunter rc=$rc (the resumed process; no marker: stage_b_1212.sh reruns the hunter step)"
fi
exec bash _reference/data/deep-runs/stage_b_1212.sh
