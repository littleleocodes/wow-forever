"""Consumables measurement for the raid pages (2026-12-11 23:4x, the Delegator: the user's raid is on 2026-12-12, the consumables section goes
first and its gains are measured again in the gear the pages show today). One raid page's pick, in its spec's True Pre-BiS main set as
pushed (origin/main's tier file, not the stage A remake), its entry as pushed (origin/main's specs.json), the page setting
(page_setting.page_config: full raid, the entry's raid rotation, options and consumables, 180 s, the target type), 12,000 fights, seeds 1
and 2, the current pin, racials off. Rows, all in one bench config per seed (common fights):
  - base: the entry's consumables;
  - remove-one: each scalar field dropped, and each member of a list field (elixirIds, extraIds) dropped;
  - candidates (--cand FILE, a JSON list of {"label", "set": {field: value}, "drop": [field or "field:id"], "add": {listfield: [ids]},
    "items": {slot index: item} or "items_from": "<simulator gear file under the checkout>:<i,j>"}), each against the base.
Gains are base / without - 1 for remove-one and cand / base - 1 for candidates; tanks get the tank value of page_setting instead (not yet).
Record r1211/cons-measure-<class>-<slug>-1211.json. Nothing the pages read is written.
--worktree (2026-12-14, E-lite, the Delegator's yes to section 5 of r1211/e-lite-design-1214.md): the set, the entry and the rotation
from the working tree (stage A's True Pre-BiS sets), a tank's pick from today's pick table (r1211/e1/pick-table-1201.json); the record
says so and replaces the one measured on the pushed set.
    python -u _reference/data/deep-runs/r1211/cons_measure_1211.py mage Fire [--cand FILE] [--fights 12000] [--seeds 1,2] [--worktree]"""
import argparse
import copy
import datetime
import json
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402
import spec_modes as SM  # noqa: E402

LISTS = ("elixirIds", "extraIds")


WORKTREE = False


def origin(rel):
    if WORKTREE:   # (2026-12-14) the working tree's file in place of origin/main's
        return (ROOT / rel).read_text(encoding="utf-8")
    p = subprocess.run(["git", "-C", str(ROOT), "show", f"origin/main:{rel}"], capture_output=True, text=True, encoding="utf-8")
    if p.returncode:
        raise SystemExit(f"git show origin/main:{rel}: {p.stderr[-300:]}")
    return p.stdout


def tank_pick(cls, spec):
    """A tank page's pick (m1208/pick-table-1201.json, as pushed): its build from origin/main's proposed builds, its entry, its set."""
    T = json.loads(((HERE / "e1") if WORKTREE else (HERE.parent / "m1208")).joinpath("pick-table-1201.json").read_text(encoding="utf-8"))["table"]
    pk = T[f"{cls}|{spec} (tank)"]["pick"]
    bs = json.loads(origin(f"{cls}/research/talents/forever/proposed-builds.json"))
    bs = bs["builds"] if isinstance(bs, dict) else bs
    b = next((x for x in bs if x["id"] == pk["build"]), None)
    if b is None:
        raise SystemExit(f"{pk['build']}: not in origin/main's proposed builds")
    return b, pk["entry"], pk["set"]


def pick(cls, spec):
    picks = json.loads((HERE / "page-picks-1211.json").read_text(encoding="utf-8"))
    for row in picks[cls]:
        if row[0] == spec:
            return row[1], (row[2] if isinstance(row[2], str) else row[2][0])
    raise SystemExit(f"no page pick for {cls} {spec}")


