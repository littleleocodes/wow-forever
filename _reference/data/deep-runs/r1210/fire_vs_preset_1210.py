"""Our Fire mage raid pick against the official simulator's own Fire preset (2026-12-10, the Delegator's read-only job for the user's
question "How does our Fire mage build and gear list and talents and rotation compare to WoWSims.com?"). Nothing the pages read is written.

The page setting (page_setting.page_config: full raid, the fire-raid entry's options and consumables, 180 s, the channel clip delay, the
target page_setting picks for the set), 10,000 fights, seeds 1 and 2, pin 14ebe8735, racials off (run.py sets WOW_FOREVER_NO_RACIALS=1).

  1. the 2 x 2 x 2 table: talents (fire-open-raid, preset Fire) x rotation (ours: the entry's raid rotation; deepFire converted fresh from
     the pin with trainer ranks, as upstream_race.copy_rotations does) x gear (our True Pre-BiS list set, their preraidFire.gear.json);
  2. gear: each slot where their set differs, swapped one at a time into ours (and ours into theirs), both seeds, and the item's list kinds;
  3. talents: the one point both ways in each set, and their Skyborne LT 180 and GT 180 presets (racial presets, raced with racials off);
  4. the rotation diff is written by --diff (no simulator).

    python _reference/data/deep-runs/r1210/fire_vs_preset_1210.py [--race] [--diff] [--pool]
Output: deep-runs/r1210/fire-vs-preset-1210.json (numbers) and the hand-written .md beside it."""
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402

OUT = HERE / "fire-vs-preset-1210.json"
ENAME = "fire-raid"
OURS_T = "0502052001002-55500001230123031-003"   # fire-open-raid
PRESET_T = "0502052001001-55500001230133031-003"  # sim preset: Fire
SKY_LT = "0502052011001-54500001230133031-003"
SKY_GT = "0502052001002-54500001230133031-003"
# the one point: Arcane Meditation 2 (ours) against Master of Elements 3 (preset)
FIGHTS = 10000
SEEDS = (1, 2)


def repo():
    R.set_game("forever")
    return R.repo_path(argparse.Namespace(repo=None))


def fresh_deepfire(rp):
    import trainer_ranks as TR
    mp = TR.load_map()
    fwd = {b: (v["trainer"], v["trainer_rank"]) for b, v in mp.items()}
    rot = json.loads((rp / "ui/specs/mage/dps/apls/deepFire.apl.json").read_text(encoding="utf-8"))
    text = TR.swap_text(json.dumps(rot, indent=1) + "\n", fwd)
    p = HERE / "fire-deepfire-fresh-1210.apl.json"
    p.write_text(text, encoding="utf-8", newline="")
    committed = (DATA / "raidsim/apls/mage/upstream/deepFire.apl.json").read_text(encoding="utf-8")
    return p, json.loads(text) == json.loads(committed)


def sets(rp):
    ours = json.load(open(PS.set_file("mage", "Fire"), encoding="utf-8"))["items"]
    theirs = json.load(open(rp / "ui/specs/mage/dps/gear_sets/preraidFire.gear.json", encoding="utf-8"))["items"]
    return ours, theirs


def gear_variants(ours, theirs):
    """Named item lists: the two sets, and every differing slot swapped one at a time both ways (the off hand moves with a two-hander)."""
    v = {"G:ours": ours, "G:theirs": theirs}
    diff = [i for i, (a, b) in enumerate(zip(ours, theirs)) if a != b]
    groups = []
    if 14 in diff or 15 in diff:
        groups.append(("weapon (main and off hand)", [14, 15]))
    if 12 in diff or 13 in diff:
        groups.append(("trinket order", [12, 13]))
    for i in diff:
        if i not in (12, 13, 14, 15):
            groups.append((f"slot {i}", [i]))
    for name, idx in groups:
        a = [dict(x) for x in ours]
        b = [dict(x) for x in theirs]
        for i in idx:
            a[i], b[i] = dict(theirs[i]), dict(ours[i])
        v[f"G:ours+their {name}"] = a
        v[f"G:theirs+our {name}"] = b
    return v, groups


