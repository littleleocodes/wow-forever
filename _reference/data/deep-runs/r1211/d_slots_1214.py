"""Stage D's one-slot pass (2026-12-14, the Delegator's approval of stage-d-design-1214.md, with its decisions): the 2nd and 3rd choices of
every list block a page or GearCheck shows, raced against the set as shown. Record only: no set file, list record, page record or tier
record is written; a candidate ahead of the shown item is held for the Delegator (stop 2), never adopted.

Blocks (d_blocks.blocks over gear_tables' spec keys, 179 on 2026-12-14): the 31 damage picks' Easy Pre-BiS, True Pre-BiS, True BiS and the
two no-PvP versions; the three tanks' and five healers' three lists. Alliance only (the lists are).

Damage and tanks, in the page setting (page_setting.page_config: full raid, the entry's raid rotation, options and written consumables, the
target type the set allows, a hunter's list bag), the pick table's build (deep-runs/m1125/pick-table-1201.json, frozen at the snapshot):
  candidates  slot_pass_1127's rules on the block's own pool (forced_slot_1201.OwnPool: no-PvP and rank switches, Alliance): per slot the
              top 20 by the set's weights, up to 5 more with an item effect, up to 3 more with hit when under the cap; the set's other
              items left out, unique keys kept, the slot's enchant by gear_tiers.item_enchant; list_guard and wear_check on each;
  pre-screen  every candidate, 1,000 fights, seed 1;
  screen      per slot those within 1.0% of the slot's best pre-screen, and at least its best 6, at 3,000 fights, seed 1;
  confirm     per slot the best 4 of the screen at 12,000 fights on seeds 1 and 2 (every row of a seed on the same fights); seed 3 for a
              slot's best two when their order differs between seeds 1 and 2;
  ranked      the four by their mean gain over the seeds they ran (the 2nd and 3rd choices are the first two the list's rules admit);
  stop 2      a candidate 0.2% or more ahead of the shown item on both seeds: listed under "ahead" with its items and seeds, and in
              deep-runs/d1214/stop2.json, for the Delegator; the run goes on (nothing is adopted);
  control     the first three blocks of each kind screen their pre-screen drops at 3,000 too: a drop at or above a slot's 4th confirmed
              candidate's screen stops the pass (widen the window).
Tanks score tank value (run.tank_value against tank-gear.json's reference). Healers use the healer pass's own method
(slot_pass_heal_1127.py): the top 20 per slot by the set's healer-lab weights, capacity screened on 200 seeds paired with the shown set,
the best 4 per slot verified on heal_gear's 1,000 verify seeds (ratio, bootstrap SE, halves); stop 2 when a candidate is over the
healer bar (ratio above 1 + 2 SE, ahead on both halves); control: the 5th and 6th verified too in the first three blocks, a stop when one leads the slot's 4th by more than two combined SE.

Record deep-runs/d1214/slots-d.json {"blocks": {key: {block, set_sha, pin, build, ..., slots: {index: {shown, ranked: [...]}}, done}}},
resumable per block. gear_tables.ranked_alts reads a block only while d_blocks.current() finds its set unchanged.

    python -u d_slots_1214.py --snapshot                 # at launch: d_blocks.SNAPSHOT (every block's first choices and set sha)
    python -u d_slots_1214.py [--part dps,tank,heal] [--only KEY ...] [--jobs 6]
    python -u d_slots_1214.py --close                    # after D's push: the first-choice guard ends
"""
import argparse
import collections
import datetime
import json
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DR = HERE.parent
DATA = DR.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(DR)]
import forced_slot_1201 as F  # noqa: E402  (its import puts the pick-table reader on make_lists.page_picks)
import d_blocks as DB  # noqa: E402

SP, M, GT, G, R, GL, PS = F.SP, F.M, F.GT, F.G, F.R, F.GL, F.PS
PRE, SCREEN, CONFIRM = (50, 100, 200) if DB.SMOKE else (1000, 3000, 12000)   # smoke: tiny budgets into WOW_FOREVER_D_DIR
WINDOW, MIN_SCREEN, TOP, AHEAD, CONTROLS = 0.010, 6, 4, 0.002, 3
TANK_WINDOW = 0.020   # the tanks' pre-screen window once their control fires on noise (the Delegator's pre-approved fallback)
SIDE = "Alliance"
STOP2 = DB.RECORD.parent / "stop2.json"
PICK_TABLE = DR / "m1125" / "pick-table-1201.json"


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def log(msg):
    print(f"{datetime.datetime.now():%Y-%m-%d %H:%M} {msg}", flush=True)


