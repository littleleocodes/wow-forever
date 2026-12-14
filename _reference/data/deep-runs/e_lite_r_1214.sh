#!/usr/bin/env bash
# E-lite, the render-side steps that do not need lists-final (2026-12-14, the Delegator's yes after stop 4): the tier rankings
# (ml_builds --rank), the gear links, GearCheck's raid and tank values in the page setting (addon_weights.py: only the points whose set,
# rotation or pin moved are measured again; page_stat_weights.py is research only since 2026-12-10), then the add-on file
# (addon_values.py, which refuses a stale point). Nothing rendered, committed or pushed. Log r1211/e-lite.log, step logs el-<tag>.log,
# markers r1211/sa/r-*. Resume: run again.
#   bash _reference/data/deep-runs/e_lite_r_1214.sh      (mem_floor_1211.ps1 and stage_a_watch_1211.ps1 beside it)
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET WOW_FOREVER_PUSHED_DIR WOW_FOREVER_CARRY WOW_FOREVER_BEFORE_DIR
cd F:/wow-forever || exit 1
. _reference/data/deep-runs/r1211/self_mode_1211.sh
D=_reference/data; R=$D/raidsim; L=$D/deep-runs; W=$L/r1211; M=$W/sa
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/e-lite.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/el-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
[ -f $M/9-compare ] || { say "STOP: part B2 has not passed"; exit 1; }
[ -f $M/running ] && { say "STOP: another lane holds r1211/sa/running"; exit 1; }
touch $M/running
say "start, E-lite render-side steps (rank, links, GearCheck values)"
run r-rank $R/ml_builds.py --rank || stop "ml_builds --rank (el-r-rank.log)"
run r-links $R/gear_links.py --write || stop "gear_links (el-r-links.log)"
run r-weights $R/addon_weights.py || stop "addon_weights (el-r-weights.log)"
# (2026-12-14, the first run's stop) the tank values (characters/weights/<class>-tank[-easy].json) were measured on pin 14ebe8735 and
# addon_values refuses them on 9774cb963: the three tank picks x two gear points again, as r1210/tank_lane_1210.sh ran them
T=$R/gear_sets/forever/tiers
tw() { local n=$1; shift; run r-tank-$n $D/characters/tank_weights.py "$@" --iterations 10000 || stop "tank_weights $n (el-r-tank-$n.log)"; }
tw druid-true druid feral-bear-tank feral-combat-bear-preset-tank "Feral Combat" --gear $T/druid-feral-combat-tank-prebis.gear.json --out druid-tank.json
tw druid-easy druid feral-bear-tank feral-combat-bear-preset-tank "Feral Combat" --gear $T/druid-feral-combat-tank-dungeon.gear.json --out druid-tank-easy.json
tw paladin-true paladin prot-tank prot-tank Protection --gear $T/paladin-protection-prebis.gear.json --out paladin-tank.json
tw paladin-easy paladin prot-tank prot-tank Protection --gear $T/paladin-protection-dungeon.gear.json --out paladin-tank-easy.json
tw warrior-true warrior prot-tank protection-ml-tank Protection --gear $T/warrior-protection-prebis.gear.json --out warrior-tank.json
tw warrior-easy warrior prot-tank protection-ml-tank Protection --gear $T/warrior-protection-dungeon.gear.json --out warrior-tank-easy.json
# (2026-12-14, the Delegator) the tier record (page-tiers.json, pin 14ebe8735 and the pushed sets until now) for all 34 picks, the stale
# check that now covers it (fatal), the rankings again on it, then the add-on file and the set-guard tests
run r-tiers $R/page_tiers.py || stop "page_tiers (el-r-tiers.log)"
run r-stale $R/page_setting.py --list-stale || stop "--list-stale after page_tiers (el-r-stale.log): a page or tier record is stale"
run r-rank2 $R/ml_builds.py --rank || stop "ml_builds --rank on the new tier record (el-r-rank2.log)"
run r-values $D/characters/addon_values.py || stop "addon_values (el-r-values.log)"
run r-guards $D/characters/addon_set_guard_tests.py || stop "the set-guard tests (el-r-guards.log)"
run r-tiertests $R/page_tiers_stale_tests.py || stop "the tier stale tests (el-r-tiertests.log)"
say "E-lite render-side steps done (lists-final, the guide export, Levels and render wait for the Wowhead reads)"
rm -f $M/running
