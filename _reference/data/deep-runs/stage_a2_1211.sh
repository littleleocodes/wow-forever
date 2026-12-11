#!/usr/bin/env bash
# Stage A, second half (2026-12-11): the no-PvP and rank versions, no faction set (held until the user's answer on Alliance-only lists;
# stage_a_1211.sh's versions and spot markers were set by hand so it ends after the gains check). The six specs whose True Pre-BiS wears a
# Horde-only item go late: their mains would be made again. Then the carried sets against every effect trinket, then the spot test.
# Log r1211/stage-a.log, markers r1211/sa/. Resume: run again.   bash _reference/data/deep-runs/stage_a2_1211.sh
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
export WOW_FOREVER_BEFORE_DIR=F:/wow-forever/_reference/data/deep-runs/r1211/before/tiers
export WOW_FOREVER_PAGE_PICKS=F:/wow-forever/_reference/data/deep-runs/r1211/page-picks-1211.json
unset WOW_FOREVER_GEAR_BUDGET WOW_FOREVER_SIM WOW_FOREVER_MAKER_TARGET
cd F:/wow-forever || exit 1
W=_reference/data/deep-runs/r1211; M=$W/sa
say() { echo "=== $(date +%Y-%m-%d_%H:%M) $*" >> $W/stage-a.log; }
run() { local tag=$1; shift; [ -f $M/$tag ] && return 0
  python -u "$@" > $W/sa-$tag.log 2>&1; local rc=$?
  say "$tag rc=$rc"; [ $rc -eq 0 ] && touch $M/$tag; return $rc; }
stop() { say "STOP: $*"; rm -f $M/running; exit 1; }
[ -f $M/gains-check ] || stop "stage A's first half is not finished (no gains-check marker)"
touch $M/running
say "start, second half (no faction sets)"
v() { local tag=$1; shift; run $tag $W/make_lists_nosides_1211.py "$@" --only prebis --carry --phases nopvp,rank || stop "versions ($tag)"; }
# 2026-12-11 13:10: the specs whose True Pre-BiS wears the Arcanite Dragonling (60-minute use, Engineering 300 to wear) wait behind the
# others: the Delegator has the question whether it may stay on the lists.
v v2-druid-balance druid --spec Balance
v v2-rogue-combat rogue --spec Combat
v v2-warlock-aff warlock --spec Affliction
v v2-warrior warrior
v v2-hunter-horde hunter --spec Survival Marksmanship
v v2-rogue-horde rogue --spec "Hybrid Assassination/Subtlety"
v v2-mage mage
v v2-paladin paladin
v v2-hunter-bm hunter --spec "Beast Mastery" "Hybrid Beast Mastery/Marksmanship" "Hybrid Beast Mastery/Survival"
v v2-rogue rogue --spec Assassination Subtlety "Hybrid Assassination/Combat"
v v2-warlock warlock --spec "Hybrid Affliction/Destruction" Demonology Destruction
v v2-druid druid --spec "Feral Combat"
v v2-shaman shaman
v v2-priest priest
run carried-effects $W/carried_effects_1211.py || stop "the carried sets against the effect trinkets"
run spot2 $W/carry_spot_1211.py || stop "the carried sets' spot test"
rm -f $M/running
say "second half done: only the faction sets are left (held)"