def save(rec):
    DB.RECORD.parent.mkdir(parents=True, exist_ok=True)
    tmp = DB.RECORD.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, DB.RECORD)


def spec_keys():
    sys.path.insert(0, str(DATA))
    import gear_tables as GTB
    return list(GTB.data()["specs"]), GTB


def picks():
    """{(class, spec, tank): (build, entry)} from the pick table."""
    t = json.load(open(PICK_TABLE, encoding="utf-8"))["table"]
    out = {}
    for k, r in t.items():
        pk = r.get("pick") or {}
        if pk.get("build"):
            tank = "(tank)" in k
            cls, spec = k.replace(" (tank)", "").split("|")
            out[(cls, spec, tank)] = (pk["build"], pk["entry"])
    return out


def file_sha(p):
    return PS.file_sha(p) if p.exists() else None


# ---------------------------------------------------------------- snapshot (the first-choice guard)

def snapshot(a):
    keys, GTB = spec_keys()
    bl = DB.blocks(keys)
    sp = GTB.data()["specs"]
    out = {"made": now(), "closed": False, "pick_table": file_sha(PICK_TABLE), "blocks": {}}
    bad = []
    for b in bl:
        sk = "|".join([b["cls"], b["spec"]] + ([b["role"]] if b["role"] else []))
        rows = sp[sk]["lists"][b["lk"]]["rows"]
        its = DB.set_items(b)
        first = {str(r["index"]): r["id"] for r in rows}
        mis = [i for i, v in first.items() if (its[int(i)] or {}).get("id") != v]
        if mis:
            bad.append(f"{b['key']}: the page rows differ from the set file in slots {mis}")
        out["blocks"][b["key"]] = {"set": b["set"], "bag": b["bag"], "set_sha": DB.block_sha(b), "first": first}
    if bad:
        raise SystemExit("snapshot refused (gear links stale against the set files):\n  " + "\n  ".join(bad))
    DB.SNAPSHOT.parent.mkdir(parents=True, exist_ok=True)
    DB.SNAPSHOT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    log(f"snapshot: {len(out['blocks'])} blocks -> {DB.SNAPSHOT.as_posix()}")


def close(a):
    s = json.load(open(DB.SNAPSHOT, encoding="utf-8"))
    s["closed"], s["closed_at"] = True, now()
    DB.SNAPSHOT.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    log("snapshot closed: the first-choice guard ends")


# ---------------------------------------------------------------- damage and tanks

class Bench:
    """{label: score} in the page setting, every row of a call on the same per-fight seeds (forced_slot_1201.PageBench, any score)."""

    def __init__(self, repo, cls, ename, entry, tal, bag, score):
        self.repo, self.cls, self.ename, self.entry, self.tal, self.bag, self.score = repo, cls, ename, entry, tal, bag, score

    def run(self, shown, sets, its, seed, tag):
        out, labs = {}, list(sets)
        for n in range(0, max(1, len(labs)), SP.CHUNK):
            part = {"shown": shown, **{x: sets[x] for x in labs[n:n + SP.CHUNK]}}
            tt = PS.target_type(self.cls, part)
            cfg = PS.page_config(self.cls, self.ename, self.entry, self.repo, its, tt, self.bag)
            cfg.update(seed=R.sim_seed(seed), builds=[{"label": x, "talents": self.tal, "gear_json": {"items": v}} for x, v in part.items()])
            p = self.repo / "bench" / f"{tag}-{n}.json"
            p.write_text(json.dumps(cfg), encoding="utf-8")
            exe = self.repo / ("foreverbench.exe" if (self.repo / "foreverbench.exe").exists() else "foreverbench")
            r = subprocess.run([str(exe), "--config", str(p), "--root", str(self.repo)], capture_output=True, text=True, encoding="utf-8",
                               errors="replace")
            if r.returncode:
                raise SystemExit(f"d_slots: bench failed ({tag}): {r.stderr[-800:]}")
            R.check_bench_stderr(r, tag)
            rows = {x["label"]: x for x in (json.loads(ln) for ln in r.stdout.splitlines() if ln.startswith("{"))}
            for x in part:
                if not (x == "shown" and "shown" in out):
                    out[x] = self.score(rows.get(x) or {}) or 0.0
        return out


