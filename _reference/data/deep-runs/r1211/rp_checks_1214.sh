#!/usr/bin/env bash
# Re-pin step 1 (2026-12-14, the Delegator's order; plan r1211/repin-plan-1214.md): the pin test's checks against the worktree at
# 3e9640d89 (~/.wow-forever-tools/wowsims-forever-r1214, patched bench built there). Read only: no --write anywhere; each tool logs to
# r1211/rp-1-<tool>.log, the summary to r1211/rp-1-checks.log.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
cd F:/wow-forever || exit 1
D=_reference/data; R=$D/raidsim; W=$D/deep-runs/r1211
WT="$(cd ~/.wow-forever-tools/wowsims-forever-r1214 && pwd -W)"
S=$W/rp-1-checks.log
: > $S
one() { local tag=$1; shift; echo "=== $(date +%H:%M) $tag" >> $S
  "$@" > $W/rp-1-$tag.log 2>&1; local rc=$?; echo "    rc=$rc" >> $S; }
one apl_validate env WOW_FOREVER_SIM="$WT" python -u $R/apl_validate.py --all-talents --repo "$WT"
one spec_check python -u $R/spec_check.py --repo "$WT"
one options_check python -u $R/options_check.py --repo "$WT"
one gear_check env WOW_FOREVER_SIM="$WT" python -u $R/gear_check.py
one gear_check_pool env WOW_FOREVER_SIM="$WT" python -u $R/gear_check.py --pool
one reconvert env WOW_FOREVER_SIM="$WT" python -u $D/deep-runs/reconvert_upstream_1204.py
echo "=== $(date +%H:%M) done" >> $S
