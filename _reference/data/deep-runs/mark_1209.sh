#!/usr/bin/env bash
# mark_1209.sh (2026-12-09, stage D item 1, page-audit R35): after the Hunter's Mark patch's removal (rank 4, +90, stands; aura checks on
# 14325), the checks and the hunter page records on pin 9d41fb062: the flags bench and its record, apl_validate (hunter, both modes), the
# hunter play check, then page_setting.py hunter (each pick in its True Pre-BiS set, full raid, 10,000 fights, seeds 1 and 2).
# Writes records only, no build and no page; the records before are in deep-runs/r1209/mark-before/. Run through gm.sh.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
L=_reference/data/deep-runs/r1209
step() { echo "$(date +%F_%H:%M:%S) $*" >> $L/mark-progress.log; }
step start
python -u _reference/data/raidsim/flags_bench.py --build --write > $L/mark-flags.log 2>&1; step "flags exit $?"
python -u _reference/data/raidsim/apl_validate.py hunter --write > $L/mark-aplv.log 2>&1; step "apl_validate exit $?"
python -u _reference/data/raidsim/apl_validate.py hunter --all-talents --write > $L/mark-aplv-all.log 2>&1; step "apl_validate all exit $?"
python -u _reference/data/raidsim/play_check.py hunter --write > $L/mark-play.log 2>&1; step "play_check exit $?"
python -u _reference/data/raidsim/page_setting.py hunter > $L/mark-page.log 2>&1; step "page_setting exit $?"
step DONE
