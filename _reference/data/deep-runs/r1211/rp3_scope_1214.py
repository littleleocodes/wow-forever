"""rp3_scope_1214.py (re-pin step 3, the Delegator's go of 2026-12-14): what the pin's item database moved, which list sets hold it, which
make_lists states step 3 clears so those sets are made again (maker_fp and the raid fingerprint do not hold the pin, so every state reads
current).

    python _reference/data/deep-runs/r1211/rp3_scope_1214.py <db.json at the old pin> <db.json at 3e9640d89> [--reset]

Kinds of change, per item of both databases: proc rate or item effects; phase; scaling or area; a drop source in Molten Core lost; and the
hand-coded effects new at the pin (Prism of Duality and four others). A new source alone is not a change of any set's number and stays out.
Writes r1211/rp3-scope.json: per file the reasons, the remade files by maker, the state keys to clear. --reset clears them in
deep-runs/make-lists-state.json (a copy first: r1211/make-lists-state.before-rp3.json; a second --reset keeps that copy)."""
import collections
import glob
import json
import os
import pathlib
import shutil
import sys

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
ROOT = D.parents[1]
TIERS_DIR = D / "raidsim" / "gear_sets" / "forever" / "tiers"
STATE = D / "deep-runs" / "make-lists-state.json"
OUT = H / "rp3-scope.json"
NEW_CODE = {278304, 278229, 278224, 278216, 280207}   # hand-coded item effects new at 3e9640d89 (Prism of Duality ...)
MC = 2717

# the damage specs whose True BiS main is remade, by file stem -> make_lists spec name
BIS_SPECS = {
    "hunter-beast-mastery": ("hunter", "Beast Mastery"), "hunter-hybrid-beast-mastery-marksmanship": ("hunter", "Hybrid Beast Mastery/Marksmanship"),
    "hunter-hybrid-beast-mastery-survival": ("hunter", "Hybrid Beast Mastery/Survival"), "hunter-survival": ("hunter", "Survival"),
    "mage-fire": ("mage", "Fire"), "mage-frost": ("mage", "Frost"), "mage-hybrid-arcane-frost": ("mage", "Hybrid Arcane/Frost"),
    "mage-hybrid-fire-frost": ("mage", "Hybrid Fire/Frost"), "paladin-hybrid-holy-retribution": ("paladin", "Hybrid Holy/Retribution"),
    "paladin-hybrid-protection-retribution": ("paladin", "Hybrid Protection/Retribution"), "paladin-retribution": ("paladin", "Retribution"),
    "priest-shadow": ("priest", "Shadow"), "rogue-hybrid-assassination-combat": ("rogue", "Hybrid Assassination/Combat"),
    "shaman-elemental": ("shaman", "Elemental"), "warlock-affliction": ("warlock", "Affliction"), "warlock-destruction": ("warlock", "Destruction"),
    "warlock-hybrid-affliction-destruction": ("warlock", "Hybrid Affliction/Destruction"), "warrior-arms": ("warrior", "Arms")}
HEALERS = {"druid-restoration", "priest-discipline", "priest-holy", "shaman-restoration"}
TANK_STEMS = ("druid-feral-combat-tank", "warrior-protection", "paladin-protection")   # raidsim/tank-gear.json's sets


def kinds(o, n):
    A = {x["id"]: x for x in o["items"]}
    B = {x["id"]: x for x in n["items"]}
    cat = collections.defaultdict(set)
    for i in A:
        if i not in B:
            continue
        a, b = A[i], B[i]
        if a.get("procRate") != b.get("procRate") or a.get("itemEffects") != b.get("itemEffects"):
            cat["proc"].add(i)
        if a.get("phase") != b.get("phase"):
            cat["phase"].add(i)
        if a.get("scalingOptions") != b.get("scalingOptions") or a.get("areaTypes") != b.get("areaTypes"):
            cat["stats/area"].add(i)
        za = {s["drop"].get("zoneId") for s in a.get("sources", []) if "drop" in s}
        zb = {s["drop"].get("zoneId") for s in b.get("sources", []) if "drop" in s}
        if MC in za - zb:
            cat["MC-left"].add(i)
    cat["new-code-effect"] |= NEW_CODE
    return cat, B


