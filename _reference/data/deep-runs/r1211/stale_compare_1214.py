"""The 13 page records the new stale test found (2026-12-14, after stop 2), before and after their re-race: every row's page number
(tank value for a tank), the change, and for each class the simulator files that changed between the pins (14ebe87 -> 9774cb9) under
sim/<class>/ and sim/core/, so a moved number names the code behind it. Rows of the two expected false positives (hunter melee-dps and
survival-pet-raid: their rotation files were rewritten byte-identical) are flagged when they move more than 0.1%; any other row when it
moves 1% or more. Writes r1211/stale-compare-1214.json and .md; exit 1 when a row is flagged.
    python _reference/data/deep-runs/r1211/stale_compare_1214.py
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BEFORE = HERE / "stale-before"
FALSE_POS = {("hunter", "melee-dps"), ("hunter", "survival-pet-raid")}
OLD_PIN, NEW_PIN = "14ebe873", "9774cb96"
SIM = pathlib.Path.home() / ".wow-forever-tools" / "wowsims-forever"


def num(r):
    v = (r.get("value") or {}).get("page")
    return v if v is not None else (r.get("dps") or {}).get("page")


def sim_files(cls):
    out = subprocess.run(["git", "-C", str(SIM), "diff", "--stat=200", OLD_PIN, NEW_PIN, "--", f"sim/{cls}", "sim/core", "sim/common"],
                         capture_output=True, text=True).stdout.splitlines()
    return [ln.split("|")[0].strip() + " (" + ln.split("|")[1].strip() + ")" for ln in out
            if "|" in ln and not ln.split("|")[0].strip().endswith(".results")]


rows, flags = [], []
for f in sorted(BEFORE.glob("*-page.json")):
    cls, ename = f.name[:-len("-page.json")].split("--")
    old = json.load(open(f, encoding="utf-8"))
    new = json.load(open(ROOT / cls / "research" / "raid" / "raidsim" / f"{ename}-page.json", encoding="utf-8"))
    nr = {r["label"]: r for r in new.get("results") or []}
    for r in old.get("results") or []:
        a, b = num(r), num(nr.get(r["label"]) or {})
        pct = round(100 * (b / a - 1), 3) if a and b else None
        bar = 0.1 if (cls, ename) in FALSE_POS else 1.0
        row = {"class": cls, "entry": ename, "label": r["label"], "before": a, "after": b, "pct": pct,
               "before_commit": (old.get("sim") or {}).get("commit"), "after_commit": (new.get("sim") or {}).get("commit"),
               "bar": bar, "flag": pct is None or abs(pct) > bar if bar == 0.1 else pct is None or abs(pct) >= bar}
        rows.append(row)
        if row["flag"]:
            flags.append(row)
classes = sorted({r["class"] for r in rows})
code = {c: sim_files(c) for c in classes}
(HERE / "stale-compare-1214.json").write_text(json.dumps({"rows": rows, "flags": flags, "sim_files": code}, indent=1) + "\n", encoding="utf-8")
md = ["# The 13 stale page records, before and after their re-race (2026-12-14)", "",
      f"Flagged: {len(flags)} (a move over 0.1% for the two expected false positives, 1% or more for the rest).", "",
      "| Class | Entry | Build | Before | After | Change | Commits |", "|---|---|---|---|---|---|---|"]
for r in rows:
    pct = "" if r["pct"] is None else f"{r['pct']:+.3f}%"
    md.append(f"| {r['class']} | {r['entry']} | {r['label']}{' **(flag)**' if r['flag'] else ''} | {r['before']} | {r['after']} | {pct} | "
              f"{r['before_commit']} -> {r['after_commit']} |")
md += ["", "## Simulator files changed between the pins (sim/<class>, sim/core, sim/common; test results left out)", ""]
for c in classes:
    md.append(f"- {c}: " + ("; ".join(code[c]) if code[c] else "none"))
(HERE / "stale-compare-1214.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"rows {len(rows)}, flagged {len(flags)}" + "".join(f"\n  {r['class']} {r['entry']} {r['label']}: {r['before']} -> {r['after']} ({r['pct']}%)"
                                                     for r in flags))
sys.exit(1 if flags else 0)
