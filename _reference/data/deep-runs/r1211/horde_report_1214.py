"""The Horde removal's report per class (2026-12-14, the Delegator: "Report per class: records removed and items left with no way. Name any
first choice lost"). Compares each class's Levels file at a git revision (default HEAD: the files before the removal) with the working
tree's (after addon_levels.py with horde_removal), and the guide export's list items: an item the Levels file lost that is a list's first
choice (the guide's first item of a slot in any list block) is named. Reads the "Horde removal:" line each class's log printed
(deep-runs/r1211/el-9-levels-<class>.log). Writes deep-runs/r1211/horde-report-1214.json and .md."""
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
ADDON = DATA / "characters" / "addon"
CLASSES = ["druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior"]


def at(rev, rel):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:{rel}"], capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout) if r.returncode == 0 else None


def first_choices(guide):
    """{item id: [where]} of every slot's first item in every list block of the guide export."""
    out = {}

    def walk(x, path):
        if isinstance(x, dict):
            if "items" in x and isinstance(x["items"], list) and x["items"] and re.search(r"/((nopvp_)?slots|nopvp|sides/[^/]+)/[^/]+$", path):
                out.setdefault(str(x["items"][0]), []).append(path)
            for k, v in x.items():
                walk(v, f"{path}/{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, f"{path}[{i}]")
    walk(guide["lists"], "")
    return out


def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    guide = json.load(open(ADDON / "forever-gear-guide.json", encoding="utf-8"))
    fc = first_choices(guide)
    rec, md = {}, ["# Horde removal by class (2026-12-14)", "", f"Before: the Levels files at {rev}; after: the working tree's. First "
                   "choices: the first item of a slot in any list block of the guide export.", "",
                   "| Class | Removal line | Items before -> after | Items gone | First choices lost | Vectors before -> after |",
                   "|---|---|---|---|---|---|"]
    for cls in CLASSES:
        rel = f"_reference/data/characters/addon/forever-gear-leveling-{cls}.json"
        b = at(rev, rel)
        a = json.load(open(ROOT / rel, encoding="utf-8"))
        log = HERE / f"el-9-levels-{cls}.log"
        line = next((ln.strip() for ln in (log.read_text(encoding="utf-8", errors="replace").splitlines() if log.exists() else [])
                     if ln.startswith("Horde removal:")), "(no line)")
        gone = sorted(set(b["items"]) - set(a["items"]), key=int)
        lost = {i: fc[i] for i in gone if i in fc}
        vb = {(v["level"], v.get("entry")): v for v in b.get("vectors") or []}
        va = {(v["level"], v.get("entry")): v for v in a.get("vectors") or []}
        vch = [{"key": list(k), "before": (vb.get(k) or {}).get("name"), "after": (va.get(k) or {}).get("name")}
               for k in sorted(set(vb) | set(va), key=lambda t: (t[0], str(t[1])))
               if (vb.get(k) or {}).get("name") != (va.get(k) or {}).get("name")]
        rec[cls] = {"line": line, "items_before": len(b["items"]), "items_after": len(a["items"]),
                    "gone": [{"id": i, "name": b["items"][i].get("name")} for i in gone], "first_choices_lost": lost,
                    "quests_before": len(b.get("quests") or {}), "quests_after": len(a.get("quests") or {}),
                    "npcs_before": len(b.get("npcs") or {}), "npcs_after": len(a.get("npcs") or {}), "vectors_changed": vch}
        md.append(f"| {cls} | {line[len('Horde removal: '):]} | {len(b['items'])} -> {len(a['items'])} | {len(gone)} | "
                  f"{', '.join(b['items'][i].get('name') for i in lost) or 'none'} | {len(b.get('vectors') or [])} -> {len(a.get('vectors') or [])}"
                  f" ({len(vch)} changed) |")
    md += [""]
    for cls, r in rec.items():
        if r["vectors_changed"]:
            md += [f"## {cls}: vectors changed", ""] + [f"- level {v['key'][0]}: {v['before']} -> {v['after']}" for v in r["vectors_changed"]] + [""]
    (HERE / "horde-report-1214.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (HERE / "horde-report-1214.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(md[4:4 + len(CLASSES) + 2]))
    if any(r["first_choices_lost"] for r in rec.values()):
        print("FIRST CHOICES LOST:", {c: r["first_choices_lost"] for c, r in rec.items() if r["first_choices_lost"]})


if __name__ == "__main__":
    main()
