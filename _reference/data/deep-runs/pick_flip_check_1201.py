"""The boss-rule lane's flip stop (2026-12-01, the audit session's GO): every pick of the pick table rebuilt after the forced and normal passes
(m1125/pick-table-1201.json) against the table before the lane (m1125/pick-table-1201.before-boss.json). A spec whose pick build or entry
changed is a flip: listed, exit 1 (the lane stops for the audit session). Read-only."""
import json
import pathlib
import sys

M = pathlib.Path(__file__).resolve().parent / "m1125"
a = json.load(open(M / "pick-table-1201.before-boss.json", encoding="utf-8"))["table"]
b = json.load(open(M / "pick-table-1201.json", encoding="utf-8"))["table"]
flips = []
for k in sorted(set(a) | set(b)):
    pa, pb = (a.get(k) or {}).get("pick") or {}, (b.get(k) or {}).get("pick") or {}
    if (pa.get("build"), pa.get("entry")) != (pb.get("build"), pb.get("entry")):
        flips.append(f"{k}: {pa.get('build')} ({pa.get('entry')}) -> {pb.get('build')} ({pb.get('entry')})")
print(f"{len(b)} picks, {len(flips)} flips")
for f in flips:
    print("FLIP", f)
sys.exit(1 if flips else 0)