def main():
    old, new = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3])
    cat, B = kinds(old, new)
    files = {}
    for f in sorted(glob.glob(str(TIERS_DIR / "*.gear.json"))):
        stem = os.path.basename(f).replace(".gear.json", "")
        why = set()
        for it in json.load(open(f, encoding="utf-8")).get("items", []):
            for c, s in cat.items():
                if it.get("id") in s:
                    why.add(f"{c}: {(B.get(it['id']) or {}).get('name')}")
        if why:
            files[stem] = sorted(why)
    remade, keys, runs = {}, [], []

    def add(stem, how):
        remade[stem] = how

    for stem, (cls, spec) in BIS_SPECS.items():
        if stem + "-bis" not in files:
            raise SystemExit(f"rp3_scope: {stem}-bis holds no changed item: the scope list is stale")
        keys.append(f"{cls}|{spec}|true@bis")
        for v in ("bis", "bis-nopvp", "bis-rank"):
            add(f"{stem}-{v}", f"make_lists {cls} --spec '{spec}' --only bis")
    for stem, cls, spec in (("paladin-retribution", "paladin", "Retribution"),
                            ("paladin-hybrid-protection-retribution", "paladin", "Hybrid Protection/Retribution"),
                            ("warrior-arms", "warrior", "Arms")):
        keys.append(f"{cls}|{spec}|true@prebis")
        for v in ("prebis", "prebis-nopvp", "prebis-rank"):
            add(f"{stem}-{v}", f"make_lists {cls} --spec '{spec}' --only prebis")
    keys.append("warrior|Fury two-hander|true")
    add("warrior-fury-two-hander-prebis", "make_lists --variant warrior:2h")
    # versions touched while their main is not remade (the Delegator: remade, nopvp with rank after it)
    for stem, cls, spec, half in (("mage-arcane", "mage", "Arcane", "bis"), ("rogue-combat", "rogue", "Combat", "bis"),
                                  ("rogue-hybrid-assassination-subtlety", "rogue", "Hybrid Assassination/Subtlety", "bis"),
                                  ("shaman-hybrid-elemental-enhancement", "shaman", "Hybrid Elemental/Enhancement", "bis"),
                                  ("shaman-elemental", "shaman", "Elemental", "prebis")):
        if f"{stem}-{half}-nopvp" not in files:
            raise SystemExit(f"rp3_scope: {stem}-{half}-nopvp holds no changed item: the scope list is stale")
        keys.append(f"{cls}|{spec}|nopvp@{half}")
        for v in (f"{half}-nopvp", f"{half}-rank"):
            add(f"{stem}-{v}", f"make_lists {cls} --spec '{spec}' --only {half} --phases nopvp,rank")
    for stem in HEALERS:
        add(f"{stem}-bis", "heal_gear --fresh --tiers bis")
    for stem in TANK_STEMS:
        for t in ("dungeon", "prebis", "bis"):
            if (TIERS_DIR / f"{stem}-{t}.gear.json").exists():
                add(f"{stem}-{t}", "tank_gear --tiers dungeon,prebis,bis --fresh-standard")
    st = json.load(open(STATE, encoding="utf-8"))
    missing = [k for k in keys if k not in st]
    if missing:
        raise SystemExit(f"rp3_scope: state keys not found: {missing}")
    unmade = sorted(s for s in files if s not in remade)
    rel = lambda s: (TIERS_DIR / f"{s}.gear.json").relative_to(ROOT).as_posix()   # noqa: E731
    rec = {"made": "2026-12-14", "db_old": sys.argv[1], "db_new": sys.argv[2],
           "counts": {"changed_items": {c: len(s) for c, s in cat.items()}, "files_touched": len(files), "remade": len(remade),
                      "touched_not_remade": len(unmade), "state_keys": len(keys)},
           "files": files, "remade": remade, "remade_files": [rel(s) for s in remade], "touched_not_remade": unmade,
           "state_keys": keys}
    OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(rec["counts"]))
    print("touched, not remade:", unmade)
    if "--reset" in sys.argv:
        bak = H / "make-lists-state.before-rp3.json"
        if not bak.exists():
            shutil.copyfile(STATE, bak)
        for k in keys:
            st.pop(k, None)
        STATE.write_text(json.dumps(st, indent=1) + "\n", encoding="utf-8")
        print(f"cleared {len(keys)} state keys")


if __name__ == "__main__":
    main()
