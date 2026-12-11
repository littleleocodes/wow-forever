"""GearCheck's raid and tank stat values in the page setting (2026-12-01, the user's order through the audit session: "make sure ALL of our
addons ... have been updated. Especially GearCheck"; items 1-3 and 5 of the order; the Addons session's shape A: two gear points).

    python _reference/data/raidsim/addon_weights.py [classes] [--points true,easy] [--iterations 10000] [--only <class|spec> ...]

For each page pick of the pick table (deep-runs/m1125/pick-table-1201.json; tanks too), at two gear points, "True Pre-BiS" (the spec's True
Pre-BiS list set) and "Easy Pre-BiS" (its Easy list set): the simulator's stat weights for the pick in that set, in the page setting
(page_setting.page_config: full raid, the entry's raid rotation, options and written consumables, 180 +- 15 s, the channel clip delay,
the page record's target type, a hunter's bag from that list's block), with their standard errors (the bench's weights_se) stored by this
tool, and hit's value below the cap (the same run with the set's hit rating taken off); tanks on tank value against their page record's
reference (the bench's tank weights). Each point carries what it was measured on: the set file and its content hash
(page_setting.content_sha), the rotation file's sha, the simulator pin, the date, and item_stats (the sum of the set's item and enchant
stats, for GearCheck to place a player between the points). Writes raidsim/addon-weights.json; addon_values.py reads it and refuses a point
whose set or rotation has changed since (the same guard as render's page_guard), or that was measured on another simulator pin or patch set
(each point stores both since 2026-12-10)."""
import argparse
import datetime
import hashlib
import json
import os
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

OUT = HERE / "addon-weights.json"
TABLE = DATA / "deep-runs" / "m1125" / "pick-table-1201.json"
POINTS = {"true": ("True Pre-BiS", "prebis"), "easy": ("Easy Pre-BiS", "dungeon")}
SETTING = ("the page setting: full raid (every raid buff and debuff), the entry's raid rotation, options and written consumables, 180 +- 15 s "
           "fights, the page record's neutral target type, the pick in the gear point's own list set (a hunter with that list's bag), the "
           "official wowsims/forever simulator at its pin")


