"""Rotation guides on the player pages (2026-10-09, user request: "I want each of the classes spec sections to have sort of a mini guide on
why the rotation is how it is. And the caveats and when you should use certain spells over another or when you should diverge from the
rotation itself").

    python _reference/data/guides.py --check [--write]     # validate every guide, list missing and outdated ones (_reference/guide-check.md)
    python _reference/data/guides.py --stamp <class> [--spec "<spec>"] [--mode raid|leveling]   # record the rotations a guide was written for

Hand-kept source, one file per class: `_reference/data/guides/<class>.json`
    {"class": "rogue", "guides": {"<spec name as the pages use it>": {"raid": GUIDE, "leveling": GUIDE}}}
    GUIDE = {"written": "YYYY-MM-DD", "rotations": {label: fingerprint, ...},   # filled by --stamp
             "plan": "one or two sentences: the idea of the rotation",
             "why": ["why each part of the list sits where it does", ...],
             "caveats": ["situations that change the picture: several targets, moving, mana, the execute phase", ...],
             "diverge": ["when to leave the list and what to press instead", ...]}
Every **bold** name must be a spell or talent of the class (the beta spellbook and the talent trees), as in leveling-steps.json.
`render_modes.py` prints the guide under "How to play" as "## Why this rotation". The rotation a page shows can change (the searches
re-tune rotations): the page compares the rotation's fingerprint with the one the guide was stamped for and, when they differ, says the
list was re-tuned after the guide was written, so the reasons may lag. --check lists those guides for review (since 2026-10-18 it
compares every stamp with the current fingerprint) and the leveling steps that name a spell the tuned rules switch off.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DIR = HERE / "guides"
PAGE = ROOT / "_reference" / "guide-check.md"
TODAY = datetime.date.today().isoformat()
_CACHE = {}


def load(cls):
    if cls not in _CACHE:
        f = DIR / f"{cls}.json"
        _CACHE[cls] = json.load(open(f, encoding="utf-8")) if f.exists() else {"class": cls, "guides": {}}
    return _CACHE[cls]


def guide(cls, spec, mode):
    return ((load(cls).get("guides") or {}).get(spec) or {}).get(mode)


def _digest(chunks):
    h = hashlib.sha256()
    for c in chunks:
        h.update(c.replace("\r\n", "\n").encode("utf-8") if isinstance(c, str) else c)
    return h.hexdigest()[:12]


def raid_fingerprint(cls, entry):
    """The full-raid rotation of a raid simulator entry (the file the pages' How to play comes from)."""
    specs = json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8"))
    e = (specs.get(cls) or {}).get(entry) or {}
    rel = e.get("apl_opt_raid") or e.get("apl")
    if not rel:
        return None
    p = ROOT / rel
    if not p.exists():
        return None
    return _digest([p.read_text(encoding="utf-8")])


def leveling_fingerprint(cls, model):
    """The fight lab's leveling rotation of a spec model: the page's hand-kept steps and the tuned rotation rules."""
    steps = json.load(open(HERE / "leveling-steps.json", encoding="utf-8"))
    chunks = [json.dumps(((steps.get(cls) or {}).get(model)), sort_keys=True)]
    rules = HERE / "fightlab" / "rotations" / f"{cls}-{model}.json"
    if rules.exists():
        chunks.append(rules.read_text(encoding="utf-8"))
    return _digest(chunks)


def healer_fingerprint(cls):
    """The healer lab's heal-choice policies of the class (shared by its healing specs)."""
    files = sorted((HERE / "heallab" / "rotations").glob(f"{cls}-*.json"))
    return _digest([f.read_text(encoding="utf-8") for f in files]) if files else None


def bold_names(text):
    return re.findall(r"\*\*(.+?)\*\*", text)


def class_names(cls):
    """Every spell of the class's beta spellbook and every talent name (the names a guide may set in bold)."""
    names = set()
    for tab in json.load(open(HERE / "forever-spells" / f"{cls}.json", encoding="utf-8"))["tabs"]:
        names.update(sp["name"] for sp in tab["spells"])
    for tr in json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8")).get("trees", []):
        names.update(t["name"] for t in tr.get("talents", []))
    return names


def render(cls, spec, mode, label, fingerprint, title="Why this rotation"):
    """Markdown lines for a spec page (empty when the spec has no guide for the mode). Healer pages have no rotation list, so their
    guide is the page's "How to heal"."""
    g = guide(cls, spec, mode)
    if not g:
        return []
    # a guide whose rotation was replaced wholesale is not printed under a notice (2026-11-20, the audit session: it describes a
    # rotation the page no longer plays): `rewrite` {rotation label: date} prints a placeholder until the rewrite is stamped
    rw = (g.get("rewrite") or {}).get(label)
    if rw:
        return [f"## {title}", "", f"*Guide being rewritten for the new rotation ({rw}).*", ""]
    o = [f"## {title}", ""]
    if g.get("plan"):
        o += [g["plan"], ""]
    for key, head in (("why", "Why it works"), ("caveats", "Caveats"), ("diverge", "When to change it")):
        if g.get(key):
            o += [f"**{head}**", ""] + [f"- {x}" for x in g[key]] + [""]
    stamped = (g.get("rotations") or {}).get(label)
    if fingerprint and not stamped and label and label != "healer-policy" and g.get("rotations"):
        # the page plays a rotation this guide was never stamped for (2026-11-20: the Affliction page's pick plays the Wrack entry, its
        # guide was written for affliction-raid and printed with no notice)
        o += ["*This guide was written for another of this spec's rotations; follow the list where the two differ.*", ""]
    if fingerprint and stamped and stamped != fingerprint:
        o += [f"*This guide was written for the rotation of {g.get('written', 'an earlier date')}; the list above was re-tuned since, so "
              "follow the list where the two differ.*", ""]
    return o


def own_numbers():
    """(2026-11-24, the audit session's page read item 1: ten guides quoted DPS numbers the pages' own tables had moved away from) a
    "<N> DPS" in a raid guide that names the page's own full-raid number (within 5% of the page pick's number, and no other build of the
    class within 0.5% of it) and is more than 0.5% off that number. The page picks as the pages show them (page_stat_weights.py --list,
    its own process), the numbers from render_modes.raid_numbers."""
    import subprocess
    sys.path[:0] = [str(HERE), str(HERE / "raidsim"), str(HERE / "scorer")]
    import spec_modes as SM
    import render_modes as RM
    r = subprocess.run([sys.executable, str(HERE / "raidsim" / "page_stat_weights.py"), "--list", *SM.CLASSES], capture_output=True,
                       text=True, cwd=str(HERE.parents[1]))
    if r.returncode:
        return [f"the page picks could not be read for the number check: {r.stderr[-300:]}"]
    picks = {(c, s): b["id"] for c, rows in json.loads(r.stdout).items() for s, b, e in rows}
    out = []
    for cls in SM.CLASSES:
        rn = RM.raid_numbers(cls)
        nums = {k: v.get("group") for k, v in rn.items() if v.get("group")}
        every = [v for x in rn.values() for v in (x.get("group"), x.get("dps")) if v]   # full raid and training dummy
        for spec, modes in (load(cls).get("guides") or {}).items():
            g, pick = (modes or {}).get("raid"), picks.get((cls, spec))
            own = nums.get(pick) if pick else None
            if not g or not own:
                continue
            text = json.dumps(g, ensure_ascii=False)
            for m in re.finditer(r"\b(\d{3,4}(?:\.\d+)?) DPS\b", text):
                n = float(m.group(1))
                if not any(abs(n / v - 1) <= 0.005 for v in every):   # no current build of the class reads this
                    out.append(f"{cls} {spec} raid: \"{m.group(0)}\" is no current number of a {cls} build (full raid or training "
                               f"dummy, within 0.5%); the page's own is {own:.1f}")
                    continue
                if abs(n / own - 1) > 0.05 or abs(n / own - 1) <= 0.005:
                    continue
                if any(abs(n / v - 1) < abs(n / own - 1) for k, v in nums.items() if k != pick):   # closer to another build's
                    continue
                out.append(f"{cls} {spec} raid: \"{m.group(0)}\" reads as the page's own number, which is {own:.1f} ({n / own - 1:+.1%})")
    # (2026-12-01, the audit session's ruling on (e) b) a guide's "<N> DPS in a full raid" is the page's own number: it must equal the pick
    # table's (deep-runs/m1125/pick-table-1201.json, or WOW_FOREVER_PICK_TABLE) within the guide's own rounding. Since 2026-12-10 (R2, the
    # Delegator's (c)): the table gives the pick (build and entry), the number is the pick's in its entry's page record (the pages' own
    # source); the table's number only where no page record holds the pick (its numbers are of 2026-12-01 and moved with every re-pin)
    import paths
    pt = pathlib.Path(os.environ.get("WOW_FOREVER_PICK_TABLE") or (HERE / "deep-runs" / "m1125" / "pick-table-1201.json"))
    table = (json.loads(pt.read_text(encoding="utf-8")).get("table") or {}) if pt.exists() else {}
    for cls in SM.CLASSES:
        for spec, modes in (load(cls).get("guides") or {}).items():
            g = (modes or {}).get("raid")
            pk = (table.get(f"{cls}|{spec}") or {}).get("pick") or {}
            own, src = pk.get("number"), "the pick table's number"
            pf = paths.raidsim_dir(cls) / f"{pk.get('entry')}-page.json"
            if pk.get("build") and pf.exists():
                row = next((r for r in json.loads(pf.read_text(encoding="utf-8")).get("results", [])
                            if r.get("label") == pk["build"] and (r.get("dps") or {}).get("page")), None)
                if row:
                    own, src = row["dps"]["page"], f"the page record's number ({pk['entry']})"
            if not g or not own:
                continue
            for m in re.finditer(r"\b(\d{3,4}(?:\.(\d+))?) DPS in a full raid\b", json.dumps(g, ensure_ascii=False)):
                n, dec = float(m.group(1)), len(m.group(2) or "")
                if round(own, dec) != n:
                    out.append(f"{cls} {spec} raid: \"{m.group(0)}\" is not {src} for the page, {round(own, dec)}")
    out += pick_checks(table)
    return out


OTHER_BUILD = re.compile(r"\b(earlier pick|other build|another build|against \d)", re.I)   # a sentence comparing with another build
LACKS = re.compile(r"\b(lacks?|without|no|not|nor|neither|instead of|in place of|skip|drops?|doesn't|does not|none of)\b", re.I)


def pick_checks(table):
    """(2026-12-01, the audit session's ruling on (e) b) against the pick table: (a) a raid guide's stamped rotations include the entry of
    the page's pick (a pick that moved to another entry left the Beast-Survival guide written for the old one); (b) every bold talent a
    raid guide names is in the page's pick, unless its sentence says the build lacks it."""
    sys.path[:0] = [str(HERE)]
    import spec_modes as SM
    import paths
    out = []
    for cls in SM.CLASSES:
        tal = {t["name"] for tr in json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8")).get("trees", [])
               for t in tr.get("talents", [])}
        builds = {b["id"]: b for b in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}
        for spec, modes in (load(cls).get("guides") or {}).items():
            g = (modes or {}).get("raid")
            pk = ((table.get(f"{cls}|{spec}") or {}).get("pick") or {})
            if not g or not pk.get("build") or pk["build"] not in builds:
                continue
            if pk.get("entry") and pk["entry"] not in (g.get("rotations") or {}):
                out.append(f"{cls} {spec} raid: the guide's rotations ({', '.join(g.get('rotations') or {}) or 'none'}) do not include the "
                           f"pick's entry {pk['entry']} ({pk['build']}): written for another pick?")
            # (2026-12-01, the audit session) the pet a hunter raid guide names is the entry's petType; a warlock guide's own demon ("your
            # <demon>", "the <demon>'s") is the entry's summon
            opts = json.dumps(((json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8")).get(cls) or {}).get(pk["entry"]) or {}))
            txt = json.dumps(g, ensure_ascii=False)
            if cls == "hunter":
                m = re.search(r'"petType": "([^"]+)"', opts)
                ptype = (m.group(1) if m else "").lower()
                for w in sorted({x.lower() for x in re.findall(r"\b(cat|raptor|wolf|boar|bat|owl|wind serpent|carrion bird|gorilla|"
                                                                r"scorpid|turtle|hyena|crab|crocolisk|spider|tallstrider|bear)(?:'s|s)?\b"
                                                                r"(?! Strike)", txt, re.I)
                                 if not re.search(r"(Lone|Aspect of the) " + x, txt)}):
                    if w != ptype and not (ptype == "petnone" and w in ("cat", "raptor")):
                        out.append(f"{cls} {spec} raid: names a {w} as the pet; the entry {pk['entry']} simulates petType {m.group(1) if m else '?'}")
            if cls == "warlock":
                m = re.search(r'"summon": "([^"]+)"', opts)
                found = re.findall(r"\byour (Imp|Voidwalker|Succubus|Felhunter|Felguard)\b|\bthe (Imp|Voidwalker|Succubus|Felhunter|Felguard)'s",
                                   txt)
                for d in sorted({a or b for a, b in found}):
                    if m and d != m.group(1):
                        out.append(f"{cls} {spec} raid: names your {d}; the entry {pk['entry']} summons the {m.group(1)}")
            have = {n for t in builds[pk["build"]]["allocation"].values() for n, k in t if k}
            for key, val in g.items():
                for s in (val if isinstance(val, list) else [val] if isinstance(val, str) else []):
                    if not isinstance(s, str):
                        continue
                    for sent in re.split(r"(?<=[.!?])\s+", s):
                        for t in re.findall(r"\*\*([^*]+)\*\*", sent):
                            if t in tal and t not in have and not LACKS.search(sent) and not OTHER_BUILD.search(sent):
                                out.append(f"{cls} {spec} raid {key}: names the talent **{t}**, which the pick {pk['build']} does not take: "
                                           f"\"{sent[:140]}\"")
    return out


def check(write=False):
    """Validate the guides; list the page specs without one and the guides whose rotation changed (needs the pages' own view)."""
    sys.path[:0] = [str(HERE), str(HERE / "scorer")]
    import spec_modes as SM
    rows, problems = [], []
    for cls in SM.CLASSES:
        data = load(cls)
        names = class_names(cls)
        for spec, modes in (data.get("guides") or {}).items():
            for mode, g in modes.items():
                for key in ("plan", "why", "caveats", "diverge"):
                    vals = [g.get(key)] if key == "plan" else (g.get(key) or [])
                    for v in vals:
                        for n in bold_names(v or ""):
                            if n not in names:
                                problems.append(f"{cls} {spec} {mode}: **{n}** is not a spell or talent of the class")
                if not g.get("why"):
                    problems.append(f"{cls} {spec} {mode}: no 'why' bullets")
                rows.append((cls, spec, mode, g.get("written"), sorted((g.get("rotations") or {}).items())))
    problems += own_numbers()
    stale = stale_guides(rows)
    vetoed = vetoed_steps()
    out = ["# Rotation guide check (generated)", "", f"> Generated by `_reference/data/guides.py --check` on {TODAY}. Do not hand-edit.", ""]
    out += [f"{len(rows)} guides. Problems:", ""] + ([f"- {p}" for p in problems] or ["- none"]) + [""]
    out += [f"Guides whose rotation changed since they were stamped ({len(stale)}; rewrite or confirm, then `--stamp`):", ""]
    out += [f"- {c} {s} {m}: {', '.join(labels)}" for c, s, m, labels in stale] or ["- none"]
    out += ["", f"Leveling steps that name a spell the tuned rules never cast ({len(vetoed)}; `fightlab/rotations/<class>-<model>.json` "
            "veto `off`; rewrite the steps in leveling-steps.json when the rules settle):", ""]
    out += [f"- {c} {m}: **{n}** ({where})" for c, m, n, where in vetoed] or ["- none"]
    out += [""]
    out += ["| Class | Spec | Mode | Written | Rotations stamped |", "|---|---|---|---|---|"]
    out += [f"| {c} | {s} | {m} | {w or '-'} | {', '.join(f'{k} {v}' for k, v in r) or '-'} |" for c, s, m, w, r in rows]
    if write:
        PAGE.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[:out.index("| Class | Spec | Mode | Written | Rotations stamped |")]))
    return problems


def current_fingerprint(cls, label):
    """The fingerprint a stamp label refers to now: leveling:<model>, healer-policy or a raid simulator entry."""
    if label.startswith("leveling:"):
        return leveling_fingerprint(cls, label.split(":", 1)[1])
    if label == "healer-policy":
        return healer_fingerprint(cls)
    return raid_fingerprint(cls, label)


def stale_guides(rows):
    """Audit 2026-10-18 row 95: --check printed "Problems: none" while 107 of 186 stamps differed from the rotations the pages show.
    [(class, spec, mode, [labels whose fingerprint moved])]; a guide never stamped is listed as "not stamped"."""
    out = []
    for cls, spec, mode, written, stamps in rows:
        moved = [k for k, v in stamps if current_fingerprint(cls, k) != v] if stamps else ["not stamped"]
        if moved:
            out.append((cls, spec, mode, moved))
    return out


def vetoed_steps():
    """Audit 2026-10-18 row 90: the hand-kept leveling steps the pages print verbatim against the tuned rules (rotation_opt.py): every
    bold name in a model's steps that its rules file switches off (veto `off`). [(class, model, name, where)]."""
    steps = json.load(open(HERE / "leveling-steps.json", encoding="utf-8"))
    out = []
    for cls, models in steps.items():
        if not isinstance(models, dict):   # the file's own notes ("_note")
            continue
        for model, st in models.items():
            f = HERE / "fightlab" / "rotations" / f"{cls}-{model}.json"
            if not f.exists() or not isinstance(st, dict):
                continue
            off = {n for n, v in (json.load(open(f, encoding="utf-8")).get("veto") or {}).items() if isinstance(v, dict) and v.get("off")}
            seen = set()
            for key, vals in st.items():
                for v in (vals if isinstance(vals, list) else [vals]):
                    for n in bold_names(v if isinstance(v, str) else ""):
                        # a step that tells the player not to cast it agrees with the veto (2026-11-09: the BM steps' "No other shots
                        # on a single mob: the fight lab levels faster skipping **Arcane Shot** and **Multi-Shot**")
                        lead = v[:v.find(f"**{n}**")].lower()
                        if any(k in lead for k in ("skipping", "skip ", "no other", "without", "never", "not ", "instead of")):
                            continue
                        if n in off and n not in seen:
                            seen.add(n)
                            out.append((cls, model, n, key))
    return out


def stamp(cls, spec=None, mode=None):
    """Record, for each guide of the class, the fingerprints of the rotations it was written for: every raid entry built for the spec
    (spec_modes.RAID_ENTRY_TREES), the leveling models of the spec's leveling pages, the class's healer policies."""
    sys.path[:0] = [str(HERE), str(HERE / "scorer")]
    import spec_modes as SM
    data = load(cls)
    steps = json.load(open(HERE / "leveling-steps.json", encoding="utf-8")).get(cls) or {}
    for sp, modes in (data.get("guides") or {}).items():
        if spec and sp != spec:
            continue
        for md, g in modes.items():
            if mode and md != mode:
                continue
            fp = {}
            if md == "raid":
                for (c, entry), trees in SM.RAID_ENTRY_TREES.items():
                    if c == cls and SM.rotation_allows(sp, trees):
                        x = raid_fingerprint(cls, entry)
                        if x:
                            fp[entry] = x
                h = healer_fingerprint(cls)
                if h and sp in (SM.HEAL_TREES.get(cls) or ()):
                    fp["healer-policy"] = h
            else:
                for model in steps:
                    fp[f"leveling:{model}"] = leveling_fingerprint(cls, model)
            g["rotations"] = fp
            g["written"] = g.get("written") or TODAY
            g.pop("rewrite", None)   # stamped: the text fits the rotations again, the placeholder goes
    # LF, as the hand-kept files are (2026-11-22: a stamp on Windows wrote CRLF, and each stamp had to be converted back)
    (DIR / f"{cls}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"stamped {cls}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--stamp")
    ap.add_argument("--spec")
    ap.add_argument("--mode")
    a = ap.parse_args()
    if a.stamp:
        stamp(a.stamp, a.spec, a.mode)
    if a.check:
        sys.exit(1 if check(a.write) else 0)


if __name__ == "__main__":
    main()
