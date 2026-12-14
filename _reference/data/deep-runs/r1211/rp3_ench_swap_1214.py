"""rp3_ench_swap_1214.py (re-pin step 3; the Delegator, 2026-12-14 17:1x: "add the enchant-only swap race to step 3 ... every non-remade
Easy and True Pre-BiS set with an off-hand (7659/7660) or a shield (7663/7664); take a swap only at 0.5% on both seeds. D must not change
first choices, so it can't be left to D").

For every damage spec of make_lists (the page's pick and entry), its Easy and True Pre-BiS lists and their -nopvp and -rank versions that
step 3 did not remake (r1211/rp3-scope.json): when slot 15 holds an item one of the four enchants goes on (gear_tiers.fits_enchant) and
the list's rules admit it (gear_tiers.enchant_ok), each such enchant replaces the slot's enchant alone and races the file as it stands,
full raid (gear_opt.bench_cfg, the entry's raid setting, as keep-on-tie), 12,000 fights on seeds 1 and 2. The best swap is taken only
when ahead by 0.5% on both seeds and the set still passes its list's guard; then the file and the record entry are written
(make_lists.redescribe; `enchant_swap` holds the race). Record r1211/rp3-ench-swap-1214.json; prints the classes it changed.

    python -u _reference/data/deep-runs/r1211/rp3_ench_swap_1214.py   (after the lane's makes; the lane's envs)"""
import argparse
import json
import pathlib
import sys
import time

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M  # noqa: E402

GT, G, R, MF = M.GT, M.G, M.R, M.MF
EIDS = (7659, 7660, 7663, 7664)
BAR, FIGHTS = 0.005, 12000
OUT = H / "rp3-ench-swap-1214.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="list the sets and candidates, race nothing")
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    remade = set(json.load(open(H / "rp3-scope.json", encoding="utf-8"))["remade_files"])
    ents = [e for e in GT._ENCH["entries"] if e["effectId"] in EIDS]
    rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {"sets": {}}
    rec.update(bar=BAR, fights=FIGHTS, seeds=[1, 2], enchants=list(EIDS))
    changed = set()
    for s in M.specs([], None):
        for tier in ("dungeon", "prebis"):
            for kind, kw in (("main", {}), ("nopvp", {"nopvp": True}), ("rank", {"rank": True})):
                if tier == "dungeon" and kind != "main":
                    continue
                p = GT.set_path(s["cls"], s["spec"], tier, **kw)
                rel = p.relative_to(ROOT).as_posix()
                if not p.exists() or rel in remade or (rec["sets"].get(rel) or {}).get("verdict"):
                    continue
                filed = json.load(open(p, encoding="utf-8"))
                items = GT.norm17(filed["items"])
                it = db.get(items[15].get("id")) if items[15].get("id") else None
                if not it:
                    continue
                cands = sorted({e["effectId"] for e in ents if GT.fits_enchant(e, it, 15) and GT.enchant_ok(e, tier, zones)}
                               - {items[15].get("enchant")})
                if not cands:
                    continue
                k = tier + ("" if kind == "main" else f"-{kind}")
                print(f"{s['cls']} {s['spec']} {k}: {it['name']} (enchant {items[15].get('enchant')}) -> candidates {cands}", flush=True)
                if a.dry_run:
                    continue
                sets = {"file": items}
                for eid in cands:
                    v = [dict(x) for x in items]
                    v[15] = dict(v[15], enchant=eid)
                    sets[str(eid)] = v
                tal = M.talents_of(s, repo)
                entry = R.SPECS[s["cls"]][s["entry"]]
                res = {}
                for sd in (1, 2):
                    rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}}
                                                                       for x, v in sets.items()], FIGHTS, sd, "raid"),
                                       f"rp3ench-{s['cls']}-{GT.SM.slug(s['spec'])}-{k}-{sd}")
                    res[sd] = {x: (rows.get(x) or {}).get("dps") or 0.0 for x in sets}
                gains = {eid: [res[sd][eid] / res[sd]["file"] - 1 for sd in (1, 2)] for eid in map(str, cands)}
                best = max(gains, key=lambda e: min(gains[e]))
                r = {"spec": f"{s['cls']}|{s['spec']}", "list": k, "item": it["name"], "enchant_before": items[15].get("enchant"),
                     "dps": {str(sd): {x: round(v, 2) for x, v in res[sd].items()} for sd in res},
                     "gains": {e: [round(g, 5) for g in v] for e, v in gains.items()}, "best": int(best)}
                take = min(gains[best]) >= BAR
                if take:
                    bad = (GT.list_guard(sets[best], tier, db, zones, repo, nopvp=kind == "nopvp", rank=kind == "rank", cls=s["cls"])
                           + GT.wear_check(s["cls"], sets[best], db))
                    if bad:
                        take = False
                        r["refused"] = bad[:4]
                r["verdict"] = "taken" if take else "kept"
                print(f"  best {best}: {gains[best][0]:+.2%} / {gains[best][1]:+.2%} -> {r['verdict']}", flush=True)
                if take:
                    p.write_text(json.dumps(dict(filed, items=sets[best], enchant_swap=f"2026-12-14, re-pin step 3: off-hand enchant "
                                                 f"{items[15].get('enchant')} -> {best} (r1211/rp3-ench-swap-1214.json)"), indent=1) + "\n",
                                 encoding="utf-8")
                    rd = json.load(open(s["record"], encoding="utf-8"))
                    gk = next((x for x, g in (rd.get("gear") or {}).items() if isinstance(g, dict) and g.get("gear") == rel), None)
                    if gk is None:
                        raise SystemExit(f"rp3_ench_swap: {s['record'].name} has no entry for {rel}")
                    g = rd["gear"][gk]
                    new = dict(g)
                    new.update(M.redescribe(s, g, sets[best], gk, db, zones, repo, g.get("chosen"), g.get("feedback_race")))
                    new.update(gear=rel, maker_fp=MF.fingerprint(), enchant_swap={k2: r[k2] for k2 in ("enchant_before", "best", "gains")},
                               enchant_swap_on=time.strftime("%Y-%m-%d"))
                    M.update_record(s, lambda rd, gk=gk, new=new: rd["gear"].__setitem__(gk, new))
                    changed.add(s["cls"])
                rec["sets"][rel] = r
                OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    rec["changed_classes"] = sorted(set(rec.get("changed_classes") or []) | changed)
    if not a.dry_run:
        OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8", newline="\n")
    n = {v: sum(1 for x in rec["sets"].values() if x.get("verdict") == v) for v in ("taken", "kept")}
    print(f"rp3_ench_swap: {n}; classes changed: {rec['changed_classes']}")


if __name__ == "__main__":
    main()
