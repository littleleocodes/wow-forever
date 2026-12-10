"""R2 (2026-12-10): every page record before (pin 9d41fb062, deep-runs/r1210/before/) and after (14ebe8735): each build's page number,
moves over 0.5%, and the order of the top two of each entry. Read-only.  python _reference/data/deep-runs/r1210/page_compare_1210.py"""
import json, glob, pathlib
ROOT = pathlib.Path("F:/wow-forever"); B = ROOT / "_reference/data/deep-runs/r1210/before"
rows = []
for f in sorted(glob.glob(str(ROOT / "*/research/raid/raidsim/*-page.json"))):
    rel = pathlib.Path(f).relative_to(ROOT).as_posix(); bf = B / rel.replace("/", "_")
    if not bf.exists(): print("NEW", rel); continue
    a, b = json.load(open(bf, encoding="utf-8")), json.load(open(f, encoding="utf-8"))
    na = {r["label"]: r["dps"]["page"] for r in a["results"] if r.get("dps")}
    nb = {r["label"]: r["dps"]["page"] for r in b["results"] if r.get("dps")}
    sb = {r["label"]: r["dps"] for r in b["results"] if r.get("dps")}
    ta = sorted(na, key=na.get, reverse=True)[:2]; tb = sorted(nb, key=nb.get, reverse=True)[:2]
    ent = f"{b['class']}/{b['entry']}"
    if ta[:1] != tb[:1]: print(f"TOP CHANGED {ent}: {ta} -> {tb}")
    for k in sorted(set(na) | set(nb)):
        x, y = na.get(k), nb.get(k)
        if x is None or y is None: print(f"  {ent} {k}: {x} -> {y}"); continue
        mv = (y / x - 1) * 100
        rows.append(mv)
        if abs(mv) > 0.5:
            s = sb[k]; print(f"  {ent} {k}: {x:.1f} -> {y:.1f} ({mv:+.2f}%) seeds {s.get('seed1', 0):.1f}/{s.get('seed2', 0):.1f}")
print(f"{len(rows)} numbers compared; {sum(abs(m) > 0.5 for m in rows)} moved more than 0.5%; max |move| {max(map(abs, rows)):.2f}%")
