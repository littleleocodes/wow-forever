"""The pushed leveling picks, the incumbents of the leveling stability rule (2026-12-04, the user, relayed by the Delegator: "Go with
your recommendations"): a leveling pick stays unless another build is 0.5% faster (render_modes.rank_builds, LEVELING_STABLE).

`python _reference/data/leveling_incumbents.py [--ref origin/main] --write` reads each class's pushed leveling spec pages at the ref
(the first build link, "../research/leveling/builds/<id>.md") and writes leveling-incumbents.json {ref, commit, picks: {class: {page:
build id}}}. Run it after every push of leveling pages, so the incumbents are what players last saw."""
import argparse
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = HERE / "leveling-incumbents.json"
CLASSES = "druid hunter mage paladin priest rogue shaman warlock warrior".split()
LINK = re.compile(r"\]\(\.\./research/leveling/builds/([a-z0-9-]+)\.md\)")


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True).stdout


def read(ref):
    picks = {}
    for cls in CLASSES:
        for path in git("ls-tree", "--name-only", f"{ref}:{cls}/leveling").split():
            if not path.endswith(".md") or path in ("README.md", "keybinds.md") or path.endswith("-by-level.md"):
                continue
            m = LINK.search(git("show", f"{ref}:{cls}/leveling/{path}"))
            if m:
                picks.setdefault(cls, {})[path[:-3]] = m.group(1)
    return picks


def load():
    return json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {"picks": {}}


def ids(cls):
    return set((load().get("picks") or {}).get(cls, {}).values())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    p = read(a.ref)
    rec = {"ref": a.ref, "commit": git("rev-parse", "--short=9", a.ref).strip(), "picks": p}
    for cls, d in p.items():
        for page, bid in sorted(d.items()):
            print(f"{cls:8} {page:28} {bid}")
    if a.write:
        OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("wrote", OUT.name)
