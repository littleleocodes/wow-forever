"""Does the Elemental raid rotation's fallback line (priority[7], Lightning Bolt rank 8, 10392, after the unconditional rank 10) fire anywhere
the page covers? (2026-12-08, stage C; the Delegator's rule of 2026-12-07 in _reference/repin-1207-plan.md "C: the shaman Elemental
fallback line"). The entry's page builds in the page setting (page_setting.page_config: full raid, raid rotation, options), each in the
spec's Easy Pre-BiS (dungeon), True Pre-BiS (prebis) and True BiS (bis) sets, at 180 s and at 360 s (run.CURVE's longest), and in True
Pre-BiS with the raid's mana buffs off (run.LADDER's mana group cleared). 3,000 fights, seeds 1 and 2. Prints the casts a fight of ranks 10
and 8 and the seconds out of mana (the bench reports no mana a cast). Writes nothing in the tree:
the rows go to this folder's elemental-fallback-probe.json.

    python elemental_fallback_probe.py"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402

R.set_game("forever")
import argparse  # noqa: E402
repo = R.repo_path(argparse.Namespace(repo=None))
cls, ename = "shaman", "elemental-dps"
entry = R.SPECS[cls][ename]
exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
pc = json.load(open(DATA / "raidsim" / "play-check.json", encoding="utf-8"))[cls][ename]["builds"]
page = {r["label"]: r for r in json.load(open(DATA.parents[1] / cls / "research" / "raid" / "raidsim" / f"{ename}-page.json",
                                               encoding="utf-8"))["results"]}
labels = [b for b in pc if b in page]
mana_buffs = [k for k in R.LADDER[0][1]]
mana_debuffs = [k for k in R.LADDER[0][2]]
rows = []
for tier in ("dungeon", "prebis", "bis"):
    f = PS.set_file(cls, "Elemental", tier)
    items = json.load(open(f, encoding="utf-8"))["items"]
    variants = [("180 s", {}), ("360 s", {"duration": 360})]
    if tier == "prebis":
        variants.append(("mana buffs off", "manaoff"))
    for vname, over in variants:
        base = PS.page_config(cls, ename, entry, repo, 3000, "Beast")
        if over == "manaoff":
            base["buffs_off"] = list(base.get("buffs_off", [])) + mana_buffs
            base["debuffs_off"] = list(base.get("debuffs_off", [])) + mana_debuffs
        else:
            base.update(over)
        for sd in (1, 2):
            cfg = dict(base, seed=R.sim_seed(sd), builds=[{"label": b, "talents": page[b]["talents"], "gear_json": {"items": items}}
                                                          for b in labels])
            cp = repo / "bench" / f"elem-fallback-{tier}-{vname.replace(' ', '')}-{sd}.json"
            cp.write_text(json.dumps(cfg), encoding="utf-8")
            r = subprocess.run([str(exe), "--config", str(cp), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8",
                               errors="replace", cwd=str(repo))
            if r.returncode:
                sys.exit(f"bench failed: {r.stderr[-600:]}")
            R.check_bench_stderr(r, "elemental fallback probe")
            for ln in r.stdout.splitlines():
                if not ln.startswith("{"):
                    continue
                d = json.loads(ln)
                ids = R.action_casts(d.get("actions"), {})[0]
                row = {"tier": tier, "variant": vname, "seed": sd, "label": d["label"], "dps": d.get("dps"),
                       "r10_casts": round(ids.get("15208", 0), 2), "r8_casts": round(ids.get("10392", 0), 3),
                       "oom_s": d.get("oom_seconds")}
                rows.append(row)
                print(json.dumps(row), flush=True)
            if not rows:
                print(r.stdout[:2000])
(HERE / "elemental-fallback-probe.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
print("rank 8 fired in", sum(1 for x in rows if x["r8_casts"] > 0), "of", len(rows), "rows")
