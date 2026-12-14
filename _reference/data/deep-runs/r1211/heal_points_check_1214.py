"""Every heal gear point of GearCheck's values file carries output, output_per_point and pct_per_point (the Delegator, 2026-12-14: the
heal values had stood in the 2026-12-01 sets, and addon_values left 8 of 10 points without them). Reads the working tree's
characters/addon/forever-gear-values.json; with --pushed it also lists origin/main's state. Fatal (exit 1) when a point lacks a field,
unless --allow names it as class|spec|label. Read only."""
import argparse
import json
import pathlib
import subprocess
import sys

DATA = pathlib.Path(__file__).resolve().parents[2]
F = DATA / "characters" / "addon" / "forever-gear-values.json"
FIELDS = ("output", "output_per_point", "pct_per_point")


def points(d):
    for cls, c in d["classes"].items():
        for e in c.get("heal") or []:
            for g in e.get("gear") or []:
                yield f"{cls}|{e['spec']}|{g['label']}", g


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pushed", action="store_true")
    ap.add_argument("--allow", nargs="*", default=[])
    a = ap.parse_args()
    if a.pushed:
        t = subprocess.run(["git", "-C", str(DATA), "show", "origin/main:_reference/data/characters/addon/forever-gear-values.json"],
                           capture_output=True, text=True, encoding="utf-8", check=True).stdout
        pp = list(points(json.loads(t)))
        print(f"pushed: {sum(all(k in g for k in FIELDS) for _, g in pp)} of {len(pp)} heal points carry the fields")
    pts = list(points(json.load(open(F, encoding="utf-8"))))
    bad = [(k, [f for f in FIELDS if f not in g]) for k, g in pts if not all(f in g for f in FIELDS)]
    print(f"now: {len(pts) - len(bad)} of {len(pts)} heal points carry the fields")
    for k, g in pts:
        if all(f in g for f in FIELDS):
            print(f"  {k}: output {g['output']}, per point {g['output_per_point']}, {g['pct_per_point']} of it a point")
    fatal = [b for b in bad if b[0] not in a.allow]
    for k, m in bad:
        print(f"  {'FAIL' if (k, m) in fatal else 'named'} {k}: lacks {', '.join(m)}")
    sys.exit(1 if fatal else 0)


if __name__ == "__main__":
    main()
