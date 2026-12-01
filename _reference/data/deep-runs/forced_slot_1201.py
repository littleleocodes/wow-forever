"""The forced one-slot pass of the boss rule (2026-12-01; the user's word that the summoned Abyssal lords are raids, the audit session's GO):
every damage list block (main, no-PvP, one faction, rank) whose set holds an item the rule took out of its list (Elemental Focus Band,
20682, out of True Pre-BiS) gets that slot re-picked among the legal candidates alone.

Per block and slot: candidates from the block's OWN pool (gear_tiers.pool_of with its no-PvP, side and rank switches) through the one-slot
pass's own candidate rules (slot_pass_1127.Cands: the top 20 by the set's weights, items with an effect, hit items under the cap; the
items worn elsewhere, the other ring among them, left out; unique keys honored; the enchant by gear_tiers.item_enchant), list_guard and
wear_check on every variant. Races in the page setting (page_setting.page_config: the block's hunter bag, the target type the set allows):
pre-screen 1,000 fights (seed 1), those within 1.0% of the best variant screened at 3,000, those within 0.149% of the best screen raced at
12,000 on seeds 1 and 2 (the same per-fight seeds for every row); the best by the sum of the two seeds is adopted against the others; when
the best two swap order between the seeds, seed 3 at 12,000 decides. The removed item is no candidate and no bar applies: the slot must
change. Written through the adopter path (the set file and its feedback line; the record block by make_lists.redescribe) and recorded as a
"forced by the pool rule of 2026-12-01" adoption with the removed item, the winner, the runner-up and every seed (deep-runs/m1125/
forced-slot-1201.json; the pages' "otherwise" and the improvement log read it). Resumable per block. --dry-run races and records only."""
import argparse
import datetime
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import slot_pass_1127 as SP  # noqa: E402
import page_setting as PS  # noqa: E402
import paths  # noqa: E402

M, GT, G, R, GL = SP.M, SP.GT, SP.G, SP.R, SP.GL
ROOT = HERE.parents[2]
OUT = HERE / "m1125" / "forced-slot-1201.json"
REMOVED = {20682: "Elemental Focus Band", 20685: "Wavefront Necklace"}
PRE, SCREEN, CONFIRM = 1000, 3000, 12000
PRE_WINDOW, LINE = -0.010, -0.00149
RULE = "forced by the pool rule of 2026-12-01 (a boss-class creature outside any instance is raid-class: True BiS only)"


class OwnPool(SP.Cands):
    """slot_pass_1127.Cands on the block's own pool (its no-PvP, side and rank switches)."""

    def __init__(self, c, cls, lk, w, hit_report):
        self.c, self.cls, self.tier, self.w = c, cls, lk.split("-")[0], w
        rest = lk.split("-")[1:]
        side = next((r.capitalize() for r in rest if r in ("alliance", "horde")), None)
        self.pool = GT.pool_of(self.tier, c.zones, c.repo, nopvp="nopvp" in rest, side=side, rank="rank" in rest)
        _, _, self.greedy = G.class_picker(c.repo, cls, c.db, self.pool)
        hit_idx = {v: k for k, v in G.STAT.items()}.get("StatHitRating")
        self.hit_idx = str(hit_idx) if hit_idx is not None else None
        used = (hit_report or {}).get("used") or []
        self.under_cap = any((u.get("value") or 0) < (u.get("cap") or 0) for u in used)


def own_variants(c, cn, cls, lk, shown, w, slot):
    """slot_pass_1127.variants for one slot, with list_guard under the block's OWN rules (its no-PvP, side and rank switches): the
    pass's variants() guards with the main list's rules, which refuse every variant of a rank block (its honor-rank weapon is no True
    Pre-BiS item: Smite's rank block stopped the first run, 2026-12-01, nothing written)."""
    import collections
    out, excl = {}, collections.Counter()
    tier, rest = lk.split("-")[0], lk.split("-")[1:]
    side = next((r.capitalize() for r in rest if r in ("alliance", "horde")), None)
    for it, rank, why in cn.items_for(shown, slot):
        v = [dict(x) for x in shown]
        v[slot] = {"id": it["id"], **GT.item_enchant(cls, c.db.get(shown[slot].get("id")), it, slot, shown[slot].get("enchant"), w, tier, c.zones)}
        if slot == 14 and it.get("handType") == 4:
            v[15] = {}
        bad = GT.list_guard(v, tier, c.db, c.zones, c.repo, nopvp="nopvp" in rest, side=side, cls=cls, rank="rank" in rest)             + GT.wear_check(cls, v, c.db)
        if bad:
            excl[bad[0][:80]] += 1
            continue
        out[f"{it['id']}@{slot}"] = (v, {"item": it["id"], "name": it.get("name"), "slot": slot, "rank": rank, "kind": why})
    return out, excl