def variants(c, cls, lk, shown, w, hit):
    """{label: (items, meta)} of every candidate of every filled slot, on the block's own pool, Alliance."""
    tier, rest = lk.split("-")[0], lk.split("-")[1:]
    cn = F.OwnPool(c, cls, lk, w, hit)
    cn.pool = GT.pool_of(tier, c.zones, c.repo, nopvp="nopvp" in rest, side=SIDE, rank="rank" in rest)
    _, _, cn.greedy = G.class_picker(c.repo, cls, c.db, cn.pool)
    out, excl = {}, collections.Counter()
    for s in range(17):
        if not (shown[s] or {}).get("id"):
            continue
        for it, rank, why in cn.items_for(shown, s):
            if not cn.pool(it):
                continue
            v = [dict(x) for x in shown]
            v[s] = {"id": it["id"], **GT.item_enchant(cls, c.db.get(shown[s].get("id")), it, s, shown[s].get("enchant"), w, tier, c.zones)}
            if s == 14 and it.get("handType") == 4:
                v[15] = {}
            bad = GT.list_guard(v, tier, c.db, c.zones, c.repo, nopvp="nopvp" in rest, side=SIDE, cls=cls, rank="rank" in rest) \
                + GT.wear_check(cls, v, c.db)
            if bad:
                excl[bad[0][:80]] += 1
                continue
            out[f"{it['id']}@{s}"] = (v, {"item": it["id"], "name": it.get("name"), "slot": s, "rank": rank, "kind": why,
                                          "unread": it["id"] not in c.read})
    return out, excl


def by_slot(labels, cand):
    d = collections.defaultdict(list)
    for x in labels:
        d[cand[x][1]["slot"]].append(x)
    return d