def sha16(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()[:16]


def stat_names(repo):
    import re
    import setup as SETUP
    txt = subprocess.run(["git", "show", f"{SETUP.GAMES['forever']['commit']}:proto/common.proto"], cwd=repo,
                         capture_output=True, text=True, encoding="utf-8").stdout or (repo / "proto" / "common.proto").read_text(encoding="utf-8")
    m = re.search(r"enum Stat \{(.*?)\}", txt, re.S)
    return {int(b): a for a, b in re.findall(r"\s*(Stat\w+)\s*=\s*(\d+)", m.group(1))}


def item_stats(items, db, ench, names):
    tot = {}
    for x in items:
        if not x:
            continue
        it = db.get(x.get("id")) or {}
        for k, v in (((it.get("scalingOptions") or {}).get("0") or {}).get("stats") or {}).items():
            n = names.get(int(k), k)
            tot[n] = tot.get(n, 0) + v
        e = ench.get(x.get("enchant")) or {}
        es = e.get("stats") or {}
        for k, v in (enumerate(es) if isinstance(es, list) else es.items()):
            if not v:
                continue
            n = names.get(int(k), k) if str(k).isdigit() else k
            tot[n] = tot.get(n, 0) + v
    return {k: round(v, 2) for k, v in sorted(tot.items()) if v}


def bench(repo, cfg, tag):
    p = repo / "bench" / f"addonw-{tag}.json"
    p.write_text(json.dumps(cfg), encoding="utf-8")
    exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
    r = subprocess.run([str(exe), "--config", str(p), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(f"addon_weights: bench failed ({tag}): {r.stderr[-800:]}")
    R.check_bench_stderr(r, tag)
    return {x["label"]: x for x in (json.loads(ln) for ln in r.stdout.splitlines() if ln.startswith("{"))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--points", default="true,easy")
    ap.add_argument("--iterations", type=int, default=10000)
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--fresh", action="store_true")
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    import gear_tiers as GT
    db, _ = GT.load_db(repo)
    dbj = json.load(open(repo / "assets" / "database" / "db.json", encoding="utf-8"))
    ench = {e.get("effectId"): e for e in dbj.get("enchants", [])}
    names = stat_names(repo)
    table = json.load(open(TABLE, encoding="utf-8"))["table"]
    rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() and not a.fresh else {"rows": {}}
    import setup as SETUP
    rec.update(made=datetime.date.today().isoformat(), setting=SETTING, pin=SETUP.GAMES["forever"]["commit"][:9],
               iterations=a.iterations)
    # (2026-12-10, lesson 4t) each point carries the simulator it was measured on: the pin and the bench's patch set; a point measured on
    # another is stale like a point whose set or rotation changed (32 of 62 raid points had read current after two re-pins)
    pin, phash = SETUP.GAMES["forever"]["commit"][:9], R.bench_stamp(repo)
    tank_gear = json.load(open(HERE / "tank-gear.json", encoding="utf-8"))
    for key, row in sorted(table.items()):
        cls = key.split("|")[0]
        spec = key.split("|")[1].replace(" (tank)", "")
        tank = "(tank)" in key
        if a.classes and cls not in a.classes or a.only and key not in a.only:
            continue
        if tank:   # the tanks' rows: characters/tank_weights.py --gear (its tank-value combination), not this tool
            continue
        pk = row.get("pick") or {}
        if not pk.get("build"):
            continue
        entry = R.SPECS[cls][pk["entry"]]
        b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[pk["build"]]
        tal = R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))
        page = json.load(open(paths.raidsim_dir(cls) / f"{pk['entry']}-page.json", encoding="utf-8"))
        rot = pathlib.Path(R.apl_path(entry, repo, "raid"))
        out = rec["rows"].setdefault(key, {"class": cls, "spec": spec, "tank": tank})
        out.update(build=pk["build"], entry=pk["entry"], rotation=str(rot.relative_to(ROOT)).replace("\\", "/") if str(rot).startswith(str(ROOT)) else str(rot),
                   rotation_sha=sha16(rot), target=page.get("target"))
        for pt in a.points.split(","):
            label, tier = POINTS[pt]
            done = (out.get("points") or {}).get(label)
            if tank:
                f = ROOT / ((tank_gear.get(cls) or {}).get(tier) or {}).get("gear", "") if ((tank_gear.get(cls) or {}).get(tier) or {}).get("gear") else None
            else:
                f = PS.entry_set_file(cls, pk["entry"], spec, tier)
            if not f or not f.exists():
                out.setdefault("points", {})[label] = {"missing": f"no {label} list set ({f.name if f else 'none'})"}
                print(f"{key} {label}: no set", flush=True)
                continue
            bag = PS.list_bag(cls, spec, tier) if cls == "hunter" else None
            csha = PS.content_sha(f, bag)
            if done and done.get("content_sha") == csha and done.get("rotation_sha") == out["rotation_sha"] and done.get("iterations") == a.iterations                     and done.get("pin") == pin and done.get("patch_hash") == phash:
                print(f"{key} {label}: current", flush=True)
                continue
            items = json.load(open(f, encoding="utf-8"))["items"]
            cfg = PS.page_config(cls, pk["entry"], entry, repo, a.iterations, page.get("target"), bag)
            cfg.update(seed=R.sim_seed(1), statweights=True, builds=[{"label": "w", "talents": tal, "gear_json": {"items": items}, **R.scroll_build(entry, repo, items)}])
            if tank and (page.get("reference") or {}).get("new"):
                cfg["tankReference"] = {"threat": page["reference"]["new"]["threat"], "dtps": page["reference"]["new"]["dtps"]}
            w = bench(repo, cfg, f"{cls}-{SM.slug(spec)}-{pt}")["w"]
            if w.get("error"):
                raise SystemExit(f"{key} {label}: {w['error']}")
            hit = sum(((db.get((x or {}).get("id")) or {}).get("scalingOptions", {}).get("0", {}).get("stats", {}).get("17", 0) or 0)
                      for x in items if x)
            below = None
            if hit:
                cfg2 = dict(cfg, builds=[{"label": "w", "talents": tal, "gear_json": {"items": items}, **R.scroll_build(entry, repo, items), "bonus_stats": {"StatHitRating": -float(hit)}}])
                below = (bench(repo, cfg2, f"{cls}-{SM.slug(spec)}-{pt}-hit")["w"].get("weights") or {}).get("StatHitRating")
            out.setdefault("points", {})[label] = {
                "set": str(f.relative_to(ROOT)).replace("\\", "/"), "content_sha": csha, "rotation_sha": out["rotation_sha"],
                "iterations": a.iterations, "made": datetime.date.today().isoformat(), "pin": pin, "patch_hash": phash,
                "weights": w.get("weights") or {},
                "weights_se": w.get("weights_se") or {}, **({"dtps_weights": w["dtps_weights"]} if w.get("dtps_weights") else {}),
                "hit_rating_in_set": hit, "hit_below_cap": round(below, 4) if below is not None else None,
                "item_stats": item_stats(items, db, ench, names), "bag": bag}
            top = sorted((w.get("weights") or {}).items(), key=lambda t: -abs(t[1]))[:3]
            print(f"{key} {label}: " + ", ".join(f"{k} {v:.4f}" for k, v in top), flush=True)
            OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