class PageBench:
    """{label: dps} in the page setting, every row on the same per-fight seeds (one bench call per chunk, the shown set in each)."""

    def __init__(self, repo, cls, entry_name, entry, spec, lk, tal):
        self.repo, self.cls, self.entry_name, self.entry, self.tal = repo, cls, entry_name, entry, tal
        self.bag = PS.list_bag(cls, spec, lk.split("-")[0]) if cls == "hunter" else None

    def run(self, shown, sets, its, seed, tag):
        out, labs = {}, list(sets)
        for n in range(0, max(1, len(labs)), SP.CHUNK):
            part = {"shown": shown, **{x: sets[x] for x in labs[n:n + SP.CHUNK]}}
            tt = PS.target_type(self.cls, part)
            cfg = PS.page_config(self.cls, self.entry_name, self.entry, self.repo, its, tt, self.bag)
            cfg.update(seed=R.sim_seed(seed), builds=[{"label": x, "talents": self.tal, "gear_json": {"items": v}} for x, v in part.items()])
            p = self.repo / "bench" / f"{tag}-{n}.json"
            p.write_text(json.dumps(cfg), encoding="utf-8")
            exe = self.repo / ("foreverbench.exe" if (self.repo / "foreverbench.exe").exists() else "foreverbench")
            r = subprocess.run([str(exe), "--config", str(p), "--root", str(self.repo)], capture_output=True, text=True, encoding="utf-8",
                               errors="replace")
            if r.returncode:
                raise SystemExit(f"forced_slot: bench failed ({tag}): {r.stderr[-800:]}")
            R.check_bench_stderr(r, tag)
            rows = {x["label"]: x for x in (json.loads(ln) for ln in r.stdout.splitlines() if ln.startswith("{"))}
            for x in part:
                if not (x == "shown" and "shown" in out):
                    out[x] = (rows.get(x) or {}).get("dps") or 0.0
        return out


