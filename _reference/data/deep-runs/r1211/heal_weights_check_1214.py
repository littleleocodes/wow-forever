"""heal_weights_check_1214.py (the Delegator, 2026-12-14, guard 2 after the heal-fields fix). Read only: writes
deep-runs/r1211/heal-weights-check-1214.json and .md.

heal-gear.json's weights per list were measured at the first set heal_gear.py chose (`st1`), not at the set the list holds now (the
refreshed pick, the ladder, the set before the lane or the pool rule's feedback swaps). heal_values.py (2026-12-14 rerun) measured the
capacity and capacity per healing point at the current set's own stats (True Pre-BiS: heal-values.json, Easy Pre-BiS:
heal-values-easy.json); its healing-power equivalents give the other stats' weights there. Per heal point:
1. GearCheck's two heal-gear numbers (capacity and the healing weight w: output and output_per_point) and every stat's w and
   pct_per_unit, heal-gear's against the current set's, per point;
2. heal_gear.choose() run again on the list's own pool with the current-stat weights (and with heal-gear's own weights, to show what the
   recorded weights pick today): the slots that would change, and the first-order capacity the change is worth by the current weights.
True BiS has no measurement at its current stats (heal_values runs prebis and dungeon only): named, not judged."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "heallab")]
import heal_gear as HG  # noqa: E402

RATING = {"crit_gear": 14.0}
NAME = {"crit_rating": "crit_gear"}
POINTS = (("True Pre-BiS", "prebis", "heal-values.json"), ("Easy Pre-BiS", "dungeon", "heal-values-easy.json"))


def cur_weights(row):
    """{lab key: capacity per unit} at the row's own set from its healing-power equivalents and its capacity per healing point."""
    hpp = row["healing_per_point"]
    out = {}
    for k, v in row["values"].items():
        if k == "haste_rating":
            continue
        lk = NAME.get(k, k)
        f = 0.01 / RATING[lk] if lk in RATING else 1.0
        out[lk] = v["healing_eq"] / f * hpp
    return out


