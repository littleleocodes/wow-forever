"""E-lite stop 1 (2026-12-14, the Delegator's approval of r1211/e-lite-design-1214.md): the pick table made from today's page records
(WOW_FOREVER_PICK_TABLE_OUT=r1211/e1, d2f_pick_table_1201.py) against the pushed one (r1211/pushed-picks/pick-table-1201.json, made
from the page records on origin/main): every spec whose pick changes, every number that moves, the preset gaps. Writes r1211/picks-compare-1214.json and .md;
exit 1 when a pick changes (the lane stops for the Delegator). Since 2026-12-14 (the Delegator, after stop 2: Marksmanship's number fell
14.68% through an entry change while the pick stayed and the stop read "0 changes") a row whose number moves 1% or more, or whose entry
changes, is flagged and counts as a change too."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
# the baseline (2026-12-14, after stop 2): the pick table made from origin/main's own page records (d2f_pick_table_1201.py run in the
# F:/wow-forever-cons worktree at 431ce7b2, WOW_FOREVER_PICK_TABLE_OUT=r1211/pushed-picks). m1208's table, used until then, predates the
# pushes of 2026-12-10/11 and read five page numbers that had already moved as moves of today's lane.
# since the Delegator's process fix (same day): every push saves the table of the commit it pushes (save_pushed_picks_1214.py, run by
# push_step_1214.sh); this reads the one for origin/main's head as git knows it (fetch first) and fails when it is missing
import subprocess
HEAD = subprocess.run(["git", "rev-parse", "--short=8", "origin/main"], cwd=HERE, capture_output=True, text=True, check=True).stdout.strip()
BASE = HERE / "pushed-picks" / f"pick-table-{HEAD}.json"
if not BASE.exists():
    sys.exit(f"no pick table for origin/main ({HEAD}): run save_pushed_picks_1214.py {HEAD} (the push step saves one at every push)")
OLD = json.load(open(BASE, encoding="utf-8"))["table"]
NEW = json.load(open(HERE / "e1" / "pick-table-1201.json", encoding="utf-8"))["table"]


def num(p):
    return (p or {}).get("number") or 0


MOVE = 1.0   # percent

rows, changed = [], []
for k in sorted(set(OLD) | set(NEW)):
    o, n = (OLD.get(k) or {}).get("pick") or {}, (NEW.get(k) or {}).get("pick") or {}
    pr = (NEW.get(k) or {}).get("preset") or {}
    r = {"spec": k, "old": o.get("build"), "new": n.get("build"), "old_number": num(o), "new_number": num(n),
         "pct": round(100 * (num(n) / num(o) - 1), 2) if num(o) and num(n) else None,
         "old_entry": o.get("entry"), "new_entry": n.get("entry"), "old_set": o.get("set"), "new_set": n.get("set"), "preset": pr.get("build") or pr.get("label"), "preset_number": num(pr)}
    why = []
    if r["old"] != r["new"]:
        why.append("pick")
    if r["old_entry"] != r["new_entry"]:
        why.append(f"entry {r['old_entry']} -> {r['new_entry']}")
    if r["pct"] is None and (r["old_number"] or r["new_number"]):
        why.append("number missing")
    elif r["pct"] is not None and abs(r["pct"]) >= MOVE:
        why.append(f"number {r['pct']:+.2f}%")
    r["why"] = why
    rows.append(r)
    if why:
        changed.append(r)
out = {"made": "2026-12-14", "changed": changed, "rows": rows}
(HERE / "picks-compare-1214.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
md = ["# E-lite stop 1: page picks against the pushed pages (2026-12-14)", "",
      f"Rows that change (a pick, an entry, or a number moving {MOVE:g}% or more): {len(changed)}.", "", "| Spec | Pushed pick | Today's pick | Pushed | Today | Change | Best preset |",
      "|---|---|---|---|---|---|---|"]
for r in rows:
    mark = f" **({'; '.join(r['why'])})**" if r["why"] else ""
    pct = "" if r["pct"] is None else f"{r['pct']:+.2f}%"
    md.append(f"| {r['spec']} | {r['old']} | {r['new']}{mark} | {r['old_number']} | {r['new_number']} | {pct} | "
              f"{r['preset'] or ''} {r['preset_number'] or ''} |")
(HERE / "picks-compare-1214.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"rows that change: {len(changed)}" + "".join(f"\n  {r['spec']}: {r['old']} -> {r['new']} ({'; '.join(r['why'])})" for r in changed))
sys.exit(1 if changed else 0)
