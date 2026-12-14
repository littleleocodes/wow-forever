"""Stamp the consumables records with the set they were measured on (2026-12-14, the Delegator's freshness gate: "consumables records
against their sets"). The records name their set as "origin/main:<path>" or "worktree:<path>", which says where it was read, not what it
held. The bench configs of each record's last run are still in the simulator checkout (bench/cons-measure-<class>-<slug>[-tank]-<seed>.json,
written by cons_measure_1211.py): a config whose time falls inside the record's run (started - 2 min .. ended + 2 min) gives the items
exactly (the "base" build's gear_json) and the hunter's bag as the config carried it. Writes set_content_sha, bag and stamped_from into the
record; a record with no matching config is listed and left unstamped (the freshness gate then fails it). Read-only otherwise.
    python _reference/data/deep-runs/r1211/cons_stamp_1214.py [--write]
"""
import argparse
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(HERE)]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402
import cons_measure_1211 as CM  # noqa: E402

SLACK = datetime.timedelta(minutes=2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    R.set_game("forever")
    rp = pathlib.Path(R.repo_path(argparse.Namespace(repo=None)))
    bad = []
    for f in sorted(HERE.glob("cons-measure-*-1211.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        if "rows" not in rec or "started" not in rec:
            continue
        stem = f.name[len("cons-measure-"):-len("-1211.json")]
        t0 = datetime.datetime.strptime(rec["started"], "%Y-%m-%d %H:%M") - SLACK
        t1 = datetime.datetime.strptime(rec["ended"], "%Y-%m-%d %H:%M") + datetime.timedelta(minutes=1) + SLACK
        shas, src = set(), []
        for sd in (1, 2, 3):
            cp = rp / "bench" / f"cons-measure-{stem}-{sd}.json"
            if not cp.exists():
                continue
            mt = datetime.datetime.fromtimestamp(cp.stat().st_mtime)
            if not (t0 <= mt <= t1):
                continue
            cfg = json.loads(cp.read_text(encoding="utf-8"))
            base = next((b for b in cfg["builds"] if b["label"] == "base"), None)
            if not base or base.get("talents") != rec.get("talents"):
                continue
            bag = CM.cfg_bag(cfg)
            shas.add((PS.items_sha(base["gear_json"]["items"], bag), json.dumps(bag)))
            src.append(f"{cp.name} {mt:%Y-%m-%d %H:%M}")
        if len(shas) != 1:
            bad.append((f.name, "no bench config of this run" if not shas else f"the seeds' configs disagree: {sorted(shas)}"))
            continue
        sha, bag = next(iter(shas))
        print(f"{f.name}: {sha} bag {bag} ({', '.join(src)})")
        if a.write:
            rec.update(set_content_sha=sha, bag=json.loads(bag), stamped_from="bench config: " + ", ".join(src))
            f.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for n, why in bad:
        print(f"UNSTAMPED {n}: {why}")
    print(f"{len(bad)} records left unstamped")


if __name__ == "__main__":
    main()