def main():
    import importlib.util
    import tables  # noqa: F401  the healer lab's modules first, as heal_gear.main loads them
    import heal_worker  # noqa: F401
    s = importlib.util.spec_from_file_location("gear_tiers", DATA / "raidsim" / "gear_tiers.py")
    HG.GT = importlib.util.module_from_spec(s)   # heal_gear's own copy of gear_tiers, as its main() sets it
    s.loader.exec_module(HG.GT)
    sys.path.insert(0, str(DATA / "raidsim"))   # fill_enchants
    hg = json.load(open(DATA / "heallab" / "heal-gear.json", encoding="utf-8"))["specs"]
    gs = HG.GT.load_db(HG.repo())
    db = HG.sim_db()["items"]
    res, md = [], ["# Healer weights at the current sets (2026-12-14)", "",
                   "heal-gear.json's weights per list were measured at the first set heal_gear.py chose; heal_values.py measured the current "
                   "sets. Per point: GearCheck's two numbers, every stat's weight, and heal_gear.choose() run again with the current weights.", ""]
    for key, h in hg.items():
        cls, spec = h["class"], h["spec"]
        for label, tier, rec in POINTS:
            hv = (json.load(open(DATA / "heallab" / rec, encoding="utf-8"))["specs"]).get(key)
            if not hv or hv.get("healing_per_point") is None:
                raise SystemExit(f"{key} {label}: {rec} has no healing_per_point (heal_values.py of 2026-12-14 not run)")
            old = h["weights"][tier]
            wc = cur_weights(hv)
            cap_c = hv["capacity_exact"]
            stats = {}
            for k in HG.LAB_KEYS:
                wo = old["weights"].get(k, {}).get("w")
                po = old["weights"].get(k, {}).get("pct_per_unit")
                pc = 100 * wc[k] / cap_c if k in wc else None
                stats[k] = {"w_heal_gear": wo, "w_now": wc.get(k), "w_move": (wc[k] / wo - 1) if wo and k in wc else None,
                            "pct_heal_gear": po, "pct_now": pc, "pct_move": (pc / po - 1) if po and pc is not None else None}
            pool = HG.GT.pool_of(tier, gs[1])
            items = HG.admissible(cls, tier, pool)
            now = json.load(open(ROOT / h["sets"][tier]["gear"], encoding="utf-8"))["items"]
            pick_c, _ = HG.choose(cls, items, wc, tier, gs[1])
            pick_o, _ = HG.choose(cls, items, {k: v["w"] for k, v in old["weights"].items()}, tier, gs[1])

            def nm(x):
                return (db.get(x.get("id")) or {}).get("name") if x and x.get("id") else None

            def diff(a, b):
                a, b = HG.GT.norm17(a), HG.GT.norm17(b)
                for pair in ((10, 11), (12, 13)):   # rings and trinkets: the same two items in either order are one choice
                    if sorted(json.dumps(a[i] or {}, sort_keys=True) for i in pair) == sorted(json.dumps(b[i] or {}, sort_keys=True) for i in pair):
                        b = list(b)
                        for i in pair:
                            b[i] = a[i]
                return [{"slot": i, "now": nm(x), "now_enchant": (x or {}).get("enchant"), "pick": nm(y), "pick_enchant": (y or {}).get("enchant")}
                        for i, (x, y) in enumerate(zip(a, b)) if (x or {}) != (y or {})]

            def worth(items):   # capacity by the weights: each item's and enchant's own stats (value() reads stat ids)
                v = 0.0
                for x in HG.GT.norm17(items):
                    if x and x.get("id") in db:
                        v += HG.value(HG.item_stats(db[x["id"]]), wc)
                        if x.get("enchant"):
                            v += HG.value(HG.enchant_stats(x["enchant"]), wc)
                return v
            vnow = worth(now)
            vpick = worth(pick_c)
            r = {"key": key, "point": label, "set": h["sets"][tier]["gear"], "set_stats": hv["stats"], "heal_gear_stats": old["gear"],
                 "capacity": {"heal_gear": old["capacity"], "now": cap_c, "move": cap_c / old["capacity"] - 1},
                 "stats": stats, "current_weights_change": diff(now, pick_c), "recorded_weights_change": diff(now, pick_o),
                 "first_order_gain": (vpick - vnow) / cap_c}
            res.append(r)
            hw = stats["healing"]
            md += [f"## {key} {label}", "",
                   f"- set {r['set']}: stats now " + ", ".join(f"{k} {hv['stats'][k]:g}" for k in HG.LAB_KEYS)
                   + "; heal-gear measured at " + ", ".join(f"{k} {old['gear'][k]:g}" for k in HG.LAB_KEYS),
                   f"- GearCheck's numbers: capacity {old['capacity']:.4f} -> {cap_c:.4f} ({r['capacity']['move']:+.1%}); healing w "
                   f"{hw['w_heal_gear']:.3g} -> {hw['w_now']:.3g} ({hw['w_move']:+.1%})",
                   "- per stat (w, pct_per_unit): " + "; ".join(
                       f"{k} {v['w_move']:+.0%} / {v['pct_move']:+.0%}" if v["w_move"] is not None else f"{k} n/a" for k, v in stats.items()),
                   "- heal_gear.choose() with the current weights: " + ("the same set" if not r["current_weights_change"] else
                       f"{len(r['current_weights_change'])} slots differ, worth {r['first_order_gain']:+.2%} capacity first-order: "
                       + "; ".join(f"slot {d['slot']}: {d['now']} -> {d['pick']}" + (f" (enchant {d['now_enchant']} -> {d['pick_enchant']})"
                                   if d["now_enchant"] != d["pick_enchant"] else "") for d in r["current_weights_change"])),
                   "- with heal-gear's own weights today: " + ("the same set" if not r["recorded_weights_change"] else
                       f"{len(r['recorded_weights_change'])} slots differ (the set came from a race, the ladder or a pool-rule swap): "
                       + "; ".join(f"slot {d['slot']}: {d['now']} -> {d['pick']}" for d in r["recorded_weights_change"])), ""]
    md += ["True BiS: no measurement at the current sets' stats (heal_values.py runs prebis and dungeon); not judged.", ""]
    (HERE / "heal-weights-check-1214.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    (HERE / "heal-weights-check-1214.md").write_text("\n".join(md), encoding="utf-8", newline="\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
