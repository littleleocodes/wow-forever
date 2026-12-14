#!/usr/bin/env bash
# E-lite's push step (2026-12-14). Run only on the Delegator's word, with the exact commit it names as verified:
#   bash _reference/data/deep-runs/r1211/push_step_1214.sh <commit>
# 0. the freshness gate (raidsim/fresh_gate.py --commit <commit>) passes;
# 1. the commit descends from origin/main (no force push, ever);
# 2. the pick table of the commit's own pages is saved beside the push (save_pushed_picks_1214.py: r1211/pushed-picks/
#    pick-table-<commit>.json), before the push, so a push never leaves without its baseline (the Delegator, after stop 2);
# 3. git push origin <commit>:main, then the ls-remote line for the report.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
c=${1:?the commit the Delegator named}
cd F:/wow-forever || exit 1
git fetch origin || exit 1
# (2026-12-14, the Delegator's cleanup brief, item 1) the freshness gate first: every stale check, and the checked files must be the commit's
python -u _reference/data/raidsim/fresh_gate.py --commit "$c" || { echo "STOP: the freshness gate failed for $c"; exit 1; }
git merge-base --is-ancestor origin/main "$c" || { echo "STOP: $c does not descend from origin/main"; exit 1; }
# (2026-12-14, the Delegator's hold: _reference/dps-rankings.md had kept Horde sources and Pix without the Reals) the faction and currency
# rules on every class page and every README-linked page, fatal; they read the working tree, so HEAD must be the commit pushed
[ "$(git rev-parse HEAD)" = "$(git rev-parse "$c")" ] || { echo "STOP: HEAD is not $c (the page checks read the working tree)"; exit 1; }
PYTHONIOENCODING=utf-8 python -u _reference/data/page_lint.py > /dev/null || { echo "STOP: page_lint's faction or currency rule failed"; exit 1; }
PYTHONIOENCODING=utf-8 python -u _reference/data/deep-runs/r1211/currency_check_1214.py --pages --fatal || { echo "STOP: currency_check failed"; exit 1; }
python -u _reference/data/deep-runs/r1211/save_pushed_picks_1214.py "$c" || { echo "STOP: no pick table for $c"; exit 1; }
git push origin "$c":main || exit 1
git ls-remote origin refs/heads/main