def race_block(c, b, bench, w, hit, first_ctl, stop2, window=WINDOW):
    cls, lk = b["cls"], b["lk"]
    shown = GT.norm17(DB.set_items(b))
    cand, excl = variants(c, cls, lk, shown, w, hit)
    tag = f"d-{b['key']}".replace("|", "-").replace(" ", "").replace("/", "")
    t0 = datetime.datetime.now()
    row = {"block": b, "set_sha": DB.block_sha(b), "at": now(), "candidates": len(cand), "excluded": dict(excl), "window": window,
           "fights": {"pre": PRE, "screen": SCREEN, "confirm": CONFIRM}, "slots": {}, "ahead": []}
    log(f"== {b['key']}: {len(cand)} candidates ({sum(excl.values())} refused by the rules)")
    pre = bench.run(shown, {x: v for x, (v, _) in cand.items()}, PRE, 1, f"{tag}-pre")
    g_pre = {x: SP.gap(pre, x) for x in cand}
    slots = by_slot(cand, cand)
    keep, drop = [], []
    for s, xs in slots.items():
        xs = sorted(xs, key=lambda x: -g_pre[x])
        best = g_pre[xs[0]]
        k = [x for n, x in enumerate(xs) if n < MIN_SCREEN or g_pre[x] >= best - window]
        keep += k
        drop += [x for x in xs if x not in k]
    sc = bench.run(shown, {x: cand[x][0] for x in keep}, SCREEN, 1, f"{tag}-scr") if keep else {"shown": 1.0}
    g_scr = {x: SP.gap(sc, x) for x in keep}
    go = []
    for s, xs in by_slot(keep, cand).items():
        go += sorted(xs, key=lambda x: -g_scr[x])[:TOP]
    r1 = bench.run(shown, {x: cand[x][0] for x in go}, CONFIRM, 1, f"{tag}-s1") if go else {"shown": 1.0}
    r2 = bench.run(shown, {x: cand[x][0] for x in go}, CONFIRM, 2, f"{tag}-s2") if go else {"shown": 1.0}
    g1, g2 = {x: SP.gap(r1, x) for x in go}, {x: SP.gap(r2, x) for x in go}
    swap = []
    for s, xs in by_slot(go, cand).items():
        o = sorted(xs, key=lambda x: -(g1[x] + g2[x]))
        if len(o) > 1 and (g1[o[0]] - g1[o[1]]) * (g2[o[0]] - g2[o[1]]) < 0:
            swap += o[:2]
    g3 = {}
    if swap:
        r3 = bench.run(shown, {x: cand[x][0] for x in swap}, CONFIRM, 3, f"{tag}-s3")
        g3 = {x: SP.gap(r3, x) for x in swap}
    row["dps_shown"] = {"seed1": r1.get("shown"), "seed2": r2.get("shown"), **({"seed3": r3.get("shown")} if swap else {})}
    for s in sorted(slots):
        xs = slots[s]
        conf = [x for x in go if cand[x][1]["slot"] == s]
        ranked = []
        for x in conf:
            gains = [g1[x], g2[x]] + ([g3[x]] if x in g3 else [])
            m = cand[x][1]
            ranked.append({"label": x, "item": m["item"], "name": m["name"], "gains": gains, "mean": round(sum(gains) / len(gains), 5),
                           "less": round(-sum(gains) / len(gains), 5), "evidence": "three seeds" if len(gains) == 3 else "both seeds",
                           "kind": m["kind"], "rank_by_weights": m["rank"], "unread": m["unread"],
                           "held": bool(g1[x] >= AHEAD and g2[x] >= AHEAD)})
            if g1[x] >= AHEAD and g2[x] >= AHEAD:
                ah = {"block": b["key"], "slot": s, "shown": shown[s].get("id"), "shown_name": (c.db.get(shown[s].get("id")) or {}).get("name"),
                      "item": m["item"], "name": m["name"], "gains": gains, "items": GT.norm17(cand[x][0]), "at": now()}
                row["ahead"].append(ah)
                stop2.append(ah)
                STOP2.write_text(json.dumps(stop2, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
                log(f"   STOP 2 (held, not adopted): {b['key']} slot {s}: {m['name']} ({m['item']}) ahead of "
                    f"{ah['shown_name']} on both seeds ({' / '.join(f'{v:+.2%}' for v in gains)})")
        ranked.sort(key=lambda r: -r["mean"])
        row["slots"][str(s)] = {"shown": shown[s].get("id"), "n": len(xs),
                                "pre": {x: g_pre[x] for x in xs}, "screen": {x: g_scr[x] for x in xs if x in g_scr}, "ranked": ranked}
    if first_ctl:
        cs = bench.run(shown, {x: cand[x][0] for x in drop}, SCREEN, 1, f"{tag}-control") if drop else {"shown": 1.0}
        cg = {x: SP.gap(cs, x) for x in drop}
        hits = {}
        for s, xs in by_slot(drop, cand).items():
            conf = sorted((g_scr[x] for x in go if cand[x][1]["slot"] == s), reverse=True)
            line = conf[TOP - 1] if len(conf) >= TOP else (conf[-1] if conf else None)
            hits.update({x: cg[x] for x in xs if line is not None and cg[x] >= line})
        row["control"] = {"dropped": len(drop), "best_dropped_at_screen": max(cg.values(), default=None), "would_confirm": hits}
        log(f"   CONTROL: {len(drop)} pre-screen drops screened at {SCREEN}; would have reached the confirmation: {len(hits)}")
        if hits:
            row["stopped"] = "control"
            return row, f"STOP: the control found pre-screen drops that would have been confirmed on {b['key']}: {hits} (widen the window)"
    row["done"] = now()
    row["seconds"] = round((datetime.datetime.now() - t0).total_seconds())
    n2 = sum(1 for v in row["slots"].values() if len(v["ranked"]) >= 2)
    log(f"   done: {len(go)} confirmed over {len(row['slots'])} slots ({n2} with two or more); swaps to seed 3: {len(swap) // 2}; "
        f"ahead: {len(row['ahead'])}")
    return row, None


# ---------------------------------------------------------------- healers

def heal_blocks(bl, rec, a, stop2, kinds_done):
    import importlib.util
    import numpy as np
    for p_ in (str(DATA / "heallab"),):
        if p_ not in sys.path:
            sys.path.insert(0, p_)
    import tables  # noqa: F401
    import heal_worker  # noqa: F401
    s_ = importlib.util.spec_from_file_location("heal_gear", DATA / "heallab" / "heal_gear.py")
    HG = importlib.util.module_from_spec(s_)
    s_.loader.exec_module(HG)
    HG.GT = GT
    repo = HG.repo()
    db, zones = GT.load_db(repo)
    sdb = HG.sim_db()["items"]
    hrec = json.load(open(HG.RECORD, encoding="utf-8"))
    vseeds = list(range(HG.VERIFY_SEED0, HG.VERIFY_SEED0 + (40 if DB.SMOKE else HG.FULL["verify_seeds"])))
    half = len(vseeds) // 2
    screen_seeds = list(range(3_000_000, 3_000_000 + (20 if DB.SMOKE else 200)))
    for b in bl:
        if (rec["blocks"].get(b["key"]) or {}).get("done"):
            continue
        cls, tier = b["cls"], b["lk"]
        sp = hrec["specs"][f"{cls}|{b['spec']}"]
        shown = GT.norm17(DB.set_items(b))
        w = {k: v["w"] for k, v in ((sp.get("weights") or {}).get(tier) or {}).get("weights", {}).items()}
        pool = GT.pool_of(tier, zones, repo, side=SIDE)
        adm = HG.admissible(cls, tier, pool)
        bid, alloc, _ = HG.raid_pick(cls, sp["spec"])
        cand = {}
        for s in range(17):
            cur = sdb.get(shown[s].get("id")) if shown[s].get("id") else None
            if not cur:
                continue
            worn = {x.get("id") for x in shown if x.get("id")}
            cs = [it for it in adm if it.get("type") == HG.SLOT_TYPE[s] and it["id"] not in worn]
            if s == 14:
                cs = [it for it in cs if (it.get("handType") == 4) == (cur.get("handType") == 4) and it.get("handType") != 3]
            if s == 15:
                cs = [it for it in cs if it.get("weaponType") == cur.get("weaponType") and it.get("handType") in (1, 3)]
            cs.sort(key=lambda it: -HG.value(HG.item_stats(it), w))
            for n, it in enumerate(cs[:SP.TOP]):
                v = [dict(x) for x in shown]
                e = shown[s].get("enchant")
                v[s] = {"id": it["id"], **({"enchant": e} if e and GT.enchant_allowed(e, G.SLOT_TYPE[s], tier, zones) else {})}
                if GT.list_guard(v, tier, db, zones, repo, side=SIDE, cls=cls) or GT.wear_check(cls, v, db):
                    continue
                cand[f"{it['id']}@{s}"] = (v, {"item": it["id"], "name": it.get("name"), "slot": s, "rank": n + 1})
        log(f"== {b['key']}: {len(cand)} candidates (healer lab, build {bid})")
        t0 = datetime.datetime.now()
        row = {"block": b, "set_sha": DB.block_sha(b), "at": now(), "build": bid, "candidates": len(cand), "slots": {}, "ahead": [],
               "method": "healer lab: capacity screened on 200 seeds paired with the shown set, the best 4 a slot verified on 1,000 seeds"}
        ctl = kinds_done["heal"] < CONTROLS
        lab = HG.Lab(cls, alloc, max(1, min(a.jobs, 6)))
        try:
            caps = lab.caps({"shown": HG.lab_gear(HG.gear_stats(shown)), **{x: HG.lab_gear(HG.gear_stats(v)) for x, (v, _) in cand.items()}},
                            screen_seeds, HG.FULL["verify_steps"])
            base = HG.tail_mean(caps["shown"])
            scr = {x: round(HG.tail_mean(caps[x]) / base, 5) for x in cand}
            ver = []
            for s, xs in by_slot(cand, cand).items():
                ver += sorted(xs, key=lambda x: -scr[x])[:TOP + (2 if ctl else 0)]
            vc = lab.caps({"shown": HG.lab_gear(HG.gear_stats(shown)), **{x: HG.lab_gear(HG.gear_stats(cand[x][0])) for x in ver}},
                          vseeds, HG.FULL["verify_steps"]) if ver else {}
        finally:
            lab.close()
        vres = {}
        if ver:
            bt = HG.boot_tails(vc, HG.FULL["boot"], seed=4)
            b0 = HG.tail_mean(vc["shown"])
            row["capacity_shown"] = round(b0, 5)
            for x in ver:
                r = HG.tail_mean(vc[x]) / b0
                se = float(np.std(bt[x] / bt["shown"], ddof=1))
                hv = [HG.tail_mean(vc[x][:half]) / HG.tail_mean(vc["shown"][:half]), HG.tail_mean(vc[x][half:]) / HG.tail_mean(vc["shown"][half:])]
                vres[x] = {"ratio": round(r, 5), "se": round(se, 5), "halves": [round(h, 5) for h in hv],
                           "over": bool(r > 1 + 2 * se and all(h > 1 for h in hv))}
        hits = {}
        for s, xs in by_slot(cand, cand).items():
            vx = sorted((x for x in xs if x in vres), key=lambda x: -scr[x])
            top, extra = vx[:TOP], vx[TOP:]
            ranked = []
            for x in top:
                m, v_ = cand[x][1], vres[x]
                ranked.append({"label": x, "item": m["item"], "name": m["name"], "ratio": v_["ratio"], "se": v_["se"], "halves": v_["halves"],
                               "mean": round(v_["ratio"] - 1, 5), "less": round(1 - v_["ratio"], 5), "evidence": "healer capacity",
                               "rank_by_weights": m["rank"], "held": v_["over"]})
                if v_["over"]:
                    ah = {"block": b["key"], "slot": s, "shown": shown[s].get("id"), "item": m["item"], "name": m["name"], "verify": v_,
                          "items": GT.norm17(cand[x][0]), "at": now()}
                    row["ahead"].append(ah)
                    stop2.append(ah)
                    STOP2.write_text(json.dumps(stop2, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
                    log(f"   STOP 2 (held, not adopted): {b['key']} slot {s}: {m['name']} capacity x{v_['ratio']:.4f} +- {v_['se']:.4f}")
            ranked.sort(key=lambda r: -r["ratio"])
            if extra and len(ranked) >= TOP:   # a 5th or 6th ahead of the 4th by more than two combined errors (verify noise is ~1 SE)
                fourth = min(ranked, key=lambda r: r["ratio"])
                hits.update({x: vres[x]["ratio"] for x in extra
                             if vres[x]["ratio"] - fourth["ratio"] > 2 * (vres[x]["se"] ** 2 + fourth["se"] ** 2) ** 0.5})
            row["slots"][str(s)] = {"shown": shown[s].get("id"), "n": len(xs), "screen": {x: scr[x] for x in xs}, "ranked": ranked}
        if ctl:
            row["control"] = {"verified_beyond_top": sum(1 for s in row["slots"]), "beat_the_4th": hits}
            log(f"   CONTROL: 5th and 6th of each slot verified; beat a slot's 4th: {len(hits)}")
        kinds_done["heal"] += 1
        if hits:
            row["stopped"] = "control"
            rec["blocks"][b["key"]] = row
            save(rec)
            raise SystemExit(f"STOP: the healer control found candidates below the screen's top 4 that verify above the 4th on {b['key']}: "
                             f"{hits} (widen the verify set)")
        row["done"] = now()
        row["seconds"] = round((datetime.datetime.now() - t0).total_seconds())
        rec["blocks"][b["key"]] = row
        save(rec)
        log(f"   done: {sum(len(v['ranked']) for v in row['slots'].values())} verified over {len(row['slots'])} slots; ahead {len(row['ahead'])}")


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--snapshot", action="store_true")
    ap.add_argument("--close", action="store_true")
    ap.add_argument("--part", default="dps,tank,heal")
    ap.add_argument("--only", nargs="*", default=[])
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--dry-list", action="store_true", help="list the blocks and their candidate counts, race nothing")
    a = ap.parse_args()
    if a.snapshot:
        return snapshot(a)
    if a.close:
        return close(a)
    keys, _ = spec_keys()
    bl = [b for b in DB.blocks(keys) if not a.only or b["key"] in a.only]
    if not a.dry_list:
        if not DB.SNAPSHOT.exists():
            raise SystemExit("d_slots: no snapshot: run --snapshot first (at launch, right after the E-lite push)")
        snap = json.load(open(DB.SNAPSHOT, encoding="utf-8"))
        if snap.get("pick_table") != file_sha(PICK_TABLE):
            raise SystemExit("d_slots: the pick table changed since the snapshot")
        for b in bl:
            s = snap["blocks"].get(b["key"])
            if not s or s["set_sha"] != DB.block_sha(b):
                raise SystemExit(f"d_slots: {b['key']}: the set differs from the snapshot (a first choice moved): stop")
    rec = DB.load()
    rec.setdefault("blocks", {})
    rec["about"] = ("stage D's one-slot pass (deep-runs/r1211/d_slots_1214.py): the 2nd and 3rd choices of every shown list block, "
                    "raced against the set as shown; record only")
    stop2 = json.load(open(STOP2, encoding="utf-8")) if STOP2.exists() else []
    parts = a.part.split(",")
    c = SP.Ctx()
    rec["pin"] = R.git_commit(c.repo)[:9]
    pk = picks()
    tg = json.load(open(DATA / "raidsim" / "tank-gear.json", encoding="utf-8"))
    kinds_done = collections.Counter(("heal" if v["block"]["role"] == "heal" else "tank" if v["block"]["role"] == "tank" else "dps")
                                     for v in rec["blocks"].values() if v.get("done"))
    for kind in ("dps", "tank"):
        if kind not in parts:
            continue
        for b in [x for x in bl if (x["role"] or "dps") == kind]:
            if (rec["blocks"].get(b["key"]) or {}).get("done"):
                continue
            tank = kind == "tank"
            build, ename = pk[(b["cls"], b["spec"], tank)]
            entry = R.SPECS[b["cls"]][ename]
            tal = M.talents_of({"cls": b["cls"], "build": build}, c.repo)
            if tank:
                t = tg[b["cls"]]
                w = (t.get(b["lk"]) or {}).get("weights") or {}
                ref = t["reference"]
                score = lambda r, ref=ref: R.tank_value(r, ref)  # noqa: E731
                hit = None
            else:
                ml = json.load(open(DATA / "raidsim" / "ml" / f"{b['cls']}-{GT.SM.slug(b['spec'])}.json", encoding="utf-8"))
                g0 = (ml.get("gear") or {}).get(b["lk"]) or {}
                w = g0.get("weights") or ((ml.get("gear") or {}).get(b["lk"].split("-")[0]) or {}).get("weights") or {}
                hit = g0.get("hit")
                score = lambda r: r.get("dps")  # noqa: E731
            if not w:
                raise SystemExit(f"d_slots: {b['key']}: no weights to rank its candidates")
            bench = Bench(c.repo, b["cls"], ename, entry, tal, b["bag"], score)
            if a.dry_list:
                cand, excl = variants(c, b["cls"], b["lk"], GT.norm17(DB.set_items(b)), w, hit)
                log(f"{b['key']}: {len(cand)} candidates over {len(by_slot(cand, cand))} slots; refused {sum(excl.values())}")
                continue
            win = rec.get("tank_window", WINDOW) if tank else WINDOW
            row, stop = race_block(c, b, bench, w, hit, kinds_done[kind] < CONTROLS, stop2, win)
            if stop and tank and win < TANK_WINDOW:
                # (the Delegator's pre-approved fallback, 2026-12-14) the tank control on screen noise: the tanks' pre-screen window
                # widens to 2% for every tank block from here and the block runs again; a second firing stops for the Delegator
                rec["tank_window"] = TANK_WINDOW
                rec.setdefault("notes", []).append(f"{now()}: the tank control fired on {b['key']} at a {win:.0%} window "
                                                   f"({len(row['control']['would_confirm'])} drops); the tanks' window widened to "
                                                   f"{TANK_WINDOW:.0%} (the Delegator's pre-approved fallback)")
                rec["blocks"][b["key"] + " (control at 1%)"] = row
                save(rec)
                log(f"   the tank control fired at {win:.0%}: the tanks' window widens to {TANK_WINDOW:.0%}; {b['key']} runs again")
                row, stop = race_block(c, b, bench, w, hit, True, stop2, TANK_WINDOW)
            row.update(build=build, entry=ename, pin=rec["pin"], rotation=PS.rotation_stamp(entry, c.repo))
            rec["blocks"][b["key"]] = row
            save(rec)
            if stop:
                raise SystemExit(stop)
            kinds_done[kind] += 1
    if "heal" in parts and not a.dry_list:
        heal_blocks([x for x in bl if x["role"] == "heal"], rec, a, stop2, kinds_done)
    done = sum(1 for v in rec["blocks"].values() if v.get("done"))
    log(f"=== D slots: {done} blocks done of {len(DB.blocks(keys))}; stop 2 held: {len(stop2)}")


if __name__ == "__main__":
    main()
