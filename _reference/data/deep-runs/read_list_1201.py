"""(e) d, the audit session's read list (2026-12-01): per class, each raid pick's cast list (the play check's casts and
procs_and_triggered summed by name, per fight) and the rendered pages sorted into two kinds against origin/main:
  - "notes only": every changed line is a page-texts line (raidsim/page-texts.json) or the footer;
  - "content": the build, rotation, lists or guide changed (the changed sections are named).
Writes deep-runs/m1125/read-list-1201.md. Read-only otherwise."""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
DATA = ROOT / "_reference" / "data"
PC = json.load(open(DATA / "raidsim" / "play-check.json", encoding="utf-8"))
TABLE = json.load(open(DATA / "deep-runs" / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"]
TEXTS = json.load(open(DATA / "raidsim" / "page-texts.json", encoding="utf-8"))
CLASSES = "druid hunter mage paladin priest rogue shaman warlock warrior".split()


def casts(cls, entry, build):
    b = ((PC.get(cls) or {}).get(entry) or {}).get("builds", {}).get(build)
    if not b:
        return None, None
    tot = {}
    for part in ("casts", "procs_and_triggered"):
        for k, v in (b.get(part) or {}).items():
            tot[k] = round(tot.get(k, 0) + v, 2)
    return dict(sorted(tot.items(), key=lambda t: -t[1])), b


def text_lines():
    out = {TEXTS.get("footer", "")}
    for p in TEXTS["pages"].values():
        for v in p.values():
            for x in (v if isinstance(v, list) else [v]):
                if isinstance(x, str) and x:
                    out.add(x.strip())
    return {x for x in out if x}


def norm(s):
    return re.sub(r"[*_`]", "", s).strip(" -").strip()


def classify(path, known):
    rel = path.relative_to(ROOT).as_posix()
    r = subprocess.run(["git", "diff", "--ignore-space-at-eol", "--unified=0", "origin/main", "--", rel], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if not r.stdout and subprocess.run(["git", "cat-file", "-e", f"origin/main:{rel}"], cwd=ROOT).returncode:
        return "new", ["the page is new"]
    sections, other, total = set(), 0, 0
    kn = [norm(k) for k in known]
    for ln in r.stdout.splitlines():
        if ln.startswith("@@"):
            continue
        if ln.startswith(("+++", "---")) or not ln[:1] in "+-":
            continue
        body = norm(ln[1:])
        if not body:
            continue
        total += 1
        if any(k and (k in body or body in k) for k in kn if len(k) > 20) or "generated" in body.lower() and "footer" not in body:
            continue
        if re.match(r"#+ ", ln[1:]):
            sections.add(ln[1:].strip("# ").strip())
        other += 1
    if not total:
        return "unchanged", []
    if not other:
        return "notes only", []
    return "content", sorted(sections) or [f"{other} changed lines"]


def main():
    known = text_lines()
    out = ["# The read list (2026-12-01, (e) d)", "",
           "Per class: each raid pick's casts per fight (casts and procs or triggered actions summed by name, the play check's 3,000 "
           "page-setting fights), then the class's pages against origin/main, the second kind first (read line by line), the first kind "
           "after (sample).", ""]
    for cls in CLASSES:
        out += [f"## {cls}", ""]
        for k, row in sorted(TABLE.items()):
            if not k.startswith(cls + "|"):
                continue
            p = row.get("pick") or {}
            if not p.get("build"):
                continue
            c, b = casts(cls, p["entry"], p["build"])
            if c is None:
                out.append(f"- **{k.split('|')[1]}** {p['build']} ({p['entry']}): no play-check row")
                continue
            out.append(f"- **{k.split('|')[1]}** {p['build']} ({p['entry']}), {b.get('dps')} DPS, fail {b.get('fail') or 'none'}: "
                       + ", ".join(f"{n} {v:g}" for n, v in c.items()))
        out.append("")
        pages = sorted((ROOT / cls).rglob("*.md"))
        kinds = {"content": [], "new": [], "notes only": [], "unchanged": []}
        for f in pages:
            if "research" in f.parts:
                continue
            kind, why = classify(f, known)
            r = subprocess.run(["git", "diff", "--quiet", "--ignore-space-at-eol", "origin/main", "--", f.relative_to(ROOT).as_posix()], cwd=ROOT)
            if (r.returncode == 0 or kind == "unchanged") and kind != "new":
                continue
            kinds[kind].append((f.relative_to(ROOT).as_posix(), why))
        for kind in ("content", "new", "notes only"):
            if kinds[kind]:
                out.append(f"**{kind}** ({len(kinds[kind])}):")
                out += [f"- {p}" + (f": {'; '.join(w)[:300]}" if w else "") for p, w in kinds[kind]]
                out.append("")
    # (2026-12-01, the audit session's reading order) the content pages it names first, then one notes-only page per class
    order = ["druid/raid/balance.md", "hunter/raid/beast-survival.md", "hunter/raid/survival.md", "rogue/raid/combat.md",
             "shaman/raid/enhancement.md", "shaman/raid/elemental-enhancement.md", "priest/raid/shadow.md", "priest/raid/smite.md",
             "mage/raid/frost.md", "shaman/raid/elemental.md", "warrior/raid/fury.md", "warrior/raid/arms.md", "paladin/raid/retribution.md",
             "paladin/raid/prot-ret.md", "paladin/raid/shockadin.md", "warrior/raid/protection.md", "paladin/raid/protection.md",
             "druid/raid/feral-combat.md"]
    head = ["## Reading order", "", "The content pages first, in the order asked; the kind and the changed sections against origin/main:", ""]
    for rel in order:
        kind, why = classify(ROOT / rel, known)
        head.append(f"{len(head) - 3}. {rel}: {kind}" + (f" ({'; '.join(why)[:200]})" if why else ""))
    head += ["", "Then one notes-only page per class:", ""]
    for cls in CLASSES:
        pick = next((f.relative_to(ROOT).as_posix() for f in sorted((ROOT / cls).rglob("*.md")) if "research" not in f.parts
                     and f.relative_to(ROOT).as_posix() not in order and classify(f, known)[0] == "notes only"), None)
        head.append(f"- {cls}: {pick or 'none'}")
    head += ["", "page_lint's six build rows of the first render, now 0 (guide_edits_1201g.py, m1125/guide-fixes-1201b.md):", "",
             "- hunter/raid/beast-survival.md: the guide names Lone Wolf (now unbolded: the earlier pick)",
             "- hunter/raid/beast-survival.md: Survivalist's Discipline 1 said, 2 taken (now 2 points, the trap every 18 seconds)",
             "- mage/raid/frost.md: the guide said the build lacks Frost Channeling (now: Frost Channeling 3 points)",
             "- shaman/raid/elemental.md: Anticipation, Earth's Grasp, Toughness named (now Tidal Focus, Mindfulness, Natural Grace; Eye of the "
             "Storm and Elemental Reach the tier points)",
             "- shaman/raid/elemental.md: the guide said the build lacks Lightning Mastery (now: takes it, 1.5 a fight)",
             "- shaman/raid/elemental.md: Elemental Fury 4 said, 5 taken (now 5 points, 200%)", ""]
    out[4:4] = head
    dst = DATA / "deep-runs" / "m1125" / "read-list-1201.md"
    dst.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {dst.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
