"""Re-convert the official simulator's rotations at the new pin (2026-12-04, the narrow re-pin's step 2; repin-checklist "The official
rotations re-converted from the head's .siml files").

Every converted copy under raidsim/apls/<class>/upstream/*.apl.json is made again from its source at the pin's checkout, the way
play_check.fresh_conversion reads it (apls/<name>.apl.siml or .apl.json, else builds/<name>.build.json's rotation), plus the sources the
head moved: Balance, Shadow and Elemental ship their rotation in the spec's defaults.siml (DEFAULTS below). Converted as
siml_upstream_race does: the aura patches (patch_auras) and the book ranks swapped to trainer ranks (trainer_ranks.swap_text). Prints, per
file, unchanged / changed (lines, casts added and dropped) / no source. Writes only with --write.

    python _reference/data/deep-runs/reconvert_upstream_1204.py [--write]
"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
sys.path[:0] = [str(HERE), str(DATA / "raidsim"), str(DATA)]
import run as R  # noqa: E402

R.set_game("forever")
import siml_upstream_race as SU  # noqa: E402
import trainer_ranks as TR  # noqa: E402

# our file -> the head's source, where the name alone does not find it (the head moved these into the spec's defaults.siml)
DEFAULTS = {("druid", "balance-default"): "ui/specs/druid/balance/defaults.siml",
            ("priest", "shadow-testing"): "ui/specs/priest/dps/defaults.siml",
            ("shaman", "elemental-default"): "ui/specs/shaman/elemental/defaults.siml",
            # Enhancement moved from builds/default.build.json into defaults.siml at upstream 4fb0bc11c (2026-12-07; seen at the re-pin of
            # 2026-12-08)
            ("shaman", "enhancement-default"): "ui/specs/shaman/enhancement/defaults.siml",
            # two specs ship a file of the same name: the spec's own folder (play_check.fresh_conversion's rule)
            ("druid", "adaptive"): "ui/specs/druid/feralcat/apls/adaptive.apl.siml",
            ("druid", "feralbear-adaptive"): "ui/specs/druid/feralbear/apls/adaptive.apl.siml",
            ("paladin", "default"): "ui/specs/paladin/retribution/apls/default.apl.siml",
            ("paladin", "protection-default"): "ui/specs/paladin/protection/apls/default.apl.siml",
            ("warrior", "protection-default"): "ui/specs/warrior/protection/apls/default.apl.json"}
WITHDRAWN = {("priest", "smite-testing")}
# made from another converted file with options set (deep-runs/combat_pick_1201.py): redone by hand when its source changes
DERIVED = {("rogue", "combat-configurable"): ("rogue", "default")}


def source(repo, cls, name):
    if (cls, name) in DEFAULTS:
        p = repo / DEFAULTS[(cls, name)]
        return p if p.exists() else None
    for pat in (f"ui/specs/{cls}/*/apls/{name}.apl.siml", f"ui/specs/{cls}/*/apls/{name}.apl.json",
                f"ui/specs/{cls}/*/builds/{name}.build.json", f"ui/specs/{cls}/*/builds/{name.replace('-', '_')}.build.json"):
        hits = sorted(repo.glob(pat))
        if hits:
            return hits[0]
    return None


def convert(repo, src):
    if src.suffix == ".siml":
        d = SU.siml2json(repo, src)
        rot = (d.get("player") or {}).get("rotation") if "player" in d else d
    else:
        d = json.load(open(src, encoding="utf-8"))
        rot = (d.get("player") or {}).get("rotation") if "player" in d else d
    if not rot:
        return None
    SU.patch_auras(rot)
    mp = TR.load_map()
    fwd = {b: (v["trainer"], v["trainer_rank"]) for b, v in mp.items()}
    return json.loads(TR.swap_text(json.dumps(rot, indent=1) + "\n", fwd))


def casts(rot):
    out = set()

    def walk(x):
        if isinstance(x, dict):
            cs = x.get("castSpell")
            if isinstance(cs, dict) and isinstance(cs.get("spellId"), dict):
                out.add((cs["spellId"].get("spellId"), cs["spellId"].get("tag")))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(rot.get("priorityList") or [])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    repo = pathlib.Path(R.repo_path(argparse.Namespace(repo=None)))
    print("checkout", repo, R.git_commit(repo))
    for f in sorted((DATA / "raidsim" / "apls").glob("*/upstream/*.apl.json")):
        cls, name = f.parts[-3], f.name.replace(".apl.json", "")
        if (cls, name) in WITHDRAWN:
            print(f"withdrawn  {cls}/{name}")
            continue
        if (cls, name) in DERIVED:
            print(f"derived    {cls}/{name} from {'/'.join(DERIVED[(cls, name)])} (see that file's line)")
            continue
        src = source(repo, cls, name)
        if src is None:
            print(f"NO SOURCE  {cls}/{name}")
            continue
        new = convert(repo, src)
        if new is None:
            print(f"NO ROTATION {cls}/{name} in {src.relative_to(repo)}")
            continue
        old = json.load(open(f, encoding="utf-8"))
        if new == old:
            print(f"unchanged  {cls}/{name}  <- {src.relative_to(repo)}")
            continue
        co, cn = casts(old), casts(new)
        print(f"CHANGED    {cls}/{name}  <- {src.relative_to(repo)}: lines {len(old.get('priorityList') or [])} -> "
              f"{len(new.get('priorityList') or [])}; casts added {sorted(cn - co, key=str)}, dropped {sorted(co - cn, key=str)}")
        ol, nl = old.get("priorityList") or [], new.get("priorityList") or []
        for i in range(max(len(ol), len(nl))):
            x, y = (ol[i] if i < len(ol) else None), (nl[i] if i < len(nl) else None)
            if x != y:
                print(f"      line {i}: {json.dumps(x)[:150]}")
                print(f"         -> {json.dumps(y)[:150]}")
        for k in sorted((set(old) | set(new)) - {"priorityList"}):
            if old.get(k) != new.get(k):
                print(f"      {k}: {json.dumps(old.get(k))[:150]}")
                print(f"         -> {json.dumps(new.get(k))[:150]}")
        if a.write:
            f.write_text(json.dumps(new, indent=1) + "\n", encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
