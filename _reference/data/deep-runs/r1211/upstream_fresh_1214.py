"""Every converted upstream rotation of every class against a fresh conversion at the current pin (2026-12-14, the Delegator at stop 2:
the play check's rule (e) compares only an entry's own raid and dummy rotation when it lies under apls/<class>/upstream/, so the hunter's
turret.apl.json, stale since the pin moved from 14ebe87 to 9774cb9, was the one it happened to reach). Read-only: for each
apls/<class>/upstream/*.apl.json, play_check.fresh_conversion (the same source search, aura patch and trainer-rank swap as rule (e));
a file whose source the search does not find is listed as "no source found" with the converter that wrote it, if its git log names one.
Writes r1211/upstream-fresh-1214.json; exit 1 when any file differs.
    python _reference/data/deep-runs/r1211/upstream_fresh_1214.py
"""
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA / "deep-runs"), str(DATA)]
import run as R  # noqa: E402
import play_check as P  # noqa: E402


def main():
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    pin = subprocess.run(["git", "-C", str(repo), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    rows = []
    for f in sorted((DATA / "raidsim" / "apls").glob("*/upstream/*.apl.json")):
        cls = f.parts[-3]
        # the entry whose spec key picks the right folder when two specs ship a file of that name (fresh_conversion's rule)
        entry = next((e for e in (R.SPECS.get(cls) or {}).values()
                      if isinstance(e, dict) and any(str(e.get(k, "")).endswith(f"upstream/{f.name}") for k in ("apl", "apl_raid", "apl_opt", "apl_opt_raid"))), None)
        # no entry uses the file as its own rotation (a c2 comparison copy): every spec folder of the class is tried, the file is "same"
        # when one of them converts to it (paladin default.apl.json: the Protection folder's file of that name came first)
        cands = [entry] if entry else ([None] + [e for e in (R.SPECS.get(cls) or {}).values() if isinstance(e, dict) and e.get("spec")])
        seen, d = set(), None
        for e in cands:
            key = next(iter((e or {}).get("spec") or {}), "")
            if key in seen:
                continue
            seen.add(key)
            try:
                r = P.fresh_conversion(cls, f, repo, e)
            except Exception as ex:  # noqa: BLE001
                r = [f"error: {type(ex).__name__}: {ex}"]
            if r == []:
                d = r
                break
            if d is None:
                d = r
        rel = f.relative_to(ROOT).as_posix()
        last = subprocess.run(["git", "log", "-1", "--format=%h %ad %s", "--date=short", "--", rel], cwd=ROOT, capture_output=True,
                              text=True).stdout.strip()
        state = "no source found" if d is None else ("same" if not d else "DIFFERS")
        rows.append({"file": rel, "class": cls, "state": state, "diffs": d or [], "last_commit": last})
        print(f"{state:<16} {rel}" + ("" if not d else "  " + "; ".join(d)) + ("" if state != "no source found" else f"   ({last[:90]})"))
    (HERE / "upstream-fresh-1214.json").write_text(json.dumps({"pin": pin, "rows": rows}, indent=1) + "\n", encoding="utf-8")
    n = {s: sum(r["state"] == s for r in rows) for s in ("same", "DIFFERS", "no source found")}
    print(f"pin {pin}: {len(rows)} files; " + ", ".join(f"{k} {v}" for k, v in n.items()))
    sys.exit(1 if n["DIFFERS"] else 0)


if __name__ == "__main__":
    main()
