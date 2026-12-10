"""Arcea's profession paths, dry (2026-12-09, stage D; the Delegator: "run it DRY and send me the old and new path costs"): plan.py on a
scratch copy of _characters/arcea (no refresh from Blizzard, nothing in the real folder written, nothing published), once with the
game's hotfixed reagents and once without (WOW_FOREVER_NO_HOTFIX_REAGENTS=1), at the same hour's prices. Prints, per profession, the
known-only path and the path with recipes to learn: total, where it stops, and each step.

    python arcea_paths_dry_1209.py <scratch dir> [--no-hotfix]
"""
import json
import os
import pathlib
import shutil
import sys

DATA = pathlib.Path(__file__).resolve().parents[2]
ROOT = DATA.parents[1]
scratch = pathlib.Path(sys.argv[1])
if "--no-hotfix" in sys.argv:
    os.environ["WOW_FOREVER_NO_HOTFIX_REAGENTS"] = "1"
dst = scratch / "arcea"
if dst.exists():
    shutil.rmtree(dst)
shutil.copytree(ROOT / "_characters" / "arcea", dst)
sys.path[:0] = [str(DATA / "characters"), str(DATA)]
import plan  # noqa: E402

plan.char_dir = lambda name: scratch / name.lower()
sys.argv = ["plan.py", "arcea", "--no-refresh"]
try:
    plan.main()
except SystemExit as e:
    if e.code not in (None, 0):
        raise
known = {}
tri = plan.PF.thresholds()
for p in plan.CTX.get("professions") or []:
    if p.get("capped"):
        continue
    groups, stop, mats = plan.PF.skill_plan(p["name"], p["skill"], p["cap"], plan.RECIPES, tri, plan.unit_price, sell=plan.resale)
    known[p["name"]] = {"total": sum(c for *_, c in groups), "stop": stop,
                        "steps": [(a, b, r["name"], round(n, 1), round(c)) for a, b, r, n, c in groups]}
out = {"hotfix": os.environ.get("WOW_FOREVER_NO_HOTFIX_REAGENTS") != "1", "professions": plan.CTX.get("professions"),
       "learn_paths": plan.CTX.get("learn_paths"), "known_only": known}
tag = "hotfix" if out["hotfix"] else "base"
(scratch / f"paths-{tag}.json").write_text(json.dumps(out, indent=1, default=str) + "\n", encoding="utf-8")
for p in out["professions"] or []:
    print(f"{tag} {p['name']} {p['skill']}->{p.get('stop')} of {p['cap']}: total {p.get('total')}")
print(tag, "learn paths:", out["learn_paths"])
for k, v in known.items():
    print(f"{tag} known-only {k}: total {v['total']:.0f} stop {v['stop']}")
    for s in v["steps"]:
        print("   ", s)
