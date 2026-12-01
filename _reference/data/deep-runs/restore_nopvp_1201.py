"""The restore of the six True BiS no-PvP blocks pass (b) wrote with PvP items (2026-12-01; the audit session's GO, item 1). The bad state is
copied to m1125/bad-nopvp-1201/ first (done by hand before this script). Source: raidsim/gear-links.json as written at 11:50 (before (b),
12:57; the lane stopped before rewriting it; the forced pass did not touch True BiS blocks): each row's item id, slot index and enchant
effect id. Independent checks BEFORE any write (all must hold, else the script stops and writes nothing):
  - content hash (page_setting.content_sha, no bag: no hunter here) against the hash the exact-alternative races recorded for the block
    before (b) (deep-runs/m1125/alt-race-1201.json set_sha: Shadow, Combat, Destruction);
  - where no such hash exists (Fire, Assassination, Enhancement): every slot's item id and enchant name against the spec page as rendered at
    11:51 (its "True BiS without PvP rewards" table: a second witness);
  - every enchant effect id resolves, for its slot's item, to the enchant gear-links names (raidsim/gear_links.Links.enchant: one effect
    serves a bracer and a glove enchant, a 1H and a 2H one).
Then: the set file's items and feedback line; the record block re-described by make_lists.redescribe on the restored items, with its
maker_fp, rules, chosen and chosen_source carried from before (b) (before_feedback) and a "restored" note. --write writes."""
import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import forced_slot_1201 as F  # noqa: E402  (the pick-table reader on make_lists.page_picks)
import page_setting as PS  # noqa: E402

M, GT, R = F.M, F.GT, F.R
BLOCKS = {"mage|Fire": "mage/raid/fire.md", "priest|Shadow": "priest/raid/shadow.md", "rogue|Assassination": "rogue/raid/assassination.md",
          "rogue|Combat": "rogue/raid/combat.md", "shaman|Enhancement": "shaman/raid/enhancement.md",
          "warlock|Destruction": "warlock/raid/destruction.md"}
LK = "bis-nopvp"
HOW = ("restored to its state before pass (b) of 2026-12-01 (raidsim/gear-links.json as written at 11:50); (b) had adopted the main True "
       "Pre-BiS set, PvP items and all, through a whole-set candidate guarded by the main list's rules")


def page_table(md, rows_n):
    """{slot index: (item id, enchant name or None)} of the page's "True BiS without PvP rewards" table (the first table after it)."""
    t = (ROOT / md).read_text(encoding="utf-8")
    i = t.find("True BiS without PvP rewards")
    if i < 0:
        return None
    out = {}
    slots = ["Head", "Neck", "Shoulders", "Back", "Chest", "Wrist", "Hands", "Waist", "Legs", "Feet", "Finger", "Finger", "Trinket",
             "Trinket", "Main hand", "Off hand", "Ranged/relic"]
    seen = {}
    for ln in t[i:].splitlines()[1:60]:
        if ln.startswith("**") and out:
            break
        m = re.match(r"\| ([A-Za-z /]+) \| \[[^]]+\]\(https://www\.wowhead\.com/forever/item=(\d+)\)[^|]*\|[^|]*\| (.*) \|$", ln)
        if not m:
            continue
        name = m.group(1).strip()
        k = seen.get(name, 0)
        seen[name] = k + 1
        idx = [n for n, s in enumerate(slots) if s == name][k] if name in slots else None
        e = re.match(r"\[([^]]+)\]", m.group(3).strip())
        out[idx] = (int(m.group(2)), e.group(1) if e else None)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    links = json.load(open(DATA / "raidsim" / "gear-links.json", encoding="utf-8"))["specs"]
    alt = json.load(open(HERE / "m1125" / "alt-race-1201.json", encoding="utf-8"))
    import gear_links as GLk
    c = F.SP.Ctx()
    lk_ = GLk.DB(c.repo)
    specs = {f"{s['cls']}|{s['spec']}": s for s in M.specs([], [])}
    plan, bad = [], []
    for key, md in BLOCKS.items():
        rows = links[key]["lists"][LK]["rows"]
        items = [{} for _ in range(17)]
        for r in rows:
            items[r["index"]] = {"id": r["id"], **({"enchant": r["enchant"]["effect"]} if (r.get("enchant") or {}).get("effect") else {})}
        s = specs[key]
        rec = json.load(open(s["record"], encoding="utf-8"))
        f = ROOT / rec["gear"][LK]["gear"]
        tmp = HERE / "m1125" / f"restore-{key.replace('|', '-').replace(' ', '')}.gear.json"
        tmp.write_text(json.dumps({"items": items}), encoding="utf-8")
        sha = PS.content_sha(tmp, None)
        tmp.unlink()
        ref = next((v.get("set_sha") for k, v in alt.items() if k.startswith(f"{key}|{LK}|")), None)
        how_checked = []
        if ref:
            ok = sha == ref
            how_checked.append(f"content hash {sha} {'=' if ok else '!='} the alternative race's {ref} (before (b))")
            if not ok:
                bad.append(f"{key}: hash {sha} != {ref}")
        else:
            pt = page_table(md, len(rows))
            if not pt:
                bad.append(f"{key}: no page table to compare")
            else:
                diffs = []
                for r in rows:
                    pid, pen = pt.get(r["index"], (None, None))
                    gen = (r.get("enchant") or {}).get("name")
                    if pid != r["id"] or (pen or None) != (gen or None):
                        diffs.append(f"slot {r['index']}: page {pid}/{pen} vs links {r['id']}/{gen}")
                if len(pt) != len(rows):
                    diffs.append(f"{len(pt)} page rows against {len(rows)} link rows")
                how_checked.append("every slot's item and enchant against the page rendered at 11:51" + (f": {diffs}" if diffs else ": equal"))
                if diffs:
                    bad.append(f"{key}: {diffs}")
        # the enchants resolve, per slot, to the enchant gear-links names
        for r in rows:
            e = r.get("enchant") or {}
            if e.get("effect"):
                got = lk_.enchant(e["effect"], c.db.get(r["id"]) or {}) or {}
                if (got.get("name") or None) != e.get("name"):
                    bad.append(f"{key} slot {r['index']}: effect {e['effect']} resolves to {got.get('name')}, links say {e.get('name')}")
        how_checked.append("enchants resolve per slot")
        plan.append((key, s, f, items, how_checked))
        print(f"{key}: {len(rows)} rows; " + "; ".join(how_checked), flush=True)
    if bad:
        for b in bad:
            print("BAD", b)
        sys.exit("STOP: the restore's checks failed; nothing written")
    if not a.write:
        print("checks hold; --write to write")
        return
    for key, s, f, items, how_checked in plan:
        d = json.load(open(f, encoding="utf-8"))
        d["items"], d["feedback"] = items, HOW
        f.write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
        rec = json.load(open(s["record"], encoding="utf-8"))
        old = rec["gear"][LK]
        ne = M.redescribe(s, old, GT.norm17(items), LK, c.db, c.zones, c.repo, HOW, {"restored": True})
        bf = old.get("before_feedback") or {}
        for k_ in ("maker_fp", "rules"):
            if old.get(k_) is not None:
                ne[k_] = old[k_]
        for k_ in ("chosen", "chosen_source"):
            if bf.get(k_):
                ne[k_] = bf[k_]
        ne["restored"] = {"date": "2026-12-01", "how": HOW, "checked": how_checked}
        ne.pop("slot_pass", None)
        M.update_record(s, lambda q, ne=ne: q["gear"].__setitem__(LK, ne))
        print(f"written {key}", flush=True)


if __name__ == "__main__":
    main()
