"""Read-only races of step 4b (2026-12-04, the narrow re-pin; the Delegator's answers on STOP B part 1). The page setting (page_setting:
full raid, the spec's True Pre-BiS set, the entry's options and written consumables, 180 s), 10,000 fights, seeds 1 and 2 (run.sim_seed):
- balance: our pick (balance-eclipse-preset-raid), the simulator's Moonkin build as it ships, and that build after the exact filler pass
  (deep-runs/m1125/step4/moonkin-fillers-1204.json) when the pass moved points;
- arcane: arcane-fire-raid under our raid rotation (the committed file), upstream's arcaneFireFill (converted, apls/mage/upstream/), and
  ours re-tuned by apl_opt in the scratch worktree F:/wow-forever-s4b (its arcane-dps-raid.apl.json), when that file exists.
Writes only deep-runs/m1125/step4/step4b-races-1204.json.
    python _reference/data/deep-runs/step4b_races_1204.py [balance|arcane ...]
"""
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import page_setting as PS  # noqa: E402
import paths  # noqa: E402
import run as R  # noqa: E402

OUT = HERE / "m1125" / "step4" / "step4b-races-1204.json"
WT = pathlib.Path("F:/wow-forever-s4b")
FIGHTS = 10000


def bench(repo, cfg, tag):
    p = repo / "bench" / f"s4b1204-{tag}.json"
    p.write_text(json.dumps(cfg), encoding="utf-8")
    exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
    r = subprocess.run([str(exe), "--config", str(p), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(f"step4b: bench failed ({tag}): {r.stderr[-800:]}")
    R.check_bench_stderr(r, tag)
    return {x["label"]: x for x in (json.loads(ln) for ln in r.stdout.splitlines() if ln.startswith("{"))}


def build_string(repo, cls, bid):
    b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[bid]
    return R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))


def race(repo, cls, spec, ename, rows, apls=None):
    """rows: [(label, talents)]; apls: {label: rotation path} to race one build under several rotations (one bench call each)."""
    entry = R.SPECS[cls][ename]
    items = json.load(open(PS.set_file(cls, spec), encoding="utf-8"))["items"]
    tt = PS.target_type(cls, {"x": items})
    base = PS.page_config(cls, ename, entry, repo, FIGHTS, tt, PS.list_bag(cls, spec) if cls == "hunter" else None)
    out = {}
    for seed in (1, 2):
        if apls:
            res = {}
            for lab, apl in apls.items():
                cfg = dict(base, apl=str(apl), seed=R.sim_seed(seed), builds=[{"label": lab, "talents": rows[0][1], "gear_json": {"items": items}}])
                res.update(bench(repo, cfg, f"{ename}-{lab}-{seed}"))
        else:
            cfg = dict(base, seed=R.sim_seed(seed), builds=[{"label": lab, "talents": t, "gear_json": {"items": items}} for lab, t in rows])
            res = bench(repo, cfg, f"{ename}-{seed}")
        for lab, x in res.items():
            out.setdefault(lab, {})[f"seed{seed}"] = x["dps"]
            out[lab].setdefault("casts", {})
            if seed == 1:
                out[lab]["casts"] = {a.get("name") or str(a.get("spellId")): a.get("casts") for a in x.get("actions") or [] if a.get("casts")}
    ref = next(iter(out))
    for lab, v in out.items():
        v["dps"] = round((v["seed1"] + v["seed2"]) / 2, 2)
        v["vs_" + ref] = [round(v[s] / out[ref][s] - 1, 5) for s in ("seed1", "seed2")]
    return {"set": str(PS.set_file(cls, spec)), "target": tt, "fights": FIGHTS, "pin": R.git_commit(repo)[:9], "rows": out}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("which", nargs="*", default=["balance", "arcane", "checks"])
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    rec = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    if "balance" in a.which:
        entry = R.SPECS["druid"]["balance-dps"]
        pr = {p["label"]: p["talents"] for p in R.sim_presets(repo, dict(entry, **{"preset_names": ["Moonkin"]}))}
        rows = [("ours", build_string(repo, "druid", "balance-eclipse-preset-raid")), ("moonkin", pr["sim preset: Moonkin"])]
        fp = HERE / "m1125" / "step4" / "moonkin-fillers-1204.json"
        fr = (json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else {}).get("druid/sim-preset-moonkin-1204") or {}
        if fr.get("moves"):
            flat = {n: r for items in fr["allocation"].values() for n, r in items if r}
            rows.append(("moonkin-repaired", R.talents_string(R.load_trees(repo, "druid"), flat)))
        rec["balance"] = dict(race(repo, "druid", "Balance", "balance-dps", rows), filler_moves=fr.get("moves"), filler_free=fr.get("free"))
    if "arcane" in a.which:
        entry = R.SPECS["mage"]["arcane-dps"]
        apls = {"ours": R.apl_path(entry, repo, "raid"), "upstream-arcaneFireFill": DATA / "raidsim" / "apls" / "mage" / "upstream" / "arcaneFireFill.apl.json"}
        tuned = WT / pathlib.Path(R.apl_label(entry, repo, "raid"))
        if tuned.exists() and tuned.read_bytes() != apls["ours"].read_bytes():
            apls["ours-retuned"] = tuned
        rec["arcane"] = dict(race(repo, "mage", "Arcane", "arcane-dps", [("arcane-fire-raid", build_string(repo, "mage", "arcane-fire-raid"))], apls),
                             rotations={k: str(v) for k, v in apls.items()})
    if "checks" in a.which:   # step 4's escalated short checks (run in the entry's gear): the moved build in the page setting
        table = json.load(open(HERE / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"]
        for f in sorted((HERE / "m1125" / "step4").glob("check-*.json")):
            c = json.loads(f.read_text(encoding="utf-8"))
            s = c.get("search") or {}
            if not s.get("moves") or not s.get("dps_start") or s["dps_end"] / s["dps_start"] - 1 < 0.005:
                continue
            cls = f.stem.split("-")[1]
            k = next((k for k, v in table.items() if k.startswith(cls + "|") and (v.get("pick") or {}).get("build") == s["start"]), None)
            if not k:
                continue
            spec, ename = k.split("|")[1], table[k]["pick"]["entry"]
            flat = {n: r for items in c["allocation"].values() for n, r in items if r}
            rows = [("pick", build_string(repo, cls, s["start"])), ("moved", R.talents_string(R.load_trees(repo, cls), flat))]
            rec[f"check:{cls}|{spec}"] = dict(race(repo, cls, spec, ename, rows), start=s["start"], moves=s["moves"],
                                              entry_gear_gain=s["gain"])
    OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    for k, v in rec.items():
        print(k, {lab: (x["dps"], x.get(next(kk for kk in x if kk.startswith("vs_")))) for lab, x in v["rows"].items()})


if __name__ == "__main__":
    main()
