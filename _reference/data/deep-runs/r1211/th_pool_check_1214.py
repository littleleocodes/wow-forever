"""E-lite part B, the 17 tank and healer list files on an older maker_fp (the Delegator, 2026-12-14, stop 3 item 2): read-only. Each file
whose maker_fp is not today's (tank-gear.json, heal-gear.json) is run through today's list guard (gear_tiers.list_guard: today's pool,
the Alliance-only lists, the 30-minute use rule, the raids' items by today's sources, the enchant pool). A file with no refusal is a
"pass" (the lane stamps it), else a "remake" (tank_gear / heal_gear under today's code, then confirm and keep-on-tie on two seeds).
    python _reference/data/deep-runs/r1211/th_pool_check_1214.py      -> r1211/th-pool-1214.json"""
import argparse
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
HERE = pathlib.Path(__file__).resolve().parent
D = HERE.parents[1]
ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
import maker_fp as MF  # noqa: E402

R = GT.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
F1 = MF.fingerprint()
files = []
for cls, t in json.load(open(D / "raidsim" / "tank-gear.json", encoding="utf-8")).items():
    for tier, g in (t.items() if isinstance(t, dict) else []):
        if isinstance(g, dict) and g.get("gear"):
            files.append(("tank", cls, cls, tier, g["gear"]))
for sk, sp in json.load(open(D / "heallab" / "heal-gear.json", encoding="utf-8")).get("specs", {}).items():
    for tier, g in (sp.get("sets") or {}).items():
        if g.get("gear"):
            files.append(("heal", sk.split("|")[0], sk, tier, g["gear"]))
out = []
for role, cls, key, tier, gear in files:
    p = ROOT / gear
    if not p.exists() or tier not in ("dungeon", "prebis", "bis"):
        continue
    fd = json.load(open(p, encoding="utf-8"))
    if fd.get("maker_fp") == F1 or not fd.get("rules"):
        continue
    bad = GT.list_guard(fd["items"], tier, db, zones, repo, cls=cls)
    out.append({"role": role, "spec": key, "tier": tier, "file": gear, "maker_fp": fd.get("maker_fp"),
                "verdict": "remake" if bad else "pass", "refused": bad})
    print(f"{'REMAKE' if bad else 'PASS  '} {role} {key} {tier} ({fd.get('maker_fp')})" + ("".join(f"\n        {b}" for b in bad)))
(HERE / "th-pool-1214.json").write_text(json.dumps({"fingerprint": F1, "files": out}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"{len(out)} files: {sum(x['verdict'] == 'pass' for x in out)} pass, {sum(x['verdict'] == 'remake' for x in out)} to make again")
