"""Stamp today's hunter and warlock leveling weights with the lab fingerprint (2026-12-10).

They were measured 14:28-15:40 in R4 step 2's lane, after the knob-on commit 82cd325f (05:30). No lab input moved since
(git diff 82cd325f against the working tree: engine, tables, run.py, the class modules, rules files, talent and spell data,
the lab's json tables are all unchanged; checked before running this). Only files dated 2026-12-10 get a stamp.

    python _reference/data/deep-runs/r1210/stamp_lab_1210.py
"""
import json
import pathlib
import subprocess
import sys

DATA = pathlib.Path(__file__).resolve().parents[2]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "characters"), str(DATA / "fightlab"), str(DATA / "scorer"), str(DATA)]
import level_guides as LG  # noqa: E402
import stat_weights as SW  # noqa: E402

INPUTS = ["_reference/data/fightlab/engine.py", "_reference/data/fightlab/tables.py", "_reference/data/fightlab/run.py",
          "_reference/data/fightlab/rotations", "_reference/data/fightlab/hunter.py", "_reference/data/fightlab/warlock.py",
          "_reference/data/forever-spells", "_reference/data/forever-talents", "_reference/data/fightlab/mob_stats.json",
          "_reference/data/fightlab/gear_stats.json", "_reference/data/fightlab/player_expected_stat.json",
          "_reference/data/fightlab/spell_gcd.json", "_reference/data/fightlab/spell_scaling.json"]


def main():
    d = subprocess.run(["git", "diff", "--name-only", "82cd325f", "--"] + INPUTS, cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if d:
        raise SystemExit(f"lab inputs moved since 82cd325f, not stamping:\n{d}")
    SA = LG.fightlab_signature_audit()
    for cls in ("hunter", "warlock"):
        for s in SA.page_slots(cls, signature=True):
            if not s[1]:
                continue
            spec = s[0]
            b, order, _, rot = LG.pick(cls, spec)
            f = DATA / "characters" / "weights" / "leveling" / f"{cls}-{b['id']}.json"
            w = json.loads(f.read_text(encoding="utf-8"))
            if w.get("date") != "2026-12-10" or w.get("rotation") != rot:
                print(f"{f.name}: dated {w.get('date')}, rotation {w.get('rotation')}: left unstamped")
                continue
            w["lab"] = SW.lab_fingerprint(cls, rot, {"allocation": b["allocation"], "order": order})
            f.write_text(json.dumps(w, indent=1) + "\n", encoding="utf-8")
            print(f"{f.name}: lab {w['lab']}")


if __name__ == "__main__":
    main()
