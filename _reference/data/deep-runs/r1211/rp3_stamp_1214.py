"""rp3_stamp_1214.py (re-pin step 3, the Delegator's approval of 2026-12-14 17:2x): the measured stamp on pin 3e9640d89.

Every damage list set of a page pick, the mains (Easy, True Pre-BiS, True BiS), their -nopvp and -rank versions and the weapon variants'
sets:
1. gear_tiers.list_guard (and wear_check) on the file as it stands. A refusal of a set step 3 did not remake is fatal (exit 2): it is made
   again, never stamped.
2. The file raced with the page's pick in the page setting (page_setting.page_config: full raid, the entry's raid rotation and options,
   the set's target type, the hunter's list bag), 12,000 fights on seeds 1 and 2, on the pin the bench is built on.
3. Against the pushed number (page-tiers.json at origin/main, the mains only): the move. Versions have no pushed number; their ratio to
   the main on the new pin is recorded.
Nothing is written but the record (r1211/rp3-stamp-1214.json): no set file, no ML record. Stop 3 lists every main whose number moved more
than 0.5% against its pushed number, and every set the scope did not remake.

    python -u _reference/data/deep-runs/r1211/rp3_stamp_1214.py [classes]   (WOW_FOREVER_NO_RACIALS=1, as the lane sets)"""
import argparse
import json
import os
import pathlib
import subprocess
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
import page_setting as PS  # noqa: E402
import page_tiers as PT  # noqa: E402
import paths  # noqa: E402
import spec_modes as SM  # noqa: E402

R = GT.R
OUT = H / "rp3-stamp-1214.json"
SCOPE = H / "rp3-scope.json"
FIGHTS = 12000
BAR = 0.005
TIERS = ("dungeon", "prebis", "bis")


