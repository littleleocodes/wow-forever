"""R2 (2026-12-10): the play check before (pin 9d41fb062) and after (14ebe8735), per class, entry and build: fail lists and the
rotation-level fails that changed, and the DPS each build read (3,000 fights, seed 1). Read-only.
    python _reference/data/deep-runs/r1210/play_compare_1210.py [classes]"""
import json, sys, pathlib
D = pathlib.Path(__file__).resolve().parents[2]
a = json.load(open(D / "deep-runs/r1210/before/play-check.json", encoding="utf-8"))
b = json.load(open(D / "raidsim/play-check.json", encoding="utf-8"))
only = sys.argv[1:]
for cls in sorted(set(a) | set(b)):
    if only and cls not in only or not isinstance(b.get(cls), dict): continue
    for ent in sorted(set(a.get(cls, {})) | set(b.get(cls, {}))):
        ea, eb = a.get(cls, {}).get(ent, {}), b.get(cls, {}).get(ent, {})
        if not isinstance(eb, dict): continue
        if ea.get("date") == eb.get("date"): continue      # not re-run
        for key in ("rotation_fail", "fail"):
            if ea.get(key) != eb.get(key) and not isinstance(eb.get(key), dict):
                print(f"{cls}/{ent} {key}: {ea.get(key)} -> {eb.get(key)}")
        for bid in sorted(set(ea.get("builds", {})) | set(eb.get("builds", {}))):
            ra, rb = ea.get("builds", {}).get(bid, {}), eb.get("builds", {}).get(bid, {})
            fa, fb = ra.get("fail") or [], rb.get("fail") or []
            da, db = float(ra.get("dps") or 0), float(rb.get("dps") or 0)
            mv = (db / da - 1) * 100 if da and db else None
            if fa != fb or (mv is not None and abs(mv) > 0.5) or not ra or not rb:
                print(f"{cls}/{ent}/{bid}: dps {da:.1f} -> {db:.1f} ({'' if mv is None else f'{mv:+.2f}%'}); fail {len(fa)} -> {len(fb)}")
                for f in fb:
                    if f not in fa: print(f"    new: {f}")
                for f in fa:
                    if f not in fb: print(f"    gone: {f}")
