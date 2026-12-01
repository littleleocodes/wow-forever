"""MythicSim and Zockify against our True Pre-BiS lists (2026-12-01; the audit session's plan, steps 2 and 3; read-only, nothing written but
the record m1125/outside-compare-1201.json).

Per outside list matched to a page of ours (raidsim/outside_sites.py's playstyle table), per slot: their pick (MythicSim: each slot's first
item; Zockify: each slot's first item, the first two for Finger and Trinket) against our True Pre-BiS list as the page shows it (gear-links
rows; a faction list against our list for that faction when we show one, else our main list):
  same            - our list holds it in that slot (rings and trinkets order-blind; an unresolved Zockify name: the same name);
  raced, lost     - a recorded race or screen of that item in that slot of that list (slot-pass-1127, forced-slot-1201, outside-swaps-1127,
                    alt-race-1201), its best evidence: the 12,000-fight seeds, else the 3,000-fight screen, else the pre-screen; with the date
                    of the set it was measured against;
  never raced     - the swap's set passes the list's own rules (gear_tiers.list_guard with the list's side and the pool's eligibility after
                    the boss rule) and no record holds it;
  kept out        - the swap's set fails the list's rules: the rule (raid-class, honor rank, a reputation not reachable, an event ...);
  unknown         - the simulator's database lacks the item;
  unresolved      - a Zockify name with several ids or none.
Also: every item of either site's lists (picks and alternatives) the database or item-sources.json lacks (step 2), and the race list
(step 4: every never-raced pick on a damage page, and every raced one within 0.2%)."""
import collections
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import slot_pass_versions_1201 as V  # noqa: E402  (own_bad: list_guard with the block's switches + the pool's eligibility)
import outside_swaps_1127 as OS  # noqa: E402

M, GT = V.M, V.GT
OUT = HERE / "m1125" / "outside-compare-1201.json"
NEAR = -0.002
LEVEL = {"race": 3, "screen": 2, "pre": 1}


def evidence():
    """{(page key, list key, item, slot): {"level", "gap", "gaps", "source", "date"}}: the best recorded measurement of an item in a slot."""
    ev = {}

    def put(pk, lk, iid, slot, level, gap, src, date, gaps=None):
        k = (pk, lk, int(iid), int(slot))
        old = ev.get(k)
        if old is None or LEVEL[level] > LEVEL[old["level"]] or (LEVEL[level] == LEVEL[old["level"]] and gap > old["gap"]):
            ev[k] = {"level": level, "gap": round(gap, 5), "source": src, "date": date, **({"gaps": gaps} if gaps else {})}
    sp = json.load(open(HERE / "slot-pass-1127.json", encoding="utf-8"))
    for k, v in sp.items():
        if k.count("|") != 2 or not isinstance(v, dict):
            continue
        cls, spec, lk = k.split("|")
        d = (v.get("at") or "")[:10]
        for r in v.get("rounds") or []:
            for lvl, f in (("pre", "pre"), ("screen", "screen")):
                for x, g in (r.get(f) or {}).items():
                    if "@" not in x or g is None:
                        continue
                    i, s = x.split("@")
                    put(f"{cls}|{spec}", lk, i, s, lvl, g, "slot pass 2026-11-27", d)
            s1, s2 = r.get("seed1") or {}, r.get("seed2") or {}
            for x in {y for y in set(s1) & set(s2) if "@" in y}:
                i, s = x.split("@")
                put(f"{cls}|{spec}", lk, i, s, "race", min(s1[x], s2[x]), "slot pass 2026-11-27", d, [s1[x], s2[x]])
            for x in {y for y in set(s1) - set(s2) if "@" in y}:
                i, s = x.split("@")
                put(f"{cls}|{spec}", lk, i, s, "screen", s1[x], "slot pass 2026-11-27 (seed 1 only)", d)
    fs = json.load(open(HERE / "m1125" / "forced-slot-1201.json", encoding="utf-8"))
    for k, v in fs.items():
        if k.count("|") != 3 or not isinstance(v, dict):
            continue
        cls, spec, lk, slot = k.split("|")
        for lvl, f in (("pre", "pre"), ("screen", "screen")):
            for x, g in (v.get(f) or {}).items():
                if "@" not in x or g is None or isinstance(g, (list, dict)):
                    continue
                i, s = x.split("@")
                put(f"{cls}|{spec}", lk, i, s, lvl, g, "forced one-slot pass 2026-12-01", "2026-12-01")
        if v.get("runner_up") and v.get("runner_up_less") is not None:
            put(f"{cls}|{spec}", lk, v["runner_up"], slot, "race", v["runner_up_less"], "forced one-slot pass 2026-12-01", "2026-12-01")
    os_ = json.load(open(HERE / "outside-swaps-1127.json", encoding="utf-8"))
    for k, v in os_.items():
        if k.count("|") != 2 or not isinstance(v, dict):
            continue
        cls, spec, lk = k.split("|")
        d = (v.get("at") or "")[:10]
        for x, rows in (v.get("screen") or {}).items():
            if "@" in x:
                i, s = x.split("@")
                put(f"{cls}|{spec}", lk, i, s, "screen", max(r["gap"] for r in rows), "outside swaps 2026-11-27", d)
        for r in v.get("races") or []:
            if "@" in r["swap"]:
                i, s = r["swap"].split("@")
                put(f"{cls}|{spec}", lk, i, s, "race", min(r["gain"]), "outside swaps 2026-11-27", d, r["gain"])
    ar = json.load(open(HERE / "m1125" / "alt-race-1201.json", encoding="utf-8"))
    for k, v in ar.items():
        p = k.split("|")
        if len(p) == 4 and isinstance(v, dict) and v.get("alt") and v.get("gains"):
            put(f"{p[0]}|{p[1]}", p[2], v["alt"], v["slot"], "race", min(v["gains"]), "alternative race 2026-12-01", "2026-12-01", v["gains"])
    return ev


