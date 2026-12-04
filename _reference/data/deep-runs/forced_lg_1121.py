"""Forced runs for the leveling play check's Lg rows (2026-11-21, the audit session's ruling on the first run: everything else that
deals damage and can be cast gets its forced run at 4 workers, each pick's other bolts first). The groups with a recorded verdict
(mana gems, wards, spells the rotation's form cannot cast, racials, poisons, imbues, Undead-only, party-only, shield-only) are not run;
the warlock's demon spells are the pet's (the play check's pet tab). Batch A here: the rotations no other job of the day changes (Frost,
Frostfire, the priest and the warlock follow once the gate step, the Frostfire knob and the two investigations are in).
Log deep-runs/forced-lg-1121.log (its own); ends with "=== all done". Arguments: a batch name ("a" default, "b" for the second).
"""
import os
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[3]
D = ROOT / "_reference" / "data"
batch = sys.argv[1] if len(sys.argv) > 1 else "a"
LOG = D / "deep-runs" / f"forced-lg-1121-{batch}.log"
env = dict(os.environ, PYTHONIOENCODING="utf-8")
A = [   # (class, guide, spells): the other bolts first
    ("mage", "Arcane", ["Frostfire Bolt", "Mana Shield"]),
    ("mage", "Hybrid Arcane/Frost", ["Fireball", "Scorch", "Frostfire Bolt", "Mana Shield"]),
    ("mage", "Fire", ["Frostbolt", "Arcane Missiles", "Frostfire Bolt", "Mana Shield"]),
    ("druid", "Balance", ["Entangling Roots", "Thorns"]),
    ("druid", "Feral Combat", ["Pounce"]),
    ("hunter", "Beast Mastery", ["Explosive Trap", "Immolation Trap", "Lacerate", "Wing Clip"]),
    ("hunter", "Survival", ["Arcane Shot", "Explosive Trap", "Wing Clip"]),
    ("hunter", "Marksmanship", ["Explosive Trap", "Immolation Trap", "Lacerate"]),
    ("paladin", "Holy", ["Lay on Hands", "Retribution Aura", "Seal of Fury", "Seal of Wisdom"]),
    ("paladin", "Protection", ["Lay on Hands", "Retribution Aura", "Seal of Wisdom", "Templar's Bulwark"]),
    ("paladin", "Retribution", ["Lay on Hands", "Retribution Aura", "Seal of Fury", "Seal of Wisdom"]),
    # 2026-12-04: a talent's ability is forced on a pick that takes the talent. The verdict is kept per rotation, and the Retribution
    # pick (no Templar's Bulwark) had written "never cast when forced" over the Prot-Ret build's tried verdict (Mana Tide likewise)
    ("paladin", "Hybrid Protection/Retribution", ["Templar's Bulwark"]),
    ("rogue", "Assassination", ["Gouge", "Rupture"]),
    ("rogue", "Combat", ["Gouge", "Rupture"]),
    ("rogue", "Subtlety", ["Gouge", "Rupture"]),
    ("shaman", "Elemental", ["Flametongue Totem", "Frost Shock", "Mana Spring Totem"]),
    ("shaman", "Enhancement", ["Flame Shock", "Flametongue Totem", "Frost Shock", "Mana Spring Totem"]),
    ("shaman", "Restoration", ["Mana Tide Totem"]),
    ("warrior", "Arms", ["Hamstring", "Intercept", "Mocking Blow", "Pummel"]),
    ("warrior", "Fury", ["Hamstring", "Intercept", "Mocking Blow", "Pummel"]),
    ("warrior", "Protection", ["Execute", "Hamstring", "Intercept", "Mocking Blow", "Pummel"]),
]
B = [
    ("mage", "Frost", ["Fireball", "Scorch", "Frostfire Bolt", "Arcane Missiles", "Mana Shield"]),
    ("mage", "Hybrid Fire/Frost", ["Fireball", "Scorch", "Arcane Missiles", "Mana Shield"]),
    ("priest", "Discipline", ["Renew", "Shadow Word: Death"]),
    ("priest", "Holy", ["Renew", "Shadow Word: Death"]),
    ("priest", "Shadow", ["Holy Fire", "Renew"]),
    ("warlock", "Affliction", ["Death Coil", "Drain Soul", "Searing Pain", "Soul Fire"]),
    ("warlock", "Demonology", ["Death Coil", "Demonic Sacrifice", "Drain Soul", "Soul Fire"]),
    ("warlock", "Destruction", ["Bane of Agony", "Corruption", "Drain Soul", "Soul Fire"]),
]
for cls, guide, spells in (A if batch == "a" else B):
    with open(LOG, "a", encoding="utf-8") as log:
        log.write(f"##### {time.strftime('%Y-%m-%d_%H:%M')} {cls} {guide}: {', '.join(spells)}\n")
        log.flush()
        args = [sys.executable, "-u", str(D / "fightlab" / "force_run.py"), cls, "--guide", guide, "--jobs", "4", "--write"]
        for sp in spells:
            args += ["--spell", sp]
        rc = subprocess.run(args, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT).returncode
        log.write(f"=== {time.strftime('%Y-%m-%d_%H:%M')} {cls} {guide} rc={rc}\n")
with open(LOG, "a", encoding="utf-8") as log:
    log.write(f"=== {time.strftime('%Y-%m-%d_%H:%M')} all done\n")
