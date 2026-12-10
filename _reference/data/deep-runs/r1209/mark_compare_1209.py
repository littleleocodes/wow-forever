"""Hunter page records before (deep-runs/r1209/mark-before/, rank 3 patched) and after the Hunter's Mark patch's removal (2026-12-09,
stage D item 1): every build of each hunter entry, page number and both seeds, and the play check's verdicts. Read only."""
import json
import pathlib

ROOT = pathlib.Path("F:/wow-forever")
B = ROOT / "_reference/data/deep-runs/r1209/mark-before"
A = ROOT / "hunter/research/raid/raidsim"
for f in sorted(A.glob("*-page.json")):
    before = {r["label"]: r for r in json.load(open(B / f.name, encoding="utf-8"))["results"]}
    after = json.load(open(f, encoding="utf-8"))
    print(f"== {after['entry']} ({after.get('date')})")
    for r in sorted(after["results"], key=lambda x: -x["dps"]["page"]):
        o = before.get(r["label"])
        ob = o["dps"]["page"] if o else None
        d = f"{r['dps']['page'] / ob - 1:+.2%}" if ob else "new"
        print(f"  {r['label']:<42} {ob if ob else '-':>8} -> {r['dps']['page']:>8.2f} ({d}); seeds {r['dps']['seed1']:.1f} / "
              f"{r['dps']['seed2']:.1f}; mark casts {r.get('raid_spell_casts', {}).get('14325', 0)}")
pc_b = json.load(open(B / "play-check.json", encoding="utf-8")).get("hunter", {})
pc_a = json.load(open(ROOT / "_reference/data/raidsim/play-check.json", encoding="utf-8")).get("hunter", {})
print("play check:", {k: (v.get("verdict") if isinstance(v, dict) else v) for k, v in pc_a.items()} if isinstance(pc_a, dict) else pc_a)
