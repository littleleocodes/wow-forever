"""Holy paladin's gear weights with Holy Power at 225% (the lab before) and 175% (EV-0290), at the pushed lists' stats. Read only."""
import json, multiprocessing, sys
sys.path[:0] = ["F:/wow-forever/_reference/data/heallab", "F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]


def init(cls, whole):
    import heal_worker as W
    W.init(cls)
    import tables as T
    T.HOLY_POWER_WHOLE_CRIT = whole


def main():
    import heal_gear as H
    import heal_worker as W
    B = H.FULL
    bid, alloc, _ = H.raid_pick("paladin", "Holy")
    out = {}
    for whole in (True, False):
        lab = H.Lab.__new__(H.Lab)
        lab.cls, lab.alloc, lab.W, lab.jobs = "paladin", alloc, W, 11
        lab.pool = multiprocessing.get_context("spawn").Pool(11, initializer=init, initargs=("paladin", whole))
        for tier in ("prebis", "bis"):
            items = json.load(open(H.gear_path("paladin", "Holy", tier), encoding="utf-8"))["items"]
            g = H.lab_gear(H.gear_stats(items))
            w, c, se = H.measure_weights(lab, g, list(range(H.WEIGHT_SEED0, H.WEIGHT_SEED0 + B["weight_seeds"])), B["weight_steps"], B["boot"])
            out[f"{'225' if whole else '175'}|{tier}"] = {"capacity": round(c, 4), "se": round(se, 4), **{k: [round(v["hp_eq"], 2), round(v["hp_eq_se"], 2)] for k, v in w.items()}}
            print(bid, whole, tier, out[f"{'225' if whole else '175'}|{tier}"], flush=True)
        lab.close()
    json.dump(out, open("F:/wow-forever/_reference/data/deep-runs/r1211/holy-weights-1211.json", "w"), indent=1)
    print("=== done", flush=True)


if __name__ == "__main__":
    main()
