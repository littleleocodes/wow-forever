"""The eight-class confirmation run (2026-12-09, stage D; rerace_1209.sh): every non-hunter page record and play-check verdict against
the copies taken before (deep-runs/r1209/rerace-before/). Every number should reproduce exactly (the Hunter's Mark patch touched only the
hunter); anything else is a finding. Read only; prints a summary and exits 1 on any difference."""
import json
import pathlib
import sys

ROOT = pathlib.Path("F:/wow-forever")
B = ROOT / "_reference/data/deep-runs/r1209/rerace-before"
CLASSES = ["druid", "warrior", "mage", "paladin", "priest", "rogue", "shaman", "warlock"]
bad = 0
for c in CLASSES:
    for f in sorted((B / c).glob("*-page.json")):
        a = json.load(open(f, encoding="utf-8"))
        b = json.load(open(ROOT / c / "research/raid/raidsim" / f.name, encoding="utf-8"))
        ka = {r["label"]: (r.get("dps") or r.get("value")) for r in a["results"]}
        kb = {r["label"]: (r.get("dps") or r.get("value")) for r in b["results"]}
        diff = [(k, ka[k], kb.get(k)) for k in ka if ka[k] != kb.get(k)] + [(k, None, kb[k]) for k in kb if k not in ka]
        stamp = b["sim"].get("patch_hash")
        print(f"{c} {f.name}: {len(ka)} rows, {len(diff)} differ, stamp {a['sim'].get('patch_hash')} -> {stamp}")
        for d in diff:
            print("    DIFF", d)
        bad += len(diff)
pa = json.load(open(B / "play-check.json", encoding="utf-8"))
pb = json.load(open(ROOT / "_reference/data/raidsim/play-check.json", encoding="utf-8"))
for c in CLASSES:
    for e, v in (pa.get(c) or {}).items():
        w = (pb.get(c) or {}).get(e) or {}
        for bid, x in v["builds"].items():
            y = (w.get("builds") or {}).get(bid)
            if y is None:
                print(f"    PLAY MISSING {c} {e} {bid}")
                bad += 1
                continue
            for k in ("dps", "fail", "never_cast", "zero_talents", "casts_by_id"):
                if x.get(k) != y.get(k):
                    print(f"    PLAY DIFF {c} {e} {bid} {k}: {str(x.get(k))[:120]} -> {str(y.get(k))[:120]}")
                    bad += 1
print("differences:", bad)
sys.exit(1 if bad else 0)
