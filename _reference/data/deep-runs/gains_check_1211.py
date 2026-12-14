"""The standing check after a lists phase (the audit session's ruling of 2026-11-25; it caught Balance and Marksmanship that morning): from
deep-runs/r1211/remake-gains-1211.json, every main set against its before-lane base, re-filled until wearable, at 12,000 fights on seeds 1 and 2.
A set below its base on both seeds stops the lane before the later phases (exit 1), listed with both numbers; a row with no wearable base
is listed too."""
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
rows = json.load(open(HERE / "r1211" / os.environ.get("WOW_FOREVER_GAINS_FILE", "remake-gains-1211.json"), encoding="utf-8"))   # (2026-12-12) stage B: its own file
below = [r for r in rows if r.get("gain") and r["gain"][0] < 0 and r["gain"][1] < 0]
nobase = [r for r in rows if r.get("note")]
print(f"gains check: {len(rows)} rows; below the before-lane base on both seeds: {len(below)}; no wearable base: {len(nobase)}")
for r in below:
    print(f"  BELOW {r['class']} {r['spec']} {r['list']}: {r['gain'][0]:+.2%} / {r['gain'][1]:+.2%} ({r['dps']})")
for r in nobase:
    print(f"  NOTE {r['class']} {r['spec']} {r['list']}: {r['note']}")
sys.exit(1 if below else 0)
