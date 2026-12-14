#!/usr/bin/env bash
# E-lite, part B1 (2026-12-14, the Delegator's decisions at stop 3, option B): the gear fixes lists-final found, before the local commit.
#  1. the 124 faction sets go (Alliance only; their blocks kept in r1211/faction-removed-1214.json);
#  2. the 99 list versions (-nopvp, -rank) without a guard stamp: checked and stamped (a failure stops: made again, never stamped);
#  3. the two feedback entries an earlier make left: moved to lists.feedback_superseded (records only);
#  4. the tanks' 7 sets on an older maker: made again under keep-on-tie (tank_gear.py), the paladin's base its pushed sets;
#  5. the healers: the screen, the 7 lists it finds the same stamped, the 3 it does not made again (heal_gear.py) and raced against
#     their pushed sets (heal_keep_on_tie_1214.py: both seed sets ahead and 0.2% on the mean, else the pushed set);
#  6. the tank/heal guard stamps, then gear_check --lists-final, fatal.
# Ends at stop 4's gear part: nothing rendered, nothing committed, nothing pushed. Log r1211/e-lite.log, step logs el-<tag>.log,
# markers r1211/sa/8-*. Resume: run again.
#   bash _reference/data/deep-runs/e_lite_b1_1214.sh      (mem_floor_1211.ps1 and stage_a_watch_1211.ps1 beside it)
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET WOW_FOREVER_PUSHED_DIR WOW_FOREVER_CARRY WOW_FOREVER_BEFORE_DIR
cd F:/wow-forever || exit 1
. _reference/data/deep-runs/r1211/self_mode_1211.sh
R=_reference/data/raidsim; L=_reference/data/deep-runs; W=$L/r1211; M=$W/sa; H=_reference/data/heallab
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/e-lite.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/el-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
grep -q "E-lite part A done" $W/e-lite.log || { say "STOP: part A has not ended"; exit 1; }
[ -f $M/running ] && { say "STOP: another lane holds r1211/sa/running"; exit 1; }
touch $M/running
say "start, E-lite part B1 (gear fixes): HEAD $(git rev-parse --short HEAD), maker $(python -c "import sys; sys.path.insert(0, '$R'); import maker_fp; print(maker_fp.fingerprint())")"
run 8-faction $W/faction_removal_1214.py --write || stop "faction removal"
run 8-versions $W/guard_pass_versions_1214.py --stamp || stop "version blocks: a set fails today's guard (el-8-versions.log): make it again"
run 8-feedback $W/feedback_superseded_1214.py --write || stop "feedback leftovers"
# the tanks: the paladin's base is its pushed set (it passes today's guard; the Delegator, 2026-12-14)
for t in dungeon prebis bis; do
  [ -f $W/before-tank/tiers/paladin-protection-$t.gear.json ] || cp $W/before/tiers/paladin-protection-$t.gear.json $W/before-tank/tiers/ || stop "paladin base $t"
done
( export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before-tank/tiers \
         WOW_FOREVER_PUSHED_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
  run 8-tank-warrior $R/tank_gear.py warrior --tiers dungeon,prebis || exit 1
  run 8-tank-druid $R/tank_gear.py druid --tiers dungeon,prebis || exit 1
  run 8-tank-paladin $R/tank_gear.py paladin --tiers dungeon,prebis,bis || exit 1 ) || stop "the tanks' sets"
( export WOW_FOREVER_TANK_CLASSES=warrior,druid,paladin WOW_FOREVER_TANK_TIERS=dungeon,prebis WOW_FOREVER_TANK_REPORT=tank-report-1214
  run 8-tank-report $W/tank_report_1212.py ) || stop "the tank checks (dungeon, prebis)"
( export WOW_FOREVER_TANK_CLASSES=paladin WOW_FOREVER_TANK_TIERS=bis WOW_FOREVER_TANK_REPORT=tank-report-1214-paladin-bis
  run 8-tank-report-bis $W/tank_report_1212.py ) || stop "the tank checks (paladin bis)"
# the healers: screen first (on the files as they stand), then make the 3 again and race them against the pushed sets; the 7 are stamped last
run 8-heal-screen $W/heal_screen_1214.py || stop "healer screen"
( export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
  run 8-heal-druid $H/heal_gear.py druid --spec Restoration --fresh --tiers dungeon,prebis || exit 1
  run 8-heal-shaman $H/heal_gear.py shaman --spec Restoration --fresh --tiers dungeon || exit 1 ) || stop "the healers' sets"
run 8-heal-kot $W/heal_keep_on_tie_1214.py druid:Restoration:dungeon druid:Restoration:prebis shaman:Restoration:dungeon || stop "healer keep-on-tie"
run 8-th-guard $L/tank_heal_guard_1128.py --stamp || stop "tank/heal guard stamps"
# last, so the guard tool's own stamp text does not replace the screen's reason on the 7 lists (it rewrites guard_check on every set it qualifies)
run 8-heal-stamp $W/heal_stamp_screen_1214.py --write || stop "healer stamps (the screen's split moved?)"
run 8-lists-final $R/gear_check.py --lists-final --quiet || stop "lists-final (el-8-lists-final.log)"
say "E-lite part B1 done: stop 4 (gear part)"
rm -f $M/running