def variants(cons, cands, items, rp):
    v = {"base": (cons, items)}
    for k in sorted(cons):
        if k in LISTS and isinstance(cons[k], list):
            for i in cons[k]:
                c = copy.deepcopy(cons)
                c[k] = [x for x in c[k] if x != i]
                if not c[k]:
                    del c[k]
                v[f"-{k}:{i}"] = (c, items)
        else:
            c = copy.deepcopy(cons)
            del c[k]
            v[f"-{k}"] = (c, items)
    for cd in cands:
        c = copy.deepcopy(cons)
        for d in cd.get("drop", []):
            if ":" in d:
                f, i = d.split(":")
                c[f] = [x for x in c.get(f, []) if x != int(i)]
                if not c[f]:
                    del c[f]
            else:
                c.pop(d, None)
        c.update(cd.get("set", {}))
        for f, ids in cd.get("add", {}).items():
            c[f] = list(c.get(f, [])) + [i for i in ids if i not in c.get(f, [])]
        its = items
        if cd.get("items_from"):
            path, idx = cd["items_from"].rsplit(":", 1)
            other = json.load(open(rp / path, encoding="utf-8"))["items"]
            its = [dict(x) if x else x for x in items]
            for i in (int(s) for s in idx.split(",")):
                its[i] = dict(other[i]) if other[i] else {}
        for i, x in (cd.get("items") or {}).items():
            its = [dict(y) if y else y for y in its]
            its[int(i)] = x
        v[cd["label"]] = (c, its)
    return v


def page_bag(cls, spec, tank):
    """The bag the page races with (2026-12-14, the freshness gate's finding: the hunters' consumables had been measured with
    quiverBonus null while their pages race with the list's quiver): the hunter's list bag, else None."""
    return PS.list_bag(cls, spec) if cls == "hunter" and not tank else None


def base_config(cls, spec, tank, ename, entry, rp, fights, vs):
    """The page setting a consumables measurement runs in: page_setting.page_config with the page's own bag (page_bag)."""
    return PS.page_config(cls, ename, entry, rp, fights, PS.target_type(cls, {k: it for k, (_, it) in vs.items()}),
                          bag=page_bag(cls, spec, tank))