def our_rows(links, page_key, faction):
    L = (links.get(page_key) or {}).get("lists") or {}
    lk = "prebis"
    if faction in ("Alliance", "Horde") and f"prebis-{faction.lower()}" in L:
        lk = f"prebis-{faction.lower()}"
    rows = (L.get(lk) or {}).get("rows") or []
    items = [{} for _ in range(17)]
    for r in rows:
        items[r["index"]] = {"id": r["id"], **({"enchant": r["enchant"]["effect"]} if (r.get("enchant") or {}).get("effect") else {})}
    return lk, GT.norm17(items), {r["index"]: r.get("name") for r in rows}


def main():
    c = V.SP.Ctx()
    db, zones, repo = c.db, c.zones, c.repo
    links = json.load(open(DATA / "raidsim" / "gear-links.json", encoding="utf-8"))["specs"]
    srcs = json.load(open(DATA / "raidsim" / "item-sources.json", encoding="utf-8"))["items"]
    rec = json.load(open(DATA / "raidsim" / "outside-lists.json", encoding="utf-8"))
    new = [x for x in rec["lists"] if x["site"] in ("mythicsim", "zockify")]
    import outside_lists as OL
    by_name = {f"{x['site']} {x['page']} {x.get('variant') or ''}".strip(): x["set"] for x in new}
    ev = evidence()
    damage = {f"{s['cls']}|{s['spec']}": s for s in M.specs([], [])}
    weights = {}
    out = {"date": datetime.date.today().isoformat(), "lists": [], "unknown_items": [], "race": [], "no_counterpart": []}
    # step 2: every item of either site the database or item-sources.json lacks
    seen = {}
    for x in new:
        sl = x.get("slots_raw") or {}
        for lab, ids in sl.items():
            for i in ids:
                if isinstance(i, int):
                    if i not in db or str(i) not in srcs:
                        seen.setdefault(i, {"item": i, "name": None, "in_database": i in db, "in_item_sources": str(i) in srcs,
                                            "where": []})["where"].append(f"{x['site']} {x['page']} {lab}")
        if x["site"] == "zockify":
            for idx, y in enumerate(x["set"]):
                if y.get("id") and str(y["id"]) not in srcs:
                    seen.setdefault(y["id"], {"item": y["id"], "name": (db.get(y["id"]) or {}).get("name"), "in_database": True,
                                              "in_item_sources": False, "where": []})["where"].append(f"zockify {x['page']} slot {idx}")
    raw_names = {}
    for x in new:
        if x["site"] == "mythicsim":
            f = OL.RAW / "2026-12-01" / "mythicsim" / "bis-pages.json"
            if not raw_names:
                for _, lines in json.load(open(f, encoding="utf-8"))["pages"].items():
                    for ln in lines:
                        if ln.startswith("I "):
                            p = ln[2:].split(" ", 1)
                            raw_names[int(p[0])] = p[1] if len(p) > 1 else ""
    for v in seen.values():
        v["name"] = v["name"] or raw_names.get(v["item"]) or (db.get(v["item"]) or {}).get("name")
        v["where"] = sorted(set(v["where"]))
    out["unknown_items"] = sorted(seen.values(), key=lambda v: (v["in_database"], v["item"]))
    out["unresolved_names"] = rec.get("unresolved", {}).get("zockify") or []
    # step 3: coverage
    for x in new:
        label = f"{x['site']} {x['page']} {x.get('variant') or ''}".strip()
        if not x.get("for"):
            out["no_counterpart"].append({"list": label, "why": x.get("no_counterpart")})
            continue
        for cls, spec in [tuple(x["for"])] + [tuple(p) for p in x.get("also_for") or []]:
            page_key = f"{cls}|{spec}"
            role = spec.split("|")[1] if "|" in spec else None
            lk, ours, names = our_rows(links, page_key, x.get("faction") if x["site"] == "zockify" else None)
            spec0 = spec.split("|")[0]
            dk = f"{cls}|{spec0}"
            if dk in damage and dk not in weights:
                rr = json.load(open(damage[dk]["record"], encoding="utf-8"))
                weights[dk] = ((rr.get("gear") or {}).get("prebis") or {}).get("weights") or {}
            w = weights.get(dk, {})
            rows = []
            pairs = {10: (10, 11), 11: (10, 11), 12: (12, 13), 13: (12, 13)}
            for i, t in enumerate(x["set"]):
                if not t:
                    continue
                grp = pairs.get(i, (i,))
                have = {ours[j].get("id") for j in grp}
                row = {"slot": i, "ours": [ours[j].get("id") for j in grp]}
                if t.get("name") and not t.get("id"):
                    same = t["name"] in {names.get(j) for j in grp}
                    row.update(item=None, name=t["name"], how="same (by name)" if same else "unresolved name")
                    rows.append(row)
                    continue
                iid = t["id"]
                it = db.get(iid)
                row.update(item=iid, name=(it or {}).get("name") or raw_names.get(iid))
                if iid in have:
                    row["how"] = "same"
                elif it is None:
                    row["how"] = "unknown: not in the simulator's database"
                else:
                    sw = {"item": iid, "slot": grp[0], "lists": [label]}
                    vs = OS.variants(ours, sw, by_name, db, zones, cls, w, "prebis")
                    legal = []
                    bad_all = []
                    for lab, v in vs:
                        bad = V.own_bad(c, v, cls, lk)
                        (bad_all.append(bad) if bad else legal.append(lab))
                    e = [ev.get((dk, lk, iid, s)) or ev.get((dk, "prebis", iid, s)) for s in grp]
                    e = max((y for y in e if y), key=lambda y: (LEVEL[y["level"]], y["gap"]), default=None)
                    if not vs:
                        row["how"] = "kept out: a one-hander with no off hand from the list beside our two-hander"
                    elif not legal:
                        row["how"] = "kept out"
                        row["rule"] = "; ".join(sorted({b_[0] for b_ in bad_all}))[:300]
                        row["rule_kinds"] = OL.rule_text(it, c.ctx if hasattr(c, "ctx") else GT.rules_ctx(zones, repo), __import__("gear_lists"))[:300]
                    elif e:
                        row.update(how="raced, lost", evidence=e, variants=legal)
                    else:
                        row.update(how="never raced", variants=legal)
                    if row["how"] in ("never raced",) or (row["how"] == "raced, lost" and e["gap"] >= NEAR):
                        if role is None and dk in damage:
                            out["race"].append({"page": dk, "list_key": lk, "slot": i, "item": iid, "name": row["name"],
                                                "variants": legal, "from": [label], "why": row["how"],
                                                **({"evidence": e} if e else {})})
                        row["race"] = role is None and dk in damage
                rows.append(row)
            n = len(rows)
            cnt = collections.Counter(r["how"].split(":")[0] for r in rows)
            out["lists"].append({"list": label, "page": page_key, "our_list": lk, "faction": x.get("faction"), "playstyle": x.get("playstyle"),
                                 "slots": n, "counts": dict(cnt), "agree": round((cnt["same"] + cnt["same (by name)"]) / n, 3) if n else None,
                                 "rows": rows})
    # one race row per (page, list key, item, slot group)
    merged = {}
    for r in out["race"]:
        g = 10 if r["slot"] in (10, 11) else 12 if r["slot"] in (12, 13) else r["slot"]
        k = (r["page"], r["list_key"], r["item"], g)
        if k in merged:
            merged[k]["from"] = sorted(set(merged[k]["from"]) | set(r["from"]))
        else:
            merged[k] = r
    out["race"] = sorted(merged.values(), key=lambda r: (r["page"], r["list_key"], r["slot"]))
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for L in out["lists"]:
        print(f"{L['list'][:44]:44s} -> {L['page']:38s} {L['our_list']:14s} agree {L['agree']:.0%}  {L['counts']}")
    print(f"no counterpart: {len(out['no_counterpart'])}; unknown items {len(out['unknown_items'])} "
          f"(not in database {sum(1 for v in out['unknown_items'] if not v['in_database'])}); unresolved names "
          f"{len({u['name'] for u in out['unresolved_names']})}; race list {len(out['race'])} swaps on "
          f"{len({(r['page'], r['list_key']) for r in out['race']})} lists, variants {sum(len(r['variants']) for r in out['race'])}")


if __name__ == "__main__":
    main()
