"""Each raid pick in its three list sets, in the page setting: one measurement the pages, the class READMEs, the rankings page and the tier
list all read (2026-12-01, the audit session's finding 1 of its read: the page ranked on its page record's number while its "This build in
each list's set" line and the READMEs' "By gear tier" tables printed pick_tiers' older measurement, other consumables and fights, 17 of 31
pages with two numbers for one thing).

    python _reference/data/raidsim/page_tiers.py [classes] [--iterations 10000]

Per damage pick of the pick table (deep-runs/m1125/pick-table-1201.json):
  - True Pre-BiS: the page record's own number (<entry>-page.json, the pick's row: dps.page and its seeds), not a second run; the record's
    set file must still hold the content it was raced on (page_setting.content_sha), else this tool stops;
  - Easy Pre-BiS and True BiS: page_setting.page_config with the tier's list set (page_setting.entry_set_file), the tier's hunter bag, the
    target type that set allows (page_setting.target_type: no worn item's creature-type condition on), 10,000 fights, seeds 1 and 2 (the
    page record's seeds, run.sim_seed), the mean of the two.
Writes raidsim/page-tiers.json {rows: {class|spec: {build, entry, tiers: {dungeon|prebis|bis: {dps, seed1, seed2, set, content_sha, target,
source}}}}}; render_modes.tier_lines, the class README's gear-tier table, ml_builds --rank and render_tier_list read it, and the render's
self-check stops when a page's True Pre-BiS figure is not its page number."""
import argparse
import datetime
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(DATA)]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402
import paths  # noqa: E402
import spec_modes as SM  # noqa: E402

OUT = HERE / "page-tiers.json"
TABLE = DATA / "deep-runs" / "m1125" / "pick-table-1201.json"
LABELS = {"dungeon": "Easy Pre-BiS", "prebis": "True Pre-BiS", "bis": "True BiS"}


