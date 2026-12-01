"""The share of each raid pick's damage that takes Forever's Spell Piercing bonus (2026-12-01, the audit session: GearCheck should score
piercing from the player's own total, since the bonus has a threshold and a curve, not a slope).

    python _reference/data/raidsim/piercing_share.py [classes] [--iterations 10000] [--min-weight 0.05]

The simulator (sim/core/spell_resistances.go; upstream's evidence EV-0142): against a target with no resistance (every raid target here) a
spell's average share is -P / (P + 8L + 19), paid out as bonus damage on hits and full-share ticks; a share under 1% pays nothing; ticks at
a tenth of the share (most DoTs, channels' ticks) and binary DoT ticks take none; Holy, physical and the shaman's totems none. So
bonus(P) = f x P / (P + 499) at level 60 (0 while P / (P + 499) < 1%), with f the share of the pick's damage that takes the full bonus.
f is measured, not classified by spell: the pick in its True Pre-BiS list set in the page setting (page_setting.page_config), once with
the set's and the talents' piercing taken off (P = 0: no bonus; Arcane Subtlety's 8 or 15) and once at P = 50, common fights; f = (DPS50 / DPS0 - 1) / (50 / 549). Writes
raidsim/piercing-share.json (per class and spec: f, the set's own P, DPS at 0 and 50, the fights); addon_values.py turns it into each
entry's "piercing" block. Entries whose piercing weight in raidsim/addon-weights.json is under --min-weight DPS a point are skipped."""
import argparse
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(DATA)]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402
import paths  # noqa: E402
import addon_weights as AW  # noqa: E402

OUT = HERE / "piercing-share.json"
K60 = 8 * 60 + 19
P_HI = 50
# (2026-12-01, found while drafting the Frost guide's threat line) talents that pierce (the simulator applies them as Spell Piercing,
# sim/mage/talents_arcane.go: ParseStatic of the rank): the only one in the Forever trees, by rank
TALENT_PIERCE = {"Arcane Subtlety": [8, 15]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--iterations", type=int, default=10000)
    ap.add_argument("--min-weight", type=float, default=0.05)
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    import gear_tiers as GT
    db, _ = GT.load_db(repo)
    aw = json.load(open(AW.OUT, encoding="utf-8"))
    table = json.load(open(AW.TABLE, encoding="utf-8"))["table"]
    rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {"rows": {}}
    rec.update(made=datetime.date.today().isoformat(), k60=K60, p_hi=P_HI, iterations=a.iterations,
               method="the pick in its True Pre-BiS list set, page setting, the set's piercing taken off (P = 0) against P = 50, common fights")
    for key, row in sorted(table.items()):
        cls, spec = key.split("|")[0], key.split("|")[1]
        if "(tank)" in key or a.classes and cls not in a.classes:
            continue
        pk = row.get("pick") or {}
        if not pk.get("build"):
            continue
        pt = ((aw["rows"].get(key) or {}).get("points") or {}).get("True Pre-BiS") or {}
        w = (pt.get("weights") or {}).get("StatSpellPiercing")
        if w is None:
            print(f"{key}: no True Pre-BiS weights yet, skipped", flush=True)
            continue
        if w < a.min_weight:
            rec["rows"][key] = {"class": cls, "spec": spec, "build": pk["build"], "f": 0.0, "weight": w,
                                "note": f"piercing weight {w:.3f} DPS a point: no measurable bonus"}
            continue
        entry = R.SPECS[cls][pk["entry"]]
        b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[pk["build"]]
        tal = R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))
        page = json.load(open(paths.raidsim_dir(cls) / f"{pk['entry']}-page.json", encoding="utf-8"))
        f = ROOT / pt["set"]
        items = json.load(open(f, encoding="utf-8"))["items"]
        p_set = sum(((db.get((x or {}).get("id")) or {}).get("scalingOptions", {}).get("0", {}).get("stats", {}).get("12", 0) or 0)
                    for x in items if x)
        alloc = R.alloc_of(b)
        p_tal = sum(TALENT_PIERCE[n][r - 1] for n, r in alloc.items() if n in TALENT_PIERCE and r)
        cfg = PS.page_config(cls, pk["entry"], entry, repo, a.iterations, page.get("target"), pt.get("bag"))
        base = {"talents": tal, "gear_json": {"items": items}}
        cfg.update(seed=R.sim_seed(1), builds=[dict(base, label="p0", bonus_stats={"StatSpellPiercing": -float(p_set + p_tal)}),
                                               dict(base, label="p50", bonus_stats={"StatSpellPiercing": float(P_HI - p_set - p_tal)})])
        res = AW.bench(repo, cfg, f"pierce-{cls}")
        d0, d50 = res["p0"]["dps"], res["p50"]["dps"]
        share = (d50 / d0 - 1) / (P_HI / (P_HI + K60))
        rec["rows"][key] = {"class": cls, "spec": spec, "build": pk["build"], "f": round(share, 4), "p_set": p_set, "dps_p0": round(d0, 2),
                            "dps_p50": round(d50, 2), "weight": w, "p_talent": p_tal, "set": pt["set"], "content_sha": pt["content_sha"],
                            "rotation_sha": pt["rotation_sha"]}
        print(f"{key}: f {share:.3f} (set P {p_set}, talents {p_tal}, {d0:.1f} -> {d50:.1f} DPS)", flush=True)
        OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
