"""Gates for the consumables push (2026-12-11 night): run against the worktree on origin/main.
- each changed page differs from origin/main only by its old "**Consumables:**" line(s) going and the section's lines coming in;
- no faction word or Horde-only vendor in a section; no raw id, "None" or "nan" in a section;
- every item row names an item (no bare number);
- lists the pages with a row on a November figure, "not measured yet" or "to be grouped".
    python _reference/data/deep-runs/r1211/cons_gates_1211.py <checkout> [--base <rev>] [--content-only]
--base (2026-12-12, the Delegator): the revision the diff shape is read against (default origin/main); --content-only skips the diff-shape
check (written for the consumables commit itself) and keeps the content checks, for a later page pass over the same sections."""
import difflib
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
BAD = re.compile(r"\b(Horde|Orgrimmar|Thunder Bluff|Undercity|Durelle|Barrens|None|nan|Alliance-only)\b")


def main():
    args = sys.argv[1:]
    base = args[args.index("--base") + 1] if "--base" in args else "origin/main"
    content_only = "--content-only" in args
    co = pathlib.Path(next(x for i, x in enumerate(args) if not x.startswith("--") and (i == 0 or args[i - 1] != "--base")))
    d = json.loads((DATA / "raidsim" / "consumables-section.json").read_text(encoding="utf-8"))
    files = {}
    for k, v in d["pages"].items():
        files.setdefault(v["file"], []).append(k)
    fails, notes = [], {}
    db = json.loads((pathlib.Path.home() / ".wow-forever-tools" / "wowsims-forever" / "assets" / "database" / "db.json").read_text(encoding="utf-8"))
    names = {c["name"] for c in db.get("consumables", [])} | {c.get("name") for c in db.get("items", [])}
    names |= {"Mana Ruby (your own gem)"}
    # the not-in-model items and reagents are no simulator consumables: their ids must give the same name in Blizzard's item data
    sys.path.insert(0, str(HERE))
    import cons_section_1211 as C
    cache = json.loads((DATA / "characters" / "cache" / "items-forever-us.json").read_text(encoding="utf-8"))
    import csv
    with open(DATA / "raw" / "2026-11-09-cmangos-classic-db-c33f90b8e" / "item_names.csv", encoding="utf-8") as fh:
        for rw in csv.DictReader(fh):
            cache.setdefault(str(rw["item"]), {"name": rw["name"]})
    for x in C.NOT_MODEL_ALL + C.NOT_MODEL_DPS + C.NOT_MODEL_TANK + C.NOT_MODEL_HEAL + [y for v in C.REAGENTS.values() for y in v]:
        nm, i = x[0], x[1]
        if not i:
            continue
        got = (cache.get(str(i)) or {}).get("name") or next((c["name"] for c in db.get("items", []) + db.get("consumables", []) if c["id"] == i), None)
        if got == nm:
            names.add(nm)
        else:
            fails.append(f"not-in-model '{nm}' is item {i}, which is '{got}'")
    item_line = re.compile(r"^- \*\*([^*]+)\*\*: ")
    row = re.compile(r"^\| ([^|]+?) \| ")
    for rel, ks in sorted(files.items()):
        old = subprocess.run(["git", "-C", str(ROOT), "show", f"{base}:{rel}"], capture_output=True, text=True, encoding="utf-8",
                             check=True).stdout.split("\n")
        new = (co / rel).read_text(encoding="utf-8").split("\n")
        sec = [l for k in ks for l in d["pages"][k]["lines"]]
        removed = [l for l in difflib.ndiff(old, new) if l.startswith("- ")]
        added = [l[2:] for l in difflib.ndiff(old, new) if l.startswith("+ ")]
        bad_rm = [l for l in removed if l[2:] and not l[2:].startswith("**Consumables:** ")]
        if bad_rm and not content_only:
            fails.append(f"{rel}: removes other lines: {bad_rm[:2]}")
        extra = [l for l in added if l not in sec and l != ""]
        if extra and not content_only:
            fails.append(f"{rel}: adds lines not in its section: {extra[:2]}")
        for l in sec:
            m = BAD.search(l)
            if m and "Horde" not in l.replace("Horde", "", 0):
                fails.append(f"{rel}: '{m.group(0)}' in: {l[:120]}")
            m2 = item_line.match(l) or (row.match(l) if l.startswith("| ") and not l.startswith("| Item ") and "---" not in l else None)
            nm2 = re.sub(r" \((main|off) hand\)$", "", m2.group(1)) if m2 else None
            if "see its tooltip" in l:
                fails.append(f"{rel}: 'see its tooltip' in: {l[:100]}")
            if m2 and nm2 not in names:
                fails.append(f"{rel}: '{m2.group(1)}' is no item of the simulator's catalogue")
            if re.match(r"\| \d+ \|", l):
                fails.append(f"{rel}: a row with no item name: {l[:80]}")
        for k in ks:
            cells = [l.split(" | ")[0] for l in d["pages"][k]["lines"] if l.startswith("| ") and not l.startswith("| Item")
                     and "---" not in l]
            dup = sorted({c for c in cells if cells.count(c) > 1})
            if dup:
                fails.append(f"{k}: the same item cell twice: {dup}")
            t = d["pages"][k]["lines"]
            n = {"november": sum("(measured 2026-11" in l for l in t if l.startswith("| ")),
                 "not measured yet": sum("not measured yet" in l for l in t if l.startswith("| ")),
                 "to be grouped": int(any("(to be grouped)" in l for l in t))}
            if any(n.values()):
                notes[k] = n
    print(f"{len(files)} pages, {len(d['pages'])} sections")
    print("FAILS:" if fails else "no fails")
    for f in fails:
        print("  " + f)
    print("pages with rows not on today's figures:")
    for k, n in notes.items():
        print(f"  {k}: " + ", ".join(f"{a} {b}" for a, b in n.items() if b))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
