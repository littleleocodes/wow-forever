"""The preset gate at the re-pin of 2026-12-14 (pin 3e9640d89; the Delegator's design, read-only): every raid pick of the pushed pages
against every simulator preset of its spec, raced fresh on the pin, in the pages' own setting (page_setting.page_entry: each build in its
spec's True Pre-BiS main set, full raid, the entry's raid rotation and options, 10,000 fights, seeds 1 and 2; tanks by tank value in the
tank list set). Nothing the pages read is written: the fresh records go to deep-runs/pg1214/, the report to deep-runs/preset-gate-1214.md
and .json.

Per spec of the pick table (deep-runs/r1211/pushed-picks/pick-table-fe5996ea.json, the table of the pushed pages): the pick's fresh number on both
seeds, each preset row of that spec in any entry of the class (page_setting files a preset under the spec its talents make), its gap on
each seed, and a verdict:
  AHEAD       more than 0.5% above the pick on both seeds and passing the rules (own rotation, signature): goes to the Delegator;
  AHEAD-FAILS more than 0.5% above on both seeds but raced in an entry whose rotation is not built for its spec, or failing its signature
              rule: listed, not counted as ahead;
  within      otherwise.
Drift: the fresh pick and preset numbers against the stored page records (a change above 0.1% is listed).
The simulator ships no leveling presets (presets.ts holds raid talents only), so leveling picks have nothing to gate here.

    python _reference/data/deep-runs/preset_gate_1214.py [--race] [--report] [classes]"""
import argparse
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402
import raid_signature as RSIG  # noqa: E402
import spec_modes as SM  # noqa: E402
import paths  # noqa: E402

OUT = HERE / "pg1214"
TABLE = HERE / "r1211" / "pushed-picks" / "pick-table-fe5996ea.json"
LINE = 0.005


def race(classes):
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    OUT.mkdir(exist_ok=True)
    for cls in classes:
        for ename, e in R.SPECS[cls].items():
            if not isinstance(e, dict):
                continue
            f = OUT / f"{cls}__{ename}.json"
            if f.exists():
                continue
            if not (paths.raidsim_dir(cls) / f"{ename}-page.json").exists():
                continue   # an entry the pages do not race (no page record) is no page's
            rec = PS.page_entry(cls, ename, repo, 10000)
            if not rec:
                continue
            f.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"{datetime.datetime.now():%H:%M} raced {cls} {ename}: {len(rec['results'])} rows", flush=True)


def seeds_of(r, tank):
    if tank:
        v = r.get("value") or {}
        return [x["value"] for k, x in sorted(v.items()) if k != "page" and isinstance(x, dict) and x.get("value") is not None]
    d = r.get("dps") or {}
    return [d[k] for k in sorted(d) if k.startswith("seed")]


def trees_of(spec):
    s = spec.replace(" (tank)", "")
    return set(s[len("Hybrid "):].split("/")) if s.startswith("Hybrid ") else {s}


