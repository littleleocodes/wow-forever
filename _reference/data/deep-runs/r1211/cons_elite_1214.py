"""E-lite's consumables re-measure (2026-12-14, the Delegator's yes to section 5 of r1211/e-lite-design-1214.md, and to running it before the
17 Wowhead reads). The pages whose True Pre-BiS set differs from origin/main's in an item or an enchant: the design's 15 (stage A) and
the paladin tank (B1: Talisman of Evasion's enchant 904 -> 925); the bear's and the warrior tank's sets were also remade in B1. The 19
other pages' sets differ only in the stamp fields (rules, feedback, kept): their records stand. For each page:
  - its record measured on the pushed set is kept as r1211/cons-before-1214/<record> (once; never overwritten);
  - its candidates are made again by the queues' own rules (cons_queue_1211.candidates, cons_tank_queue_1211.candidates) from the
    working tree's set and entry (a stone fits the weapon the new set holds), into r1211/cons-cand-1214/;
  - cons_measure_1211.py --worktree [--tank] --cand: 12,000 fights, seeds 1 and 2, the page setting, the current pin.
A page whose record already says "worktree:" is skipped (resumable). Then the comparison, r1211/cons-elite-compare-1214.json/.md:
every row's mean gain before and after and its group (cons_section_1211's rule: Core 1% or more, Worth it 0.3-1%, Marginal under 0.3%;
the free-item and tank Health rules are the section's own and are not judged here), rows that change group first. The section is
rendered from the new records by cons_section_1211.py at the render step. Exit 1 when a measurement fails.
    python -u _reference/data/deep-runs/r1211/cons_elite_1214.py [--compare-only]"""
import argparse
import datetime
import json
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cons_queue_1211 as Q  # noqa: E402
import cons_tank_queue_1211 as TQ  # noqa: E402

ROOT = Q.ROOT
PAGES = [("druid", "Balance", False), ("druid", "Feral Combat", True), ("hunter", "Hybrid Beast Mastery/Survival", False),
         ("hunter", "Marksmanship", False), ("hunter", "Survival", False), ("mage", "Hybrid Fire/Frost", False),
         ("paladin", "Hybrid Holy/Retribution", False), ("paladin", "Protection", True), ("paladin", "Retribution", False),
         ("rogue", "Hybrid Assassination/Subtlety", False), ("shaman", "Elemental", False),
         ("shaman", "Hybrid Elemental/Enhancement", False), ("warlock", "Demonology", False), ("warlock", "Destruction", False),
         ("warrior", "Arms", False), ("warrior", "Protection", True)]
BEFORE = HERE / "cons-before-1214"
CAND = HERE / "cons-cand-1214"
LOG = HERE / "cons-elite-1214.log"


def say(t):
    line = f"{datetime.datetime.now():%Y-%m-%d %H:%M} {t}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def rec_name(cls, spec, tank):
    return f"cons-measure-{cls}-{Q.SM.slug(spec)}{'-tank' if tank else ''}-1211.json"


def group(g):
    return "Core" if g >= 0.01 else "Worth it" if g >= 0.003 else "Marginal"


def mean_gain(r):
    v = list((r.get("gain") or {}).values())
    return sum(v) / len(v) if v else None


