"""Read-only (2026-12-04, the narrow re-pin; the Delegator's GO (c)): the 12 Horde list blocks that hold Highborne Research Tablet
(260205, Alliance only on the new database), one slot raced on the new pin (496baf7f1). Per block:
- the set: the block's file (<cls>-<spec>-<tier>-horde.gear.json), the Tablet's slot;
- candidates: every trinket of the Horde pool for that list (gear_tiers.pool_of with side="Horde"; gear_opt.class_picker's fits), not
  worn in the other trinket slot, no unique-key clash, each variant passing the block's own rules (gear_tiers.list_guard with side="Horde")
  and wear_check;
- the page setting (page_setting.page_config: full raid, the pick's entry, its raid rotation, options and written consumables, the
  target type the set allows, the hunter's bag of that list) with the spec pick's talents (pick-table-1201.json);
- a screen of every candidate at 2,000 fights, seed 1, in one bench call (common fights); the best 8 and the Tablet row raced at 10,000
  fights on seeds 1 and 2 (the page record's seeds, run.sim_seed).
Writes only deep-runs/m1125/horde-tablet-1204.json (resumable per block); no gear file changes.
    python _reference/data/deep-runs/horde_tablet_1204.py [--smoke]
"""
import argparse
import collections
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import make_lists as M  # noqa: E402
import page_setting as PS  # noqa: E402
import spec_modes as SM  # noqa: E402
import paths  # noqa: E402

GT, G, R = M.GT, M.G, M.R
TAB = 260205
OUT = HERE / "m1125" / "horde-tablet-1204.json"
TIERS = PS.TIERS_DIR
TOP, SCREEN, RACE = 8, 2000, 10000


def bench(repo, cfg, tag):
    p = repo / "bench" / f"ht1204-{tag}.json"
    p.write_text(json.dumps(cfg), encoding="utf-8")
    exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
    r = subprocess.run([str(exe), "--config", str(p), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(f"horde_tablet: bench failed ({tag}): {r.stderr[-800:]}")
    R.check_bench_stderr(r, tag)
    return {x["label"]: x.get("dps") for x in (json.loads(ln) for ln in r.stdout.splitlines() if ln.startswith("{"))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="one block, 300/1000 fights, no record")
    a = ap.parse_args()
    R.set_game("forever")
    import argparse as _ap
    repo = R.repo_path(_ap.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    by_type = collections.defaultdict(list)
    for it in db.values():
        by_type[it.get("type")].append(it)
    table = json.load(open(HERE / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"]
    by_slug = {}
    for k, v in table.items():
        cls, spec = k.split("|")
        if "(tank)" not in k and (v.get("pick") or {}).get("build"):
            by_slug[f"{cls}-{SM.slug(spec)}"] = (cls, spec, v["pick"])
    files = sorted(f for f in TIERS.glob("*-horde.gear.json")
                   if TAB in [(x or {}).get("id") for x in json.load(open(f, encoding="utf-8"))["items"]])
    out = json.load(open(OUT, encoding="utf-8")) if OUT.exists() and not a.smoke else {}
    print(f"{len(files)} Horde blocks hold the Tablet", flush=True)
    for f in files[:1] if a.smoke else files:
        name = f.name.replace("-horde.gear.json", "")
        tier = next(t for t in ("dungeon", "prebis", "bis") if name.endswith("-" + t))
        slug = name[: -len(tier) - 1]
        if name in out:
            continue
        if slug not in by_slug:
            out[name] = {"skipped": "no damage pick for this spec in the pick table"}
            print(f"{name}: skipped (no pick)", flush=True)
            continue
        cls, spec, pk = by_slug[slug]
        items = [dict(x) if x else {} for x in json.load(open(f, encoding="utf-8"))["items"]]
        s = next(i for i in (12, 13) if items[i].get("id") == TAB)
        other = items[12 if s == 13 else 13].get("id")
        pool = GT.pool_of(tier, zones, repo, side="Horde")
        _, _, greedy = G.class_picker(repo, cls, db, pool)
        uk = set()
        for i, x in enumerate(items):
            if i != s and x.get("id") in db:
                uk |= G.unique_keys(db[x["id"]])
        vs, excl = {}, collections.Counter()
        for it in by_type.get(G.SLOT_TYPE[s], []):
            if it["id"] in (TAB, other) or not greedy.fits(it, s, db.get(TAB) or {}) or (G.unique_keys(it) & uk):
                continue
            v = [dict(x) for x in items]
            v[s] = {"id": it["id"]}
            # only the raced slot is judged: another slot's standing rule break (Heartflame Gauntlets in the Prot/Ret Easy block, a
            # re-make item) is the same for every variant and the Tablet row
            bad = [x for x in GT.list_guard(v, tier, db, zones, repo, side="Horde", cls=cls) + GT.wear_check(cls, v, db)
                   if f"slot {s} " in x or "slot" not in x]
            bad = [x for x in bad if not any(f"slot {o} " in x for o in range(17) if o != s)]
            if bad:
                excl[bad[0][:70]] += 1
                continue
            vs[str(it["id"])] = v
        entry = R.SPECS[cls][pk["entry"]]
        b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[pk["build"]]
        tal = R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))
        bag = PS.list_bag(cls, spec, tier) if cls == "hunter" else None
        tt = PS.target_type(cls, {"tablet": items, **vs})
        base = PS.page_config(cls, pk["entry"], entry, repo, 300 if a.smoke else SCREEN, tt, bag)
        rows = [{"label": "tablet", "talents": tal, "gear_json": {"items": items}}] + \
               [{"label": k, "talents": tal, "gear_json": {"items": v}} for k, v in vs.items()]
        sc = bench(repo, dict(base, seed=R.sim_seed(1), builds=rows), f"{name}-screen")
        ranked = sorted(vs, key=lambda k: -(sc.get(k) or 0))[:TOP]
        race = {}
        for seed in (1, 2):
            cfg = dict(base, iterations=1000 if a.smoke else RACE, seed=R.sim_seed(seed),
                       builds=[x for x in rows if x["label"] in ["tablet"] + ranked])
            race[f"seed{seed}"] = bench(repo, cfg, f"{name}-race-{seed}")
        res = []
        for k in ranked:
            g = [race[sd][k] / race[sd]["tablet"] - 1 for sd in ("seed1", "seed2")]
            res.append({"id": int(k), "name": db[int(k)].get("name"), "screen": sc.get(k), "seed1": race["seed1"][k],
                        "seed2": race["seed2"][k], "dps": round((race["seed1"][k] + race["seed2"][k]) / 2, 2),
                        "vs_tablet": [round(x, 5) for x in g]})
        res.sort(key=lambda r: -r["dps"])
        out[name] = {"cls": cls, "spec": spec, "tier": tier, "slot": s, "other_trinket": other, "build": pk["build"], "entry": pk["entry"],
                     "target": tt, "candidates": len(vs), "excluded": dict(excl), "screen_fights": base["iterations"],
                     "tablet": {"seed1": race["seed1"]["tablet"], "seed2": race["seed2"]["tablet"],
                                "dps": round((race["seed1"]["tablet"] + race["seed2"]["tablet"]) / 2, 2)},
                     "best_horde": res[0] if res else None, "raced": res,
                     "pin": R.git_commit(repo)[:9]}
        bh = res[0] if res else {}
        print(f"{name}: {len(vs)} Horde candidates; Tablet {out[name]['tablet']['dps']}; best Horde {bh.get('name')} {bh.get('dps')} "
              f"({', '.join(f'{x:+.2%}' for x in bh.get('vs_tablet', []))})", flush=True)
        if not a.smoke:
            OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
