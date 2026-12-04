"""What render's own raid ranking (render_modes.rank_builds) does for each spec, in its own process (the page code and the simulator share
a module name `run`; page_stat_weights.page_specs runs the same way). Prints one JSON line: {class: {spec: {"top": id, "order": [ids],
"nums": {id: {"entry", "group"}}, "flags": {id: {"derived", "preset", "generated", "alternative", "sig_fail", "missing_talents"}}}}}.
Read-only. Used by d2f_pick_table_1201.py to say which rule in rank_builds made render name another build than the pick table."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent)]
import render_modes as RM  # noqa: E402
import render_rotations as rr  # noqa: E402
import spec_modes as SM  # noqa: E402


def main():
    out = {}
    for cls in sys.argv[1:]:
        B = rr.builds(cls)
        g = SM.grid(cls, list(B.values()))
        nums = (RM.raid_numbers(cls), RM.leveling_numbers(cls), RM.healer_numbers(cls))
        g = RM.own_rotation_only(cls, g, nums)
        R = nums[0]
        specs = SM.trees(cls) + sorted(s for s in g if s.startswith("Hybrid") and g[s].get("raid"))
        res = {}
        for spec in specs:
            bs = (g.get(spec) or {}).get("raid") or []
            if not bs:
                continue
            top = RM.rank_builds(cls, "raid", bs, nums)
            flags = {}
            for b in bs:
                chk = RM.raid_sig_check(cls, SM.spec_of(cls, b), b, (R.get(b["id"]) or {}).get("entry")) if b.get("role") != "healer" else None
                flags[b["id"]] = {"derived": b.get("derived"), "preset": b.get("preset"), "generated": b.get("generated"),
                                  "alternative": b.get("_alternative"), "sig_fail": bool(chk is not None and not chk.get("ok")),
                                  "missing_talents": (chk or {}).get("missing_talents")}
            res[spec] = {"top": top[0]["id"] if top else None, "order": [b["id"] for b in top],
                         "in_grid": [b["id"] for b in bs],
                         "nums": {b["id"]: {"entry": (R.get(b["id"]) or {}).get("entry"), "group": (R.get(b["id"]) or {}).get("group")}
                                  for b in bs},
                         "flags": flags}
        out[cls] = res
    print(json.dumps(out, default=str))


if __name__ == "__main__":
    main()
