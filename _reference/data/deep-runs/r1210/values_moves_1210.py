"""GearCheck's leveling values (both gear points) in characters/addon/forever-gear-values.json against a git ref (2026-12-11, commit 2's
report): per class, values that matter (at least a tenth of the point's largest value, either version) that moved more than 5%, and the
largest move. Read-only.

    python _reference/data/deep-runs/r1210/values_moves_1210.py [--ref HEAD]
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
F = "_reference/data/characters/addon/forever-gear-values.json"
ref = sys.argv[sys.argv.index("--ref") + 1] if "--ref" in sys.argv else "HEAD"
a = json.loads(subprocess.run(["git", "show", f"{ref}:{F}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout)
b = json.load(open(ROOT / F, encoding="utf-8"))
print(f"GearCheck leveling values, {ref} against the working tree; moves over 5% on values worth at least a tenth of the point's largest\n")
for cls in b["classes"]:
    ea = {e["build"]: e for e in a["classes"][cls]["leveling"]}
    for label in ("standard", "best"):
        n = m = 0
        top = None
        for e in b["classes"][cls]["leveling"]:
            o = ea.get(e["build"])
            if not o:
                continue
            for lv, x in e["levels"].items():
                y = o["levels"].get(lv)
                if not y:
                    continue
                gx = next((g for g in x.get("gear") or [] if g["label"].startswith(label)), None)
                gy = next((g for g in y.get("gear") or [] if g["label"].startswith(label)), None)
                if not gx or not gy:
                    continue
                big = max([abs(t) for t in gx["values"].values()] + [abs(t) for t in gy["values"].values()] + [1e-12])
                for k in set(gx["values"]) | set(gy["values"]):
                    nv, ov = gx["values"].get(k, 0.0), gy["values"].get(k, 0.0)
                    if max(abs(nv), abs(ov)) < 0.1 * big:
                        continue
                    n += 1
                    ch = (nv - ov) / max(abs(nv), abs(ov))
                    if abs(ch) > 0.05:
                        m += 1
                        if top is None or abs(ch) > abs(top[0]):
                            top = (ch, e["spec"], lv, k, ov, nv)
        t = f"; largest {top[1]} L{top[2]} {top[3]} {top[4]:.4f} -> {top[5]:.4f} ({top[0]:+.0%} of the larger)" if top else ""
        print(f"{cls:8s} {label:8s}: {m} of {n} values that matter moved >5%{t}")
