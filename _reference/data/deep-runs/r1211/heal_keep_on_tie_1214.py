"""E-lite part B: keep-on-tie for the healers' remade lists (the Delegator, 2026-12-14, option B; heal_gear.py unchanged). After heal_gear
made a list again, its new set races the pushed set (r1211/before/tiers, the sets origin/main shows) in the healer lab on the spec's raid
pick, on two seed sets of 1,000 disjoint from heal_gear's weight and verify seeds, verify_steps steps, capacity = the tail mean. The new
set stays only when it is ahead on both seed sets and by 0.2% or more on their mean; otherwise the pushed set is written back (file and
record, its rows described as heal_gear describes them) and the record says so. Each list's race goes into the record's set entry as
"keep_on_tie". A list whose new set is the pushed set item for item is "same", no race. When the pushed set stands (the Delegator,
2026-12-14), the record's top level describes it: the made set's fields (items, rows, stats, notes, refresh_race, ladder, guard fields,
the spec's check[tier] and weights[tier]) move under keep_on_tie.candidate, the pushed set gets its own check (heal_gear's verify seeds,
bootstrap seed 2, the lab's standard seeds) and its own weights at its stats (heal_gear.measure_weights), and its guard stamp.
    python -u _reference/data/deep-runs/r1211/heal_keep_on_tie_1214.py druid:Restoration:dungeon druid:Restoration:prebis \\
        shaman:Restoration:dungeon [--jobs 6] [--dry-run]          -> r1211/heal-keep-on-tie-1214.json"""
import argparse
import importlib.util
import json
import os
import pathlib
import sys

os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
HERE = pathlib.Path(__file__).resolve().parent
D = HERE.parents[1]
ROOT = D.parents[1]
PUSHED = HERE / "before" / "tiers"
sys.path[:0] = [str(D / "heallab"), str(D / "raidsim"), str(D)]
import heal_gear as HG  # noqa: E402