def bench(repo, cfg, tag):
    p = repo / "bench" / f"pagetiers-{tag}.json"
    p.write_text(json.dumps(cfg), encoding="utf-8")
    exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
    r = subprocess.run([str(exe), "--config", str(p), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(f"page_tiers: bench failed ({tag}): {r.stderr[-800:]}")
    R.check_bench_stderr(r, tag)
    return {x["label"]: x for x in (json.loads(ln) for ln in r.stdout.splitlines() if ln.startswith("{"))}


def tank_row(rec, key, cls, pk, repo, iterations):
    """(2026-12-04, the narrow re-pin; the Delegator's GO (a): one simulator per page, the tank pages too) a tank pick in its class's three
    tank list sets (tank-gear.json): True Pre-BiS is the page record's own row (value against the record's reference, made in that set);
    Easy Pre-BiS and True BiS the same config with the tier's tank set, 10,000 fights, seeds 1 and 2, tank value against the same
    reference (threat and damage taken per second kept)."""
    entry = R.SPECS[cls][pk["entry"]]
    page = json.load(open(paths.raidsim_dir(cls) / f"{pk['entry']}-page.json", encoding="utf-8"))
    pr = next((x for x in page["results"] if x["label"] == pk["build"]), None)
    if not pr or not (pr.get("value") or {}).get("page"):
        raise SystemExit(f"page_tiers: {key}: {pk['build']} has no tank value in {pk['entry']}-page.json")
    ref = (page.get("reference") or {}).get("new")
    if not ref:
        raise SystemExit(f"page_tiers: {key}: {pk['entry']}-page.json holds no reference")
    if PS.content_sha(ROOT / pr["gear"]["file"], None) != pr["gear"]["content_sha"]:
        raise SystemExit(f"page_tiers: {key}: {pr['gear']['file']} changed since the page record raced it: run the page record again")
    tg = json.load(open(HERE / "tank-gear.json", encoding="utf-8"))[cls]
    tiers = {"prebis": {"value": pr["value"]["page"], "seed1": pr["value"].get("seed1"), "seed2": pr["value"].get("seed2"),
                        "set": pr["gear"]["file"], "content_sha": pr["gear"]["content_sha"], "target": page.get("target"),
                        "reference": ref.get("build"), "source": f"the page record ({pk['entry']}-page.json, {page.get('date')})"}}
    b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[pk["build"]]
    tal = R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))
    for tier in ("dungeon", "bis"):
        f = ROOT / ((tg.get(tier) or {}).get("gear") or "")
        if not (tg.get(tier) or {}).get("gear") or not f.exists():
            tiers[tier] = {"missing": f"no {LABELS[tier]} tank list set"}
            continue
        items = json.load(open(f, encoding="utf-8"))["items"]
        tt = PS.target_type(cls, {pk["build"]: items})
        seeds = {}
        for s in (1, 2):
            cfg = PS.page_config(cls, pk["entry"], entry, repo, iterations, tt, None)
            cfg.update(seed=R.sim_seed(s), builds=[{"label": "t", "talents": tal, "gear_json": {"items": items}, **R.scroll_build(entry, repo, items)}])
            d = bench(repo, cfg, f"{cls}-tank-{tier}-{s}")["t"]
            seeds[f"seed{s}"] = {"threat": d.get("threat"), "dtps": d.get("dtps"), "value": R.tank_value(d, ref)}
        v = [x["value"] for x in seeds.values()]
        tiers[tier] = {"value": round(sum(v) / 2, 5), **seeds, "set": str(f.relative_to(ROOT)).replace("\\", "/"),
                       "content_sha": PS.content_sha(f, None), "target": tt, "reference": ref.get("build"),
                       "source": f"page_tiers.py ({rec['made']})"}
    rec["rows"][key] = {"build": pk["build"], "entry": pk["entry"], "tank": True, "pin": rec["pin"], "tiers": tiers}
    print(f"{key}: " + ", ".join(f"{LABELS[t]} {tiers[t].get('value', 'missing')}" for t in ("dungeon", "prebis", "bis")), flush=True)
    OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--iterations", type=int, default=10000)
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    table = json.load(open(TABLE, encoding="utf-8"))["table"]
    rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {"rows": {}}
    import setup as SETUP
    rec.update(made=datetime.date.today().isoformat(), iterations=a.iterations, seeds=[1, 2], pin=SETUP.GAMES["forever"]["commit"][:9],
               setting="the page setting (page_setting.page_config); True Pre-BiS is the page record's own number")
    for key, row in sorted(table.items()):
        cls, spec = key.split("|")
        pk = row.get("pick") or {}
        if not pk.get("build") or a.classes and cls not in a.classes:
            continue
        if "(tank)" in key:
            tank_row(rec, key, cls, pk, repo, a.iterations)
            continue
        entry = R.SPECS[cls][pk["entry"]]
        page = json.load(open(paths.raidsim_dir(cls) / f"{pk['entry']}-page.json", encoding="utf-8"))
        pr = next((x for x in page["results"] if x["label"] == pk["build"]), None)
        if not pr:
            raise SystemExit(f"page_tiers: {key}: {pk['build']} has no row in {pk['entry']}-page.json")
        f0 = ROOT / pr["gear"]["file"]
        bag0 = PS.list_bag(cls, spec, "prebis") if cls == "hunter" else None
        if PS.content_sha(f0, bag0) != pr["gear"]["content_sha"]:
            raise SystemExit(f"page_tiers: {key}: {pr['gear']['file']} changed since the page record raced it: run the page record again")
        out = rec["rows"].setdefault(key, {})
        # (2026-12-14, the Delegator) each row carries the pin it was measured on: the record's `pin` is stamped at every run, a run of
        # some classes too, so it cannot say a row is current (page_setting.stale_tiers reads the row's)
        out.update(build=pk["build"], entry=pk["entry"], pin=rec["pin"])
        tiers = {"prebis": {"dps": pr["dps"]["page"], "seed1": pr["dps"].get("seed1"), "seed2": pr["dps"].get("seed2"),
                            "set": pr["gear"]["file"], "content_sha": pr["gear"]["content_sha"], "target": page.get("target"),
                            "source": f"the page record ({pk['entry']}-page.json, {page.get('date')})"}}
        b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[pk["build"]]
        tal = R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))
        for tier in ("dungeon", "bis"):
            f = PS.entry_set_file(cls, pk["entry"], spec, tier)
            if not f.exists():
                tiers[tier] = {"missing": f"no {LABELS[tier]} list set ({f.name})"}
                continue
            items = json.load(open(f, encoding="utf-8"))["items"]
            bag = PS.list_bag(cls, spec, tier) if cls == "hunter" else None
            tt = PS.target_type(cls, {pk["build"]: items})
            res = []
            for s in (1, 2):
                cfg = PS.page_config(cls, pk["entry"], entry, repo, a.iterations, tt, bag)
                cfg.update(seed=R.sim_seed(s), builds=[{"label": "t", "talents": tal, "gear_json": {"items": items}, **R.scroll_build(entry, repo, items)}])
                res.append(bench(repo, cfg, f"{cls}-{SM.slug(spec)}-{tier}-{s}")["t"]["dps"])
            tiers[tier] = {"dps": round(sum(res) / 2, 2), "seed1": res[0], "seed2": res[1], "set": str(f.relative_to(ROOT)).replace("\\", "/"),
                           "content_sha": PS.content_sha(f, bag), "target": tt, "source": f"page_tiers.py ({rec['made']})"}
        out["tiers"] = tiers
        print(f"{key}: " + ", ".join(f"{LABELS[t]} {tiers[t].get('dps', 'missing')}" for t in ("dungeon", "prebis", "bis")), flush=True)
        OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
