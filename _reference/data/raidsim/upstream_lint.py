"""What an official rotation leans on that a build lacks, and its hidden lines (2026-12-03, re-pin prep; search-improvements 3x, the audit
session's ruling of 2026-12-01).

Our patch forever_absent.go reads a rotation condition on an aura, dot or spell the character lacks as false / 0; upstream's simulator drops
such a condition and casts, and upstream writes its rotations for its own rule. So a converted official rotation can play differently here
for a build that lacks a talent one of its conditions names (Shockadin's uw_sor_sof: 16.7% worse under upstream's rule, our rule protects
it), and a line the shipped file marks "hide": true never runs (Smite's Mind Blast, Shadow Word: Death, Devouring Plague on 2026-12-01).

    lint(rot, builds, trees, repo, entry) -> {"hidden": [...], "absent": [...]}
    print_lint(name, rot, builds, trees, repo, entry)   # what the converters print for each rotation they write
    RULES                                               # the two condition rules the parity races and the play check's c2 run

builds: {label: talent string}. A condition's spell is tied to a talent by the talent's own spell ids, or by the simulator's spell-data name:
the talent's own name (the ability it grants: SealOfFury) or a proc aura named after it (run.apl_talents' suffixes). Spells every character of the class has are not listed: this static check sees talents only.

    python _reference/data/raidsim/upstream_lint.py <class> <entry> <rotation .apl.json> [build labels or talent strings...]
"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import run as R  # noqa: E402

UPSTREAM_RULE = {"WOW_FOREVER_UNKNOWN_AURA_DROP": "1"}
RULES = (("our rule", None), ("upstream's rule", UPSTREAM_RULE))


def _line_desc(item):
    act = (item or {}).get("action") or {}
    cs = act.get("castSpell")
    if cs and isinstance(cs.get("spellId"), dict):
        return f"cast {cs['spellId'].get('spellId')}"
    return next((k for k in act if k != "condition"), "?")


def _condition_ids(x, inside=False, out=None):
    """The spell and aura ids named inside a condition, a sequence or a strict sequence (as run.apl_talents)."""
    out = set() if out is None else out
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "spellId" and isinstance(v, int) and inside:
                out.add(v)
            _condition_ids(v, inside or k in ("condition", "sequence", "strictSequence"), out)
    elif isinstance(x, list):
        for v in x:
            _condition_ids(v, inside, out)
    return out


def talent_of_ids(trees, repo, entry):
    """{spell id: talent} for every talent's own ids and the proc auras the simulator's spell data names after a talent."""
    names = dict(R.spelldata_names(repo, entry))
    names.update(R.APL_AURA_NAMES)
    out = {}
    for tr in trees:
        for t in tr["talents"]:
            nm = t.get("fancyName") or t.get("fieldName")
            for i in ([t["spellId"]] if t.get("spellId") else (t.get("spellIds") or [])):
                out[int(i)] = nm
            field = t.get("fieldName") or ""
            pascal = field[:1].upper() + field[1:]
            if pascal:
                for i, n in names.items():
                    if n == pascal or n in (pascal + s for s in R.AURA_SUFFIXES):   # the ability itself (SealOfFury) or its proc aura
                        out.setdefault(i, nm)
    return out


def ranks(trees, talents):
    """{talent: rank} of a simulator talent string."""
    out = {}
    for tr, part in zip(trees, (talents or "").split("-")):
        for t, ch in zip(tr["talents"], part):
            if ch != "0":
                out[t.get("fancyName") or t.get("fieldName")] = int(ch)
    return out


def _places(rot):
    """(place, item, whole): every line of the prepull, the priority list and each group, each group's own variables, and every value
    variable (its whole value is a condition: whole=True)."""
    for part in ("prepullActions", "priorityList"):
        for i, item in enumerate(rot.get(part) or []):
            yield f"{part}[{i}]", item, False
    for g in rot.get("groups") or []:
        for i, item in enumerate(g.get("actions") or []):
            yield f"group \"{g.get('name')}\"[{i}]", item, False
        for v in g.get("variables") or []:   # APLGroup.variables, proto field 3 (the Delegator's finding 7, 2026-12-03)
            yield f"group \"{g.get('name')}\" variable \"{v.get('name')}\"", {"action": {"condition": v.get("value")}}, True
    for v in rot.get("valueVariables") or []:
        yield f"variable \"{v.get('name')}\"", {"action": {"condition": v.get("value")}}, True


def lint(rot, builds, trees, repo, entry):
    """{"hidden": lines marked hide, "absent": conditions on a talent some build lacks, "unresolved": condition ids neither a talent nor
    the simulator's spell data names (an aura a talent makes under an id of its own: Unsealed Wrath's stacks, 1311704, on 2026-12-03)}.
    Groups and value variables are read as well as the priority list (Shockadin's 2026-12-01 gap sat in a variable)."""
    tid = talent_of_ids(trees, repo, entry)
    known = set(R.spelldata_names(repo, entry)) | set(R.APL_AURA_NAMES)
    have = {lab: ranks(trees, t) for lab, t in builds.items()}
    hidden, absent, unresolved = [], [], []
    for place, item, _whole in _places(rot):
        desc = "its value" if _whole else _line_desc(item)
        if (item or {}).get("hide"):
            hidden.append({"line": place, "action": desc})
            continue
        act = (item or {}).get("action") or {}
        for sid in sorted(_condition_ids(act, False)):
            tal = tid.get(sid)
            if not tal:
                if sid not in known:
                    unresolved.append({"line": place, "action": desc, "spell": sid})
                continue
            lack = sorted(lab for lab, h in have.items() if not h.get(tal))
            if lack:
                absent.append({"line": place, "action": desc, "spell": sid, "talent": tal, "builds_lacking": lack})
    return {"hidden": hidden, "absent": absent, "unresolved": unresolved}


UPSTREAM_TAG = "|upstream rule"


def lint_rotations(rots, builds, trees, repo, entry):
    """{rotation name: lint} for every rotation of a parity race but ours, printed (the converters' 3x listing)."""
    out = {}
    for n, f in rots.items():
        if n == "ours":
            continue
        rot = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
        out[n] = print_lint(pathlib.Path(f).name, rot, builds, trees, repo, entry)
    return out


def under_upstream_rule(bench, bl):
    """The official rows of a parity race (every label not starting "ours|") once more under upstream's condition rule, labels tagged
    UPSTREAM_TAG: {label: row}. `bench(builds, env)` runs one bench call. A parity race reports the higher of the two rules for each
    official rotation (the audit session's ruling of 2026-12-01: upstream writes its rotations for its own rule)."""
    off = [dict(b, label=b["label"] + UPSTREAM_TAG) for b in bl if not b["label"].startswith("ours|")]
    return bench(off, UPSTREAM_RULE) if off else {}


def print_lint(name, rot, builds, trees, repo, entry):
    r = lint(rot, builds, trees, repo, entry)
    for h in r["hidden"]:
        print(f"   {name}: HIDDEN {h['line']} ({h['action']}): never runs", flush=True)
    for x in r["absent"]:
        print(f"   {name}: {x['line']} ({x['action']}) conditions on {x['talent']} ({x['spell']}), which "
              f"{', '.join(x['builds_lacking'])} lack: our rule reads it false / 0, upstream's drops the condition", flush=True)
    for x in r["unresolved"]:
        print(f"   {name}: {x['line']} ({x['action']}) conditions on {x['spell']}, which neither a talent nor the simulator's spell data "
              f"names: a build may lack it (read it before trusting parity)", flush=True)
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cls")
    ap.add_argument("entry")
    ap.add_argument("rotation")
    ap.add_argument("builds", nargs="*", help="build ids of ours or talent strings (default: the entry's builds)")
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    entry = R.SPECS[a.cls][a.entry]
    trees = R.load_trees(repo, a.cls)
    import paths
    data = {b["id"]: b for b in json.load(open(paths.builds_json("forever", a.cls), encoding="utf-8"))["builds"]}
    builds = {}
    for b in a.builds or entry.get("builds", []):
        builds[b] = R.talents_string(trees, R.alloc_of(data[b])) if b in data else b
    rot = json.loads(pathlib.Path(a.rotation).read_text(encoding="utf-8"))
    r = print_lint(pathlib.Path(a.rotation).name, rot, builds, trees, repo, entry)
    print(f"{len(r['hidden'])} hidden lines, {len(r['absent'])} conditions on a talent some build lacks, {len(r['unresolved'])} unresolved")


if __name__ == "__main__":
    main()
