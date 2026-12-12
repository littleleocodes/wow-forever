"""The addendum to the confirm report after the grouped confirm (the Delegator, 2026-12-12 11:18): the confirm report made again from the
records (the stage C report kept as confirm-report-1212-stageC.json/.md), then confirm-addendum-1212.md/.json: Holy/Retribution True
Pre-BiS's old row (stage C) and new row with its group and joint rows, the 16 lists' screen rows (on the written set; the four replaced
lists also on their pushed counterpart), the fingerprint move and whether the list joins the consumables re-measure at stage E.
    python _reference/data/deep-runs/r1211/group_addendum_1212.py"""
import json
import pathlib
import shutil
import subprocess
import sys

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import maker_fp as MF  # noqa: E402
import make_lists as M  # noqa: E402

for ext in ("json", "md"):
    src, keep = H / f"confirm-report-1212.{ext}", H / f"confirm-report-1212-stageC.{ext}"
    if not keep.exists():
        shutil.copy(src, keep)
subprocess.run([sys.executable, "-u", str(H / "confirm_report_1212.py")], check=True)
old = json.load(open(H / "confirm-report-1212-stageC.json", encoding="utf-8"))
new = json.load(open(H / "confirm-report-1212.json", encoding="utf-8"))
pick = lambda rep: next(r for r in rep["rows"] if (r["spec"], r["list"]) == ("Hybrid Holy/Retribution", "True Pre-BiS"))  # noqa: E731
o, n = pick(old), pick(new)
s = next(x for x in M.specs(["paladin"], ["Hybrid Holy/Retribution"]) if x["spec"] == "Hybrid Holy/Retribution")
cf = (json.load(open(s["record"], encoding="utf-8"))["gear"]["prebis"].get("enchants") or {}).get("confirm") or {}
restamp = json.load(open(H / "restamp-1212g.json", encoding="utf-8"))
held = json.load(open(H / "group-screen-1212.json", encoding="utf-8"))
cpr = json.load(open(H / "group-screen-1212-counterpart.json", encoding="utf-8"))
cons = [x for x in new.get("consumables_again_at_stage_e") or [] if "holy-retribution" in x["set"]]
out = {"fingerprint": {"from": restamp["from"], "to": MF.fingerprint(), "sets_restamped": restamp["kept"], "to_make_again": restamp["again"]},
       "holy_ret_prebis": {"old": o, "new": n, "groups": cf.get("groups"), "joint": cf.get("joint")},
       "consumables_again_at_stage_e": cons, "counts_before": old["counts"], "counts_after": new["counts"]}
(H / "confirm-addendum-1212.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
pct = lambda x: "-" if x is None else f"{x:+.3%}"  # noqa: E731
gl = lambda r: " / ".join(pct(x) for x in (r.get("gains") or [None, None]))  # noqa: E731
md = ["# Confirm report, addendum: the grouped confirm (2026-12-12)", "",
      f"Fingerprint {out['fingerprint']['from']} -> {out['fingerprint']['to']}: {restamp['kept']} sets re-stamped, "
      f"{len(restamp['again'])} to make again by the restamp's own rules.", "",
      "## Holy/Retribution True Pre-BiS, made again by the new code", "",
      "| | Result | Against | Gains (seed 1 / seed 2) | Items in | Items out |", "|---|---|---|---|---|---|",
      f"| Old (stage C) | {o['new'].get('result')} | {o['new'].get('against')} | {gl(o['new'])} | {', '.join((o['new'].get('items') or {}).get('in', []))} | "
      f"{', '.join((o['new'].get('items') or {}).get('out', []))} |",
      f"| New | {n['new'].get('result')} | {n['new'].get('against')} | {gl(n['new'])} | {', '.join((n['new'].get('items') or {}).get('in', []))} | "
      f"{', '.join((n['new'].get('items') or {}).get('out', []))} |", ""]
for g in cf.get("groups") or []:
    md.append(f"- Group {g['to']} on slots {'+'.join(map(str, g['slots']))}: {pct(g['gain_seed1'])} / {pct(g['gain_seed2'])}, mean "
              f"{pct(g['mean'])}, {'stands' if g['stands'] else 'refused'}.")
j = cf.get("joint")
md.append(f"- Joint check: {pct(j['gain_seed1'])} / {pct(j['gain_seed2'])}, {'clears (not adopted)' if j['clears'] else 'does not clear'}."
          if j else "- Joint check: no refused change left.")
md.append(f"- Consumables re-measure at stage E: {', '.join(x['set'] for x in cons) if cons else 'no change for this list'}.")
md += ["", "## The 16 lists not made again (the group screen, full raid, 12,000 fights, seeds 1 and 2)", "",
       "| Class | Spec | List | Base | Change | Seed 1 | Seed 2 | Mean | Clears |", "|---|---|---|---|---|---|---|---|---|"]
for base, rep in (("written set", held), ("pushed counterpart", cpr)):
    for r in rep["lists"]:
        if (r["spec"], r["list"]) == ("Hybrid Holy/Retribution", "True Pre-BiS"):
            continue
        for lab, x in r["results"].items():
            md.append(f"| {r['class']} | {r['spec']} | {r['list']} | {base} | {lab} | {pct(x['gains'][0])} | {pct(x['gains'][1])} | "
                      f"{pct(x['mean'])} | {'yes' if x['clears'] else 'no'} |")
md += ["", f"Counts before: {old['counts']}", "", f"Counts after: {new['counts']}"]
(H / "confirm-addendum-1212.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md[:16]))
