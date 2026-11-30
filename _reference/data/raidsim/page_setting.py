"""The pages' raid setting (2026-11-24, the user's word relayed by the audit session, "Go with your recommendations", on its question "Do you
want the rankings moved to True Pre-BiS gear before the first push?"): every page build of a damage spec runs in its own spec's True
Pre-BiS main set (a build of another spec in a shared entry takes its own spec's set), full raid, the entry's raid rotation and options,
10,000 fights on seeds 1 and 2, casts and shares recorded. The page number, "Other builds", the class and index rankings, the S/A/B/C
tiers, "How to play" and "Advanced", the signature verdicts, the play check and the guides' numbers read it; True BiS takes over by
PAGE_TIER on 2026-12-09 (a switch, not a rewrite). The entries' standard sets stay for searches, calibrations, rotation tuning and the
filler audits. Tanks and healers keep their own measures.

Per entry: <class>/research/raid/raidsim/<entry>-page.json, rows like the environments run's ({label, ours, spec, dps: {page, seed1,
seed2}, raid_spell_casts, raid_casts, raid_shares, raid_fp, gear: {file, sha}}); a build whose spec has no lists is left out with why.
The simulator's presets compete in the spec their talents make (tree points, SPEC_POINTS) and that spec's set.
    python _reference/data/raidsim/page_setting.py <class> [--entry E ...] [--iterations 10000]"""
import argparse
import datetime
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(HERE.parent)]
import run as R  # noqa: E402
import spec_modes as SM  # noqa: E402
import paths  # noqa: E402
import sim_info  # noqa: E402

PAGE_TIER = "prebis"   # "bis" from 2026-12-09, when the raids open (True BiS)
TIERS_DIR = HERE / "gear_sets" / "forever" / "tiers"


def set_file(cls, spec, tier=PAGE_TIER):
    return TIERS_DIR / f"{cls}-{SM.slug(spec)}-{tier}.gear.json"


def file_sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def spec_of_string(cls, talents):
    """The spec a talent string makes (a preset's): tree points in the class's tree order, SM.spec_of's rule."""
    pts = [sum(int(c) for c in part if c.isdigit()) for part in (talents.split("-") + ["", "", ""])[:3]]
    names = SM.trees(cls)
    by = dict(zip(names, pts))
    top = sorted(names, key=lambda t: -by[t])
    if by[top[0]] >= SM.SPEC_POINTS:
        return top[0]
    return "Hybrid " + "/".join(t for t in names if t in top[:2])


