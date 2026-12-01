#!/usr/bin/env bash
# The boss-rule lane, part 2 (after the restore of the six no-PvP blocks): (b) on the six under the fix, then the end steps. Originally: the boss-rule lane after the forced passes (2026-12-01, the audit session's GO and its items (a) and (b)). Markers m1125/lb-<step>.
# Log deep-runs/lb2-1201.log. Stops: any step that fails (a silent bench death resumes on a re-run: every step is resumable or idempotent),
# a pick flip in the pick table, lists-final. Full power by default.
#   1. the normal one-slot pass on the 7 main True Pre-BiS blocks (slot_pass_main7_1201.py), then (a) on the two no-PvP blocks;
#   2. beside each other: (b) the swapped slots of the 46 slot-by-slot version blocks (version blocks only, atomic record writes) and the
#      chain for the 7 main entries (it reads main sets only: page records, play check, pick table, page-tiers, the add-on True Pre-BiS
#      points and piercing shares; the healers' True Pre-BiS values);
#   3. after both: lists-final, gear links, the add-on file, the guides' figures, page-texts, the render, page_lint, linkcheck, read list.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_WEAPON_FAMILY
cd F:/wow-forever || exit 1
L=_reference/data/deep-runs; R=_reference/data/raidsim; D=_reference/data; M=$L/m1125
WINPID=$(cat /proc/$$/winpid 2>/dev/null)
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $L/lb2-1201.log 2>&1
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $L/lb2-1201.log; }
run() { local tag=$1; shift; [ -f $M/lb2-$tag ] && return 0
  local log=$L/lb2-1201-$tag.log n=1; while [ -e "$log" ]; do log=$L/lb2-1201-$tag.$n.log; n=$((n+1)); done
  python -u "$@" < /dev/null > "$log" 2>&1; local rc=$?
  say "$tag rc=$rc ($log)"; [ $rc -eq 0 ] && touch $M/lb2-$tag; return $rc; }
say "start"
run swapped6 $L/slot_pass_versions_1201.py --swapped "mage|Fire|bis-nopvp" "priest|Shadow|bis-nopvp" "rogue|Assassination|bis-nopvp" "rogue|Combat|bis-nopvp" "shaman|Enhancement|bis-nopvp" "warlock|Destruction|bis-nopvp" || { say "STOP: (b) on the six"; exit 1; }
run audit $L/audit_written_1201.py || { say "STOP: the audit of the written blocks"; exit 1; }
run final $R/gear_check.py --lists-final --quiet || { say "STOP: lists-final"; exit 1; }
run links $R/gear_links.py --write || { say "STOP: gear links"; exit 1; }
run addon $D/characters/addon_values.py || { say "STOP: addon_values"; exit 1; }
run figures $L/guide_figures_1201.py || { say "STOP: guide figures"; exit 1; }
run texts $L/stage_e_texts_v2_1201.py || { say "STOP: page texts"; exit 1; }
run rank $R/ml_builds.py --rank || { say "STOP: rankings"; exit 1; }
run render $D/render_modes.py || { say "STOP: render"; exit 1; }
run tierlist $D/render_tier_list.py || { say "STOP: tier list"; exit 1; }
run lint $D/page_lint.py --write || { say "STOP: page_lint"; exit 1; }
run linkcheck $D/linkcheck.py || { say "STOP: linkcheck"; exit 1; }
run readlist $L/read_list_1201.py || { say "STOP: read list"; exit 1; }
say "all done"
