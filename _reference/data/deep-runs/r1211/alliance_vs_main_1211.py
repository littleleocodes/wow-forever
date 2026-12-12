"""The pushed -alliance sets against the new mains (the Delegator, 2026-12-11 21:27): an Alliance reader's page and GearCheck show the
-alliance set of a list today, and stage A's gains guard compared the new main only with the pushed main. For each Easy and True Pre-BiS
main whose pushed -alliance set (origin/main) differs from it in an item or an enchant: that set, its slots today's list rules refuse
filled from the new main (re-filled until wearable, as remake_gains_1211.py does), against the new main, full raid, 12,000 fights, seeds 1
and 2. Inside 0.2% either way on both seeds: a tie. Runs only after "stage A done", never beside a lane. Output
deep-runs/r1211/alliance-vs-main-1211.json; Fire's Easy row first."""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent / "raidsim"), str(HERE.parent.parent)]
import make_lists as M  # noqa: E402

GT, G, R = M.GT, M.G, M.R
ROOT = HERE.parents[3]
TIE = 0.002


def pushed(path):
    p = subprocess.run(["git", "-C", str(ROOT), "show", f"origin/main:{path}"], capture_output=True, text=True, encoding="utf-8")
    return json.loads(p.stdout) if p.returncode == 0 else None


def bench(repo, entry, tal, sets, seed, tag):
    rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in sets.items()],
                                         12000, seed, "raid"), tag)
    return {x: round((rows.get(x) or {}).get("dps") or 0.0, 2) for x in sets}


def main():
    repo = R.repo_path(type("A", (), {"repo": None})())
    db, zones = GT.load_db(repo)
    ctx = GT.rules_ctx(zones, repo)
    key = lambda its: [(x.get("id"), x.get("enchant")) for x in its]  # noqa: E731
    out = []
    for s in M.specs([], []):
        entry, tal = R.SPECS[s["cls"]][s["entry"]], M.talents_of(s, repo)
        rec = json.load(open(s["record"], encoding="utf-8"))
        for tier in ("dungeon", "prebis"):
            g = (rec.get("gear") or {}).get(tier)
            if not isinstance(g, dict) or not g.get("gear"):
                continue
            rel = g["gear"].replace("\\", "/")
            a = pushed(rel.replace(".gear.json", "-alliance.gear.json"))
            if a is None:
                continue
            new = GT.norm17(json.load(open(ROOT / rel, encoding="utf-8"))["items"])
            old = GT.norm17(a["items"])
            if key(old) == key(new):
                continue
            bad, held = [], set()
            for i in range(17):
                iid = old[i].get("id")
                if iid and (iid not in db or tier not in GT.GL.lists_of(db[iid], ctx)):
                    bad.append(i)
                k = G.unique_keys(db.get(iid)) if iid else set()
                if k & held and i not in bad:
                    bad.append(i)
                held |= k
            base = [dict(new[i]) if i in bad else dict(old[i]) for i in range(17)]
            for _ in range(17):
                w_ = GT.wear_check(s["cls"], base, db)
                if not w_:
                    break
                more = [int(x.split()[1]) for x in w_ if x.startswith("slot ")]
                more = [i for i in more if i not in bad] or [i for i in range(17) if i not in bad and base[i].get("id") != new[i].get("id")][:1]
                if not more:
                    break
                bad += more
                base = [dict(new[i]) if i in bad else dict(old[i]) for i in range(17)]
            nm = lambda i: (db.get(i) or {}).get("name")  # noqa: E731
            row = {"class": s["cls"], "spec": s["spec"], "list": tier, "file": pathlib.Path(rel).name, "repaired_slots": bad,
                   "item_slots": [(i, nm(old[i].get("id")), old[i].get("id"), nm(new[i].get("id")), new[i].get("id"))
                                  for i in range(17) if old[i].get("id") != new[i].get("id")],
                   "enchant_slots": [(i, old[i].get("id"), old[i].get("enchant"), new[i].get("enchant"))
                                     for i in range(17) if old[i].get("id") == new[i].get("id") and old[i].get("enchant") != new[i].get("enchant")]}
            if GT.wear_check(s["cls"], base, db):
                row["note"] = "no wearable repaired -alliance set"
            elif key(base) == key(new):
                row["note"] = "equal to the new main once repaired"
            else:
                r = {sd: bench(repo, entry, tal, {"alliance": base, "new": new}, sd, f"avm-{s['cls']}-{tier}-{sd}") for sd in (1, 2)}
                gain = [round(r[sd]["new"] / r[sd]["alliance"] - 1, 5) for sd in (1, 2)]
                if all(abs(x) < TIE for x in gain):
                    verdict = "tie"
                elif all(x > 0 for x in gain) and not all(abs(x) < TIE for x in gain):
                    verdict = "new main ahead"
                elif all(x < 0 for x in gain):
                    verdict = "pushed -alliance ahead (regression)"
                else:
                    verdict = "seeds disagree"
                row.update(dps={sd: r[sd] for sd in r}, new_vs_alliance=gain, verdict=verdict)
            out.append(row)
            print(json.dumps(row, ensure_ascii=False)[:400], flush=True)
    out.sort(key=lambda x: (not (x["class"] == "mage" and x["spec"] == "Fire" and x["list"] == "dungeon"),))
    (HERE / "alliance-vs-main-1211.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("done", len(out), "rows", flush=True)


if __name__ == "__main__":
    main()