def cfg_bag(cfg):
    """The hunter's quiverBonus a bench config carries (the first classOptions block), else None."""
    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("classOptions"), dict) and "quiverBonus" in x["classOptions"]:
                return x["classOptions"]["quiverBonus"]
            for v in x.values():
                r = walk(v)
                if r is not None:
                    return r
        return None
    return walk(cfg.get("spec") or {})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cls")
    ap.add_argument("spec")
    ap.add_argument("--cand")
    ap.add_argument("--fights", type=int, default=12000)
    ap.add_argument("--seeds", default="1,2")
    ap.add_argument("--tank", action="store_true", help="a tank page: gains as tank value (raid-tank profile: threat and damage taken)")
    ap.add_argument("--worktree", action="store_true", help="the working tree's set, entry and rotation (2026-12-14, E-lite)")
    a = ap.parse_args()
    global WORKTREE
    WORKTREE = a.worktree
    R.set_game("forever")
    rp = R.repo_path(argparse.Namespace(repo=None))
    if a.tank:
        build, ename, set_rel = tank_pick(a.cls, a.spec)
    else:
        build, ename = pick(a.cls, a.spec)
    specs_o = json.loads(origin("_reference/data/raidsim/specs.json"))
    entry = specs_o[a.cls][ename]
    local_entry = R.SPECS[a.cls][ename]
    apl_local = pathlib.Path(R.apl_path(local_entry, rp, "raid"))
    apl_rel = apl_local.resolve().relative_to(ROOT.resolve()).as_posix()
    apl_same = json.loads(origin(apl_rel)) == json.loads(apl_local.read_text(encoding="utf-8"))
    if not a.tank:
        set_rel = PS.set_file(a.cls, a.spec).resolve().relative_to(ROOT.resolve()).as_posix()
    items = json.loads(origin(set_rel))["items"]
    trees = R.load_trees(rp, a.cls)
    tal = R.talents_string(trees, R.alloc_of(build))
    cons = entry.get("consumables") or {}
    cands = json.loads(pathlib.Path(a.cand).read_text(encoding="utf-8")) if a.cand else []
    vs = variants(cons, cands, items, rp)
    base_cfg = base_config(a.cls, a.spec, a.tank, ename, entry, rp, a.fights, vs)
    if not apl_same:
        o = HERE / f"cons-measure-{a.cls}-{SM.slug(a.spec)}{'-tank' if a.tank else ''}-origin.apl.json"
        o.write_text(origin(apl_rel), encoding="utf-8")
        base_cfg["apl"] = str(o)
    exe = rp / ("foreverbench.exe" if (rp / "foreverbench.exe").exists() else "foreverbench")
    res = {k: {} for k in vs}
    seeds = [int(s) for s in a.seeds.split(",")]
    t0 = datetime.datetime.now()
    for sd in seeds:
        cfg = dict(base_cfg, seed=R.sim_seed(sd), builds=[{"label": k, "talents": tal, "gear_json": {"items": it}, "consumables": c}
                                                          for k, (c, it) in vs.items()])
        cp = rp / "bench" / f"cons-measure-{a.cls}-{SM.slug(a.spec)}{'-tank' if a.tank else ''}-{sd}.json"
        cp.write_text(json.dumps(cfg, indent=1), encoding="utf-8")
        p = subprocess.run([str(exe), "--config", str(cp), "--root", str(rp)], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", cwd=str(rp))
        if p.returncode:
            raise SystemExit(f"bench failed (seed {sd}): {p.stderr[-600:]}")
        R.check_bench_stderr(p, f"cons-measure {a.cls} {a.spec} seed {sd}")
        for ln in p.stdout.splitlines():
            if ln.startswith("{"):
                d = json.loads(ln)
                if d.get("label") in res:
                    res[d["label"]][f"seed{sd}"] = (round(d.get("dps"), 2) if not a.tank else
                                                    {"threat": d.get("threat"), "dtps": d.get("dtps"), "dps": d.get("dps")})
        print(f"seed {sd} done at {datetime.datetime.now():%H:%M}", flush=True)
    rows = {}
    for k, r in res.items():
        if k == "base":
            continue
        g = {}
        for sd in seeds:
            b, x = res["base"].get(f"seed{sd}"), r.get(f"seed{sd}")
            if b and x and a.tank:   # the raid-tank profile's value of the build with the item against the one without
                with_, without = (b, x) if k.startswith("-") else (x, b)
                g[f"seed{sd}"] = round(R.tank_value(with_, without) - 1, 5)
            elif b and x:
                g[f"seed{sd}"] = round(b / x - 1, 5) if k.startswith("-") else round(x / b - 1, 5)
        rows[k] = {"dps": r, "gain": g, "kind": "remove-one" if k.startswith("-") else "candidate",
                   "consumables": vs[k][0], **({"items_changed": [i for i, (x, y) in enumerate(zip(vs[k][1], items)) if x != y]}
                                               if vs[k][1] is not items else {})}
    rec = {"date": datetime.date.today().isoformat(), "started": f"{t0:%Y-%m-%d %H:%M}", "ended": f"{datetime.datetime.now():%Y-%m-%d %H:%M}",
           "class": a.cls, "spec": a.spec, "entry": ename, "build": build["id"], "talents": tal, "pin": R.git_commit(rp),
           "fights": a.fights, "seeds": seeds, "racials": "off", "setting": "page setting (full raid), True Pre-BiS main set as pushed",
           "set": f"origin/main:{set_rel}", "entry_from": "origin/main specs.json", "rotation_same_as_origin": apl_same,
           "target": base_cfg.get("mobType"), "consumables": cons, "base": res["base"], "rows": rows,
           # (2026-12-14, the freshness gate) the measured set by content, with the hunter's bag as the config carried it
           "set_content_sha": PS.items_sha(items, cfg_bag(base_cfg)), "bag": cfg_bag(base_cfg)}
    if a.tank:
        rec.update(setting="page setting (full raid), the True Pre-BiS tank list set as pushed", metric="tank value (raid-tank profile)",
                   weights=dict(zip(("threat", "mitigation"), R.tank_weights())))
    if WORKTREE:
        rec.update(setting=rec["setting"].replace("as pushed", "as made in stage A (the working tree, 2026-12-14)"), set=f"worktree:{set_rel}",
                   entry_from="working tree specs.json", rotation_same_as_origin=None)
    out = HERE / f"cons-measure-{a.cls}-{SM.slug(a.spec)}{'-tank' if a.tank else ''}-1211.json"
    out.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for k, r in rows.items():
        print(f"  {k}: " + " / ".join(f"{v:+.2%}" for v in r["gain"].values()), flush=True)


if __name__ == "__main__":
    main()