def _table_picks(classes):
    """{(class, spec): (build, entry)} from the pick table (deep-runs/m1125/pick-table-1201.json), which the pages render from: the page
    run's own reader goes through the render's guard, which refuses a page record whose set this pass has just changed."""
    t = json.load(open(HERE / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"]
    return {tuple(k.split("|")): (r["pick"]["build"], r["pick"]["entry"]) for k, r in t.items()
            if "(tank)" not in k and (r.get("pick") or {}).get("build") and (not classes or k.split("|")[0] in classes)}


M.page_picks = _table_picks


def blocks(only):
    """[(spec dict, list key, slot, removed id)] of every damage block holding a removed item."""
    out = []
    for s in M.specs([], []):
        if only and f"{s['cls']}|{s['spec']}" not in only:
            continue
        rec = json.load(open(s["record"], encoding="utf-8"))
        for lk, g in sorted((rec.get("gear") or {}).items()):
            if not (isinstance(g, dict) and g.get("rules") and g.get("gear")):
                continue
            its = json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"]
            if lk.split("-")[0] not in ("prebis", "dungeon"):   # True BiS keeps the lords' items (raid-class, live)
                continue
            for sl, x in enumerate(its[:17]):
                if x and x.get("id") in REMOVED:
                    out.append((s, lk, sl, x["id"]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", nargs="*", default=[])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    c = SP.Ctx()
    out = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
    todo = blocks(a.spec)
    print(f"{len(todo)} blocks", flush=True)
    for s, lk, slot, removed in todo:
        rk = f"{s['cls']}|{s['spec']}|{lk}|{slot}"
        if (out.get(rk) or {}).get("done"):
            continue
        rec = json.load(open(s["record"], encoding="utf-8"))
        g0 = rec["gear"][lk]
        p = ROOT / g0["gear"]
        shown = GT.norm17(M.set_items(p))
        if (shown[slot] or {}).get("id") != removed:
            continue
        w = g0.get("weights") or (rec["gear"].get(lk.split("-")[0]) or {}).get("weights") or {}
        cn = OwnPool(c, s["cls"], lk, w, g0.get("hit"))
        cand, excl = own_variants(c, cn, s["cls"], lk, shown, w, slot)
        cand = {x: v for x, v in cand.items() if cn.pool(c.db[v[1]["item"]]) and v[1]["item"] not in REMOVED}
        if not cand:
            out[rk] = {"removed": removed, "winner": None, "why": "no legal candidate", "excluded": dict(excl)}
            OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            sys.exit(f"STOP: {rk}: no legal candidate for slot {slot} ({dict(excl)})")
        entry = R.SPECS[s["cls"]][s["entry"]]
        bench = PageBench(c.repo, s["cls"], s["entry"], entry, s["spec"], lk, M.talents_of(s, c.repo))
        tag = f"forced-{s['cls']}-{lk}-{slot}".replace(" ", "")
        row = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "removed": removed, "removed_name": REMOVED[removed],
               "slot": slot, "candidates": len(cand), "excluded": dict(excl)}
        pre = bench.run(shown, {x: v for x, (v, _) in cand.items()}, PRE, 1, f"{tag}-pre")
        row["pre"] = {x: SP.gap(pre, x) for x in cand}
        best = max(row["pre"].values())
        keep = [x for x in cand if row["pre"][x] >= best + PRE_WINDOW]
        sc = bench.run(shown, {x: cand[x][0] for x in keep}, SCREEN, 1, f"{tag}-scr")
        row["screen"] = {x: SP.gap(sc, x) for x in keep}
        bs = max(row["screen"].values())
        go = [x for x in keep if row["screen"][x] >= bs + LINE] or [max(keep, key=lambda x: row["screen"][x])]
        if len(go) < 2:   # the runner-up is raced too, so the row's "otherwise" carries a raced gap
            rest = sorted((x for x in keep if x not in go), key=lambda x: -row["screen"][x])
            go += rest[:1]
        r1 = bench.run(shown, {x: cand[x][0] for x in go}, CONFIRM, 1, f"{tag}-s1")
        r2 = bench.run(shown, {x: cand[x][0] for x in go}, CONFIRM, 2, f"{tag}-s2")
        row["seed1"], row["seed2"] = {x: SP.gap(r1, x) for x in go}, {x: SP.gap(r2, x) for x in go}
        order = sorted(go, key=lambda x: -(row["seed1"][x] + row["seed2"][x]))
        if len(order) > 1 and (row["seed1"][order[0]] - row["seed1"][order[1]]) * (row["seed2"][order[0]] - row["seed2"][order[1]]) < 0:
            r3 = bench.run(shown, {x: cand[x][0] for x in order[:2]}, CONFIRM, 3, f"{tag}-s3")
            row["seed3"] = {x: SP.gap(r3, x) for x in order[:2]}
            order = sorted(order[:2], key=lambda x: -(row["seed1"][x] + row["seed2"][x] + row["seed3"][x])) + order[2:]
        win, run = order[0], (order[1] if len(order) > 1 else None)
        gains = [row["seed1"][win], row["seed2"][win]] + ([row["seed3"][win]] if win in row.get("seed3", {}) else [])
        row.update(winner=cand[win][1]["item"], winner_name=cand[win][1]["name"], winner_gains_vs_shown=gains,
                   runner_up=cand[run][1]["item"] if run else None, runner_up_name=cand[run][1]["name"] if run else None,
                   runner_up_less=(round(((row["seed1"][win] - row["seed1"][run]) + (row["seed2"][win] - row["seed2"][run])) / 2, 5)
                                   if run else None),
                   dps_shown=[r1.get("shown"), r2.get("shown")], rule=RULE)
        how = (f"{RULE}: {REMOVED[removed]} out of slot {slot}; {row['winner_name']} the best legal candidate on "
               + ("three seeds" if len(gains) == 3 else "both seeds") + f" ({CONFIRM} fights, the page setting)"
               + (f", ahead of {row['runner_up_name']} by {row['runner_up_less']:.2%}" if run else ""))
        row["how"] = how
        print(f"{rk}: {REMOVED[removed]} -> {row['winner_name']} ({' / '.join(f'{x:+.2%}' for x in gains)} vs the removed item)"
              + (f"; runner-up {row['runner_up_name']} {row['runner_up_less']:.2%} behind it" if run else ""), flush=True)
        if not a.dry_run:
            new = GT.norm17(cand[win][0])
            d = json.load(open(p, encoding="utf-8"))
            d["items"], d["feedback"] = new, how
            p.write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
            ne = M.redescribe(s, g0, new, lk, c.db, c.zones, c.repo, how, {"fights": CONFIRM, "gains": gains})
            ne["forced"] = dict(row, date=datetime.date.today().isoformat())
            for k_ in ("maker_fp", "rules"):
                if g0.get(k_) is not None:
                    ne[k_] = g0[k_]
            M.update_record(s, lambda q, ne=ne, lk=lk: q["gear"].__setitem__(lk, ne))
        row["done"] = datetime.datetime.now().isoformat(timespec="seconds")
        out[rk] = row
        OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"=== {datetime.datetime.now():%Y-%m-%d_%H:%M} all done", flush=True)


if __name__ == "__main__":
    main()
