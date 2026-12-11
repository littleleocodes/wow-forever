"""The combined gear run's morning line (2026-12-11): upstream's item rows against the pin. Read-only (git fetch; no checkout). An item that
a list set holds, or one that is new or whose stats changed, is named: only those send a spec back.
    python morning_rows_1211.py"""
import argparse, json, pathlib, subprocess, sys
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import gear_tiers as GT, gear_lists as GL
R = GT.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
git = lambda *a: subprocess.run(["git", *a], cwd=repo, capture_output=True, text=True, encoding="utf-8", check=True).stdout   # noqa: E731
git("fetch", "-q", "origin", "master")
pin, head = git("rev-parse", "HEAD").strip(), git("rev-parse", "FETCH_HEAD").strip()
load = lambda c: {x["id"]: x for x in json.loads(git("show", f"{c}:assets/database/db.json"))["items"]}   # noqa: E731
a, b = load(pin), load(head)
worn = {}
for p in pathlib.Path("F:/wow-forever/_reference/data/raidsim/gear_sets/forever/tiers").glob("*.gear.json"):
    for x in json.load(open(p, encoding="utf-8")).get("items") or []:
        if x and x.get("id"):
            worn.setdefault(x["id"], set()).add(p.name.replace(".gear.json", ""))
strip = lambda it: {k: v for k, v in it.items() if k not in ("sources", "phase")}   # noqa: E731
src = lambda it: json.dumps(it.get("sources"), sort_keys=True)   # noqa: E731
new, gone = [i for i in b if i not in a], [i for i in a if i not in b]
stats = [i for i in a if i in b and strip(a[i]) != strip(b[i])]
srcs = [i for i in a if i in b and src(a[i]) != src(b[i])]
print(f"pin {pin[:9]}, upstream {head[:9]}: {len(a)} -> {len(b)} items; new {len(new)}, gone {len(gone)}, stats changed {len(stats)}, sources changed {len(srcs)}")
for what, ids in (("new", new), ("gone", gone), ("stats", stats), ("sources", srcs)):
    for i in ids:
        it = b.get(i) or a[i]
        if what in ("new", "gone", "stats") and it.get("quality", 0) >= 2 or i in worn:
            print(f"  {what}: {i} {it['name']}" + (f" | worn in {len(worn[i])} sets: {', '.join(sorted(worn[i])[:4])}" if i in worn else ""))
