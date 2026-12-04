"""Sunder Armor guards for every warrior rotation of ours (2026-12-04, re-pin prep; a step of the re-pin, run on the new pin only).

Upstream 7780b14f1 and 9f56a4da1 (2026-12-04, after our pin 03b1a2c1e; their evidence note EV-0256: 48 Expose Armor landings on a target
carrying Sunder Armor, Sunder removed in the same millisecond each time): every copy of Expose Armor, the raid's (tag -1) and a rogue's
own, takes Sunder Armor off the target when it lands, and no Sunder stack lands while any Expose copy is up. The warrior's cast still
costs its rage and makes its threat. Upstream's presets guard their stack-building and refresh lines on both copies; ours guard the
rogue's copy only (11198 rank 5, no tag) or nothing. Our full raid ticks both debuffs, so on the head every warrior raid rotation
pressed Sunder Armor all fight (the 2026-12-04 smoke on 496baf7f1, page rows, 1,000 fights: Fury -37 to -39%, Arms -24 to -37%,
Protection -7 to -8%; a Fury build cast Sunder 94.5 times a fight for no damage).

This puts upstream's guard on every Sunder Armor line of apls/warrior/*.apl.json whose condition reads Sunder Armor's own stacks or
time left (a stack-building or refresh line): the line skips while either Expose Armor copy is on the target. Unconditional lines
are fillers and stay as they are (upstream keeps Protection's filler unguarded for threat and Windfury Totem rolls). Files under
upstream/ are converted from upstream's head at the re-pin and carry its guard already.

    python _reference/data/deep-runs/sunder_guard_1204.py            # dry run: the lines it would guard
    python _reference/data/deep-runs/sunder_guard_1204.py --write    # at the re-pin

Rehearsed 2026-12-04 (every warrior entry's page rows, full raid, 1,000 fights, seed 1, the raid rotation as committed and as guarded,
apl_json per build): on 496baf7f1 the guarded rotations come back to -0.3% (Arms 2H, Fury) and -0.6% (Arms Battle Stance) of the pin,
Sunder casts 67-98 -> 0; Protection's threat -1.9 to -2.5% of the pin (its filler line still casts about 44 Sunders, as on the pin).
On the pin the guard changes nothing for the damage warriors (the raid's ramp holds the stacks there) and moves Protection's threat
by -0.1 to +0.2%. Run it with the re-pin, not before. After --write: apl_validate.py --all-talents, the races, the play check.
"""
import argparse
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
APLS = HERE.parent / "raidsim" / "apls" / "warrior"
SUNDER, EXPOSE = 11597, 11198
GUARD_NOTE = "sunder_guard_1204: skips while any Expose Armor copy is on the target (upstream 7780b14f1, EV-0256)"


def _cur(spell, tag=None):
    a = {"spellId": spell}
    if tag is not None:
        a["tag"] = tag
    return {"auraIsActive": {"sourceUnit": {"type": "CurrentTarget"}, "auraId": a}}


def reads_sunder(node):
    """Whether a condition reads Sunder Armor's own stacks or time left."""
    if isinstance(node, dict):
        for k in ("auraNumStacks", "auraRemainingTime", "auraIsActive"):
            if k in node and isinstance(node[k], dict) and (node[k].get("auraId") or {}).get("spellId") == SUNDER:
                return True
        return any(reads_sunder(v) for v in node.values())
    if isinstance(node, list):
        return any(reads_sunder(v) for v in node)
    return False


def has_raid_guard(node):
    if isinstance(node, dict):
        if "auraIsActive" in node and isinstance(node["auraIsActive"], dict):
            aid = node["auraIsActive"].get("auraId") or {}
            if aid.get("spellId") == EXPOSE and aid.get("tag") == -1:
                return True
        return any(has_raid_guard(v) for v in node.values())
    if isinstance(node, list):
        return any(has_raid_guard(v) for v in node)
    return False


def guard(rot):
    """(rotation, [indices guarded]): the stack-building and refresh Sunder lines, guarded on both Expose Armor copies."""
    done = []
    for i, it in enumerate(rot.get("priorityList") or []):
        act = it.get("action") or {}
        cs = (act.get("castSpell") or {}).get("spellId") or {}
        if cs.get("spellId") != SUNDER or "condition" not in act:
            continue
        cond = act["condition"]
        if not reads_sunder(cond) or has_raid_guard(cond):
            continue
        act["condition"] = {"and": {"vals": [cond, {"not": {"val": {"or": {"vals": [_cur(EXPOSE, -1), _cur(EXPOSE)]}}}}]}}
        it["notes"] = (it.get("notes") + "; " if it.get("notes") else "") + GUARD_NOTE
        done.append(i)
    return rot, done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    for f in sorted(APLS.glob("*.apl.json")):
        rot = json.loads(f.read_text(encoding="utf-8"))
        rot, done = guard(rot)
        if not done:
            print(f"keep  {f.name}")
            continue
        print(f"{'guard' if a.write else 'would'} {f.name}: lines {done}")
        if a.write:
            with open(f, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps(rot, indent=1) + "\n")


if __name__ == "__main__":
    main()
