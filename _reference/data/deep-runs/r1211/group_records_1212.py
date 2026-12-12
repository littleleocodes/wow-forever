"""(2026-12-12, the Delegator's decision of 11:18) the 16 lists whose same-enchant group the group screen refused are not made again: their
record's confirm entry takes the screen's rows in the grouped confirm's form (confirm.groups, confirm.joint with adopted false), marked as
raced by the screen; the four lists the confirm run replaced also take the row raced on their pushed counterpart (the base a make's confirm
step races on). Holy/Retribution True Pre-BiS, whose group cleared, is made again by the new code and is left alone here.
    python _reference/data/deep-runs/r1211/group_records_1212.py [--write]"""
import json
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M  # noqa: E402

GT = M.GT
KEY = {"Easy": "dungeon", "True Pre-BiS": "prebis"}
SKIP = {("paladin", "Hybrid Holy/Retribution", "True Pre-BiS")}
VIA = "the group screen of 2026-12-12 (deep-runs/r1211/group_screen_1212.py): not made again, the group refused"
write = "--write" in sys.argv
held = json.load(open(H / "group-screen-1212.json", encoding="utf-8"))
cp = {(r["class"], r["spec"], r["list"]): r for r in json.load(open(H / "group-screen-1212-counterpart.json", encoding="utf-8"))["lists"]}


def rows(r, base):
    gs, jt = [], None
    for lab, x in r["results"].items():
        if lab.startswith("joint"):
            jt = {"gain_seed1": x["gains"][0], "gain_seed2": x["gains"][1], "mean": x["mean"], "clears": x["clears"], "adopted": False,
                  "slots_changed": x["slots_changed"], **({"slots_not_worn": x["slots_not_worn"]} if x["slots_not_worn"] else {}),
                  "against": base, "raced_by": VIA}
        else:
            to = lab.split(" on slots ")[0]
            gs.append({"to": to, "slots": [int(s) for s in lab.split(" on slots ")[1].split(" ")[0].split("+")],
                       "gain_seed1": x["gains"][0], "gain_seed2": x["gains"][1], "mean": x["mean"], "stands": x["clears"],
                       "per_slot_mean": x["per_slot_mean"], "slots_changed": x["slots_changed"],
                       **({"slots_not_worn": x["slots_not_worn"]} if x["slots_not_worn"] else {}), "against": base, "raced_by": VIA})
    return gs, jt


done = []
for r in held["lists"]:
    t = (r["class"], r["spec"], r["list"])
    if t in SKIP:
        continue
    assert not any(x["clears"] for x in r["results"].values()), t
    s = next(x for x in M.specs([r["class"]], [r["spec"]]) if x["spec"] == r["spec"])
    gs, jt = rows(r, "the set the confirm run wrote")
    extra = {}
    if t in cp:
        assert not any(x["clears"] for x in cp[t]["results"].values()), t
        g2, j2 = rows(cp[t], "the pushed counterpart")
        extra = {"groups_on_counterpart": g2, **({"joint_on_counterpart": j2} if j2 else {})}

    def fix(rec, k=KEY[r["list"]], gs=gs, jt=jt, extra=extra):
        cf = rec["gear"][k].setdefault("enchants", {}).setdefault("confirm", {})
        assert cf.get("slots"), f"{t}: no confirm entry"
        cf["groups"], cf["joint"] = gs, jt
        cf.update(extra)

    if write:
        M.update_record(s, fix)
    done.append({"list": " / ".join(t), "groups": len(gs), "counterpart": bool(extra)})
print(json.dumps(done, indent=1))
print(len(done), "lists", "written" if write else "(dry run)")
assert len(done) == 16, len(done)
