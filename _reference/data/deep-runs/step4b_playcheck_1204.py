"""Read-only play checks of step 4b's candidates (2026-12-04, the narrow re-pin; the Delegator's design answer: the repaired simulator
build is a pick change for the user only if it passes): raidsim/play_check.check_entry on
- balance-dps with the simulator's Moonkin build after the exact filler pass (both variants: every move, and the moves of Nature's Focus
  only, Dreamstate kept as the raid utility the Delegator credited), beside our pick;
- arcane-dps with upstream's arcaneFireFill as the raid rotation, on arcane-fire-raid.
The builds come from a temporary copy of the class's builds file; specs.json, the record (raidsim/play-check.json) and every build file
stay as they are. Prints the findings and writes deep-runs/m1125/step4/step4b-playcheck-1204.json.
    python _reference/data/deep-runs/step4b_playcheck_1204.py [balance|arcane ...]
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

OUT = HERE / "m1125" / "step4" / "step4b-playcheck-1204.json"


def with_builds(cls, extra):
    real = paths.builds_json("forever", cls)
    d = json.load(open(real, encoding="utf-8"))
    d["builds"] += extra
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="pc1204-")) / "proposed-builds.json"
    tmp.write_text(json.dumps(d), encoding="utf-8")
    orig = paths.builds_json
    paths.builds_json = lambda game, c, _o=orig: tmp if (game, c) == ("forever", cls) else _o(game, c)


def build(bid, alloc, name):
    return {"id": bid, "name": name, "role": "dps", "content": "raid", "tier": "draft", "allocation": alloc, "core": [], "flex": [],
            "notes": [], "sources": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("which", nargs="*", default=["balance", "arcane"])
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    import play_check as PC
    out = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    if "balance" in a.which:
        fr = json.load(open(HERE / "m1125" / "step4" / "moonkin-fillers-1204.json", encoding="utf-8"))["druid/sim-preset-moonkin-1204"]
        full = fr["allocation"]
        # Dreamstate kept: start from the preset and apply only the Nature's Focus moves
        start = {t: [list(x) for x in v] for t, v in fr["start"].items()}
        flat = {n: r for items in start.values() for n, r in items}
        for m in fr["moves"]:
            if m["from"] == "Nature's Focus":
                flat[m["from"]] -= 1
                flat[m["to"]] = flat.get(m["to"], 0) + 1
        trees = {tr["name"]: [t["name"] for t in tr["talents"]] for tr in json.load(open(DATA / "forever-talents" / "druid.json",
                                                                                            encoding="utf-8"))["trees"]}
        keep = {tr: [[n, flat[n]] for n in names if flat.get(n)] for tr, names in trees.items()}
        with_builds("druid", [build("moonkin-repaired-1204", full, "sim preset: Moonkin, exact filler pass (every move)"),
                              build("moonkin-repaired-keep-dreamstate-1204", keep, "sim preset: Moonkin, Nature's Focus moved, Dreamstate kept")])
        PC.paths.builds_json = paths.builds_json
        entry = dict(R.SPECS["druid"]["balance-dps"], builds=["balance-eclipse-preset-raid", "moonkin-repaired-1204",
                                                               "moonkin-repaired-keep-dreamstate-1204"])
        out["balance"] = PC.check_entry("druid", "balance-dps", entry, repo, 3000)
    if "arcane" in a.which:
        entry = dict(R.SPECS["mage"]["arcane-dps"], builds=["arcane-fire-raid"])
        entry[R.apl_key(entry, "raid")] = "_reference/data/raidsim/apls/mage/upstream/arcaneFireFill.apl.json"
        out["arcane-arcaneFireFill"] = PC.check_entry("mage", "arcane-dps", entry, repo, 3000)
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n", encoding="utf-8", newline="\n")
    for k, res in out.items():
        if not res:
            print(k, "no result")
            continue
        print(f"== {k} ({res.get('rotation')}): " + (f"FAIL in {', '.join(res['fail'])}" if res.get("fail") else "pass"))
        for b, f in res["builds"].items():
            print(f"   {b} {f['dps']:.2f}: " + ("; ".join(f["fail"]) if f["fail"] else "pass"))
            for kk in ("never_cast", "abilities", "zero_talents"):
                for x in f.get(kk) or []:
                    print(f"      {kk}: {x}")


if __name__ == "__main__":
    main()
