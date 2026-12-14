"""The GearCheck unit test (2026-12-14, the Delegator; addon_values.unit_score): Retribution's raid entry reads in attack power, and
every other entry of the values file has the unit it had in the pushed be62bb94 (raid, heal, tank and leveling entries alike).
Exit 1 on a failure.

    python _reference/data/characters/addon_unit_test.py [<base commit>]
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
REL = "_reference/data/characters/addon/forever-gear-values.json"
PINNED = {("paladin", "raid", "retribution-unsealed-wrath-raid"): "attack_power"}


def units(d):
    out = {}
    for cls, c in d["classes"].items():
        for kind, ents in c.items():
            if not isinstance(ents, list):
                continue
            for e in ents:
                if not isinstance(e, dict):
                    continue
                key = (cls, kind, e.get("build") or e.get("slug") or e.get("spec"))
                if "unit" in e:
                    out[key] = e["unit"]
                for lvl, x in (e.get("levels") or {}).items():
                    if isinstance(x, dict) and "unit" in x:
                        out[key + (lvl,)] = x["unit"]
    return out


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "be62bb94"
    old = units(json.loads(subprocess.run(["git", "-C", str(ROOT), "show", f"{base}:{REL}"], capture_output=True, text=True,
                                          encoding="utf-8").stdout))
    new = units(json.load(open(ROOT / REL, encoding="utf-8")))
    bad = []
    for k, want in PINNED.items():
        if new.get(k) != want:
            bad.append(f"{k}: {new.get(k)}, wanted {want}")
    for k in sorted(set(old) | set(new), key=str):
        if k in PINNED:
            continue
        if old.get(k) != new.get(k):
            bad.append(f"{k}: {old.get(k)} at {base}, {new.get(k)} now")
    for b in bad:
        print("FAIL", b)
    print(f"{len(new)} entries; {len(PINNED)} pinned; {len(bad)} failures")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
