"""The confirm run's report (2026-12-12, for the Delegator): per main list (Easy, True Pre-BiS) of the page specs and the weapon variant,
the old row (stage A: alliance-vs-main-1211.json where the pushed Alliance set was raced, else remake-gains-1211-stageA.json against the
pushed main) and the new row (the record's keep_on_tie: kept, replaced, refused, the same set; or re-stamped, not made again), then every
enchant change the confirm step raced on a pushed item, with both seeds and where it fell (two enchants, from none, to none).
-> deep-runs/r1211/confirm-report-1212.json and .md"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]
ML = D / "raidsim" / "ml"
old_a = {(r["class"], r["spec"], r["list"]): r for r in json.load(open(H / "alliance-vs-main-1211.json", encoding="utf-8"))}
f = H / "remake-gains-1211-stageA.json"
old_g = {(r["class"], r["spec"], r["list"]): r for r in json.load(open(f, encoding="utf-8"))} if f.exists() else {}
LABEL = {"dungeon": "Easy", "prebis": "True Pre-BiS"}
rows, ench = [], []
# (07:1x) the items the new main holds that the pushed set does not, by item (two trinkets in swapped slots are no difference)
import argparse, collections
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
GT.R.set_game("forever"); db, _z = GT.load_db(GT.R.repo_path(argparse.Namespace(repo=None)))


def item_diff(kt):
    pf = H / "before" / "tiers" / (kt.get("pushed") or "")
    if not kt.get("pushed") or not pf.exists():
        return None
    pushed = collections.Counter((db.get(x.get("id")) or {}).get("name") for x in GT.norm17(json.load(open(pf, encoding="utf-8"))["items"])
                                 if x.get("id"))
    new = collections.Counter(n for n in (kt.get("new_main") or {}).get("names") or [] if n)
    return {"in": sorted((new - pushed).elements()), "out": sorted((pushed - new).elements())}
for fp in sorted(ML.glob("*.json")):
    rec = json.load(open(fp, encoding="utf-8"))
    if not rec.get("class"):
        continue
    for k in ("dungeon", "prebis"):
        g = (rec.get("gear") or {}).get(k)
        if not isinstance(g, dict) or not g.get("gear"):
            continue
        key = (rec["class"], rec["spec"], k)
        if key in old_a:
            o = old_a[key]; old = {"against": "pushed Alliance set", "gains": o.get("new_vs_alliance"), "verdict": o.get("verdict")}
        elif key in old_g:
            o = old_g[key]; old = {"against": "pushed main", "gains": o.get("gain"), "kind": o.get("kind")}
        else:
            old = None
        kt = g.get("keep_on_tie")
        new = ({"result": kt.get("result"), "against": kt.get("pushed"), "gains": kt.get("gains"), "mean": kt.get("mean"),
                "swaps": [{x: s_.get(x) for x in ("slot", "name", "gains", "not_raced")} for s_ in kt.get("swaps") or []],
                "items": item_diff(kt), **({"refused": kt.get("refused")} if kt.get("refused") else {})} if kt else {"result": "re-stamped (not made again)"})
        rows.append({"class": rec["class"], "spec": rec["spec"], "list": LABEL[k], "old": old, "new": new,
                     "hold_after_make": g.get("enchant_hold_after_make")})
        cf = (g.get("enchants") or {}).get("confirm") or {}
        for slot, r in (cf.get("slots") or {}).items():
            for c in r.get("changes") or [{"why": r.get("why")}]:
                ench.append({"class": rec["class"], "spec": rec["spec"], "list": LABEL[k], "slot": int(slot), "item": r.get("item"),
                             "own": r.get("own"), **c})
# (the Delegator, 03:45) consumables lines measured in a set this run changed are measured again at stage E: each cons-measure record's
# set file against the pushed file of the same name (the pushed Alliance set where one was pushed)
import glob, re
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
again = []
for cm in sorted(glob.glob(str(H / "cons-measure-*-1211.json"))):
    for name in sorted(set(re.findall(r"[a-z0-9\-]+\.gear\.json", open(cm, encoding="utf-8").read()))):
        cur = D / "raidsim" / "gear_sets" / "forever" / "tiers" / name
        cp = GT.counterpart(cur)[0] if cur.exists() else None
        key = lambda its: [(x.get("id"), x.get("enchant")) for x in GT.norm17(its or [])]  # noqa: E731
        if cur.exists() and (cp is None or key(json.load(open(cur, encoding="utf-8"))["items"]) != key(cp)):
            again.append({"record": pathlib.Path(cm).name, "set": name})
# (2026-12-12, the Delegator's yes of 10:55) the enchant names by slot: gear_tiers.confirm_enchants names an effect id by the catalogue's
# first entry, and one effect id serves several slots (a bracer and a glove enchant); the report names it from the item's own slot pool
TIER = {"Easy": "dungeon", "True Pre-BiS": "prebis"}
by_name = collections.defaultdict(list)
for _i, _it in db.items():
    by_name[_it.get("name")].append(_it)


def slot_name(e, eid, fallback):
    if not eid:
        return fallback
    for it in by_name.get(e.get("item"), []):
        pool, held = GT.slot_enchants(e["class"], it, e["slot"], TIER[e["list"]], _z)
        hit = next((x["name"] for x in list(pool) + list(held) if x["effectId"] == eid), None)
        if hit:
            return hit
    return fallback


renamed = 0
for e in ench:
    for fld, idf in (("to", "to_id"), ("own", "own_id")):
        if e.get(idf):
            n = slot_name(e, e[idf], e.get(fld))
            renamed += n != e.get(fld)
            e[fld] = n
print("enchant names given by slot:", renamed)
out = {"rows": rows, "enchant_changes": ench, "consumables_again_at_stage_e": again,
       "counts": {"lists": len(rows), "kept": sum(1 for r in rows if r["new"]["result"] == "the pushed set is kept"),
                  "replaced": sum(1 for r in rows if r["new"]["result"] == "the new main replaces the pushed set"),
                  "refused": sum(1 for r in rows if "refused" in r["new"]["result"]),
                  "same": sum(1 for r in rows if r["new"]["result"] == "the new main is the pushed set"),
                  "restamped": sum(1 for r in rows if r["new"]["result"].startswith("re-stamped")),
                  "enchant_changes": len([e for e in ench if "to" in e]), "stood": sum(1 for e in ench if e.get("stands")),
                  "from_none": sum(1 for e in ench if e.get("kind") == "from none")}}
(H / "confirm-report-1212.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
pc = lambda g: "/".join(f"{x:+.2%}" for x in g) if g else "-"  # noqa: E731
md = ["# The confirm run: per list, old and new (2026-12-12)", "", "| Class | Spec | List | Old (stage A) | New | Result | New main's items not in the pushed set |",
      "|---|---|---|---|---|---|---|"]
it = lambda r: ", ".join((r["new"].get("items") or {}).get("in") or []) or "-"  # noqa: E731
for r in rows:
    o = r["old"]
    md.append(f"| {r['class']} | {r['spec']} | {r['list']} | " + (f"{pc(o['gains'])} vs {o['against']}" if o else "-")
              + f" | {pc(r['new'].get('gains'))} | {r['new']['result']}" + (" (hold after make!)" if r["hold_after_make"] else "") + f" | {it(r)} |")
md += ["", "## Enchant changes raced by the confirm step", "", "| Class | Spec | List | Slot | Item | Own | To | Seed 1 | Seed 2 | Mean | Kind | Stands |",
       "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for e in ench:
    md.append(f"| {e['class']} | {e['spec']} | {e['list']} | {e['slot']} | {e['item']} | {e.get('own') or 'none'} | "
              + (f"{e.get('to') or 'none'} | {e['gain_seed1']:+.3%} | {e['gain_seed2']:+.3%} | {e['mean']:+.3%} | {e['kind']} | {e['stands']} |"
                 if "to" in e else f"- | - | - | - | {e.get('why')} | - |"))
md += ["", "Consumables to measure again at stage E (their set differs from the pushed one): "
       + (", ".join(f"{x['record']} ({x['set']})" for x in again) or "none"), "", "Counts: " + json.dumps(out["counts"])]
# (the Delegator, 07:15) the hand-written explanations the Delegator asked for, from confirm-notes-1212.json
nf = H / "confirm-notes-1212.json"
if nf.exists():
    md += ["", "## Explanations"]
    for n in json.load(open(nf, encoding="utf-8")):
        md += ["", f"**{n['title']}** " + n["text"]]
(H / "confirm-report-1212.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(json.dumps(out["counts"]))