def measure():
    specs = json.loads((ROOT / "_reference/data/raidsim/specs.json").read_text(encoding="utf-8"))
    picks = json.loads((HERE / "page-picks-1211.json").read_text(encoding="utf-8"))
    T = json.loads((HERE / "e1" / "pick-table-1201.json").read_text(encoding="utf-8"))["table"]
    BEFORE.mkdir(exist_ok=True)
    CAND.mkdir(exist_ok=True)
    bad = []
    for cls, spec, tank in PAGES:
        key = f"{cls}|{spec}{' (tank)' if tank else ''}"
        rn = rec_name(cls, spec, tank)
        cur = HERE / rn
        if not (BEFORE / rn).exists():
            shutil.copy2(cur, BEFORE / rn)
        if json.loads(cur.read_text(encoding="utf-8")).get("set", "").startswith("worktree:"):
            say(f"{key}: measured in the working tree's set already, skipped")
            continue
        if tank:
            pk = T[key]["pick"]
            cons = specs[cls][pk["entry"]].get("consumables") or {}
            items = json.loads((ROOT / pk["set"]).read_text(encoding="utf-8"))["items"]
            cands, unfit = TQ.candidates(cls, cons, items), []
        else:
            row = next(r for r in picks[cls] if r[0] == spec)
            ename = row[2] if isinstance(row[2], str) else row[2][0]
            items = json.loads(Q.PS.set_file(cls, spec).read_text(encoding="utf-8"))["items"]
            cands, unfit = Q.candidates(cls, spec, specs[cls][ename].get("consumables") or {}, items)
        cf = CAND / f"{cls}-{Q.SM.slug(spec)}{'-tank' if tank else ''}.json"
        cf.write_text(json.dumps(cands, indent=1) + "\n", encoding="utf-8")
        if unfit:
            (CAND / f"{cls}-{Q.SM.slug(spec)}-unfit.json").write_text(json.dumps(unfit, indent=1) + "\n", encoding="utf-8")
        say(f"{key}: {len(cands)} candidates; unfit {unfit}")
        p = subprocess.run([sys.executable, "-u", str(HERE / "cons_measure_1211.py"), cls, spec, "--worktree", "--cand", str(cf)]
                           + (["--tank"] if tank else []), capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
        if p.returncode:
            say(f"{key}: FAILED {p.stderr[-800:]}")
            bad.append(key)
            continue
        for ln in p.stdout.splitlines():
            say(f"{key}: {ln}")
    return bad


def compare():
    out, md = [], ["# Consumables before and after E-lite's sets (2026-12-14)", "",
                   "Mean gain over seeds 1 and 2; groups by cons_section_1211's thresholds (Core 1%+, Worth it 0.3-1%, Marginal under 0.3%).", ""]
    for cls, spec, tank in PAGES:
        rn = rec_name(cls, spec, tank)
        a = json.loads((BEFORE / rn).read_text(encoding="utf-8"))
        b = json.loads((HERE / rn).read_text(encoding="utf-8"))
        rows = []
        for k in sorted(set(a["rows"]) | set(b["rows"])):
            ga, gb = (mean_gain(a["rows"][k]) if k in a["rows"] else None), (mean_gain(b["rows"][k]) if k in b["rows"] else None)
            rows.append({"row": k, "before": ga, "after": gb, "group_before": group(ga) if ga is not None else None,
                         "group_after": group(gb) if gb is not None else None})
        moved = [r for r in rows if r["group_before"] != r["group_after"]]
        out.append({"page": f"{cls}|{spec}{' (tank)' if tank else ''}", "set_before": a["set"], "set_after": b["set"],
                    "base_before": a["base"], "base_after": b["base"], "moved": len(moved), "rows": rows})
        md += [f"## {cls} {spec}{' (tank)' if tank else ''}: {len(moved)} rows change group", ""]
        md += ["| Row | Before | After | Group |", "|---|---|---|---|"]
        for r in sorted(rows, key=lambda r: r["group_before"] == r["group_after"]):
            f = lambda g: "-" if g is None else f"{g:+.2%}"   # noqa: E731
            gr = r["group_after"] if r["group_before"] == r["group_after"] else f"**{r['group_before']} -> {r['group_after']}**"
            md.append(f"| {r['row']} | {f(r['before'])} | {f(r['after'])} | {gr} |")
        md.append("")
    (HERE / "cons-elite-compare-1214.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (HERE / "cons-elite-compare-1214.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    say(f"compare: {sum(o['moved'] for o in out)} rows change group over {len(out)} pages "
        f"({', '.join(o['page'] + ' ' + str(o['moved']) for o in out if o['moved'])})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compare-only", action="store_true")
    a = ap.parse_args()
    bad = [] if a.compare_only else measure()
    if bad:
        say(f"STOP: {len(bad)} measurements failed: {bad}")
        sys.exit(1)
    compare()
    say("consumables re-measure done")


if __name__ == "__main__":
    main()
