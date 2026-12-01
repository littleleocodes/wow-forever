"""The forced one-slot pass of the boss rule for the healers (2026-12-01; the audit session's GO): the five True Pre-BiS healer sets wear
Wavefront Necklace (20685, Lord Skwol: raid-class, out of True Pre-BiS). The neck alone is re-picked among the legal candidates by the
healer pass's own method (slot_pass_heal_1127.py: the list's pool the class can wear, heal_gear.admissible, the top 20 by the set's
healer-lab weights; list_guard and wear_check; a capacity screen on 200 seeds paired with the shown set, those within 1.0% of the best
screen verified on heal_gear's 1,000 verify seeds). The removed item is no candidate and no bar applies: the best verified candidate is
adopted against the others, the runner-up recorded with its gap. Written through the healer pass's adopter path (the set file and its
feedback line; heallab/heal-gear.json's sets[tier]); recorded as a "forced by the pool rule of 2026-12-01" adoption in
deep-runs/m1125/forced-heal-1201.json. Resumable per set."""
import datetime
import importlib.util
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
for _p in (str(DATA), str(DATA / "heallab")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import tables  # noqa: E402,F401
import heal_worker  # noqa: E402,F401

_s = importlib.util.spec_from_file_location("heal_gear", DATA / "heallab" / "heal_gear.py")
HG = importlib.util.module_from_spec(_s)
_s.loader.exec_module(HG)
_s = importlib.util.spec_from_file_location("gear_tiers", DATA / "raidsim" / "gear_tiers.py")
GT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(GT)
HG.GT = GT
sys.path.insert(0, str(DATA / "raidsim"))
G = GT.G
OUT = HERE / "m1125" / "forced-heal-1201.json"
REMOVED = 20685
TARGETS = ["priest|Holy", "priest|Discipline", "paladin|Holy", "druid|Restoration", "shaman|Restoration"]
TOP, WINDOW, SCREEN_SEEDS = 20, 0.99, list(range(3_000_000, 3_000_200))
RULE = "forced by the pool rule of 2026-12-01 (a boss-class creature outside any instance is raid-class: True BiS only)"


def main():
    import numpy as np
    repo = HG.repo()
    db, zones = GT.load_db(repo)
    sdb = HG.sim_db()["items"]
    out = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
    vseeds = list(range(HG.VERIFY_SEED0, HG.VERIFY_SEED0 + HG.FULL["verify_seeds"]))
    half = len(vseeds) // 2
    tier = "prebis"
    for sk in TARGETS:
        rk = f"{sk}|{tier}"
        if (out.get(rk) or {}).get("done"):
            continue
        rec = json.load(open(HG.RECORD, encoding="utf-8"))
        sp = rec["specs"][sk]
        cls = sp["class"]
        st = sp["sets"][tier]
        p = ROOT / st["gear"]
        shown = GT.norm17(json.load(open(p, encoding="utf-8"))["items"])
        slot = next((i for i, x in enumerate(shown) if x.get("id") == REMOVED), None)
        if slot is None:
            continue
        w = {k: v["w"] for k, v in ((sp.get("weights") or {}).get(tier) or {}).get("weights", {}).items()}
        pool = GT.pool_of(tier, zones, repo)
        adm = HG.admissible(cls, tier, pool)
        bid, alloc, _ = HG.raid_pick(cls, sp["spec"])
        worn = {x.get("id") for x in shown if x.get("id")}
        cs = [it for it in adm if it.get("type") == HG.SLOT_TYPE[slot] and it["id"] not in worn and it["id"] != REMOVED]
        cs.sort(key=lambda it: -HG.value(HG.item_stats(it), w))
        cand = {}
        for n, it in enumerate(cs[:TOP]):
            v = [dict(x) for x in shown]
            e = shown[slot].get("enchant")
            v[slot] = {"id": it["id"], **({"enchant": e} if e and GT.enchant_allowed(e, G.SLOT_TYPE[slot], tier, zones) else {})}
            if GT.list_guard(v, tier, db, zones, repo, cls=cls) or GT.wear_check(cls, v, db):
                continue
            cand[f"{it['id']}@{slot}"] = (v, {"item": it["id"], "name": it.get("name"), "slot": slot, "rank": n + 1})
        if not cand:
            sys.exit(f"STOP: {rk}: no legal candidate for the neck")
        row = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "class": cls, "spec": sp["spec"], "build": bid,
               "removed": REMOVED, "removed_name": "Wavefront Necklace", "slot": slot, "candidates": len(cand)}
        lab = HG.Lab(cls, alloc, 6)
        try:
            caps = lab.caps({"shown": HG.lab_gear(HG.gear_stats(shown)), **{x: HG.lab_gear(HG.gear_stats(v)) for x, (v, _) in cand.items()}},
                            SCREEN_SEEDS, HG.FULL["verify_steps"])
            base = HG.tail_mean(caps["shown"])
            row["screen"] = {x: round(HG.tail_mean(caps[x]) / base, 5) for x in cand}
            best = max(row["screen"].values())
            keep = [x for x in cand if row["screen"][x] >= best * WINDOW]
            if len(keep) < 2:
                keep = sorted(cand, key=lambda x: -row["screen"][x])[:2]
            vc = lab.caps({"shown": HG.lab_gear(HG.gear_stats(shown)), **{x: HG.lab_gear(HG.gear_stats(cand[x][0])) for x in keep}},
                          vseeds, HG.FULL["verify_steps"])
            bt = HG.boot_tails(vc, HG.FULL["boot"], seed=4)
            b0 = HG.tail_mean(vc["shown"])
            row["verify"] = {}
            for x in keep:
                r = HG.tail_mean(vc[x]) / b0
                se = float(np.std(bt[x] / bt["shown"], ddof=1))
                hv = [HG.tail_mean(vc[x][:half]) / HG.tail_mean(vc["shown"][:half]),
                      HG.tail_mean(vc[x][half:]) / HG.tail_mean(vc["shown"][half:])]
                row["verify"][x] = {"ratio": round(r, 5), "se": round(se, 5), "halves": [round(h, 5) for h in hv]}
            row["capacity_shown"] = round(b0, 5)
        finally:
            lab.close()
        order = sorted(keep, key=lambda x: -row["verify"][x]["ratio"])
        win, run = order[0], (order[1] if len(order) > 1 else None)
        vw = row["verify"][win]
        row.update(winner=cand[win][1]["item"], winner_name=cand[win][1]["name"], winner_vs_shown=vw,
                   runner_up=cand[run][1]["item"] if run else None, runner_up_name=cand[run][1]["name"] if run else None,
                   runner_up_less=round(1 - row["verify"][run]["ratio"] / vw["ratio"], 5) if run else None, rule=RULE)
        how = (f"{RULE}: Wavefront Necklace out of the neck; {row['winner_name']} the best legal candidate (capacity x{vw['ratio']:.4f} "
               f"against the removed necklace on 1,000 seeds)" + (f", ahead of {row['runner_up_name']} by {row['runner_up_less']:.2%}" if run else ""))
        row["how"] = how
        print(f"{rk}: Wavefront Necklace -> {row['winner_name']} (x{vw['ratio']:.4f})"
              + (f"; runner-up {row['runner_up_name']} {row['runner_up_less']:.2%} behind" if run else ""), flush=True)
        new = GT.norm17(cand[win][0])
        d = json.load(open(p, encoding="utf-8"))
        d["items"], d["feedback"] = new, how
        p.write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
        rec = json.load(open(HG.RECORD, encoding="utf-8"))
        s2 = rec["specs"][sk]["sets"][tier]
        names, ilvl, rows = HG.describe(new)
        s2.update(items=new, names=names, ilvl=ilvl, rows=rows, stats=HG.gear_stats(new),
                  forced=dict(row, date=datetime.date.today().isoformat()), notes=(s2.get("notes") or []) + [how])
        HG.RECORD.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        row["done"] = datetime.datetime.now().isoformat(timespec="seconds")
        out[rk] = row
        OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"=== {datetime.datetime.now():%Y-%m-%d_%H:%M} all done", flush=True)


if __name__ == "__main__":
    main()