def pushed_tiers():
    r = subprocess.run(["git", "show", "origin/main:_reference/data/raidsim/page-tiers.json"], cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8")
    if r.returncode:
        raise SystemExit("rp3_stamp: cannot read the pushed page-tiers.json")
    return json.loads(r.stdout)["rows"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--list", action="store_true", help="the sets and their guard verdicts only, no race")
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    import setup as SETUP
    pin = SETUP.GAMES["forever"]["commit"][:9]
    remade = set(json.load(open(SCOPE, encoding="utf-8"))["remade_files"]) if SCOPE.exists() else set()
    table = json.load(open(PT.TABLE, encoding="utf-8"))["table"]
    pushed = pushed_tiers()
    rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
    rec.update(pin=pin, fights=FIGHTS, seeds=[1, 2], bar=BAR, setting="page_setting.page_config (full raid, page rotation and options)")
    rows = rec.setdefault("rows", {})
    refused = []
    jobs = []   # (key, cls, spec label, entry name, build id, file, tier, kind)
    for key, row in sorted(table.items()):
        cls, spec = key.split("|")
        pk = row.get("pick") or {}
        if "(tank)" in key or not pk.get("build") or (a.classes and cls not in a.classes):
            continue
        for tier in TIERS:
            jobs.append((key, cls, spec, pk["entry"], pk["build"], PS.entry_set_file(cls, pk["entry"], spec, tier), tier, "main"))
            if tier != "dungeon":
                for kind, kw in (("nopvp", {"nopvp": True}), ("rank", {"rank": True})):
                    jobs.append((key, cls, spec, pk["entry"], pk["build"], GT.set_path(cls, spec, tier, **kw), tier, kind))
        for vk, v in PS.VARIANTS.items():   # a variant's sets with the spec's pick in the variant's entry
            if vk.split(":")[0] == cls and v["spec"] == spec and v["entry"] != pk["entry"]:
                for tier in TIERS:
                    jobs.append((key, cls, spec, v["entry"], pk["build"], PS.set_file(cls, v["label"], tier), tier, f"variant {v['label']}"))
    by = {}
    for j in jobs:
        f = pathlib.Path(j[5])
        if not f.exists():
            continue
        by.setdefault((j[0], j[3]), []).append(j)
    for (key, ename), js in by.items():
        cls, spec = key.split("|")
        entry = R.SPECS[cls][ename]
        b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[js[0][4]]
        tal = R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))
        groups = {}
        for (_, _, _, _, bid, f, tier, kind) in js:
            f = pathlib.Path(f)
            rel = f.relative_to(ROOT).as_posix()
            items = json.load(open(f, encoding="utf-8"))["items"]
            nopvp, rank = kind == "nopvp", kind == "rank"
            bad = GT.list_guard(GT.norm17(items), tier, db, zones, repo, nopvp=nopvp, rank=rank, cls=cls) + GT.wear_check(cls, GT.norm17(items), db)
            r = rows.setdefault(rel, {})
            r.update(key=key, entry=ename, build=bid, tier=tier, kind=kind, remade_in_step3=rel in remade, guard=bad[:6] or "passes")
            if bad and rel not in remade:
                refused.append((rel, bad[0]))
            bag = PS.list_bag(cls, spec, tier) if cls == "hunter" else None
            tt = PS.target_type(cls, {bid: items})
            if a.list:
                print(f"  {key} {ename} {kind} {tier}: {rel} guard {'passes' if not bad else bad[0]} target {tt} bag {bag}")
                continue
            groups.setdefault((tt, bag), []).append((rel, items))
        if a.list:
            continue
        for (tt, bag), sets in groups.items():
            for s in (1, 2):
                cfg = PS.page_config(cls, ename, entry, repo, FIGHTS, tt, bag)
                cfg.update(seed=R.sim_seed(s), builds=[{"label": rel, "talents": tal, "gear_json": {"items": items}, **R.scroll_build(entry, repo, items)}
                                                       for rel, items in sets])
                res = PT.bench(repo, cfg, f"rp3stamp-{cls}-{SM.slug(spec)}-{ename}-{s}")
                for rel, _ in sets:
                    rows[rel][f"seed{s}"] = res[rel]["dps"]
            for rel, items in sets:
                r = rows[rel]
                r.update(dps=round((r["seed1"] + r["seed2"]) / 2, 2), target=tt, content_sha=PS.content_sha(ROOT / rel, bag), pin=pin)
        for rel, r in rows.items():
            if r.get("key") != key or r.get("entry") != ename:
                continue
            if r["kind"] == "main":
                p = ((pushed.get(key) or {}).get("tiers") or {}).get(r["tier"]) or {}
                if p.get("dps"):
                    r["pushed"] = {"dps": p["dps"], "set": p.get("set"), "content_sha": p.get("content_sha")}
                    r["move"] = round(r["dps"] / p["dps"] - 1, 5)
                    r["same_set_as_pushed"] = p.get("content_sha") == r["content_sha"]
            else:
                m = next((x for x in rows.values() if x.get("key") == key and x.get("kind") == "main" and x.get("tier") == r["tier"]
                          and x.get("dps")), None)
                if m:
                    r["to_main"] = round(r["dps"] / m["dps"] - 1, 5)
        OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"{key} {ename}: " + "; ".join(f"{pathlib.Path(rel).name.replace('.gear.json', '')} {rows[rel]['dps']}"
                                             + (f" ({rows[rel]['move']:+.2%})" if rows[rel].get("move") is not None else "")
                                             for g in groups.values() for rel, _ in g), flush=True)
    moved = sorted((rel, r["move"]) for rel, r in rows.items() if r.get("move") is not None and abs(r["move"]) > BAR)
    rec["moved"] = [{"set": rel, "move": m, "remade_in_step3": rows[rel]["remade_in_step3"]} for rel, m in moved]
    rec["refused"] = [{"set": rel, "why": w} for rel, w in refused]
    OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(rows)} sets; {len(moved)} mains moved over {BAR:.1%} against their pushed number; {len(refused)} refused")
    for rel, m in moved:
        print(f"  moved {m:+.2%}  {rel}" + ("  (remade in step 3)" if rows[rel]["remade_in_step3"] else ""))
    for rel, w in refused:
        print(f"  REFUSED {rel}: {w}")
    if refused:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