BAR = 0.002
SEED_SETS = (3_000_000, 4_000_000)   # disjoint from heal_gear's 1,000,000 (weights) and 2,000,000 (verify)
N = 1000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lists", nargs="+", help="class:Spec:tier")
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--dry-run", action="store_true", help="race and print; write nothing")
    a = ap.parse_args()
    s = importlib.util.spec_from_file_location("gear_tiers", D / "raidsim" / "gear_tiers.py")
    GT = importlib.util.module_from_spec(s)
    s.loader.exec_module(GT)
    HG.GT = GT   # heal_gear's private copy, as its main() makes it
    db, zones = GT.load_db(HG.repo())
    rp = D / "heallab" / "heal-gear.json"
    rec = json.load(open(rp, encoding="utf-8"))
    out = []
    for arg in a.lists:
        cls, spec, tier = arg.split(":")
        sp = rec["specs"][f"{cls}|{spec}"]
        st = sp["sets"][tier]
        if st.get("maker_fp") != GT.MF.fingerprint():
            raise SystemExit(f"STOP {arg}: the record's set was not made under today's code ({st.get('maker_fp')}); run heal_gear first")
        fpath = ROOT / st["gear"]
        new = GT.norm17(json.load(open(fpath, encoding="utf-8"))["items"])
        pushed = GT.norm17(json.load(open(PUSHED / fpath.name, encoding="utf-8"))["items"])
        if GT.list_guard(pushed, tier, db, zones, HG.repo(), cls=cls):
            raise SystemExit(f"STOP {arg}: the pushed set breaks today's list guard; keep-on-tie has no base")
        row = {"list": arg, "file": st["gear"]}
        if new == pushed:
            row.update(verdict="same", note="the remade set is the pushed set item for item")
        else:
            bid, alloc, _ = HG.raid_pick(cls, spec)
            lab = HG.Lab(cls, alloc, a.jobs)
            try:
                gears = {"new": HG.lab_gear(HG.gear_stats(new)), "pushed": HG.lab_gear(HG.gear_stats(pushed))}
                r = []
                for s0 in SEED_SETS:
                    c = lab.caps(gears, list(range(s0, s0 + N)), HG.FULL["verify_steps"])
                    r.append({"seeds": [s0, s0 + N - 1], "new": HG.tail_mean(c["new"]), "pushed": HG.tail_mean(c["pushed"]),
                              "ratio": HG.tail_mean(c["new"]) / HG.tail_mean(c["pushed"])})
                mean = sum(x["ratio"] for x in r) / len(r)
                take = all(x["ratio"] > 1.0 for x in r) and mean >= 1.0 + BAR
                if not take and not a.dry_run:
                    # (the Delegator, 2026-12-14) the record's top level describes the set that stands: the pushed set's own check (as
                    # heal_gear's: its verify seeds, bootstrap seed 2, the lab's standard seeds) and its own weights at its stats
                    import numpy as np
                    import tables as T
                    B = HG.FULL
                    gd = {"default": HG.lab_gear(dict(T.HEALER_GEAR[cls])), "pushed": gears["pushed"]}
                    vc = lab.caps(gd, list(range(HG.VERIFY_SEED0, HG.VERIFY_SEED0 + B["verify_seeds"])), B["verify_steps"])
                    bt = HG.boot_tails(vc, B["boot"], seed=2)
                    std = lab.caps({"pushed": gd["pushed"]}, list(range(60)), 10)
                    p_check = {"capacity": HG.tail_mean(vc["pushed"]), "capacity_se": float(np.std(bt["pushed"], ddof=1)),
                               "vs_default": HG.tail_mean(vc["pushed"]) / HG.tail_mean(vc["default"]),
                               "vs_default_se": float(np.std(bt["pushed"] / bt["default"], ddof=1)),
                               "standard_seeds": HG.tail_mean(std["pushed"]), "stats": gd["pushed"]}
                    w, wc, wse = HG.measure_weights(lab, gd["pushed"], list(range(HG.WEIGHT_SEED0, HG.WEIGHT_SEED0 + B["weight_seeds"])),
                                                    B["weight_steps"], B["boot"])
                    p_weights = {"gear": gd["pushed"], "capacity": wc, "capacity_se": wse, "weights": w}
            finally:
                lab.close()
            row.update(build=bid, races=r, mean_ratio=mean, bar=BAR, verdict="replaced" if take else "kept the pushed set",
                       slots=[{"slot": HG.SLOTS[i], "out": (db.get(p_.get("id")) or {}).get("name") if p_ else None,
                               "in": (db.get(n_.get("id")) or {}).get("name") if n_ else None,
                               "enchant": [p_.get("enchant") if p_ else None, n_.get("enchant") if n_ else None]}
                              for i, (p_, n_) in enumerate(zip(pushed, new)) if p_ != n_])
            if not take and not a.dry_run:
                # the made set's own fields move under keep_on_tie.candidate (the Delegator: a record describing another set than its
                # file's is a mismatch waiting to happen)
                cand = {k: st.pop(k) for k in ("items", "names", "ilvl", "rows", "stats", "notes", "refresh_race", "ladder", "ladder_ratio",
                                               "vs_default", "forced", "guard_base", "guard_version", "guard_check", "kinds",
                                               "currency_cost") if k in st}
                cand["check"] = (sp.get("check") or {}).get(tier)
                cand["weights"] = (sp.get("weights") or {}).get(tier)
                sp.setdefault("check", {})[tier] = p_check
                sp.setdefault("weights", {})[tier] = p_weights
                row["candidate"] = cand
                fd = json.load(open(fpath, encoding="utf-8"))
                fd["items"] = pushed
                fd["keep_on_tie"] = "the pushed set kept (2026-12-14, E-lite: deep-runs/r1211/heal_keep_on_tie_1214.py)"
                fpath.write_text(json.dumps(fd, indent=1) + "\n", encoding="utf-8")
                names, ilvl, rows = HG.describe(pushed)
                ctx = GT.rules_ctx(zones, HG.repo())
                st.update(items=pushed, names=names, ilvl=ilvl, rows=rows, stats=HG.gear_stats(pushed),
                          notes=["the pushed set, kept by keep-on-tie (2026-12-14)"],
                          kinds={str(i): [k for k, _ in GT.GL.item_kinds(db[x["id"]], ctx)] for i, x in enumerate(pushed)
                                 if x and x.get("id") in db})
                cc = GT.GL.currency_cost(pushed, db)
                if cc:
                    st["currency_cost"] = cc
                # the guard: the pushed set passes today's list guard (checked above) and holds against the made set on both seed sets
                st["guard_version"] = GT.GUARD_VERSION
                st["guard_check"] = ("checked 2026-12-14 (deep-runs/r1211/heal_keep_on_tie_1214.py): the pushed set passes today's list "
                                     "guard and the remade set did not beat it on both seed sets by 0.2% on the mean; kept by keep-on-tie")
        st["keep_on_tie"] = {k: v for k, v in row.items() if k not in ("list", "file")}
        out.append(row)
        print(f"{arg}: {row['verdict']}" + (f" (ratios {', '.join(f'{x['ratio']:.4f}' for x in row['races'])}; mean {row['mean_ratio']:.4f})"
                                             if row.get("races") else ""), flush=True)
    if not a.dry_run:
        rp.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        (HERE / "heal-keep-on-tie-1214.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
