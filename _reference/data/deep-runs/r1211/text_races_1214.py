"""Stage E-lite page texts (2026-12-14, the Delegator's read of the page-texts plan): the numbers two kinds of page line print, measured
again on the current pin (9774cb963) in the page setting (page_setting.page_config: full raid, the pick's entry, rotation and options),
10,000 fights on seeds 1 and 2, the same fights for every build of one call:
- waist: every Easy Pre-BiS list (a damage pick's) whose waist is a PvP reward; the shown set against the set with each of up to three
  non-PvP waists (gear_tables.ranked_alts: the Alliance's, admitted by the Easy rules now; no PvP reward) in its place;
- costs: every auction weapon line of deep-runs/auction-race-1201.json whose item the list's set still holds; the shown set against the
  set with the slots' earlier items (the record's shown_key: items and enchants), each `against` item checked against the list's rules.
Writes deep-runs/r1211/text-races-1214.json (resumable by key; --fresh redoes). `less` is the fraction below the shown set, the mean of
the two seeds' ratios."""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402
import page_tiers as PT  # noqa: E402
import paths  # noqa: E402
import spec_modes as SM  # noqa: E402
import gear_tables as GT  # noqa: E402

OUT = HERE / "text-races-1214.json"
ITER = 10000


def pick(key):
    return json.load(open(DATA / "raidsim" / "page-tiers.json", encoding="utf-8"))["rows"][key]


def race(repo, cls, spec, tier, variants, tag):
    """{label: [seed1, seed2]} for the shown set ("shown") and each variant {label: items}."""
    pk = pick(f"{cls}|{spec}")
    entry = R.SPECS[cls][pk["entry"]]
    f = PS.entry_set_file(cls, pk["entry"], spec, tier)
    items = json.load(open(f, encoding="utf-8"))["items"]
    b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[pk["build"]]
    tal = R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))
    sets = {"shown": items, **variants}
    out = {k: [] for k in sets}
    for s in (1, 2):
        tt = PS.target_type(cls, {pk["build"]: items})
        cfg = PS.page_config(cls, pk["entry"], entry, repo, ITER, tt, None)
        cfg.update(seed=R.sim_seed(s), builds=[{"label": k, "talents": tal, "gear_json": {"items": v}, **R.scroll_build(entry, repo, v)}
                                               for k, v in sets.items()])
        res = PT.bench(repo, cfg, f"txt-{tag}-{s}")
        for k in sets:
            out[k].append(res[k]["dps"])
    return {"build": pk["build"], "entry": pk["entry"], "set": str(f.relative_to(ROOT)).replace("\\", "/"), "dps": out,
            "less": {k: round(1 - sum(out[k][i] / out["shown"][i] for i in (0, 1)) / 2, 5) for k in sets if k != "shown"}}


def waist_jobs():
    L = json.load(open(DATA / "raidsim" / "gear-links.json", encoding="utf-8"))["specs"]
    pvp = GT._pvp_ids()
    rows = json.load(open(DATA / "raidsim" / "page-tiers.json", encoding="utf-8"))["rows"]
    for key in sorted(L):
        if key not in rows or "(tank)" in key:
            continue
        d = (L[key].get("lists") or {}).get("dungeon")
        w = next((r for r in (d or {}).get("rows") or [] if r.get("index") == 7), None)
        if not w or w["id"] not in pvp:
            continue
        cls, spec = key.split("|")
        alts = GT.ranked_alts((cls, spec, "dungeon", frozenset(r["id"] for r in d["rows"]), None), w, exclude=pvp, n=3, side="alliance")
        yield key, cls, spec, w, [a for a in alts if a.get("id")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--only", choices=("waist", "costs"))
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    rec = {} if a.fresh or not OUT.exists() else json.load(open(OUT, encoding="utf-8"))

    def save():
        OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    if a.only in (None, "waist"):
        for key, cls, spec, w, alts in waist_jobs():
            k = f"waist|{key}"
            if k in rec:
                continue
            items = json.load(open(PS.entry_set_file(cls, pick(key)["entry"], spec, "dungeon"), encoding="utf-8"))["items"]
            var = {}
            for x in alts:
                v = [dict(i) if i else i for i in items]
                v[7] = {"id": x["id"]}
                var[f"{x['id']}"] = v
            r = race(repo, cls, spec, "dungeon", var, f"w-{cls}-{SM.slug(spec)}")
            r.update(kind="waist", shown={"id": w["id"], "name": w["name"]},
                     candidates=[{"id": x["id"], "name": x["name"], "screen_less": x.get("less"), "screen_evidence": x.get("evidence")}
                                 for x in alts])
            rec[k] = r
            best = min(r["less"].items(), key=lambda t: t[1]) if r["less"] else None
            print(k, "best", best, flush=True)
            save()
    if a.only in (None, "costs"):
        auc = json.load(open(HERE.parent / "auction-race-1201.json", encoding="utf-8"))
        for ak, v in sorted(auc.items()):
            if not (isinstance(v, dict) and v.get("adopted")):
                continue
            row = v["row"]
            cls, spec, tier = row["list"].split("|")
            k = f"costs|{row['list']}|{row['item']}"
            if k in rec:
                continue
            key = f"{cls}|{spec}"
            f = PS.entry_set_file(cls, pick(key)["entry"], spec, tier)
            items = json.load(open(f, encoding="utf-8"))["items"]
            slots = [sl for sl, x in v.get("placed") or []]
            if not any((items[sl] or {}).get("id") == row["item"] for sl in slots):
                rec[k] = {"kind": "costs", "dropped": f"{row['name']} is not in {f.name} now"}
                print(k, rec[k]["dropped"], flush=True)
                save()
                continue
            shown = v["shown_key"]
            var = [dict(i) if i else i for i in items]
            earlier = []
            for sl in slots:
                iid, en = shown[sl] if shown[sl] else (None, None)
                var[sl] = ({"id": iid, **({"enchant": en} if en else {})} if iid else {})
                if iid:
                    earlier.append({"slot": sl, "id": iid, "enchant": en, "name": (GT._items().get(iid) or {}).get("name"),
                                    "rules_out": GT.why_out(f"{tier}-alliance", iid)})
            r = race(repo, cls, spec, tier, {"earlier": var}, f"c-{cls}-{SM.slug(spec)}-{tier}")
            r.update(kind="costs", item={"id": row["item"], "name": row["name"]}, earlier=earlier,
                     shown_enchant=(items[slots[0]] or {}).get("enchant"))
            rec[k] = r
            print(k, "less", r["less"], flush=True)
            save()
    save()


if __name__ == "__main__":
    main()
