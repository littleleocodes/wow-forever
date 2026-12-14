#!/usr/bin/env bash
# Re-pin step 2, the switch (2026-12-14, the Delegator: "Switch now to 3e9640d89, in stop 1's order"). Run after setup.py --update put the
# clone and the patched bench on 3e9640d89 (rp-2-setup-update.log). In order: the official rotations re-converted (--write), the enchant
# reagents extracted again from the pin's database (bind_types: the client's craft of the effect, rp-2-reagent-full.log), the staged
# 71427 spell pull renamed to a -live- folder and applied (build_forever_spells), module_lint and sim_value_audit written, then
# apl_validate --all-talents --write, spec_check, options_check, flags_bench and flags_check, gear_check (and --pool), client_gap --write.
# Each tool logs to r1211/rp-2-<tag>.log, the summary to r1211/rp-2-switch.log; a failed step stops the script.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONIOENCODING=utf-8 WOW_FOREVER_NO_RACIALS=1
unset WOW_FOREVER_SIM
cd F:/wow-forever || exit 1
D=_reference/data; R=$D/raidsim; W=$D/deep-runs/r1211
S=$W/rp-2-switch.log
: > $S
one() { local tag=$1; shift; echo "=== $(date +%H:%M) $tag" >> $S
  "$@" < /dev/null > $W/rp-2-$tag.log 2>&1; local rc=$?; echo "    rc=$rc" >> $S
  if [ $rc -ne 0 ] && [ "${SOFT:-}" != 1 ]; then echo "STOP at $tag" >> $S; exit 1; fi; }
one reconvert python -u $D/deep-runs/reconvert_upstream_1204.py --write
one reagents python -u $R/bind_types.py --extract-enchant-reagents "$(cd ~/.wow-forever-tools/wago && pwd -W)" --build 1.60.1.71037
if [ -d $D/raw/2026-12-14-staged-71427 ]; then
  git mv $D/raw/2026-12-14-staged-71427 $D/raw/2026-12-14-live-71427 >> $S 2>&1 || { echo "STOP at the pull rename" >> $S; exit 1; }
fi
one spells python -u $D/build_forever_spells.py
SOFT=1 one module_lint python -u $D/fightlab/module_lint.py --write
SOFT=1 one sim_value_audit python -u $R/sim_value_audit.py --write
SOFT=1 one apl_validate python -u $R/apl_validate.py --all-talents --write
SOFT=1 one spec_check python -u $R/spec_check.py
SOFT=1 one options_check python -u $R/options_check.py --write
SOFT=1 one flags_bench python -u $R/flags_bench.py --build --write
SOFT=1 one gear_check python -u $R/gear_check.py
SOFT=1 one gear_check_pool python -u $R/gear_check.py --pool
SOFT=1 one client_gap python -u $D/client_gap.py --write
echo "=== $(date +%H:%M) done" >> $S
