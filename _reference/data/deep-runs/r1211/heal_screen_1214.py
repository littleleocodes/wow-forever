"""E-lite part B, the healers' remake screen (2026-12-14; read-only): would heal_gear, made again under today's code and pool, pick another
Easy or True Pre-BiS set? heal_gear's choice is choose(admissible(today's pool), weights) twice: with the weights at the lab's assumed gear
(the record's "default", measured 2026-12-13 in stage B) and with the weights measured at that first set (the record's weights[tier]).
Both choices are made here on today's pool with the recorded weights; a tier whose file holds neither is "differs" (a remake can move it),
else "same" (a remake would reach the file's set again unless the measured weights move). Prints per spec and tier, slots that differ.
    python _reference/data/deep-runs/r1211/heal_screen_1214.py      -> r1211/heal-screen-1214.json"""
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
HERE = pathlib.Path(__file__).resolve().parent
D = HERE.parents[1]
ROOT = D.parents[1]
sys.path[:0] = [str(D / "heallab"), str(D / "raidsim"), str(D)]
import heal_gear as HG  # noqa: E402

import importlib.util  # noqa: E402
_s = importlib.util.spec_from_file_location("gear_tiers", D / "raidsim" / "gear_tiers.py")
GT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(GT)
HG.GT = GT   # heal_gear's own private copy, as its main() makes it (one module copy per picker)
rec = json.load(open(D / "heallab" / "heal-gear.json", encoding="utf-8"))
gs = GT.load_db(HG.repo())
key = lambda its: [(x or {}).get("id") and ((x or {}).get("id"), (x or {}).get("enchant")) for x in GT.norm17(its)]
out = []
for sk, sp in rec["specs"].items():
    cls = sk.split("|")[0]
    w0 = {k: v["w"] for k, v in sp["weights"]["default"]["weights"].items()}
    for tier in ("dungeon", "prebis"):
        if tier not in sp["sets"]:
            continue
        f = json.load(open(ROOT / sp["sets"][tier]["gear"], encoding="utf-8"))["items"]
        items = HG.admissible(cls, tier, GT.pool_of(tier, gs[1]))
        a, _ = HG.choose(cls, items, w0, tier, gs[1])
        wt = (sp["weights"].get(tier) or {}).get("weights")
        b = HG.choose(cls, items, {k: v["w"] for k, v in wt.items()}, tier, gs[1])[0] if wt else None
        same = key(f) in (key(a), key(b) if b else None)
        near = min((sum(1 for x, y in zip(key(f), key(c)) if x != y) for c in (a, b) if c), default=None)
        out.append({"spec": sk, "tier": tier, "verdict": "same" if same else "differs", "slots_off": near})
        print(f"{'SAME   ' if same else 'DIFFERS'} {sk} {tier}" + ("" if same else f": {near} slots from the nearer choice"))
(HERE / "heal-screen-1214.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(f"{sum(x['verdict'] == 'differs' for x in out)} of {len(out)} healer lists could move in a remake")
