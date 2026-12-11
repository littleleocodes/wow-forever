#!/usr/bin/env bash
# repin_checks_1211.sh (2026-12-11, the combined gear run): the checks every re-pin runs, on the pin 3f7c259bc
# (CLAUDE.md "A fresh setup builds the pinned simulator commit", _reference/repin-checklist.md "At the pin move"),
# then the data lint after the talent export and the text pull. Read-only toward pages; writes the check records.
# Log deep-runs/r1211/repin-checks-1211.log. Run through gm.sh (gaming mode) while the game is open.
cd F:/wow-forever || exit 1
export PATH="/usr/bin:/bin:$PATH"
export PYTHONIOENCODING=utf-8
unset WOW_FOREVER_SIM
D=_reference/data
R=$D/raidsim
LOG=$D/deep-runs/r1211/repin-checks-1211.log
step() { echo "##### $(date +%F_%H:%M) $*" >> $LOG; "$@" >> $LOG 2>&1; echo "=== $(date +%F_%H:%M) rc=$? $*" >> $LOG; }
step python -u $R/spec_check.py --all-checkouts
step python -u $R/config_check.py
step python -u $R/options_check.py --write
step python -u $R/gear_check.py --quiet
step python -u $R/apl_validate.py --all-talents --write
step python -u $R/flags_bench.py --build --write
step python -u $R/stats_bench.py --build
step python -u $R/sim_value_audit.py --write
step python -u $R/spelldata_diff.py 14ebe873517b589d00a5c90f7911e1a527eb0bae 3f7c259bc6cba353338670cf325c3881618aea1f --write
step python -u $D/client_gap.py --write
step python -u -c "import sys; sys.path[:0]=['$R']; import apl_opt as A; print('hand_priced_unlisted:', A.hand_priced_unlisted())"
step python -u $D/fightlab/module_lint.py --write
step python -u $D/guides.py --check --write
step python -u $D/deep-runs/reconvert_upstream_1204.py
echo "=== $(date +%F_%H:%M) all checks done" >> $LOG
