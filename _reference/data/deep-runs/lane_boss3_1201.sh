#!/usr/bin/env bash
# The boss-rule lane, part 2 (after the restore of the six no-PvP blocks): (b) on the six under the fix, then the end steps. Originally: the boss-rule lane after the forced passes (2026-12-01, the audit session's GO and its items (a) and (b)). Markers m1125/lb-<step>.
# Log deep-runs/lb3-1201.log. Stops: any step that fails (a silent bench death resumes on a re-run: every step is resumable or idempotent),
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
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $L/lb3-1201.log 2>&1
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $L/lb3-1201.log; }
run() { local tag=$1; shift; [ -f $M/lb3-$tag ] && return 0
  local log=$L/lb3-1201-$tag.log n=1; while [ -e "$log" ]; do log=$L/lb3-1201-$tag.$n.log; n=$((n+1)); done
  python -u "$@" < /dev/null > "$log" 2>&1; local rc=$?
  say "$tag rc=$rc ($log)"; [ $rc -eq 0 ] && touch $M/lb3-$tag; return $rc; }
say "start: the five entries whose page records hold a build in a changed set"
run page-mage $R/page_setting.py mage --entry fire-raid frost-raid || { say "STOP: page mage"; exit 1; }
run page-priest $R/page_setting.py priest --entry shadow-dps || { say "STOP: page priest"; exit 1; }
run page-warlock $R/page_setting.py warlock --entry fire-destro-raid sb-raid || { say "STOP: page warlock"; exit 1; }
run pc-mage $R/play_check.py mage --entry fire-raid --entry frost-raid --write || { say "STOP: play check mage"; exit 1; }
run pc-priest $R/play_check.py priest --entry shadow-dps --write || { say "STOP: play check priest"; exit 1; }
run pc-warlock $R/play_check.py warlock --entry fire-destro-raid --entry sb-raid --write || { say "STOP: play check warlock"; exit 1; }
run stalecheck $L/stale_pages_1201.py || { say "STOP: page records still stale"; exit 1; }
run picks $L/d2f_pick_table_1201.py || { say "STOP: pick table"; exit 1; }
run flips $L/pick_flip_check_1201.py || { say "STOP: a pick flipped"; exit 1; }
run tiers $R/page_tiers.py mage priest warlock || { say "STOP: page tiers"; exit 1; }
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
