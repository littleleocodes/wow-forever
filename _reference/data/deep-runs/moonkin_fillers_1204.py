"""Read-only (2026-12-04, the narrow re-pin's step 4; the Delegator's design answer on Balance: "wait for step 4's short check from the
simulator's build with the exact filler pass on those 5 points"). The simulator's Moonkin build (balance-dps's "sim preset: Moonkin",
33/0/18) through deep-runs/credited_fillers_1120.py's exact pass (a point moves only at bit-identical full-raid DPS on seeds 1 and 2 and
on the dummy, into a more useful legal talent). The preset is not one of our builds: the pass reads it from a temporary copy of the
druid's builds file with the preset added as "sim-preset-moonkin-1204"; proposed-builds.json is never written (no --apply).
Record deep-runs/m1125/step4/moonkin-fillers-1204.json.
    python _reference/data/deep-runs/moonkin_fillers_1204.py
"""
import argparse
import json
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import paths  # noqa: E402
import run as R  # noqa: E402

BID = "sim-preset-moonkin-1204"
OUT = HERE / "m1125" / "step4" / "moonkin-fillers-1204.json"


def main():
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    entry = R.SPECS["druid"]["balance-dps"]
    pr = {p["label"]: p["talents"] for p in R.sim_presets(repo, dict(entry, **{"preset_names": ["Moonkin"]}))}
    alloc = R.preset_allocation(R.load_trees(repo, "druid"), pr["sim preset: Moonkin"])
    real = paths.builds_json("forever", "druid")
    d = json.load(open(real, encoding="utf-8"))
    d["builds"].append({"id": BID, "name": "sim preset: Moonkin (temporary copy for the exact filler pass)", "role": "dps",
                        "content": "raid", "tier": "draft", "allocation": alloc, "core": [], "flex": [], "notes": [], "sources": []})
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="moonkin1204-")) / "proposed-builds.json"
    tmp.write_text(json.dumps(d), encoding="utf-8")
    orig = paths.builds_json
    paths.builds_json = lambda game, cls, _o=orig: tmp if (game, cls) == ("forever", "druid") else _o(game, cls)
    import credited_fillers_1120 as CF
    CF.paths.builds_json = paths.builds_json
    import filler_audit as FA
    FA.paths.builds_json = paths.builds_json
    sys.argv = ["credited_fillers_1120.py", "--extra", f"druid:balance-dps:{BID}", "--only", BID, "--out", str(OUT)]
    CF.main()
    print("talents:", pr["sim preset: Moonkin"])


if __name__ == "__main__":
    main()