def page_entry(cls, ename, repo, iterations, seeds=(1, 2)):
    entry = R.SPECS[cls][ename]
    trees = R.load_trees(repo, cls)
    data = {b["id"]: b for b in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}
    builds, left = [], []
    for bid in entry["builds"]:
        b = data.get(bid)
        if not b:
            left.append({"label": bid, "why": "no such build"})
            continue
        spec = SM.spec_of(cls, b)
        f = set_file(cls, spec)
        if not f.exists():
            left.append({"label": bid, "spec": spec, "why": f"no {PAGE_TIER} list set for {spec}"})
            continue
        builds.append({"label": bid, "talents": R.talents_string(trees, R.alloc_of(b)), "spec": spec, "ours": True, "file": f})
    for pr in R.sim_presets(repo, entry):
        spec = spec_of_string(cls, pr["talents"])
        f = set_file(cls, spec)
        if not f.exists():
            left.append({"label": pr["label"], "spec": spec, "why": f"no {PAGE_TIER} list set for {spec}"})
            continue
        builds.append({"label": pr["label"], "talents": pr["talents"], "spec": spec, "ours": False, "file": f})
    if not builds:
        return None
    items = {b["label"]: json.load(open(b["file"], encoding="utf-8"))["items"] for b in builds}
    # (2026-11-30, the step-2 pause) the weapon-layout gate: a build of ours whose set does not match the entry's weapon layout or named
    # family stops the run for this entry; a preset raced in another weapon family's entry is skipped with a note
    import layout_gate as LG
    std = LG.standard_items(entry, repo)
    for b in list(builds):
        why = LG.gate(cls, ename, std, items[b["label"]])
        if why and b["ours"]:
            raise SystemExit(f"page_setting: {cls} {ename}: {b['label']}'s set fails the weapon-layout gate ({why}); the run stops for this entry")
        if why:
            left.append({"label": b["label"], "spec": b["spec"], "why": f"weapon-layout gate: {why} (a preset of another weapon family)"})
            builds.remove(b)
            del items[b["label"]]
    if not builds:
        return None
    if cls == "hunter":
        # (2026-11-30, the step-2 pause) the hunter's bag is the list's own (deep-runs/hunter_bags_1130.py: the Alterac Valley quiver or
        # bandolier, 15%, in the True lists; Ribbly's, 14%, in Easy and no-PvP), read from each build's spec's list block
        bags = set()
        for b in builds:
            rec = HERE / "ml" / f"{cls}-{SM.slug(b['spec'])}.json"
            bag = ((json.load(open(rec, encoding="utf-8")).get("gear") or {}).get(PAGE_TIER) or {}).get("bag") if rec.exists() else None
            if not bag:
                raise SystemExit(f"page_setting: {cls} {ename}: no {PAGE_TIER} bag recorded for {b['spec']} ({rec.name})")
            bags.add(bag["quiverBonus"])
        if len(bags) > 1:
            raise SystemExit(f"page_setting: {cls} {ename}: the builds' {PAGE_TIER} lists hold different bags {sorted(bags)}")
    base = {"class": entry["sim_class"], "race": entry.get("race", "RaceHuman"), "apl": str(R.apl_path(entry, repo, "raid")),
            "spec": entry.get("spec", {}), "profession1": entry.get("profession1", "Engineering"), "profession2": entry.get("profession2", ""),
            "distanceFromTarget": entry.get("distance", 5), "inFrontOfTarget": entry.get("in_front", False), "reactionTimeMs": 200,
            "channelClipDelayMs": R.CLIP_MS, "iterations": iterations, "isTank": entry.get("tank", False), "gear": R.sim_path(entry["gear"]),
            "duration": R.FIGHT, **R.setting_cfg(entry, "raid")}
    if cls == "hunter":   # after setting_cfg, which can replace "spec" with the raid fragment: every classOptions block takes the list's bag
        base["spec"] = json.loads(json.dumps(base["spec"]))
        hit = []

        def put_bag(x):
            if isinstance(x, dict):
                if isinstance(x.get("classOptions"), dict):
                    x["classOptions"]["quiverBonus"] = next(iter(bags))
                    hit.append(1)
                for v in x.values():
                    put_bag(v)
        put_bag(base["spec"])
        if not hit:
            raise SystemExit(f"page_setting: {cls} {ename}: no classOptions in the spec fragment to carry the bag")
    exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
    names = R.spell_names(repo, cls)
    dps = {b["label"]: {} for b in builds}
    casts, shares = {}, {}
    for sd in seeds:
        cfg = dict(base, seed=R.sim_seed(sd), builds=[{"label": b["label"], "talents": b["talents"], "gear_json": {"items": items[b["label"]]}}
                                                      for b in builds])
        cp = repo / "bench" / f"page-{cls}-{ename}-{sd}.json"
        cp.write_text(json.dumps(cfg, indent=1), encoding="utf-8")
        r = subprocess.run([str(exe), "--config", str(cp), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", cwd=str(repo))
        if r.returncode:
            raise SystemExit(f"page_setting: bench failed for {cls} {ename} seed {sd}: {r.stderr[-800:]}")
        R.check_bench_stderr(r, f"{cls} {ename} (page, seed {sd})")
        for ln in r.stdout.splitlines():
            if ln.startswith("{"):
                d = json.loads(ln)
                if d["label"] in dps:
                    dps[d["label"]][f"seed{sd}"] = d.get("dps")
                    if sd == seeds[0]:
                        casts[d["label"]] = R.action_casts(d.get("actions"), names)
                        shares[d["label"]] = {k: round(v, 4) for k, v in R.action_shares(d.get("actions"), names, "damage").items()} \
                            if d.get("actions") else {}
    commit = R.git_commit(repo)
    rows = []
    for b in builds:
        d = dps[b["label"]]
        mean = sum(d.values()) / len(d) if d else None
        fp = R.cfg_fingerprint(dict(base, seed=R.sim_seed(seeds[0]), builds=[{"label": b["label"], "talents": b["talents"],
                                                                             "gear_json": {"items": items[b["label"]]}}]), exe, repo, commit)
        c = casts.get(b["label"]) or ({}, {})
        rows.append({"label": b["label"], "ours": b["ours"], "spec": b["spec"], "dps": {"page": round(mean, 2) if mean else None, **d},
                     "raid_spell_casts": c[0], "raid_casts": c[1], "raid_shares": shares.get(b["label"]) or {}, "raid_fp": fp,
                     "gear": {"file": b["file"].relative_to(ROOT).as_posix(), "sha": file_sha(b["file"]), "tier": PAGE_TIER}})
    return {"class": cls, "entry": ename, "date": datetime.date.today().isoformat(), "setting": f"each build in its spec's {PAGE_TIER} list's main set",
            "sim": {"repo": sim_info.display_path(repo), "commit": commit, **R.sim_switches(repo), "iterations": iterations, "seeds": list(seeds)},
            "results": rows, "left_out": left}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cls")
    ap.add_argument("--entry", nargs="*", default=[])
    ap.add_argument("--iterations", type=int, default=10000)
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    for ename, e in R.SPECS[a.cls].items():
        if not isinstance(e, dict) or (a.entry and ename not in a.entry) or e.get("tank"):
            continue
        rec = page_entry(a.cls, ename, repo, a.iterations)
        if not rec:
            print(f"== {a.cls} {ename}: no build with a list set", flush=True)
            continue
        out = paths.raidsim_dir(a.cls) / f"{ename}-page.json"
        out.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"== {a.cls} {ename}: " + ", ".join(f"{r['label']} {r['dps']['page']}" for r in sorted(rec["results"], key=lambda r: -(r["dps"]["page"] or 0))[:5])
              + (f"; left out {len(rec['left_out'])}" if rec["left_out"] else ""), flush=True)


if __name__ == "__main__":
    main()
