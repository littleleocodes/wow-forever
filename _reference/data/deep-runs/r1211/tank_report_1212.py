"""The tank stage's checks and report (2026-12-12, the Delegator's decision of 03:45). For the warrior's and the bear's Easy and True
Pre-BiS sets (raidsim/tank-gear.json): fatal checks (the file passes today's guard and can be worn; the record names the file's items; the
record carries keep_on_tie and the base's measurement; a written set below its base on both seeds), then per set the pushed set's, the
base's and the written set's tank value, threat and damage taken on seeds 1 and 2, and kept or replaced.
-> r1211/tank-report-1212.json and .md; exit 1 on a failed check."""
import argparse, json, os, pathlib, sys
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]; ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
R = GT.R; R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
rec = json.load(open(D / "raidsim" / "tank-gear.json", encoding="utf-8"))
bad, rows = [], []
LABEL = {"dungeon": "Easy", "prebis": "True Pre-BiS", "bis": "True BiS"}
TIERS = os.environ.get("WOW_FOREVER_TANK_TIERS", "dungeon,prebis").split(",")   # (2026-12-12) stage B: bis
NAME = os.environ.get("WOW_FOREVER_TANK_REPORT", "tank-report-1212")
for cls in os.environ.get("WOW_FOREVER_TANK_CLASSES", "warrior,druid").split(","):   # (2026-12-14, E-lite: the paladin too)
    for tier in TIERS:
        g = (rec.get(cls) or {}).get(tier) or {}
        f = ROOT / g.get("gear", "")
        if not g.get("gear") or not f.exists():
            bad.append(f"{cls} {tier}: no set file in the record"); continue
        its = GT.norm17(json.load(open(f, encoding="utf-8"))["items"])
        b = GT.list_guard(its, tier, db, zones, repo, cls=cls) + GT.wear_check(cls, its, db)
        bad += [f"{cls} {tier}: {x}" for x in b]
        names = [(db.get(x.get("id")) or {}).get("name") if x.get("id") else None for x in its]
        if list(g.get("names") or []) + [None] * (17 - len(g.get("names") or [])) != names:
            bad.append(f"{cls} {tier}: the record's names differ from the file")
        kt, base = g.get("keep_on_tie") or {}, g.get("base") or {}
        if not kt.get("result"):
            bad.append(f"{cls} {tier}: no keep_on_tie in the record")
        if not base.get("runs"):
            bad.append(f"{cls} {tier}: the base was not measured against the pushed set")
        runs = base.get("runs") or {}
        row = {"class": cls, "list": LABEL[tier], "result": kt.get("result"), "file": f.name}
        for sd in ("1", "2"):
            rr = runs.get(sd) or {}
            row[f"pushed_{sd}"], row[f"base_{sd}"] = rr.get("pushed"), rr.get("base")
            if kt.get("result") == "the made set replaces the base":
                row[f"written_{sd}"] = (kt.get("runs") or {}).get(sd, {}).get("new")
            else:   # kept, or the made set is the base: the written set is the base
                row[f"written_{sd}"] = rr.get("base")
        if kt.get("result") == "the made set replaces the base" and all((kt.get("gains") or [0, 0])[i] < 0 for i in (0, 1)):
            bad.append(f"{cls} {tier}: the written set is below its base on both seeds")
        row.update(gains_vs_base=kt.get("gains"), base_vs_pushed=base.get("base_vs_pushed"),
                   swaps=[{k: s.get(k) for k in ("slot", "name", "gains", "not_raced")} for s in kt.get("swaps") or []],
                   enchant_confirm=((g.get("enchants") or {}).get("confirm") or {}).get("slots"))
        rows.append(row)
out = {"rows": rows, "failed": bad}
(H / f"{NAME}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
v = lambda x: f"{x['value']:.4f} (threat {x['threat']:.1f}, taken {x['dtps']:.1f})" if x else "-"  # noqa: E731
md = [f"# Tank stage: {' and '.join(LABEL[t] for t in TIERS)} (2026-12-12)", "", "| Tank | List | Seed | Pushed | Base | Written | Result |", "|---|---|---|---|---|---|---|"]
for r in rows:
    for sd in ("1", "2"):
        md.append(f"| {r['class']} | {r['list']} | {sd} | {v(r[f'pushed_{sd}'])} | {v(r[f'base_{sd}'])} | {v(r[f'written_{sd}'])} | {r['result']} |")
md += ["", "Failed checks: " + ("; ".join(bad) if bad else "none")]
(H / f"{NAME}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md), flush=True)
sys.exit(1 if bad else 0)