def race(rp):
    entry = R.SPECS["mage"][ENAME]
    ours, theirs = sets(rp)
    gv, groups = gear_variants(ours, theirs)
    df, same = fresh_deepfire(rp)
    rots = {"R:ours": str(R.apl_path(entry, rp, "raid")), "R:deepFire": str(df)}
    talents = {"T:ours": OURS_T, "T:preset": PRESET_T, "T:Skyborne LT 180": SKY_LT, "T:Skyborne GT 180": SKY_GT}
    exe = rp / ("foreverbench.exe" if (rp / "foreverbench.exe").exists() else "foreverbench")
    cells = []
    for g in gv:
        for r in rots:
            tl = list(talents) if g in ("G:ours", "G:theirs") else ["T:ours", "T:preset"]
            if g not in ("G:ours", "G:theirs") and r != "R:ours":
                continue   # swaps on our rotation only
            cells.append((g, r, tl))
    res = {}
    for g, r, tl in cells:
        items = gv[g]
        base = PS.page_config("mage", ENAME, entry, rp, FIGHTS, PS.target_type("mage", {"x": items}))
        base["apl"] = rots[r]
        for sd in SEEDS:
            cfg = dict(base, seed=R.sim_seed(sd), builds=[{"label": f"{t}|{r}|{g}", "talents": talents[t], "gear_json": {"items": items}}
                                                          for t in tl])
            cp = rp / "bench" / f"fire-vs-preset-{abs(hash((g, r))) % 10**8}-{sd}.json"
            cp.write_text(json.dumps(cfg, indent=1), encoding="utf-8")
            p = subprocess.run([str(exe), "--config", str(cp), "--root", str(rp)], capture_output=True, text=True, encoding="utf-8",
                               errors="replace", cwd=str(rp))
            if p.returncode:
                raise SystemExit(f"bench failed ({g} {r} seed {sd}): {p.stderr[-600:]}")
            R.check_bench_stderr(p, f"fire-vs-preset {g} {r} seed {sd}")
            for ln in p.stdout.splitlines():
                if ln.startswith("{"):
                    d = json.loads(ln)
                    if "|" in str(d.get("label")):
                        res.setdefault(d["label"], {})[f"seed{sd}"] = round(d.get("dps"), 2)
                        if sd == 1:
                            res[d["label"]]["casts"] = R.action_casts(d.get("actions"), R.spell_names(rp, "mage"))[0]
        print(f"{g} {r}: done", flush=True)
    rec = {"date": "2026-12-10", "pin": R.git_commit(rp), "fights": FIGHTS, "seeds": list(SEEDS), "racials": R.run_env().get("racials")
           if hasattr(R, "run_env") else "off", "target": PS.target_type("mage", {"x": ours}), "deepfire_equals_committed_copy": same,
           "groups": groups, "gear": gv, "results": res}
    OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def extra(rp):
    """The mage imbue scrolls (2026-12-10): their Fire build carries Scroll of Imbue Greater Flame (277500, staves only, +20 Fire power)
    as mhWeaponImbueId beside Wizard Oil; our mage entries carry none. Scroll of Imbue Spark (277489) fits a one-hand sword (Sageblade)."""
    entry = R.SPECS["mage"][ENAME]
    ours, theirs = sets(rp)
    gv, _ = gear_variants(ours, theirs)
    df, _ = fresh_deepfire(rp)
    rots = {"R:ours": str(R.apl_path(entry, rp, "raid")), "R:deepFire": str(df)}
    talents = {"T:ours": OURS_T, "T:preset": PRESET_T}
    exe = rp / ("foreverbench.exe" if (rp / "foreverbench.exe").exists() else "foreverbench")
    cells = [("G:theirs", "R:deepFire", ["T:preset", "T:ours"], 277500), ("G:theirs", "R:ours", ["T:preset", "T:ours"], 277500),
             ("G:ours+their weapon (main and off hand)", "R:ours", ["T:ours", "T:preset"], 277500),
             ("G:ours", "R:ours", ["T:ours", "T:preset"], 277489), ("G:ours", "R:deepFire", ["T:ours", "T:preset"], 277489)]
    rec = json.load(open(OUT, encoding="utf-8"))
    res = rec.setdefault("results", {})
    for g, r, tl, scroll in cells:
        items = gv[g]
        base = PS.page_config("mage", ENAME, entry, rp, FIGHTS, PS.target_type("mage", {"x": items}))
        base["apl"] = rots[r]
        base["consumables"] = dict(base.get("consumables") or {}, mhWeaponImbueId=scroll)
        for sd in SEEDS:
            cfg = dict(base, seed=R.sim_seed(sd), builds=[{"label": f"{t}|{r}|{g}|scroll {scroll}", "talents": talents[t],
                                                           "gear_json": {"items": items}} for t in tl])
            cp = rp / "bench" / f"fire-vs-preset-x{scroll}-{abs(hash((g, r))) % 10**8}-{sd}.json"
            cp.write_text(json.dumps(cfg, indent=1), encoding="utf-8")
            p = subprocess.run([str(exe), "--config", str(cp), "--root", str(rp)], capture_output=True, text=True, encoding="utf-8",
                               errors="replace", cwd=str(rp))
            if p.returncode:
                raise SystemExit(f"bench failed ({g} {r} {scroll} seed {sd}): {p.stderr[-600:]}")
            R.check_bench_stderr(p, f"fire-vs-preset {g} {r} scroll {scroll} seed {sd}")
            for ln in p.stdout.splitlines():
                if ln.startswith("{"):
                    d = json.loads(ln)
                    if "|" in str(d.get("label")):
                        res.setdefault(d["label"], {})[f"seed{sd}"] = round(d.get("dps"), 2)
                        if sd == 1:
                            res[d["label"]]["casts"] = R.action_casts(d.get("actions"), R.spell_names(rp, "mage"))[0]
        print(f"{g} {r} scroll {scroll}: done", flush=True)
    OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def pool(rp):
    import gear_tiers as GT
    import gear_lists as GL
    db, zones = GT.load_db(rp)
    ctx = GT.rules_ctx(zones, rp)
    by = {it["id"]: it for it in (db["items"] if isinstance(db, dict) and "items" in db else db.values() if isinstance(db, dict) else db)}
    ours, theirs = sets(rp)
    for i, (a, b) in enumerate(zip(ours, theirs)):
        for side, x in (("ours", a), ("theirs", b)):
            it = by.get(x.get("id"))
            if not it:
                continue
            print(i, side, x.get("id"), it.get("name"), "lists:", sorted(GL.lists_of(it, ctx)),
                  "kinds:", sorted({k for k, _ in GL.item_kinds(it, ctx)}), "enchant:", x.get("enchant"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--race", action="store_true")
    ap.add_argument("--pool", action="store_true")
    ap.add_argument("--extra", action="store_true")
    a = ap.parse_args()
    rp = repo()
    if a.pool:
        pool(rp)
    if a.race:
        race(rp)
    if a.extra:
        extra(rp)


if __name__ == "__main__":
    main()
