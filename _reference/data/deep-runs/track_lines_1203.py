"""Track lines for every hunter rotation (2026-12-03, re-pin prep; a step of the re-pin, run on the new pin only).

Upstream e26d635da (2026-11-24, after our pin 03b1a2c1e): the seven creature Track spells are castable from the rotation, one at a
time, and Improved Tracking's +5% holds only while the target's type is tracked. upstream's own rotations run a "Track the target"
group (ui/specs/hunter/dps/apls/track.apl.siml) in the prepull at -24 s. None of our hunter rotation files cast a Track spell, so on
the head every hunter build with Improved Tracking loses it (the 2026-12-03 smoke: Survival -4.8%, Lone Wolf Marksmanship -4.7%).

This adds the same group (the seven Track spells; only the one that names the target's type can be cast, so the run.py target
(Elemental) and the page setting's (Beast, Undead or Elemental: page_setting.target_type) both get theirs) and a prepull reference at
-24 s to every apls/hunter/**/*.apl.json that casts no Track spell yet. Files converted from upstream's head at the re-pin carry the
group already and are left alone.

    python _reference/data/deep-runs/track_lines_1203.py            # dry run: the files it would change
    python _reference/data/deep-runs/track_lines_1203.py --write    # at the re-pin, after the head's rotations are converted

Do not run it on the pin: there the Track spells are not rotation spells (apl_validate would list them) and Improved Tracking holds
without them. After --write: apl_validate.py --all-talents, flags_bench.py --write (every Track id must read "rotation"), the races.
"""
import argparse
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
APLS = HERE.parent / "raidsim" / "apls" / "hunter"
# Classic's and Forever's ids (the head's sim/hunter/spell_data_auto_gen.go: spelldata.Ranked(...)), in upstream's group order
TRACK = {"Track Beasts": 1494, "Track Demons": 19878, "Track Dragonkin": 19879, "Track Elementals": 19880, "Track Giants": 19882,
         "Track Humanoids": 19883, "Track Undead": 19884}
GROUP = "Track the target"
AT = "-24s"


def casts(node, out):
    if isinstance(node, dict):
        if "spellId" in node and isinstance(node["spellId"], int):
            out.add(node["spellId"])
        for v in node.values():
            casts(v, out)
    elif isinstance(node, list):
        for v in node:
            casts(v, out)
    return out


def add(rot):
    groups = rot.setdefault("groups", [])
    if not any(g.get("name") == GROUP for g in groups):
        groups.append({"name": GROUP, "actions": [{"action": {"castSpell": {"spellId": {"spellId": i}}}} for i in TRACK.values()]})
    pre = rot.setdefault("prepullActions", [])
    pre.insert(0, {"action": {"groupReference": {"groupName": GROUP}}, "doAtValue": {"const": {"val": AT}}})
    return rot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    for f in sorted(APLS.rglob("*.apl.json")):
        rot = json.loads(f.read_text(encoding="utf-8"))
        have = casts(rot, set()) & set(TRACK.values())
        if have:
            print(f"keep  {f.relative_to(APLS)}: casts {sorted(have)}")
            continue
        print(f"{'add ' if a.write else 'would'} {f.relative_to(APLS)}")
        if a.write:
            with open(f, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps(add(rot), indent=1) + "\n")


if __name__ == "__main__":
    main()
