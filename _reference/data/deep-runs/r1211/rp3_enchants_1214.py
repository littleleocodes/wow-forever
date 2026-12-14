"""rp3_enchants_1214.py (re-pin step 3, the Delegator: "the 5 phase-1 enchants as candidates ... take them as they fall, with the check
step stopping on an enchant that's out of every tier"). The five enchants the pin moved to phase 1 (2504, 7659, 7660, 7663, 7664): per
database entry, its kinds by the lists' rules (gear_lists.enchant_kinds), and for each list whether gear_tiers.enchant_ok admits it.
Exit 1 when an enchant is in no list. Writes r1211/rp3-enchants-1214.json.

    python _reference/data/deep-runs/r1211/rp3_enchants_1214.py"""
import argparse
import json
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402

EIDS = (2504, 7659, 7660, 7663, 7664)


def main():
    R = GT.R
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    ctx = GT.rules_ctx(zones)
    ents = [e for e in GT._ENCH["entries"] if e["effectId"] in EIDS]
    out, bad = {}, []
    for eid in EIDS:
        es = [e for e in ents if e["effectId"] == eid]
        if not es:
            bad.append(f"{eid}: not in the database")
            continue
        rows = []
        for e in es:
            rows.append({"name": e.get("name"), "type": e.get("type"), "phase": e.get("phase"), "kinds": GT.GL.enchant_kinds(e, ctx),
                         "lists": {t: GT.enchant_ok(e, t, zones) for t in GT.GL.LISTS}})
        out[str(eid)] = rows
        if not any(any(r["lists"].values()) for r in rows):
            bad.append(f"{eid} ({es[0].get('name')}): in no list")
        for r in rows:
            print(f"{eid} {r['name']} (type {r['type']}, phase {r['phase']}): kinds {r['kinds']}; "
                  + ", ".join(f"{GT.GL.LABEL.get(t, t)} {'yes' if v else 'no'}" for t, v in r["lists"].items()))
    (H / "rp3-enchants-1214.json").write_text(json.dumps({"enchants": out, "stop": bad}, indent=1, default=list) + "\n", encoding="utf-8",
                                               newline="\n")
    for b in bad:
        print("STOP:", b)
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
