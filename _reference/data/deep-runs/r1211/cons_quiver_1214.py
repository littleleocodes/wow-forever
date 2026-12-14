"""The five hunter picks' consumables measured again with the list's quiver (2026-12-14, the Delegator after the freshness gate's first run:
they had been measured with quiverBonus null while their pages race with the list's AncientSinewWrappedLamina; the pushed hunter pages
carry the no-quiver numbers). For each page:
  - its record as it stands is kept as r1211/cons-before-quiver-1214/<record> (once; never overwritten);
  - its candidates are made again by the queue's own rule (cons_queue_1211.candidates) from the working tree's set and entry, into
    r1211/cons-cand-quiver-1214/;
  - cons_measure_1211.py --worktree --cand: 12,000 fights, seeds 1 and 2, the page setting with the page's bag (page_bag), the current pin.
Then the comparison, r1211/cons-quiver-compare-1214.json/.md, in cons-elite-compare's shape (mean gain over the seeds, cons_section_1211's
groups). Exit 1 when a measurement fails.
    python -u _reference/data/deep-runs/r1211/cons_quiver_1214.py [--compare-only]
"""
import argparse
import json
import shutil
import subprocess
import sys

import cons_elite_1214 as E

HERE, ROOT, Q = E.HERE, E.ROOT, E.Q
PAGES = [("hunter", s, False) for s in ("Beast Mastery", "Hybrid Beast Mastery/Marksmanship", "Hybrid Beast Mastery/Survival",
                                        "Marksmanship", "Survival")]
BEFORE = HERE / "cons-before-quiver-1214"
CAND = HERE / "cons-cand-quiver-1214"


def measure():
    specs = json.loads((ROOT / "_reference/data/raidsim/specs.json").read_text(encoding="utf-8"))
    picks = json.loads((HERE / "page-picks-1211.json").read_text(encoding="utf-8"))
    BEFORE.mkdir(exist_ok=True)
    CAND.mkdir(exist_ok=True)
    bad = []
    for cls, spec, tank in PAGES:
        key = f"{cls}|{spec}"
        rn = E.rec_name(cls, spec, tank)
        if not (BEFORE / rn).exists():
            shutil.copy2(HERE / rn, BEFORE / rn)
        row = next(r for r in picks[cls] if r[0] == spec)
        ename = row[2] if isinstance(row[2], str) else row[2][0]
        items = json.loads(Q.PS.set_file(cls, spec).read_text(encoding="utf-8"))["items"]
        cands, unfit = Q.candidates(cls, spec, specs[cls][ename].get("consumables") or {}, items)
        cf = CAND / f"{cls}-{Q.SM.slug(spec)}.json"
        cf.write_text(json.dumps(cands, indent=1) + "\n", encoding="utf-8")
        E.say(f"quiver {key}: {len(cands)} candidates; unfit {unfit}")
        p = subprocess.run([sys.executable, "-u", str(HERE / "cons_measure_1211.py"), cls, spec, "--worktree", "--cand", str(cf)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
        if p.returncode:
            E.say(f"quiver {key}: FAILED {p.stderr[-800:]}")
            bad.append(key)
            continue
        rec = json.loads((HERE / rn).read_text(encoding="utf-8"))
        if rec.get("bag") != Q.PS.list_bag(cls, spec):
            E.say(f"quiver {key}: FAILED: measured with bag {rec.get('bag')}")
            bad.append(key)
            continue
        for ln in p.stdout.splitlines():
            E.say(f"quiver {key}: {ln}")
    return bad


def compare():
    out, md = [], ["# Hunter consumables with the list's quiver (2026-12-14)", "",
                   "Before: measured with quiverBonus null; after: with the page's bag (AncientSinewWrappedLamina). Mean gain over seeds 1 and "
                   "2; groups by cons_section_1211's thresholds (Core 1%+, Worth it 0.3-1%, Marginal under 0.3%).", ""]
    for cls, spec, tank in PAGES:
        rn = E.rec_name(cls, spec, tank)
        a = json.loads((BEFORE / rn).read_text(encoding="utf-8"))
        b = json.loads((HERE / rn).read_text(encoding="utf-8"))
        rows = []
        for k in sorted(set(a["rows"]) | set(b["rows"])):
            ga = E.mean_gain(a["rows"][k]) if k in a["rows"] else None
            gb = E.mean_gain(b["rows"][k]) if k in b["rows"] else None
            rows.append({"row": k, "before": ga, "after": gb, "group_before": E.group(ga) if ga is not None else None,
                         "group_after": E.group(gb) if gb is not None else None})
        moved = [r for r in rows if r["group_before"] != r["group_after"]]
        out.append({"page": f"{cls}|{spec}", "bag_before": a.get("bag"), "bag_after": b.get("bag"), "base_before": a["base"],
                    "base_after": b["base"], "moved": len(moved), "rows": rows})
        md += [f"## {cls} {spec}: {len(moved)} rows change group", "", "| Row | Before | After | Group |", "|---|---|---|---|"]
        for r in sorted(rows, key=lambda r: r["group_before"] == r["group_after"]):
            f = lambda g: "-" if g is None else f"{g:+.2%}"   # noqa: E731
            gr = r["group_after"] if r["group_before"] == r["group_after"] else f"**{r['group_before']} -> {r['group_after']}**"
            md.append(f"| {r['row']} | {f(r['before'])} | {f(r['after'])} | {gr} |")
        md.append("")
    (HERE / "cons-quiver-compare-1214.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (HERE / "cons-quiver-compare-1214.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    E.say(f"quiver compare: {sum(o['moved'] for o in out)} rows change group over {len(out)} pages "
          f"({', '.join(o['page'] + ' ' + str(o['moved']) for o in out if o['moved'])})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compare-only", action="store_true")
    a = ap.parse_args()
    bad = [] if a.compare_only else measure()
    if bad:
        E.say(f"STOP: {len(bad)} measurements failed: {bad}")
        sys.exit(1)
    compare()
    E.say("hunter quiver re-measure done")


if __name__ == "__main__":
    main()
