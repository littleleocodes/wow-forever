"""Re-pin step 2 (2026-12-14): the play check on 3e9640d89 against the committed record (the pin 9774cb963). For every build of every entry:
its verdict before and after; the page picks (the pushed pick table of fe5996ea, raid picks and healers' none) flagged. Prints the builds whose
verdict changed, every failing page pick, and the counts. Read-only.

    python _reference/data/deep-runs/r1211/rp_play_compare_1214.py [--base <commit>]"""
import argparse
import json
import pathlib
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
REC = DATA / "raidsim" / "play-check.json"
TABLE = HERE / "pushed-picks" / "pick-table-fe5996ea.json"


def verdicts(d):
    """{(class, entry, build): (verdict, failures)} from a play-check record."""
    out = {}
    for cls, entries in d.items():
        if not isinstance(entries, dict):
            continue
        for entry, e in entries.items():
            if not isinstance(e, dict):
                continue
            for b, r in (e.get("builds") or {}).items():
                if not isinstance(r, dict):
                    continue
                fails = r.get("fail") or []
                v = r.get("verdict") or ("FAIL" if fails else "pass")
                out[(cls, entry, b)] = (str(v), fails)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="ff6df2c3")
    a = ap.parse_args()
    old = json.loads(subprocess.run(["git", "show", f"{a.base}:_reference/data/raidsim/play-check.json"], capture_output=True, text=True,
                                    encoding="utf-8", cwd=DATA.parents[1]).stdout)
    new = json.load(open(REC, encoding="utf-8"))
    vo, vn = verdicts(old), verdicts(new)
    picks = {(k.split("|")[0], v["pick"]["entry"], v["pick"]["build"]) for k, v in
             json.load(open(TABLE, encoding="utf-8"))["table"].items()}
    changed = [k for k in sorted(set(vo) | set(vn)) if (vo.get(k) or ("absent",))[0] != (vn.get(k) or ("absent",))[0]]
    print(f"builds before {len(vo)}, after {len(vn)}; verdict changed: {len(changed)}")
    for k in changed:
        print(f"  {'PICK ' if k in picks else ''}{'/'.join(k)}: {(vo.get(k) or ('absent',))[0]} -> {(vn.get(k) or ('absent',))[0]}"
              f"  {'; '.join(map(str, (vn.get(k) or ('', []))[1]))[:200]}")
    bad = [k for k in sorted(picks) if (vn.get(k) or ("absent",))[0].lower() != "pass"]
    print(f"page picks: {len(picks)}; not passing: {len(bad)}")
    for k in bad:
        print(f"  {'/'.join(k)}: {(vn.get(k) or ('absent',))[0]}  {'; '.join(map(str, (vn.get(k) or ('', []))[1]))[:240]}")


if __name__ == "__main__":
    main()
