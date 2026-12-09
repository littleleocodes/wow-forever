"""The Assassination/Subtlety hybrid's short check (2026-12-08, stage C; the Delegator's answer 1b: "one or two points moved into
Hemorrhage or Ghostly Strike, a handful of builds, not a search"). Hemorrhage and Ghostly Strike are one-rank talents the build already
holds, so the handful moves points out of the talents that feed the damage outside Subtlety's core (the poisons: Vile Poisons, Improved
Poisons, Venom) into fillers of the same rows, which keeps every tier legal (rows 0-3 of Assassination must hold 20 points for Relentless
Strikes and Venom, 25 above Seal Fate). A Death Mark variant is left out: the rotation has its line (priority[18], 1325758), but Death Mark needs 30 Subtlety points above it, nine points moved, Relentless Strikes, Venom and Seal Fate among them: not one or two points.
Each candidate runs in the page setting (page_setting.page_config: the subtlety-raid entry, full raid, its raid rotation; the hybrid's
True Pre-BiS set), 10,000 fights, seeds 1 and 2, and is judged by the signature rule as the stored verdicts are (raid_signature
.check_shares, filed as Hybrid Assassination/Subtlety with the entry's trees). Writes deep-runs/repin-1207/rogue-hybrid-check-1208.json.

    python rogue_hybrid_check_1208.py"""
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
import raid_signature as RSIG  # noqa: E402
import spec_modes as SM  # noqa: E402
import validate_builds as VB  # noqa: E402

R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
cls, ename, spec = "rogue", "subtlety-raid", "Hybrid Assassination/Subtlety"
entry = R.SPECS[cls][ename]
trees = R.load_trees(repo, cls)
exe = repo / "foreverbench.exe"
page = json.load(open(ROOT / cls / "research" / "raid" / "raidsim" / f"{ename}-page.json", encoding="utf-8"))
base_row = next(r for r in page["results"] if r["label"] == "hybrid-assassination-subtlety-open-raid")
names = [[R.talent_key(t) for t in tr["talents"]] for tr in trees]
tree_names = [tr["name"] for tr in trees]


def alloc_of_string(s):
    out = {}
    for ti, part in enumerate(s.split("-")):
        for i, ch in enumerate(part):
            if ch != "0":
                out[names[ti][i]] = int(ch)
    return out


base = alloc_of_string(base_row["talents"])


def variant(changes):
    a = dict(base)
    for n, r in changes.items():
        if r:
            a[n] = r
        else:
            a.pop(n, None)
    return a


CANDS = {
    "base (failing)": {},
    "C1 Vile Poisons -> Improved Gouge 1": {"Vile Poisons": 0, "Improved Gouge": 1},
    "C2 Improved Poisons -> Remorseless Attacks 2, Improved Gouge 2": {"Improved Poisons": 0, "Remorseless Attacks": 2, "Improved Gouge": 2},
    "C3 C2 + Vile Poisons -> Improved Gouge 3": {"Improved Poisons": 0, "Vile Poisons": 0, "Remorseless Attacks": 2, "Improved Gouge": 3},
    "C4 Venom -> Improved Kidney Shot 1": {"Venom": 0, "Improved Kidney Shot": 1},
    "C5 no poison talents (C3 + C4)": {"Improved Poisons": 0, "Vile Poisons": 0, "Venom": 0, "Remorseless Attacks": 2, "Improved Gouge": 3,
                                        "Improved Kidney Shot": 1},
}


VTREES = VB.load_forever()[cls]


def legal(a):
    """validate_builds' gating on the build as {tree: {talent: rank}} (as play_check.gate)."""
    st = {}
    for ti, tr in enumerate(trees):
        st[tr["name"]] = {n: a[n] for n in names[ti] if a.get(n)}
    err = []
    VB.check_state(VTREES, st, "x", err)
    return err


builds = []
for lab, ch in CANDS.items():
    a = variant(ch)
    if sum(a.values()) != 51 or legal(a):
        sys.exit(f"{lab}: {sum(a.values())} points; {legal(a)}")
    builds.append({"label": lab, "talents": R.talents_string(trees, a)})
items = json.load(open(PS.set_file(cls, spec), encoding="utf-8"))["items"]
rn = R.spell_names(repo, cls)
res = {b["label"]: {"talents": b["talents"]} for b in builds}
for sd in (1, 2):
    cfg = dict(PS.page_config(cls, ename, entry, repo, 10000, page["target"]), seed=R.sim_seed(sd),
               builds=[dict(b, gear_json={"items": items}) for b in builds])
    cp = repo / "bench" / f"rogue-hybrid-check-{sd}.json"
    cp.write_text(json.dumps(cfg), encoding="utf-8")
    r = subprocess.run([str(exe), "--config", str(cp), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=str(repo))
    if r.returncode:
        sys.exit(r.stderr[-800:])
    R.check_bench_stderr(r, "rogue hybrid check")
    for ln in r.stdout.splitlines():
        if not ln.startswith("{"):
            continue
        d = json.loads(ln)
        x = res[d["label"]]
        x[f"seed{sd}"] = round(d["dps"], 2)
        if sd == 1:
            shares = R.action_shares(d.get("actions"), rn, "damage")
            casts = R.action_casts(d.get("actions"), rn)[1]
            v = RSIG.check_shares(cls, spec, shares, casts, alloc_of_string(x["talents"]), trees=SM.RAID_ENTRY_TREES.get((cls, ename)))
            x["verdict"] = {k: v.get(k) for k in ("ok", "core_share", "min_share", "why", "spec")} if v else None
for lab, x in res.items():
    v = x.get("verdict") or {}
    print(f"{lab:62s} {x['talents']:40s} {x['seed1']:8.1f} / {x['seed2']:8.1f}  core {v.get('core_share') or 0:.4f}  "
          f"{'PASS' if v.get('ok') else 'FAIL'} {v.get('why') or ''}")
(HERE / "rogue-hybrid-check-1208.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
