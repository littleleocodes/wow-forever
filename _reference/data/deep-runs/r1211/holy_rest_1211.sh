#!/usr/bin/env bash
export PATH="/usr/bin:/bin:$PATH" PYTHONIOENCODING=utf-8
cd F:/wow-forever/_reference/data
W=deep-runs/r1211
python -u $W/holy_weights_1211.py > $W/holy-weights.log 2>&1
python -u heallab/filler_pass.py paladin --build holy-ml-heal --runs 200 --jobs 11 > $W/holy-filler.log 2>&1
python -u heallab/rotation_opt.py paladin --build holy-ml-heal --jobs 11 > $W/holy-policy.log 2>&1
echo "=== all done $(date)" >> $W/holy-policy.log