def report(classes):
    table = json.load(open(TABLE, encoding="utf-8"))["table"]
    out, md = [], []
    for key, v in sorted(table.items()):
        cls, spec = key.split("|", 1)
        if cls not in classes:
            continue
        tank = spec.endswith("(tank)")
        bspec = spec.replace(" (tank)", "")
        p = v.get("pick") or {}
        fresh = {}
        for f in sorted(OUT.glob(f"{cls}__*.json")):
            rec = json.load(open(f, encoding="utf-8"))
            if bool(rec.get("tank")) != tank:
                continue
            fresh[rec["entry"]] = rec
        prow = next((r for r in (fresh.get(p.get("entry")) or {}).get("results", []) if r["label"] == p.get("build")), None)
        row = {"spec": key, "pick": p.get("build"), "entry": p.get("entry"), "stored": p.get("number"), "presets": []}
        if not prow:
            row["error"] = "the pick has no fresh row"
            out.append(row)
            continue
        ps = seeds_of(prow, tank)
        row["fresh"] = ps
        row["fresh_mean"] = sum(ps) / len(ps)
        if p.get("number"):
            row["drift"] = row["fresh_mean"] / p["number"] - 1
        for en, rec in sorted(fresh.items()):
            stored = {}
            sf = paths.raidsim_dir(cls) / f"{en}-page.json"
            if sf.exists():
                stored = {r["label"]: r for r in json.load(open(sf, encoding="utf-8"))["results"]}
            ent_trees = SM.RAID_ENTRY_TREES.get((cls, en))
            for r in rec["results"]:
                if r.get("ours") or r.get("spec") != bspec:
                    continue
                s = seeds_of(r, tank)
                if len(s) != len(ps) or not s:
                    continue
                gaps = [a / b - 1 for a, b in zip(s, ps)]
                own = None if ent_trees is None else (bspec in ent_trees or bool(trees_of(bspec) & {t for x in ent_trees for t in trees_of(x)}
                                                                                   if bspec.startswith("Hybrid ") else bspec in ent_trees))
                sig = None if tank else RSIG.check_shares(cls, bspec, r.get("raid_shares") or {}, r.get("raid_casts") or None,
                                                          trees=ent_trees)
                ahead = all(g > LINE for g in gaps)
                fails = []
                if own is False:
                    fails.append(f"rotation of {', '.join(sorted(ent_trees))}, not {bspec}'s")
                if sig and not sig.get("ok"):
                    fails.append(f"signature: {sig.get('why') or 'fails'}")
                verdict = ("AHEAD-FAILS" if fails else "AHEAD") if ahead else "within"
                st = stored.get(r["label"])
                sd = None
                if st:
                    ss = seeds_of(st, tank)
                    if ss:
                        sd = (sum(s) / len(s)) / (sum(ss) / len(ss)) - 1
                row["presets"].append({"label": r["label"], "entry": en, "seeds": s, "gaps": gaps, "verdict": verdict, "fails": fails,
                                       "own_rotation": own, "signature": (sig or {}).get("ok"), "drift": sd,
                                       **({"gated_from": r["gated_from"]} if r.get("gated_from") else {})})
        row["presets"].sort(key=lambda x: -min(x["gaps"]))
        out.append(row)
    js = {"made": datetime.datetime.now().isoformat(timespec="minutes"), "line": LINE, "fights": 10000, "seeds": [1, 2],
          "setting": "page_setting.page_entry (True Pre-BiS main set, full raid, entry raid rotation)", "rows": out}
    (HERE / "preset-gate-1214.json").write_text(json.dumps(js, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    unit = lambda k: "tank value" if k.endswith("(tank)") else "DPS"
    ahead = [(r, x) for r in out for x in r["presets"] if x["verdict"] != "within"]
    drift = [r for r in out if abs(r.get("drift") or 0) > 0.001] + [r for r in out if any(abs(x.get("drift") or 0) > 0.001 for x in r["presets"])]
    md += ["# Preset gate at the re-pin of 2026-12-14 (pin 3e9640d89)", "",
           "What it compares: each raid pick on the pushed pages against every simulator preset of the same spec, raced fresh on the pin",
           "(3e9640d89) in the pages' own setting: each build in its spec's True Pre-BiS set, full raid, the entry's raid rotation, 10,000",
           "fights on seeds 1 and 2 (tanks: tank value). A preset is AHEAD when it is more than 0.5% above the pick on both seeds and passes",
           "the rules (an entry rotation built for its spec, its signature spells); AHEAD-FAILS is ahead but breaks a rule. Read-only: no",
           "build, rotation, set or page was written. The simulator ships no leveling presets, so the leveling picks have nothing to gate.", "",
           f"Result: {len(out)} picks; {sum(1 for _, x in ahead if x['verdict'] == 'AHEAD')} presets AHEAD, "
           f"{sum(1 for _, x in ahead if x['verdict'] == 'AHEAD-FAILS')} AHEAD-FAILS; drift above 0.1% against the stored page records: "
           f"{len({r['spec'] for r in drift})} specs.", "",
           "| Spec | Pick (entry) | Pick seeds | Best preset (entry) | Preset seeds | Gaps | Verdict |", "|---|---|---|---|---|---|---|"]
    for r in out:
        if r.get("error"):
            md.append(f"| {r['spec']} | {r['pick']} ({r['entry']}) | {r['error']} | | | | |")
            continue
        fmt = (lambda xs: " / ".join(f"{x:.4f}" for x in xs)) if r["spec"].endswith("(tank)") else (lambda xs: " / ".join(f"{x:.1f}" for x in xs))
        b = r["presets"][0] if r["presets"] else None
        if b:
            md.append(f"| {r['spec']} | {r['pick']} ({r['entry']}) | {fmt(r['fresh'])} | {b['label'][len('sim preset: '):]} ({b['entry']}) | "
                      f"{fmt(b['seeds'])} | {' / '.join(f'{g:+.2%}' for g in b['gaps'])} | {b['verdict']}"
                      f"{': ' + '; '.join(b['fails']) if b['fails'] else ''} |")
        else:
            md.append(f"| {r['spec']} | {r['pick']} ({r['entry']}) | {fmt(r['fresh'])} | no preset of this spec | | | - |")
    if ahead:
        md += ["", "## Presets above the line", ""]
        for r, x in ahead:
            md.append(f"- {r['spec']}: {x['label']} in {x['entry']}, {' / '.join(f'{g:+.2%}' for g in x['gaps'])} against {r['pick']} "
                      f"({unit(r['spec'])}); {x['verdict']}{': ' + '; '.join(x['fails']) if x['fails'] else ''}")
    md += ["", "## Drift against the stored page records (above 0.1%)", ""]
    seen = set()
    for r in out:
        if abs(r.get("drift") or 0) > 0.001:
            md.append(f"- {r['spec']}: pick {r['pick']} {r['drift']:+.2%} (stored {r['stored']}, fresh {r['fresh_mean']:.2f})")
        for x in r["presets"]:
            if abs(x.get("drift") or 0) > 0.001 and (x["label"], x["entry"]) not in seen:
                seen.add((x["label"], x["entry"]))
                md.append(f"- {r['spec']}: {x['label']} in {x['entry']} {x['drift']:+.2%}")
    if len(md) and md[-1] == "":
        md.append("none")
    (HERE / "preset-gate-1214.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*", default=list(PS.CLASSES))
    ap.add_argument("--race", action="store_true")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if a.race:
        race(a.classes)
    if a.report:
        report(a.classes)


if __name__ == "__main__":
    main()
