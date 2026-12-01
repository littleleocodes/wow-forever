#!/usr/bin/env bash
# The boss-rule lane after the forced passes (2026-12-01, the audit session's GO and its items (a) and (b)). Markers m1125/lb-<step>.
# Log deep-runs/lb-1201.log. Stops: any step that fails (a silent bench death resumes on a re-run: every step is resumable or idempotent),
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
[ -n "$WINPID" ] && powershell -NoProfile -ExecutionPolicy Bypass -File "$L/throttle.ps1" -ProcId "$WINPID" -Reserve "${RESERVE_CPUS:-0}" -Priority "${PRIORITY:-BelowNormal}" >> $L/lb-1201.log 2>&1
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $L/lb-1201.log; }
run() { local tag=$1; shift; [ -f $M/lb-$tag ] && return 0
  local log=$L/lb-1201-$tag.log n=1; while [ -e "$log" ]; do log=$L/lb-1201-$tag.$n.log; n=$((n+1)); done
  python -u "$@" < /dev/null > "$log" 2>&1; local rc=$?
  say "$tag rc=$rc ($log)"; [ $rc -eq 0 ] && touch $M/lb-$tag; return $rc; }
say "start: waiting for the forced passes"
until grep -q "^rc=" $L/forced-1201-all2.log 2>/dev/null && grep -q "^rc=" $L/forced-heal-1201.log 2>/dev/null; do sleep 30; done
grep -q "^rc=0" $L/forced-1201-all2.log || { say "STOP: the forced pass did not end clean"; exit 1; }
grep -q "^rc=0" $L/forced-heal-1201.log || { say "STOP: the healers' forced pass did not end clean"; exit 1; }
say "forced passes done"
run main7 $L/slot_pass_main7_1201.py || { say "STOP: main7"; exit 1; }
run versions2 $L/slot_pass_versions_1201.py || { say "STOP: versions (a)"; exit 1; }
# 2. (b) beside the chain
( run swapped $L/slot_pass_versions_1201.py --swapped || say "STOP: swapped (b)" ) &
BPID=$!
chain() {
  run page-druid $R/page_setting.py druid --entry balance-dps || return 1
  run page-mage $R/page_setting.py mage --entry arcane-dps arcane-frost-raid frostfire-raid || return 1
  run page-priest $R/page_setting.py priest --entry smite-dps || return 1
  run page-warlock $R/page_setting.py warlock --entry affliction-wrack-raid affliction-raid || return 1
  run pc-druid $R/play_check.py druid --entry balance-dps --write || return 1
  run pc-mage $R/play_check.py mage --entry arcane-dps --entry arcane-frost-raid --entry frostfire-raid --write || return 1
  run pc-priest $R/play_check.py priest --entry smite-dps --write || return 1
  run pc-warlock $R/play_check.py warlock --entry affliction-wrack-raid --entry affliction-raid --write || return 1
  [ -f $M/pick-table-1201.before-boss.json ] || cp $M/pick-table-1201.json $M/pick-table-1201.before-boss.json
  run picks $L/d2f_pick_table_1201.py || return 1
  run flips $L/pick_flip_check_1201.py || { say "STOP: a pick flipped"; return 1; }
  run tiers $R/page_tiers.py druid mage priest warlock || return 1
  run aw $R/addon_weights.py --points true --only "druid|Balance" "mage|Arcane" "mage|Hybrid Arcane/Frost" "mage|Hybrid Fire/Frost" "priest|Hybrid Discipline/Holy" "warlock|Affliction" "warlock|Hybrid Affliction/Destruction" || return 1
  run pierce $R/piercing_share.py druid mage priest warlock || return 1
  run heal $D/heallab/heal_values.py --tier prebis --record heal-values.json --jobs 8 || return 1
  return 0
}
chain; CRC=$?
wait $BPID
[ $CRC -eq 0 ] || { say "STOP: the chain"; exit 1; }
[ -f $M/lb-swapped ] || { say "STOP: (b) did not finish"; exit 1; }
# 3. after both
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
