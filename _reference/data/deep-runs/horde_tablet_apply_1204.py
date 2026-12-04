"""The Horde Tablet replacement (2026-12-04, the narrow re-pin; the user's yes on STOP B, relayed by the Delegator: "the 12 Horde lists:
the Highborne Research Tablet replaced before the push, Hand of Justice in ten, Adaptive Combat Assistant in the two Survival lists").
A gear write of one slot in 12 blocks and nothing else:
- snapshot: every block file copied to deep-runs/m1125/horde-tablet-snapshot-1204/ before any write (kept if it exists);
- per block of deep-runs/m1125/horde-tablet-1204.json (horde_tablet_1204.py's race on 496baf7f1): the slot that holds the Tablet
  (260205) gets the race's best Horde trinket; any other difference from the snapshot stops it;
- the block's own rules on the result (gear_tiers.list_guard with side="Horde", wear_check), every finding printed; a finding in the
  written slot stops the write of that block.
Line endings and layout as the file had them. Then run raidsim/gear_check.py --lists-final.
    python _reference/data/deep-runs/horde_tablet_apply_1204.py [--dry-run]
"""
import argparse
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import page_setting as PS  # noqa: E402
import run as R  # noqa: E402
import gear_tiers as GT  # noqa: E402

TAB = 260205
REC = HERE / "m1125" / "horde-tablet-1204.json"
SNAP = HERE / "m1125" / "horde-tablet-snapshot-1204"
EXPECT = {"Adaptive Combat Assistant": 272437, "Hand of Justice": 11815}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    rec = json.load(open(REC, encoding="utf-8"))
    SNAP.mkdir(parents=True, exist_ok=True)
    done, bad_any = [], False
    for name, v in rec.items():
        if v.get("skipped"):
            print(f"{name}: skipped in the race ({v['skipped']})")
            continue
        f = PS.TIERS_DIR / f"{name}-horde.gear.json"
        snap = SNAP / f.name
        if not snap.exists():
            shutil.copyfile(f, snap)
        raw = f.read_bytes()
        crlf = b"\r\n" in raw
        d = json.loads(raw.decode("utf-8"))
        items = d["items"]
        s, new = v["slot"], v["best_horde"]["id"]
        assert EXPECT.get(v["best_horde"]["name"]) == new, (name, v["best_horde"])
        if (items[s] or {}).get("id") != TAB:
            if (items[s] or {}).get("id") == new and json.loads(snap.read_bytes().decode("utf-8"))["items"][s].get("id") == TAB:
                print(f"{name}: written before")
                done.append(name)
                continue
            print(f"{name}: STOP, slot {s} holds {(items[s] or {}).get('id')}, not the Tablet")
            bad_any = True
            continue
        out = [dict(x) if x else x for x in items]
        out[s] = {"id": new}
        found = GT.list_guard(out, v["tier"], db, zones, repo, side="Horde", cls=v["cls"]) + GT.wear_check(v["cls"], out, db)
        mine = [x for x in found if f"slot {s} " in x]
        print(f"{name}: slot {s} Tablet -> {v['best_horde']['name']} ({new}); "
              f"{v['best_horde']['vs_tablet']} against the Tablet on seeds 1 and 2; rule findings: {found or 'none'}")
        if mine:
            print(f"   STOP for this block: a finding in the written slot")
            bad_any = True
            continue
        if not a.dry_run:
            d["items"] = out
            txt = json.dumps(d, indent=1) + "\n"
            f.write_bytes(txt.replace("\n", "\r\n").encode("utf-8") if crlf else txt.encode("utf-8"))
            chk = json.loads(f.read_bytes().decode("utf-8"))["items"]
            old = json.loads(snap.read_bytes().decode("utf-8"))["items"]
            diff = [i for i in range(len(old)) if old[i] != chk[i]]
            assert diff == [s], (name, diff)
        done.append(name)
    print(f"\n{len(done)} of {len(rec)} blocks {'checked (dry run)' if a.dry_run else 'written'}" + ("; STOPS above" if bad_any else ""))
    sys.exit(1 if bad_any else 0)


if __name__ == "__main__":
    main()
