#!/bin/bash
# gm.sh <command...>: runs one command in gaming mode (the user's standing mode: Idle priority, the last 4 of 12 logical processors
# left free, mask 255; RESERVE_CPUS / PRIORITY override). The shell throttles itself first, so the command and every child it
# starts inherit both (2026-12-04: the user, relayed by the Delegator: "I'm also gaming now").
export PATH="/usr/bin:/bin:$PATH"
cd /f/wow-forever || exit 1
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "_reference/data/deep-runs/throttle.ps1" -ProcId "$WINPID" \
  -Reserve "${RESERVE_CPUS:-4}" -Priority "${PRIORITY:-Idle}" 1>&2
exec "$@"
