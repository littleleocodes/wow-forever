"""Every page record's builds against their sets as they are now (2026-12-01): a build raced in a set whose content (items, enchants, bag)
has changed since is stale (render's page_guard would refuse it). Lists them; exit 1 if any. Read-only."""
import glob
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE.parent / "raidsim"), str(HERE.parent)]
import page_setting as PS  # noqa: E402

stale = {}
for f in glob.glob(str(ROOT / "*" / "research" / "raid" / "raidsim" / "*-page.json")):
    p = json.load(open(f, encoding="utf-8"))
    for r in p.get("results") or []:
        g = r.get("gear") or {}
        if not g.get("file") or not g.get("content_sha"):
            continue
        bag = PS.list_bag(p["class"], r["spec"], g.get("tier") or "prebis") if p["class"] == "hunter" and r.get("spec") else None
        if PS.content_sha(ROOT / g["file"], bag) != g["content_sha"]:
            stale.setdefault(f"{p['class']} {p['entry']}", []).append(r["label"])
for k, v in sorted(stale.items()):
    print(k, v)
print(f"{len(stale)} stale page records")
sys.exit(1 if stale else 0)
