"""R2 (2026-12-10): GearCheck's raid points before (deep-runs/r1210/before/addon-weights.json) and after the re-measure on 14ebe8735: per
class the largest move of any stat value, and every value that moved more than 5%. Values: the bench's weights (DPS per point); a
value under 0.02 is listed by its absolute move only (its relative move is noise). se: the new point's standard error. Read-only."""
import json, sys
R = "F:/wow-forever/_reference/data/"
a = json.load(open(R + "deep-runs/r1210/before/addon-weights.json", encoding="utf-8"))["rows"]
b = json.load(open(R + "raidsim/addon-weights.json", encoding="utf-8"))["rows"]
big, best = [], {}
for k in sorted(b):
    for lab, pb in (b[k].get("points") or {}).items():
        pa = ((a.get(k) or {}).get("points") or {}).get(lab) or {}
        wa, wb, se = pa.get("weights") or {}, pb.get("weights") or {}, pb.get("weights_se") or {}
        for s in sorted(set(wa) | set(wb)):
            x, y = wa.get(s, 0.0), wb.get(s, 0.0)
            rel = (y / x - 1) if abs(x) >= 0.02 else None
            row = (k, lab, s, x, y, rel, se.get(s), pa.get("made"))
            cls = k.split("|")[0]
            key = abs(rel) if rel is not None else 0
            if key > best.get(cls, (0,))[0]:
                best[cls] = (key, row)
            if rel is not None and abs(rel) > 0.05:
                big.append(row)
fmt = lambda r: f"{r[0]} [{r[1]}] {r[2]}: {r[3]:.4f} -> {r[4]:.4f} ({r[5]*100:+.1f}%, se {r[6] or 0:.4f}, old point of {r[7]})"
print("Largest move per class:")
for c in sorted(best):
    print("  " + fmt(best[c][1]))
print(f"\nEvery value that moved more than 5% ({len(big)}):")
for r in sorted(big, key=lambda r: -abs(r[5])):
    print("  " + fmt(r))
