"""The gear lists for every raid damage spec, made in the order the audit session agreed (2026-11-23): the one place that order lives.

    python -u _reference/data/raidsim/make_lists.py [classes] [--spec "<spec>" ...] [--phases lists,nopvp,sides] [--dry-run] [--fresh]

Each phase runs over every spec before the next one starts (the user's order if time runs short: the three lists, then the lists without
PvP, then the faction sets):
1. lists: Easy Pre-BiS (dungeon_tier.py --fresh), then True Pre-BiS and True BiS (pick_tiers.py --make): the ladder from the bottom,
   each list's make racing the set of the list below it (gear_tiers.make);
2. nopvp: True Pre-BiS, then True BiS, without what only PvP puts in the list (gear_tiers.make nopvp; the no-PvP Pre-BiS set is the BiS
   make's lower rung);
3. sides (see below), then 4. tanks-healers: tank_gear.py and heal_gear.py --fresh (True Pre-BiS and True BiS; what they lack of
   today's rules is in the phase's comment and on their pages). The sides: each list's Alliance and Horde sets (gear_tiers.make side=, the list's full set slot by slot a known positive), made only where
   the list's set holds a one-faction item (skipped, and said, otherwise); then the side feedback, from the bottom list up: the full
   set races its side sets on seeds 1 and 2 (the confirm's fights) and takes a side set that beats it on both (ties stay); a higher
   list's set then races the changed lower set the same way (the ladder). The cause it covers: the weapon passes depend on their order
   (main hand, off hand, ranged, main hand again), and a side's make, whose pool lacks the other side's items, can reach a better set
   (Survival's True Pre-BiS, 2026-11-23: both side sets 1001.8 / 1001.6 against the full set's 998.9 / 999.1). A spec whose full set
   changed has its pick raced again in its sets (pick_tiers.py without --make), for the pages' numbers.
Records: each spec's ML record (raidsim/ml/<class>-<spec slug>.json) gains gear["<tier>-nopvp"], gear["<tier>-alliance"],
gear["<tier>-horde"] and `lists` {rules, made, skipped, side_feedback}. Progress: deep-runs/make-lists-state.json (resumable; a later
phase of a spec is stale when an earlier phase of that spec ran after it; --fresh redoes). --dry-run prints the plan, each step's state
and the makes per spec, and touches nothing. The budgets are gear_tiers.args_ns's (WOW_FOREVER_GEAR_BUDGET selects a set of them).
"""
import argparse
import datetime
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(HERE.parent)]
import gear_tiers as GT  # noqa: E402
import gear_lists as GL  # noqa: E402
import maker_fp as MF  # noqa: E402  # maker_fp

G, R = GT.G, GT.R
ML = HERE / "ml"
VARIANTS = json.load(open(HERE / "weapon-variants.json", encoding="utf-8"))["variants"]   # (2026-11-30) make_lists --variant <key>
STATE = HERE.parent / "deep-runs" / "make-lists-state.json"
LISTS = ("dungeon", "prebis", "bis")
SIDES = ()   # (2026-12-11) the user: "Alliance only"; one list each, made from an Alliance pool (gear_lists.ALLIANCE_ONLY), no faction set
KEEP = ("list", "rules", "entry", "gear", "date", "setting", "chosen", "ilvl", "trinkets", "names", "race_seed1", "confirm_seed2", "weights",
        "weapons", "set_pieces", "enchants", "kinds", "marks", "faction_alternatives", "pvp_alternatives", "currency_cost") + GT.LIST_RECORD_FIELDS
MINUTES = {"hunter": 3.3, "rogue": 2.0, "warrior": 2.0, "shaman": 1.5, "paladin": 1.5, "druid": 1.2, "mage": 0.7, "warlock": 0.7, "priest": 0.7}
# minutes a make at the tests' budgets (the list tests, 2026-11-23, 10 threads beside an Idle lane), scaled to the budget in use: the
# default budgets measured 2.4-2.7x (Survival 6.9 min against 2.6, Frost 1.2 against 0.5); first-pass doubles the confirm only
SCALE = {"tests": 1.0, "first-pass": 1.2, "default": 2.6}
BUDGET = os.environ.get("WOW_FOREVER_GEAR_BUDGET", "default")
if BUDGET == "first-pass" and os.environ.get("WOW_FOREVER_SMOKE") != "1":
    # (2026-11-24, the audit session's ruling) the first-pass budgets are for smoke tests and dry runs only: never a set a page shows
    raise SystemExit("make_lists: the first-pass budgets are retired for page lanes (2026-11-24); set WOW_FOREVER_SMOKE=1 for a smoke test")
FEEDBACK_BAR = 0.001   # a side set replaces the full set only when this far ahead on both seeds (the audit session: 0.05% at 6,000 is noise)


def page_picks(classes):
    """{(class, spec): (build id, entry)}: each raid page's damage pick as the pages show it (render_modes.rank_builds through
    page_stat_weights.py --list, in its own process: the page code and the simulator share the module name `run`)."""
    cls = classes or "druid hunter mage paladin priest rogue shaman warlock warrior".split()
    frozen = os.environ.get("WOW_FOREVER_PAGE_PICKS")
    if frozen:   # (2026-12-11) a lane that makes a class in several runs: the picks as the pages showed them at its launch (--list's json),
        #            since a page record raced in a set the lane has remade is no longer readable (page_setting.py races it again at the end)
        d = json.load(open(frozen, encoding="utf-8"))
        return {(c, s): (b["id"], e) for c in cls for s, b, e in d[c]}
    r = subprocess.run([sys.executable, str(HERE / "page_stat_weights.py"), "--list", *cls], capture_output=True, text=True, cwd=str(ROOT))
    if r.returncode:
        raise SystemExit(f"make_lists: the page picks could not be read: {r.stderr[-800:]}")
    return {(c, s): (b["id"], e) for c, rows in json.loads(r.stdout).items() for s, b, e in rows}


def specs(classes, only):
    """Each damage spec's lists are made for the build and entry its raid page shows (2026-11-23, the audit session: on 2026-11-19 an ML
    record's `best` had not been the page's pick for 17 specs, the bug behind GearCheck's raid values; a re-pin can move picks). A record
    whose best differs is made for the page's pick and says so; a page spec with no record gets one (pick_tiers.py writes it)."""
    picks = page_picks(classes)
    out, seen = [], set()
    for f in sorted(ML.glob("*.json")):
        if f.stem in ("rotations", "spell-probe"):
            continue
        d = json.load(open(f, encoding="utf-8"))
        if not d.get("class") or (classes and d["class"] not in classes) or (only and d["spec"] not in only):
            continue
        if d.get("variant"):   # (2026-11-30) a weapon variant's record is made only by --variant
            continue
        pk = picks.get((d["class"], d["spec"]))
        seen.add((d["class"], d["spec"]))
        build, entry = pk if pk else (d["best"], d["best_entry"])
        out.append({"cls": d["class"], "spec": d["spec"], "entry": entry, "build": build, "record": f, "record_best": (d["best"], d["best_entry"]),
                    "page": bool(pk), "mismatch": bool(pk) and (pk[0], pk[1]) != (d["best"], d["best_entry"])})
    for (c, s), (build, entry) in sorted(picks.items()):
        if (c, s) not in seen and (not only or s in only):
            out.append({"cls": c, "spec": s, "entry": entry, "build": build, "record": ML / f"{c}-{GT.SM.slug(s)}.json",
                        "record_best": None, "page": True, "mismatch": True})
    return out


def load_state():
    return json.load(open(STATE, encoding="utf-8")) if STATE.exists() else {}


def save_state(st):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=1) + "\n", encoding="utf-8")


def key(s, step):
    return f"{s['cls']}|{s['spec']}|{step}"


PHASE_STEPS = {"lists": ["easy", "true"], "nopvp": ["nopvp"], "sides": ["sides"], "rank": ["rank"]}
ORDER = ["easy", "true", "down", "nopvp", "sides", "pairs", "tanks", "healers", "check", "rank"]
# (2026-12-11, the combined gear run) --only prebis | bis splits a run: Easy and True Pre-BiS for every spec first, True BiS after it, so a
# raid hotfix cannot send the raid-free lists back. Each half's steps keep their own state ("nopvp@prebis"); "moved@<list>" is marked
# when the top-down feedback changes a list of that half, so only that spec's later steps of the half are made again.
ONLY = None
HALF = {"prebis": ("dungeon", "prebis"), "bis": ("bis",)}
AFTER = {"true@prebis": ["easy"], "moved@prebis": [], "nopvp@prebis": ["easy", "true@prebis", "moved@prebis"],
         "sides@prebis": ["easy", "true@prebis", "moved@prebis", "nopvp@prebis"],
         "rank@prebis": ["easy", "true@prebis", "moved@prebis", "nopvp@prebis", "sides@prebis"],
         "true@bis": ["easy", "true@prebis"], "nopvp@bis": ["true@bis"], "sides@bis": ["true@bis", "nopvp@bis"],
         "rank@bis": ["true@bis", "nopvp@bis", "sides@bis"]}


def sk(step):
    """The state name of a step: "nopvp@prebis" under --only prebis, the plain name otherwise (Easy belongs to the first half)."""
    return f"{step}@{ONLY}" if ONLY and step in ("true", "nopvp", "sides", "rank") else step


def half(tiers):
    """The lists of `tiers` the run makes (--only's half, else all of them)."""
    return [t for t in tiers if not ONLY or t in HALF[ONLY]]


def done(st, s, step, fresh):
    """A step is done when its state says so under the current rules, and no earlier step of the spec ran after it."""
    if fresh:
        return False
    x = st.get(key(s, step))
    if not x or x.get("rules") != GL.RULES:
        return False
    if step.endswith("@bis") and x.get("raid_fp") != MF.raid_fingerprint():  # maker_fp
        return False  # maker_fp
    if x.get("fp") != MF.fingerprint():  # maker_fp
        return False  # maker_fp
    seq = AFTER[step] if step in AFTER else ORDER[:ORDER.index(step)] + ([k for k in AFTER if k != "moved@prebis"] if step == "check" else
                                                                         ["true@prebis", "true@bis"] if step != "easy" else [])
    for earlier in seq:
        y = st.get(key(s, earlier))
        if y and y.get("at", "") > x.get("at", ""):
            return False
    return True


def mark(st, s, step, **kw):
    st[key(s, step)] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "rules": GL.RULES, **kw}
    st[key(s, step)]["fp"] = MF.fingerprint()  # maker_fp
    if step.endswith("@bis"):
        st[key(s, step)]["raid_fp"] = MF.raid_fingerprint()  # maker_fp
    save_state(st)


def run(cmd, log):
    print(f"  $ {' '.join(cmd)}", flush=True)
    r = subprocess.run([sys.executable, "-u"] + cmd, cwd=str(ROOT))
    if r.returncode:
        raise SystemExit(f"make_lists: {log} failed (exit {r.returncode})")


def one_faction(items, db, ctx):
    return [(i, db[x["id"]]["name"], GL.faction_of(db[x["id"]], ctx)) for i, x in enumerate(GT.norm17(items))
            if x.get("id") in db and GL.faction_of(db[x["id"]], ctx)]


def set_items(p):
    return json.load(open(p, encoding="utf-8"))["items"] if p.exists() else None


def update_record(s, fn):
    rec = json.load(open(s["record"], encoding="utf-8"))
    fn(rec)
    s["record"].write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")


def plan(sp, st, fresh, phases, db, ctx):
    total, mins = 0, 0.0
    for s in sp:
        lines, n = [], 0
        if "lists" in phases and s.get("variant"):
            lines.append(f"    {'done' if done(st, s, 'true', fresh) else 'to do'}: True Pre-BiS only, weapon variant {s['variant']} "
                         f"(pick_tiers.py --make --tiers prebis, {json.dumps(GT.G.WEAPON_FAMILY)})")
            n += 0 if done(st, s, "true", fresh) else 1
        elif "lists" in phases:
            for step, what in (("easy", "Easy Pre-BiS (dungeon_tier.py --fresh)"), ("true", "True Pre-BiS, then True BiS (pick_tiers.py --make)")):
                lines.append(f"    {'done' if done(st, s, step, fresh) else 'to do'}: {what}")
                n += 0 if done(st, s, step, fresh) else (1 if step == "easy" else 2)
        if "down" in phases:
            d = done(st, s, "down", fresh)
            lines.append(f"    {'done' if d else 'to do'}: the top-down feedback (True BiS into True Pre-BiS's pool, then into Easy's; "
                         "two races, 0.1% on both seeds to replace)")
        if "nopvp" in phases:
            d = done(st, s, "nopvp", fresh)
            lines.append(f"    {'done' if d else 'to do'}: True Pre-BiS and True BiS without PvP")
            n += 0 if d else 2
        if "rank" in phases:   # (2026-11-23b) the "if you have the rank" variants
            d = done(st, s, "rank", fresh)
            lines.append(f"    {'done' if d else 'to do'}: True Pre-BiS and True BiS with honor-rank gear allowed, each raced against "
                         "the main set (two races)")
            n += 0 if d else 2
        if "sides" in phases:
            d = done(st, s, "sides", fresh)
            for tier in LISTS:
                its = set_items(GT.set_path(s["cls"], s["spec"], tier))
                of = one_faction(its, db, ctx) if its else []
                cond = (f"the current file holds {len(of)} one-faction items ({', '.join(n_ for _, n_, _ in of[:3])})" if of
                        else ("the current file holds none" if its else "no file yet"))
                lines.append(f"    {'done' if d else 'to do'}: {GL.LABEL[tier]} Alliance and Horde if the new set holds a one-faction item "
                             f"({cond})")
                n += 0 if d else (2 if of or not its else 0)
            lines.append(f"    {'done' if d else 'to do'}: the side feedback, from Easy up (one race per list with sides)")
        total += n
        mins += n * MINUTES.get(s["cls"], 2.0) * SCALE.get(BUDGET, 1.0)
        rb = s.get("record_best")
        print(f"  {s['cls']} {s['spec']}: record best {rb[0] + ' / ' + rb[1] if rb else 'none'} | page pick {s['build']} / {s['entry']}"
              + (" | MISMATCH: made for the page's pick" if s.get("mismatch") else "") + f" | about {n} makes, about "
              f"{n * MINUTES.get(s['cls'], 2.0) * SCALE.get(BUDGET, 1.0):.0f} min at the {BUDGET} budgets", flush=True)
        for ln in lines:
            print(ln, flush=True)
    print(f"== {len(sp)} specs, about {total} makes, about {mins / 60:.1f} h of makes at the {BUDGET} budgets (12 threads, the machine "
          f"to itself); besides: pick_tiers' and dungeon_tier's races about 2.5 h, the side feedback's races about 1 h, tanks and healers "
          f"about 4-6 h, step 4 about 1-2 h", flush=True)


def talents_of(s, repo):
    trees = R.load_trees(repo, s["cls"])
    b = {x["id"]: x for x in json.load(open(ROOT / s["cls"] / "research/talents/forever/proposed-builds.json", encoding="utf-8"))["builds"]}[s["build"]]
    return R.talents_string(trees, R.alloc_of(b))


def keep(r):
    return {k: r[k] for k in KEEP if k in r}


# (2026-12-11, the Delegator's word on the narrowed stage A) --carry: a version set (no-PvP, a side's, the rank set) is kept as pushed when its
# main list kept its pushed set, it passes today's rules, and no item of its pool in the slots where it differs from the main is 0.2% ahead (the Delegator: 0.5%; the tie line is stricter)
# on two seeds; anything else is made in full. The record's `carried` says from which make and the race's numbers.
CARRY, CARRY_BAR, CARRY_TOP, CARRY_EFFECTS = False, 0.002, 20, 5


def same_set(x, y):
    f = lambda z: [(v.get("id"), v.get("enchant")) for v in GT.norm17(z or [])]   # noqa: E731
    return bool(x) and bool(y) and f(x) == f(y)


def slot_race(s, shown, slots, pool, tier, w, repo, db, zones, guard, tag):
    """Every item of `pool` that can stand in one of `slots` of the set `shown` (per slot the top CARRY_TOP by the weights `w` and the next
    CARRY_EFFECTS with an effect), one swap at a time: 1,000 fights, then 3,000 of those within 1%, then 12,000 on seeds 1 and 2 of those
    within 0.15%. {"n", "best": [label, name, gain seed 1, gain seed 2] or None}."""
    entry, tal = R.SPECS[s["cls"]][s["entry"]], talents_of(s, repo)
    shown = GT.norm17(shown)
    _, _, greedy = G.class_picker(repo, s["cls"], db, pool)
    cand = {}
    for i in slots:
        cur = db.get(shown[i].get("id")) if shown[i].get("id") else None
        if cur is None and i in (14, 15, 16):
            continue
        worn = {x.get("id") for x in shown if x.get("id")}
        uk = set().union(*[G.unique_keys(db[x["id"]]) for j, x in enumerate(shown) if j != i and x.get("id") in db] or [set()])
        fits = [it for it in db.values() if it.get("type") == G.SLOT_TYPE[i] and it["id"] not in worn and greedy.fits(it, i, cur or {})
                and not (G.unique_keys(it) & uk)]
        fits.sort(key=lambda it: -G.value(it, w, i))
        for it in fits[:CARRY_TOP] + [x for x in fits[CARRY_TOP:] if x.get("itemEffects")][:CARRY_EFFECTS]:
            v = [dict(x) for x in shown]
            v[i] = {"id": it["id"], **GT.item_enchant(s["cls"], cur, it, i, shown[i].get("enchant"), w, tier, zones)}
            if i == 14 and it.get("handType") == 4:
                v[15] = {}
            if not guard(v):
                cand[f"{it['id']}@{i}"] = (v, it["name"])

    def race(labels, its, seed):
        out = {}
        for n in range(0, len(labels), 60):
            part = {"shown": shown, **{x: cand[x][0] for x in labels[n:n + 60]}}
            rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in part.items()],
                                                 its, seed, "raid"), f"{tag}-{seed}-{n}")
            base = (rows.get("shown") or {}).get("dps") or 0.0
            out.update({x: ((rows.get(x) or {}).get("dps") or 0.0) / base - 1 for x in part if x != "shown"})
        return out

    labels, n = list(cand), len(cand)
    for its, line in ((1000, -0.010), (3000, -0.0015)):
        r = race(labels, its, 1)
        labels = [x for x in labels if r[x] >= line]
    r1, r2 = race(labels, 12000, 1), race(labels, 12000, 2)
    best = max(labels, key=lambda x: min(r1[x], r2[x]), default=None)
    return {"n": n, "raced": len(labels), "best": [best, cand[best][1], round(r1[best], 5), round(r2[best], 5)] if best else None}


def carried(s, k, tier, repo, db, zones, nopvp=False, side=None, rank=False):
    """The record entry of version `k` carried from the pushed sets, or None (made in full): the Delegator's three conditions of 2026-12-11."""
    bd = os.environ.get("WOW_FOREVER_BEFORE_DIR")
    if not CARRY or not bd:
        return None
    before = lambda p: set_items(pathlib.Path(bd) / p.name)   # noqa: E731
    mp, vp = GT.set_path(s["cls"], s["spec"], tier), GT.set_path(s["cls"], s["spec"], tier, nopvp=nopvp, side=side, rank=rank)
    main, ver = set_items(mp), before(vp)
    rec = json.load(open(s["record"], encoding="utf-8"))
    g = (rec.get("gear") or {}).get(k)
    # (2026-12-12, the Delegator) the main's pushed counterpart: the pushed Alliance set when one was pushed (gear_tiers.counterpart)
    if not ver or not g or not same_set(main, GT.counterpart(mp)[0]):
        return None
    if g.get("maker_fp") == MF.fingerprint():  # maker_fp
        return None   # made by today's code already
    old = json.load(open(pathlib.Path(bd).parent / "ml" / s["record"].name, encoding="utf-8"))   # the pushed record (the lane's snapshot)
    if (old.get("best_entry"), old.get("best")) != (s["entry"], s["build"]):
        return None   # made for another pick
    guard = lambda v: GT.list_guard(v, tier, db, zones, repo, nopvp=nopvp, side=side, cls=s["cls"], rank=rank)   # noqa: E731
    bad = guard(ver)
    if bad:
        print(f"  {s['cls']} {s['spec']} {k}: not carried, {bad[0]}", flush=True)
        return None
    w = ((rec.get("gear") or {}).get(tier) or {}).get("weights") or g.get("weights") or {}
    mv, vv = GT.norm17(main), GT.norm17(ver)
    slots = [i for i in range(17) if mv[i].get("id") != vv[i].get("id")]
    race = slot_race(s, vv, slots, GT.pool_of(tier, zones, repo, nopvp=nopvp, side=side, rank=rank), tier, w, repo, db, zones, guard,
                     f"carry-{s['cls']}-{GT.SM.slug(s['spec'])}-{k}") if slots else {"n": 0, "raced": 0, "best": None}
    b = race["best"]
    if b and min(b[2], b[3]) >= CARRY_BAR:
        print(f"  {s['cls']} {s['spec']} {k}: not carried, {b[1]} {b[2]:+.2%} / {b[3]:+.2%}", flush=True)
        return None
    if not vp.exists() or not same_set(set_items(vp), ver):
        shutil.copyfile(pathlib.Path(bd) / vp.name, vp)
    new = redescribe(s, dict(g, weights=w), vv, k, db, zones, repo, g.get("chosen"), g.get("feedback_race"))
    new.update(chosen_source=g.get("chosen_source"), rules=GL.RULES, guard_version=GT.GUARD_VERSION, gear=vp.relative_to(ROOT).as_posix(),
               carried={"made": g.get("date"), "maker_fp": g.get("maker_fp"), "on": time.strftime("%Y-%m-%d"), "slots": slots, "race": race})
    for x in ("before_feedback", "feedback_race"):
        if x not in g:
            new.pop(x, None)
        else:
            new[x] = g[x]
    new["maker_fp"] = MF.fingerprint()  # maker_fp
    print(f"  {s['cls']} {s['spec']} {k}: carried from the make of {g.get('date')} ({race['n']} swaps in {len(slots)} slots; best "
          + (f"{b[1]} {b[2]:+.2%} / {b[3]:+.2%}" if b else "none") + ")", flush=True)
    return new


KEEP_BAR, KEEP_FIGHTS = 0.002, 12000   # (2026-12-12, the Delegator's keep-on-tie rule)


def keep_on_tie(s, tier, repo, db, zones):
    """(2026-12-12, the Delegator's decisions of 03:14 and 03:16) after a main list's make: the pushed counterpart (GT.counterpart: the
    pushed Alliance set when one was pushed, else the pushed main) races the made set, full raid, 12,000 fights on seeds 1 and 2. The new
    main stands only when it is ahead on both seeds and by KEEP_BAR on their mean; otherwise the pushed set is written back as the main,
    provided it passes today's rules (list_guard: the Alliance pool, the 30-minute rule, what the game has now; and it can be worn). A
    pushed set the rules refuse is never kept. The record entry is rebuilt from the file's items (redescribe) with `keep_on_tie`: the
    rule, the pushed file, both gains, the new main's items and, for each slot where they differ, the new main's item swapped alone into
    the kept set (the same fights, both seeds) for the page's second choices. Nothing happens without WOW_FOREVER_BEFORE_DIR."""
    if not os.environ.get("WOW_FOREVER_BEFORE_DIR") or not GL.ALLIANCE_ONLY:
        return None
    p = GT.set_path(s["cls"], s["spec"], tier)
    cp, cpn = GT.counterpart(p)
    if cp is None or not p.exists():
        return None
    rel = p.relative_to(ROOT).as_posix()
    rec = json.load(open(s["record"], encoding="utf-8"))
    k = next((x for x, g in (rec.get("gear") or {}).items() if isinstance(g, dict) and g.get("gear") == rel), None)
    if k is None:
        raise SystemExit(f"make_lists keep_on_tie: STOP: {s['record'].name} has no entry for {rel}")
    g = rec["gear"][k]
    filed = json.load(open(p, encoding="utf-8"))
    new, old = GT.norm17(filed["items"]), GT.norm17(cp)
    nm = lambda its: [(db.get(x.get("id")) or {}).get("name") if x.get("id") else None for x in its]  # noqa: E731
    out = {"rule": f"the new main replaces the pushed set only when ahead on both seeds by {KEEP_BAR:.1%} on their mean",
           "pushed": cpn, "fights": KEEP_FIGHTS, "on": time.strftime("%Y-%m-%d")}
    tag = f"{s['cls']}-{GT.SM.slug(s['spec'])}-{tier}"

    def save(entry):
        update_record(s, lambda rec: rec["gear"].__setitem__(k, entry))

    if same_set(new, old):
        save(dict(g, keep_on_tie=dict(out, result="the new main is the pushed set")))
        print(f"  {tag}: keep on tie: the new main is the pushed set", flush=True)
        return "same"
    bad = GT.list_guard(old, tier, db, zones, repo, cls=s["cls"]) + GT.wear_check(s["cls"], old, db)
    if bad:
        save(dict(g, keep_on_tie=dict(out, result="the pushed set is refused by today's rules", refused=bad[:6])))
        print(f"  {tag}: keep on tie: the pushed set is refused ({bad[0]})", flush=True)
        return "refused"
    entry, tal = R.SPECS[s["cls"]][s["entry"]], talents_of(s, repo)

    def bench(sets, seed, what):
        rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in sets.items()],
                                             KEEP_FIGHTS, seed, "raid"), f"keep-{tag}-{what}-{seed}")
        return {x: (rows.get(x) or {}).get("dps") or 0.0 for x in sets}

    r = {sd: bench({"pushed": old, "new": new}, sd, "race") for sd in (1, 2)}
    gains = [r[sd]["new"] / r[sd]["pushed"] - 1 for sd in (1, 2)]
    mean = sum(gains) / 2
    diff = [i for i in range(17) if new[i].get("id") != old[i].get("id")]
    out.update(dps={str(sd): {x: round(v, 2) for x, v in r[sd].items()} for sd in r}, gains=[round(x, 5) for x in gains],
               mean=round(mean, 5), new_main={"names": nm(new), "slots": diff,
                                              "enchants": [i for i in range(17) if i not in diff and new[i].get("enchant") != old[i].get("enchant")]})
    if gains[0] > 0 and gains[1] > 0 and mean >= KEEP_BAR:
        save(dict(g, keep_on_tie=dict(out, result="the new main replaces the pushed set")))
        print(f"  {tag}: keep on tie: the new main stands, {gains[0]:+.3%} / {gains[1]:+.3%}", flush=True)
        return "replaced"
    # the new main's differing items, each swapped alone into the kept set (rings and trinkets: into the pushed pair's slot whose item the
    # new pair lacks; a two-hander clears the off hand)
    swaps, sv = [], {}
    for i in diff:
        x = new[i]
        if not x.get("id"):
            continue
        j = i
        if i in (10, 11, 12, 13):
            pair = (10, 11) if i < 12 else (12, 13)
            if x["id"] in {old[q].get("id") for q in pair}:
                continue
            npair = {new[q].get("id") for q in pair}
            j = next((q for q in pair if old[q].get("id") not in npair), i)
        v = [dict(y) for y in old]
        v[j] = dict(x)
        if j == 14 and (db.get(x["id"]) or {}).get("handType") == 4:
            v[15] = {}
        why = GT.list_guard(v, tier, db, zones, repo, cls=s["cls"]) + GT.wear_check(s["cls"], v, db)
        if why:
            swaps.append({"slot": j, "item": x["id"], "name": nm([x])[0], "not_raced": why[0]})
            continue
        sv[f"{x['id']}@{j}"] = v
    if sv:
        rs = {sd: bench({"pushed": old, **sv}, sd, "swaps") for sd in (1, 2)}
        for lab in sv:
            iid, j = (int(z) for z in lab.split("@"))
            gs = [rs[sd][lab] / rs[sd]["pushed"] - 1 for sd in (1, 2)]
            swaps.append({"slot": j, "item": iid, "name": (db.get(iid) or {}).get("name"), "enchant": sv[lab][j].get("enchant"),
                          "gains": [round(z, 5) for z in gs], "mean": round(sum(gs) / 2, 5)})
    out.update(result="the pushed set is kept", swaps=swaps)
    filed2 = {kk: vv for kk, vv in filed.items() if kk not in ("items", "ladder")}
    p.write_text(json.dumps({"items": cp, **filed2, "kept": f"the pushed set ({cpn})"}, indent=1) + "\n", encoding="utf-8")
    kept = redescribe(s, g, cp, k, db, zones, repo, f"kept on a tie: the pushed set ({cpn})",
                      {"seed1": round(gains[0], 5), "seed2": round(gains[1], 5)})
    kept.update(keep_on_tie=out, gear=rel, maker_fp=MF.fingerprint())  # maker_fp
    for x in ("ladder", "ladder_case", "known_tie"):
        kept.pop(x, None)
    save(kept)
    print(f"  {tag}: keep on tie: the pushed set is kept, the new main {gains[0]:+.3%} / {gains[1]:+.3%} ({len(diff)} items, "
          f"{len(sv)} swaps raced)", flush=True)
    return "kept"


def nopvp(s, repo, db, zones, a, st):
    tal = talents_of(s, repo)
    made = {}
    ctx = GT.rules_ctx(zones, repo)
    stale = []
    for tier in half(("prebis", "bis")):
        t0 = time.time()
        c = carried(s, f"{tier}-nopvp", tier, repo, db, zones, nopvp=True)
        if c:
            made[f"{tier}-nopvp"] = dict(c, minutes=round((time.time() - t0) / 60, 1))
            r = {"items": set_items(GT.set_path(s["cls"], s["spec"], tier, nopvp=True))}
        else:
            r = GT.make(s["cls"], s["spec"], tier, s["entry"], tal, s["build"], repo, db, zones, a, nopvp=True)
            made[f"{tier}-nopvp"] = dict(keep(r), minutes=round((time.time() - t0) / 60, 1))
            print(f"  {s['cls']} {s['spec']} {GL.LABEL[tier]} without PvP: {r.get('chosen')} ({r.get('chosen_source')}), "
                  f"{made[f'{tier}-nopvp']['minutes']} min", flush=True)
        # (2026-12-11, S63: one faction's items in the other's no-PvP list) a side's no-PvP set where the page shows a no-PvP set (the main
        # set holds an item only PvP puts in the list) and that set holds a one-faction item
        full = r["items"]
        main = set_items(GT.set_path(s["cls"], s["spec"], tier)) or []
        shown = any(GL.pvp_only(db[x["id"]], tier, ctx) for x in GT.norm17(main) if x.get("id") in db)
        of = one_faction(full, db, ctx)
        for side in SIDES:
            k = f"{tier}-nopvp-{side.lower()}"
            if not (shown and of):
                stale.append(k)
                GT.set_path(s["cls"], s["spec"], tier, nopvp=True, side=side).unlink(missing_ok=True)
                continue
            t0 = time.time()
            r2 = GT.make(s["cls"], s["spec"], tier, s["entry"], tal, s["build"], repo, db, zones, a, nopvp=True, side=side, full_set=full)
            made[k] = dict(keep(r2), minutes=round((time.time() - t0) / 60, 1))
            print(f"  {s['cls']} {s['spec']} {GL.LABEL[tier]} without PvP, {side}: {r2.get('chosen')} ({r2.get('chosen_source')}), "
                  f"{made[k]['minutes']} min", flush=True)
    update_record(s, lambda rec: ([rec["gear"].pop(k, None) for k in stale], rec["gear"].update(made),
                                  rec.setdefault("lists", {}).update(rules=GL.RULES)))
    mark(st, s, sk("nopvp"))


def rank_variant(s, repo, db, zones, a, st):
    """The "if you have the rank" variant of each True list (2026-11-23b; the user's approval of the audit session's rule 1: honor-rank
    gear "is not in the main set. It appears as a short 'if you have the rank' variant under the list: only the slots it changes, both
    sides' item names, and the DPS it adds, from a make with rank gear allowed"; no side makes for it: rank items are stat twins across
    the sides). A make with rank gear allowed (gear_tiers.make(rank=True): the main set competes, so the variant is never below it),
    raced against the main set on the same fights (the confirm budget, seeds 1 and 2) when it changes a slot. The record keeps
    gear["<tier>-rank"] and lists.rank_variant {tier: {slots: [{slot, item, name, main_item, main_name, faction?}], dps, fights, gain}};
    a slot's faction alternative (the other side's twin) comes from the make's list fields."""
    tal = talents_of(s, repo)
    entry = R.SPECS[s["cls"]][s["entry"]]
    made, rv = {}, {}
    for tier in half(("prebis", "bis")):
        rec = json.load(open(s["record"], encoding="utf-8"))
        g = (rec.get("gear") or {}).get(tier) or {}
        if not (g.get("gear") and (ROOT / g["gear"]).exists()):
            rv[tier] = {"why": "no main set file"}
            continue
        main = GT.norm17(set_items(ROOT / g["gear"]))
        t0 = time.time()
        c = carried(s, f"{tier}-rank", tier, repo, db, zones, rank=True)
        if c:   # the pushed rank set; its gain over the main set is raced again below
            r = dict(c, items=set_items(GT.set_path(s["cls"], s["spec"], tier, rank=True)))
        else:
            r = GT.make(s["cls"], s["spec"], tier, s["entry"], tal, s["build"], repo, db, zones, a, rank=True, full_set=main)
        made[f"{tier}-rank"] = dict(c or keep(r), minutes=round((time.time() - t0) / 60, 1))
        made_set = GT.norm17(r["items"])
        # only what rank gear changes (2026-11-23b, the test on Frost: a full make also moved slots rank gear has nothing to do with): the
        # main set with the make's honor-rank items swapped in, a two-handed rank weapon taking the off hand with it and a rank off hand
        # beside the main set's two-hander taking the make's main hand
        ctx = GT.rules_ctx(zones, repo)
        rank_only = lambda iid: bool(iid) and iid in db and tier not in GL.lists_of(db[iid], ctx) and f"{tier}-rank" in GL.lists_of(db[iid], ctx)  # noqa: E731
        rslots = [i for i in range(17) if rank_only(made_set[i].get("id"))]
        new = [dict(x) for x in main]
        for i in rslots:
            new[i] = dict(made_set[i])
        if 14 in rslots and (db.get(made_set[14].get("id")) or {}).get("handType") == 4:
            new[15] = {}
        if 15 in rslots and (db.get(main[14].get("id")) or {}).get("handType") == 4:
            new[14] = dict(made_set[14])
        bad = GT.list_guard(new, tier, db, zones, repo, cls=s["cls"], rank=True)
        if bad:
            raise SystemExit(f"make_lists: FATAL {s['cls']} {s['spec']} {tier}-rank: the main set with the rank items breaks the rule: " + "; ".join(bad))
        changed = [i for i in range(17) if (main[i].get("id") or 0) != (new[i].get("id") or 0)]
        made[f"{tier}-rank"]["made_set_slots"] = [i for i in range(17) if (main[i].get("id") or 0) != (made_set[i].get("id") or 0)]
        # the file and the record hold the set the page describes (the main set with the rank items), not the make's own set
        rp = GT.set_path(s["cls"], s["spec"], tier, rank=True)
        rp.write_text(json.dumps({"items": new, "list": GL.LABEL.get(tier, tier), "rules": GL.RULES, "rank": True,
                                  "made": f"the main {GL.LABEL.get(tier, tier)} set with the honor-rank items of a make with rank gear allowed "
                                          f"(slots {changed})"}, indent=1) + "\n", encoding="utf-8")
        made[f"{tier}-rank"].update(names=[(db.get(x.get("id")) or {}).get("name") if x.get("id") else None for x in new],
                                    gear=rp.relative_to(ROOT).as_posix(), chosen_source="the main set with the make's honor-rank items")
        res = {}
        if changed:
            sets = {"main": main, "rank": new}
            for seed in (1, 2):
                rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in sets.items()],
                                                     a.confirm, seed, "raid"), f"rank-{s['cls']}-{GT.SM.slug(s['spec'])}-{tier}-{seed}")
                res[seed] = {x: round((rows.get(x) or {}).get("dps") or 0.0, 2) for x in sets}
        alts = {(int(x.get("slot", -1)), x.get("item")): x for x in r.get("faction_alternatives") or []}
        slots = []
        for i in changed:
            iid = new[i].get("id")
            fa = alts.get((i, iid))
            slots.append({"slot": i, "item": iid, "name": (db.get(iid) or {}).get("name"), "main_item": main[i].get("id"),
                          "main_name": (db.get(main[i].get("id")) or {}).get("name"),
                          **({"faction": {k: fa.get(k) for k in ("faction", "for", "alternative", "alternative_name", "how")}} if fa else {})})
        gain = (sum(res[sd]["rank"] / res[sd]["main"] for sd in res if res[sd]["main"]) / len(res) - 1) if res else 0.0
        rv[tier] = {"slots": slots, "dps": res, "fights": a.confirm, "gain": round(gain, 4), "gear": made[f"{tier}-rank"].get("gear"),
                    "minutes": made[f"{tier}-rank"]["minutes"]}
        print(f"  {s['cls']} {s['spec']} {GL.LABEL[tier]}, if you have the rank: " + (f"{len(slots)} slots, {gain:+.2%} "
              f"({res[1]['rank']} / {res[2]['rank']} against {res[1]['main']} / {res[2]['main']})" if slots else "the main set") +
              f", {rv[tier]['minutes']} min", flush=True)
    update_record(s, lambda rec: (rec["gear"].update(made), rec.setdefault("lists", {}).update(
        rank_variant={**((rec.get("lists") or {}).get("rank_variant") or {}), **rv}, rules=GL.RULES)))
    mark(st, s, sk("rank"), variants={k: len(v.get("slots") or []) for k, v in rv.items()})


def redescribe(s, g, new, tier, db, zones, repo, how, race):
    """The record entry of a set a feedback put in the file (2026-11-23): the list fields on the new items, names and item level, the hit
    report and the set check of the new set (the simulator's sheet), the chosen source, the race, and the set before the feedback."""
    import stats_bench as SB
    pool = GT.pool_of(tier.split("-")[0], zones, repo)
    lf = GT.list_fields(s["cls"], new, g.get("weights") or {}, tier.split("-")[0], db, zones, repo, pool)
    its = [x for x in GT.norm17(new) if x and x.get("id") in db]
    ilvl = round(sum(db[x["id"]]["scalingOptions"]["0"].get("ilvl", 0) for x in its) / max(1, len(its)), 1)
    try:
        hit = SB.hit_report(s["cls"], s["spec"], R.SPECS[s["cls"]][s["entry"]], repo, talents_of(s, repo), GT.norm17(new), "raid",
                            bench_cfg=G.bench_cfg)
    except SystemExit as ex:
        hit = {"error": str(ex)[:300]}
    sc = GT.set_check(new, db, repo, hit.get("sets") if "error" not in hit else None)
    return dict({k: v for k, v in g.items() if k not in ("before_feedback", "confirm_margin")}, **lf, ilvl=ilvl, hit=hit, set_check=sc,
                names=[db.get(x.get("id"), {}).get("name") if x and x.get("id") else None for x in GT.norm17(new)],
                chosen=how, chosen_source=how, feedback_race=race,
                before_feedback={k: g.get(k) for k in ("chosen", "chosen_source", "names", "ilvl") if k in g})


def above_in_pool(s, k, above, shown, weights, db, zones, repo):
    """The list above's set swapped into list `k`'s pool (pool_swap from `shown`; an enchant `k` does not allow falls back to the shown set's
    enchant on the same item, else none): (items, why not) for the check's challenger and the top-down feedback (2026-11-23)."""
    pool = GT.pool_of(k, zones, repo)
    _, _, greedy = G.class_picker(repo, s["cls"], db, pool)
    shown = GT.norm17(shown)
    sw, _ = GT.pool_swap(GT.norm17(above), weights or {}, greedy, db, pool, shown)
    sw = [dict(x) for x in GT.norm17(sw)]
    for i, x in enumerate(sw):
        if x.get("enchant") and not GT.enchant_allowed(x["enchant"], G.SLOT_TYPE[i], k, zones):
            e2 = shown[i].get("enchant") if shown[i].get("id") == x.get("id") else None
            sw[i] = {"id": x["id"], **({"enchant": e2} if e2 else {})}
    bad = GT.list_guard(sw, k, db, zones, repo, cls=s["cls"])
    if bad:
        return None, "breaks the list's rule after the swap: " + "; ".join(bad)[:200]
    if [y.get("id") for y in sw] == [y.get("id") for y in shown]:
        return None, "the same items as the shown set"
    return sw, None


def down(s, repo, db, zones, a, st, after_sides=False):
    """The top-down feedback (see the module's phase list): True BiS into True Pre-BiS's pool, then True Pre-BiS into Easy's.
    after_sides (2026-11-24, the audit session's ruling on the missed Survival set): run again from sides() when the side feedback changed
    a list above Easy. The down phase runs before the sides, so a True BiS set the side feedback took was never fed down: hunter
    Survival's True BiS took its Alliance set (978.5 / 977.8 against 974.2 / 974.5) after the down feedback had raced the full set in
    True Pre-BiS's pool (962.8 / 962.0 against 964.9 / 964.1, not taken), and the phase check then found the new set in that pool 0.9%
    ahead (973.2 / 972.6). Marked only when it changes a set: the mark makes the spec's nopvp, sides, check and rank steps stale (done()),
    so the next run makes them again from the new set."""
    tal = talents_of(s, repo)
    entry = R.SPECS[s["cls"]][s["entry"]]
    fb, changed = {}, False
    for ab, k in (("bis", "prebis"), ("prebis", "dungeon")):
        rec = json.load(open(s["record"], encoding="utf-8"))
        g, ga = (rec.get("gear") or {}).get(k) or {}, (rec.get("gear") or {}).get(ab) or {}
        if not (g.get("gear") and ga.get("gear") and (ROOT / g["gear"]).exists() and (ROOT / ga["gear"]).exists()):
            fb[k] = {"why": "no set file"}
            continue
        shown = set_items(ROOT / g["gear"])
        cand, why = above_in_pool(s, k, set_items(ROOT / ga["gear"]), shown, g.get("weights") or ga.get("weights"), db, zones, repo)
        if why:
            fb[k] = {"why": why}
            continue
        sets = {"shown": GT.norm17(shown), "above": cand}
        res = {}
        for seed in (1, 2):
            rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in sets.items()],
                                                 a.confirm, seed, "raid"), f"downfb-{s['cls']}-{GT.SM.slug(s['spec'])}-{k}-{seed}")
            res[seed] = {x: round((rows.get(x) or {}).get("dps") or 0.0, 2) for x in sets}
        win = all(res[sd]["above"] > res[sd]["shown"] * (1 + FEEDBACK_BAR) for sd in (1, 2))
        race = {"fights": a.confirm, "dps": res, "taken": bool(win)}
        fb[k] = race
        print(f"  {s['cls']} {s['spec']} {GL.LABEL[k]}: the {GL.LABEL[ab]} set in this pool {res[1]['above']} / {res[2]['above']} against "
              f"{res[1]['shown']} / {res[2]['shown']}" + (": taken" if win else ""), flush=True)
        if win:
            p_ = ROOT / g["gear"]
            how = (f"the list above's set, in this pool (the {GL.LABEL[ab]} set swapped into {GL.LABEL[k]}'s pool"
                   + (", fed down again after the side feedback changed a list" if after_sides else "") + ")")
            p_.write_text(json.dumps({"items": cand, "list": GL.LABEL.get(k, k), "rules": GL.RULES,
                                      "feedback": f"{how}, ahead on both seeds ({res[1]['above']} / {res[2]['above']} against "
                                                  f"{res[1]['shown']} / {res[2]['shown']}, {a.confirm} fights)"}, indent=1) + "\n",
                          encoding="utf-8")
            new_entry = redescribe(s, g, cand, k, db, zones, repo, how, race)
            update_record(s, lambda r, k=k, ne=new_entry: r["gear"].__setitem__(k, ne))
            changed = True
    if after_sides:
        update_record(s, lambda r: r.setdefault("lists", {}).update(down_feedback_after_sides=fb))
    else:
        update_record(s, lambda r: r.setdefault("lists", {}).update(down_feedback=fb))
    if changed:
        run([str(HERE / "pick_tiers.py"), s["cls"], s["spec"], "--entry", s["entry"], "--build", s["build"]], f"{s['spec']}'s race")
    if changed and ONLY:   # a list of the first half moved: its no-PvP, side and rank steps are stale (a "moved" step never makes itself stale)
        mark(st, s, "moved@prebis", by="down")
    if changed or not after_sides:
        mark(st, s, "down", changed=changed, **({"after_sides": True} if after_sides else {}))
    if changed and after_sides:
        print(f"  {s['cls']} {s['spec']}: the down feedback after the sides changed a list: its no-PvP, side, check and rank steps are "
              f"stale and are made again on the next run", flush=True)
    return changed


def pair_enchants(s, repo, db, zones, a, tiers=LISTS):
    """One enchant per slot across a list's two side sets (2026-11-24, the audit session's page read item 6: Survival's True BiS legs
    carried Arcanum of Rapidity on the Alliance set and another arcanum on the Horde set; the Elemental/Enhancement hybrid's Easy sets
    the same item with two enchants in two slots). Each side's make chooses its enchants on one seed and checks them only against the
    full set (gear_tiers.enchant_consistency), so near-ties fall either way. For every slot where the two side sets differ in enchant,
    each side races its set with the other side's enchant there (seeds 1 and 2, the confirm's fights); the enchant with the higher sum
    over both sides and both seeds goes on both. Rewrites the side files; returns {"<tier>-<side>": note}."""
    tal = talents_of(s, repo)
    entry = R.SPECS[s["cls"]][s["entry"]]
    notes = {}
    for tier in tiers:
        pa, ph = (GT.set_path(s["cls"], s["spec"], tier, side=x) for x in SIDES)
        if not (pa.exists() and ph.exists()):
            continue
        A, H = GT.norm17(set_items(pa)), GT.norm17(set_items(ph))
        slots = [i for i in range(17) if A[i].get("id") and H[i].get("id") and A[i].get("enchant") != H[i].get("enchant")
                 and all(e is None or GT.enchant_allowed(e, G.SLOT_TYPE[i], tier, zones) for e in (A[i].get("enchant"), H[i].get("enchant")))]
        if not slots:
            continue

        def put(items, i, e):
            v = [dict(x) for x in items]
            v[i] = {k: x for k, x in v[i].items() if k != "enchant"}
            if e:
                v[i]["enchant"] = e
            return v
        sets = {"A": A, "H": H}
        for i in slots:
            sets[f"A{i}"], sets[f"H{i}"] = put(A, i, H[i].get("enchant")), put(H, i, A[i].get("enchant"))
        res = {}
        for seed in (1, 2):
            rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": k, "talents": tal, "gear_json": {"items": v}} for k, v in sets.items()],
                                                 a.confirm, seed, "raid"), f"pairench-{s['cls']}-{GT.SM.slug(s['spec'])}-{tier}-{seed}")
            res[seed] = {k: round((rows.get(k) or {}).get("dps") or 0.0, 2) for k in sets}
        rows_ = []
        for i in slots:
            ea, eh = A[i].get("enchant"), H[i].get("enchant")
            with_a = sum(res[sd]["A"] + res[sd][f"H{i}"] for sd in (1, 2))
            with_h = sum(res[sd][f"A{i}"] + res[sd]["H"] for sd in (1, 2))
            win = ea if with_a >= with_h else eh
            A, H = put(A, i, win), put(H, i, win)
            # (2026-11-24, the audit session's ruling 4) which side's enchant won, the four numbers per seed, and a close call when the
            # sums differ by less than the lists' close-call line
            four = {sd: {"alliance_set_alliance_enchant": res[sd]["A"], "alliance_set_horde_enchant": res[sd][f"A{i}"],
                         "horde_set_alliance_enchant": res[sd][f"H{i}"], "horde_set_horde_enchant": res[sd]["H"]} for sd in (1, 2)}
            rows_.append({"slot": i, "alliance": ea, "horde": eh, "taken": win, "won": "alliance" if win == ea else "horde",
                          "sum_alliance_enchant": round(with_a, 2), "sum_horde_enchant": round(with_h, 2), "numbers": four,
                          "close_call": bool(abs(with_a - with_h) < GT.CLOSE_CALL * min(with_a, with_h))})
            print(f"  {s['cls']} {s['spec']} {GL.LABEL[tier]} slot {i}: enchants {ea} (Alliance) / {eh} (Horde): {win} on both "
                  f"({with_a:.1f} against {with_h:.1f}, both sides, seeds 1 and 2)", flush=True)
        for side, items, p in (("Alliance", A, pa), ("Horde", H, ph)):
            bad = GT.list_guard(items, tier, db, zones, repo, side=side, cls=s["cls"])
            if bad:
                raise SystemExit(f"make_lists: the paired enchants break {GL.LABEL[tier]} {side}'s rule: " + "; ".join(bad))
            d = json.load(open(p, encoding="utf-8"))
            d["items"] = items
            d["pair_enchants"] = "one enchant per slot across the two side sets (make_lists.pair_enchants, 2026-11-24)"
            p.write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
            notes[f"{tier}-{side.lower()}"] = {"fights": a.confirm, "dps": res, "slots": rows_}
    return notes


def sides(s, repo, db, zones, ctx, a, st):
    tal = talents_of(s, repo)
    entry = R.SPECS[s["cls"]][s["entry"]]
    made, skipped, feedback = {}, {}, {}
    for tier in half(LISTS):
        p = GT.set_path(s["cls"], s["spec"], tier)
        full = set_items(p)
        if not full:
            skipped[tier] = "no set file"
            continue
        of = one_faction(full, db, ctx)
        if not of:
            skipped[tier] = "the set holds no one-faction item: one set serves both sides"
            print(f"  {s['cls']} {s['spec']} {GL.LABEL[tier]}: no one-faction item, no side sets", flush=True)
            continue
        for side in SIDES:
            t0 = time.time()
            c = carried(s, f"{tier}-{side.lower()}", tier, repo, db, zones, side=side)
            if c:
                made[f"{tier}-{side.lower()}"] = dict(c, minutes=round((time.time() - t0) / 60, 1))
                continue
            r = GT.make(s["cls"], s["spec"], tier, s["entry"], tal, s["build"], repo, db, zones, a, side=side, full_set=full)
            made[f"{tier}-{side.lower()}"] = dict(keep(r), minutes=round((time.time() - t0) / 60, 1))
            print(f"  {s['cls']} {s['spec']} {GL.LABEL[tier]} {side}: {r.get('chosen')} ({r.get('chosen_source')}), "
                  f"{made[f'{tier}-{side.lower()}']['minutes']} min", flush=True)
    for k_, v_ in pair_enchants(s, repo, db, zones, a, [t for t in half(LISTS) if f"{t}-alliance" in made]).items():   # (2026-11-24)
        made[k_]["pair_enchants"] = v_
    # the side feedback, from the bottom list up
    changed = False
    lower_changed = None
    took = {}
    for tier in half(LISTS):
        p = GT.set_path(s["cls"], s["spec"], tier)
        full = set_items(p)
        if not full:
            continue
        rivals = {}
        for side in SIDES:
            sp_ = GT.set_path(s["cls"], s["spec"], tier, side=side)
            if f"{tier}-{side.lower()}" in made and sp_.exists():
                rivals[f"the {side} set"] = set_items(sp_)
        if lower_changed:   # the ladder: a changed lower set races this list's set too
            rivals[f"the {GL.LABEL[lower_changed[0]]} set (changed)"] = lower_changed[1]
        if not rivals:
            continue
        sets = {"full": full, **rivals}
        res = {}
        for seed in (1, 2):
            rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": k, "talents": tal, "gear_json": {"items": v}} for k, v in sets.items()],
                                                 a.confirm, seed, "raid"), f"sidefb-{s['cls']}-{GT.SM.slug(s['spec'])}-{tier}-{seed}")
            res[seed] = {k: round((rows.get(k) or {}).get("dps") or 0.0, 2) for k in sets}
        wins = [k for k in rivals if all(res[sd][k] > res[sd]["full"] * (1 + FEEDBACK_BAR) for sd in (1, 2))]
        best = max(wins, key=lambda k: res[1][k] + res[2][k]) if wins else None
        feedback[tier] = {"fights": a.confirm, "dps": res, "taken": best}
        if best:
            new = sets[best]
            bad = GT.list_guard(new, tier, db, zones, repo, cls=s["cls"])
            if bad:
                raise SystemExit(f"make_lists: {best} for {GL.LABEL[tier]} breaks the list's rule: " + "; ".join(bad))
            p.write_text(json.dumps({"items": new, "list": GL.LABEL.get(tier, tier), "rules": GL.RULES,
                                     "feedback": f"{best}, ahead of the list's own set on both seeds ({res[1][best]} / {res[2][best]} "
                                                 f"against {res[1]['full']} / {res[2]['full']}, {a.confirm} fights)"}, indent=1) + "\n",
                         encoding="utf-8")
            changed, lower_changed = True, (tier, new)
            took[tier] = (best, new, {"fights": a.confirm, "dps": {sd: {"full": res[sd]["full"], best: res[sd][best]} for sd in (1, 2)}})
            print(f"  {s['cls']} {s['spec']} {GL.LABEL[tier]}: takes {best} ({res[1][best]} / {res[2][best]} against "
                  f"{res[1]['full']} / {res[2]['full']})", flush=True)
        else:
            lower_changed = None
    def rewrite(rec):
        # after a take the record describes the set in the file (the audit session: pages and gear_links read records); the set before
        # the feedback stays under before_feedback; gear_check checks every list's record against its file
        for tier, (best, new, race) in took.items():
            g = rec["gear"].get(tier) or {}
            rec["gear"][tier] = dict(redescribe(s, g, new, tier, db, zones, repo, f"the side feedback: {best}", race), side_feedback=race)
    update_record(s, lambda rec: (rewrite(rec), rec["gear"].update(made), rec.setdefault("lists", {}).update(
        rules=GL.RULES,
        skipped={**{k: v for k, v in ((rec.get("lists") or {}).get("skipped") or {}).items() if k not in half(LISTS)}, **skipped},
        side_feedback={**{k: v for k, v in ((rec.get("lists") or {}).get("side_feedback") or {}).items() if k not in half(LISTS)}, **feedback},
        feedback_cause="the weapon passes depend on their order (main hand, off hand, ranged, main hand again), and a side's make can "
                       "reach a better set than the full list's")))
    if changed:
        run([str(HERE / "pick_tiers.py"), s["cls"], s["spec"], "--entry", s["entry"], "--build", s["build"]], f"{s['spec']}'s race")
    mark(st, s, sk("sides"), changed=changed)
    if any(t_ in took for t_ in ("prebis", "bis")):   # (2026-11-24) a list above Easy changed: feed it down again (see down())
        down(s, repo, db, zones, a, st, after_sides=True)


PHASE_KEYS = {"lists": ("dungeon", "prebis", "bis"), "down": (), "pairs": (), "nopvp": ("prebis-nopvp", "bis-nopvp"),
              "sides": tuple(f"{t}-{s}" for t in LISTS for s in ("alliance", "horde")), "rank": ("prebis-rank", "bis-rank")}


def nopvp_factions(sp, st):
    """The no-PvP sets' one-faction items whose other-side alternative is not a stat twin (the audit session, 2026-11-23: a slot-by-slot
    alternative found by the weights is not a tested set); the count decides whether they get side makes in the second pass."""
    rows = []
    for s in sp:
        rec = json.load(open(s["record"], encoding="utf-8"))
        for k in ("prebis-nopvp", "bis-nopvp"):
            for x in ((rec.get("gear") or {}).get(k) or {}).get("faction_alternatives") or []:
                twin = x.get("alternative") and x.get("value") is not None and abs((x.get("alternative_value") or 0) - x["value"]) < 0.01
                if not twin:   # a stat twin (same stats, so the same value by the weights) is the same set on the other side
                    rows.append({"class": s["cls"], "spec": s["spec"], "list": k, "slot": x.get("slot"), "item": x.get("name"),
                                 "for": x.get("for"), "alternative": x.get("alternative_name"), "how": x.get("how")})
    st["nopvp-factions"] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "rules": GL.RULES, "rows": rows}
    save_state(st)
    print(f"== no-PvP sets' one-faction items with no stat twin on the other side: {len(rows)}" + "".join(
        f"\n   {r['class']} {r['spec']} {r['list']} slot {r['slot']}: {r['item']} -> {r['for']}: {r['alternative']} ({r['how']})" for r in rows),
        flush=True)
    return rows


PREV_DIR = HERE.parent / "deep-runs" / "lists-prev"
CHECK_ITERS, MISS = 10000, 0.005   # pick_tiers' fights; a shown set this far behind a challenger on both seeds is a miss


def page_files():
    """{path}: every set file a record the pages read names (the ML records' gear entries, the tanks' and healers' records)."""
    out = set()

    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == "gear" and isinstance(v, str) and v.endswith(".gear.json"):
                    out.add((ROOT / v).resolve())
                else:
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    for f in list(ML.glob("*.json")) + [HERE / "tank-gear.json", HERE.parent / "heallab" / "heal-gear.json"]:
        if f.exists():
            walk(json.load(open(f, encoding="utf-8")))
    return out


def snapshot(st):
    """The page files as they stand before the first make (once per run of the lists: kept across resumes), for the missed-set check."""
    if st.get("prev-snapshot", {}).get("rules") == GL.RULES and PREV_DIR.exists():
        return
    PREV_DIR.mkdir(parents=True, exist_ok=True)
    n = 0
    for p in page_files():
        if p.exists():
            (PREV_DIR / p.name).write_bytes(p.read_bytes())
            n += 1
    st["prev-snapshot"] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "rules": GL.RULES, "dir": str(PREV_DIR), "files": n}
    save_state(st)
    print(f"== snapshot: {n} page set files copied to {PREV_DIR} before the makes", flush=True)


def above_with_own_slots(k, above, shown, db, zones, repo, cls):
    """(2026-11-24, the audit session's page read item 7) the list above's set with every item list `k`'s pool does not allow replaced by
    `k`'s own item in that slot, its enchant with it; an enchant `k` does not allow falls back to the shown set's on the same item, else
    none. (items, why not). The greedy swap (above_in_pool) picks a slot's replacement by the weights; this one keeps the list's own
    choice, so a True Pre-BiS set that differs from True BiS outside its raid slots is caught (Frost's head, Survival's five slots)."""
    pool = GT.pool_of(k, zones, repo)
    above, shown = GT.norm17(above), GT.norm17(shown)
    out = []
    for i in range(17):
        x = above[i]
        it = db.get(x.get("id")) if x.get("id") else None
        out.append(dict(shown[i]) if x.get("id") and (it is None or not pool(it)) else dict(x))
    for i, x in enumerate(out):
        if x.get("enchant") and not GT.enchant_allowed(x["enchant"], G.SLOT_TYPE[i], k, zones):
            e2 = shown[i].get("enchant") if shown[i].get("id") == x.get("id") else None
            out[i] = {"id": x["id"], **({"enchant": e2} if e2 else {})}
    bad = GT.list_guard(out, k, db, zones, repo, cls=cls)
    if bad:
        return None, "breaks the list's rule: " + "; ".join(bad)[:200]
    if [(y.get("id"), y.get("enchant")) for y in out] == [(y.get("id"), y.get("enchant")) for y in shown]:
        return None, "the same set as the shown one"
    return out, None


def missed_sets(s, repo, db, zones, st, adopt=False):
    """Each of the spec's three lists against its best known positive (as its make raced it) and its previous set (the snapshot, when it
    passes the list's rule), on pick_tiers' fights: the page's pick, a full raid, 10,000 fights, seeds 1 and 2. A shown set 0.5% behind
    a challenger on both seeds is a miss: printed, kept in the record (gear[list].miss_check) and the state file."""
    tal = talents_of(s, repo)
    entry = R.SPECS[s["cls"]][s["entry"]]
    rec = json.load(open(s["record"], encoding="utf-8"))
    out, misses, adopted = {}, [], []
    for k in LISTS:
        g = (rec.get("gear") or {}).get(k) or {}
        if not g.get("gear") or not (ROOT / g["gear"]).exists():
            continue
        sets = {"shown": set_items(ROOT / g["gear"])}
        why = {}
        kps = [x for x in (g.get("known_positives") or []) if isinstance(x, dict) and x.get("items")]
        if kps:
            kb = max(kps, key=lambda x: (x.get("seed2") or 0.0, x.get("seed1") or 0.0))
            sets[f"known: {kb['name']}"] = kb["items"]
        else:
            why["known"] = "no known positive raced in the make"
        ab = {"dungeon": "prebis", "prebis": "bis"}.get(k)   # (2026-11-23, the audit session's item 6) the list above's set in this pool
        ga = (rec.get("gear") or {}).get(ab) or {} if ab else {}
        if ga.get("gear") and (ROOT / ga["gear"]).exists():
            sw, w_ = above_in_pool(s, k, set_items(ROOT / ga["gear"]), sets["shown"], g.get("weights") or ga.get("weights"), db, zones, repo)
            if w_:
                why["above"] = w_
            else:
                sets[f"the {GL.LABEL[ab]} set in this list's pool"] = sw
            ow, w2 = above_with_own_slots(k, set_items(ROOT / ga["gear"]), sets["shown"], db, zones, repo, s["cls"])
            if w2:
                why["above_own_slots"] = w2
            elif not any([(y.get("id"), y.get("enchant")) for y in GT.norm17(v)] == [(y.get("id"), y.get("enchant")) for y in ow]
                         for v in sets.values()):
                sets[f"the {GL.LABEL[ab]} set with this list's items in the slots it does not allow"] = ow
        pp = PREV_DIR / pathlib.Path(g["gear"]).name
        if pp.exists():
            prev = set_items(pp)
            bad = GT.list_guard(GT.norm17(prev), k, db, zones, repo, cls=s["cls"])
            if bad:
                why["previous"] = "breaks the list's rule: " + "; ".join(bad)[:200]
            elif [x.get("id") for x in GT.norm17(prev)] != [x.get("id") for x in GT.norm17(sets["shown"])]:
                sets["previous"] = prev
            else:
                why["previous"] = "the same items as the shown set"
        else:
            why["previous"] = "no previous set"
        res = {}
        if sets:   # (2026-11-24, the audit session's page read item 3) the shown set alone too: its numbers are the page's list numbers
            for seed in (1, 2):
                rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": x, "talents": tal, "gear_json": {"items": v}} for x, v in sets.items()],
                                                     CHECK_ITERS, seed, "raid"), f"missed-{s['cls']}-{GT.SM.slug(s['spec'])}-{k}-{seed}")
                res[seed] = {x: round((rows.get(x) or {}).get("dps") or 0.0, 1) for x in sets}
            for x in sets:
                if x != "shown" and all(res[sd][x] > res[sd]["shown"] * (1 + MISS) for sd in (1, 2)):
                    misses.append(f"{s['cls']} {s['spec']} {GL.LABEL[k]}: {x} ahead of the shown set, "
                                  + " / ".join(f"{res[sd][x]} against {res[sd]['shown']}" for sd in (1, 2)))
        out[k] = {"fights": CHECK_ITERS, "dps": res, "not_raced": why, "at": datetime.datetime.now().isoformat(timespec="seconds")}
        if adopt and res:   # (2026-11-24, the audit session's rulings) a challenger from the list above, wholly in the list's pool
            # (list_guard), ahead on both seeds here is raced again at the confirm budget: taken at CLOSE_CALL (0.2%) or more on both
            # seeds (a list claims to be the best set of its pool: its own close-call line, not the 0.5% pick bar); ahead on both but
            # under 0.2% on either, a close call on the list (miss_check.close_call), not taken
            ahead = [x for x in sets if x not in ("shown", "previous") and not x.startswith("known: ")
                     and all(res[sd][x] > res[sd]["shown"] for sd in (1, 2))]
            if ahead:
                x = max(ahead, key=lambda y: res[1][y] + res[2][y])
                new = GT.norm17(sets[x])
                conf = GT.args_ns().confirm
                cr = {}
                for sd in (1, 2):
                    rows = G.run_bench(repo, G.bench_cfg(entry, repo, [{"label": y, "talents": tal, "gear_json": {"items": v}} for y, v in
                                                                       (("shown", sets["shown"]), (x, new))], conf, sd, "raid"),
                                       f"adopt-{s['cls']}-{GT.SM.slug(s['spec'])}-{k}-{sd}")
                    cr[sd] = {y: round((rows.get(y) or {}).get("dps") or 0.0, 2) for y in ("shown", x)}
                gain = {sd: cr[sd][x] / cr[sd]["shown"] - 1 for sd in (1, 2)}
                shown_n = GT.norm17(sets["shown"])
                slots = [i for i in range(17) if (new[i].get("id"), new[i].get("enchant")) != (shown_n[i].get("id"), shown_n[i].get("enchant"))]
                race = {"fights": conf, "dps": cr, "slots": slots}
                if all(v >= GT.CLOSE_CALL for v in gain.values()):
                    bad = GT.list_guard(new, k, db, zones, repo, cls=s["cls"])
                    if bad:
                        raise SystemExit(f"make_lists: the phase check's {x} for {GL.LABEL[k]} breaks the list's rule: " + "; ".join(bad))
                    how = (f"the phase check: {x}, ahead of the list's own set on both seeds ({cr[1][x]} / {cr[2][x]} against "
                           f"{cr[1]['shown']} / {cr[2]['shown']}, {conf} fights; slots {slots})")
                    p_ = ROOT / g["gear"]
                    p_.write_text(json.dumps({"items": new, "list": GL.LABEL.get(k, k), "rules": GL.RULES, "feedback": how}, indent=1) + "\n",
                                  encoding="utf-8")
                    ne = redescribe(s, json.load(open(s["record"], encoding="utf-8"))["gear"][k], new, k, db, zones, repo, how, race)
                    update_record(s, lambda r, k=k, ne=ne: r["gear"].__setitem__(k, ne))
                    adopted.append((k, x))
                    out[k]["adopted"] = dict(race, challenger=x)
                    print(f"  ADOPTED {s['cls']} {s['spec']} {GL.LABEL[k]}: {how}", flush=True)
                else:
                    out[k]["close_call"] = dict(race, challenger=x, gain={sd: round(v, 5) for sd, v in gain.items()})
                    print(f"  CLOSE CALL {s['cls']} {s['spec']} {GL.LABEL[k]}: {x} {cr[1][x]} / {cr[2][x]} against {cr[1]['shown']} / "
                          f"{cr[2]['shown']} ({conf} fights): not taken", flush=True)
    update_record(s, lambda r: [r["gear"][k].update(miss_check=v) for k, v in out.items()])
    mark(st, s, "check", misses=misses)
    if adopted:   # the spec's no-PvP, side, pairs, check and rank steps are made again from the new set on the next run (done())
        run([str(HERE / "pick_tiers.py"), s["cls"], s["spec"], "--entry", s["entry"], "--build", s["build"]], f"{s['spec']}'s race")
        mark(st, s, "down", adopted_by_check=[f"{k}: {x}" for k, x in adopted])
    for m in misses:
        print(f"  MISS {m}", flush=True)
    return misses


def close_calls(sp, phase, st, header=True):
    """The phase's close calls (the audit session's budget ruling, 2026-11-23): makes whose chosen set led the best set that lost on the
    confirm by less than gear_tiers.CLOSE_CALL with other items, neither a ladder tie nor a known-positive tie. They, and only they, are made
    again at the default budgets in the second pass. Printed at the end of the phase and kept in the state file."""
    rows, n = [], 0
    for s in sp:
        if not pathlib.Path(s["record"]).exists():   # a variant's record before its first make
            continue
        rec = json.load(open(s["record"], encoding="utf-8"))
        for k in PHASE_KEYS[phase]:
            g = (rec.get("gear") or {}).get(k)
            if not g:
                continue
            n += 1
            cm = g.get("confirm_margin") or {}
            if cm.get("close_call"):
                rows.append({"class": s["cls"], "spec": s["spec"], "list": k, "chosen": g.get("chosen"), "over": cm.get("over"),
                             "margin": cm.get("margin"), "budget": g.get("budget")})
    if not header:
        return rows
    st[f"close-calls|{phase}"] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "rules": GL.RULES, "makes": n, "rows": rows}
    save_state(st)
    print(f"== close calls after phase {phase}: {len(rows)} of {n} makes" + "".join(
        f"\n   {r['class']} {r['spec']} {r['list']}: {r['chosen']} over {r['over']} by {r['margin']:+.3%}" for r in rows), flush=True)
    warn = []
    for s in sp:   # the set-bonus check (gear_tiers.set_check): the simulator's sheet against the parser, per made set
        rec = json.load(open(s["record"], encoding="utf-8"))
        for k in PHASE_KEYS[phase]:
            sc = ((rec.get("gear") or {}).get(k) or {}).get("set_check") or {}
            if sc.get("warning"):
                warn.append(f"{s['cls']} {s['spec']} {k}: {sc['warning']}")
    st[f"set-check|{phase}"] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "rules": GL.RULES, "warnings": warn}
    save_state(st)
    print(f"== set-bonus check after phase {phase}: {len(warn)} warnings" + "".join(f"\n   {x}" for x in warn), flush=True)
    near = []
    for s in sp:   # unsimulated set bonuses (2026-11-23): the made sets one piece short of a plain-stat bonus the simulator lacks
        rec = json.load(open(s["record"], encoding="utf-8"))
        for k in PHASE_KEYS[phase]:
            for u in (((rec.get("gear") or {}).get(k) or {}).get("set_check") or {}).get("unsimulated") or []:
                for b in u.get("one_short") or []:
                    near.append(f"{s['cls']} {s['spec']} {k}: {u['set']} ({u['worn']} worn; {b['pieces']} pc: {b['text'][:90]})")
    st[f"one-short|{phase}"] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "rules": GL.RULES, "rows": near}
    save_state(st)
    print(f"== one piece short of an unsimulated plain-stat set bonus after phase {phase}: {len(near)}"
          + "".join(f"\n   {x}" for x in near), flush=True)
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--spec", nargs="*", default=[])
    ap.add_argument("--phases", default="lists,down,nopvp,tanks-healers,check,rank")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--variant", choices=sorted(VARIANTS), help="(2026-11-30, the audit session's variant design) one weapon variant's True "
                                                             "Pre-BiS set (raidsim/weapon-variants.json), the lists phase only")
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--only", choices=sorted(HALF), help="(2026-12-11) one half of the run: prebis (Easy and True Pre-BiS) or bis (True BiS)")
    ap.add_argument("--carry", action="store_true", help="(2026-12-11) with --only prebis: keep a pushed version set whose main list did "
                    "not move and that passes the checks of carried()")
    ap.add_argument("--no-adopt", action="store_true", help="the check phase reports a missed set without taking it (2026-11-24: by "
                                                             "default a miss from the list above, wholly in the list's pool, is adopted)")
    ap.add_argument("--exclude-fails", help="a play gate's play-fails.json (tonight_1123.sh): the specs whose raid page pick fails the play "
                                            "check are left out, the tanks among them too (2026-11-23, the audit session: their lists wait "
                                            "until the FAIL is fixed and read)")
    a0 = ap.parse_args()
    global ONLY, CARRY
    ONLY, CARRY = a0.only, a0.carry
    if CARRY and (ONLY not in ("prebis", "bis") or not os.environ.get("WOW_FOREVER_BEFORE_DIR")):   # (2026-12-12, stage B: True BiS's versions carried too)
        raise SystemExit("make_lists --carry: only with --only prebis or bis and WOW_FOREVER_BEFORE_DIR (the pushed sets)")
    if ONLY == "prebis" and set(a0.phases.split(",")) & {"down", "check", "tanks-healers"}:
        raise SystemExit("make_lists --only prebis: the phases down, check and tanks-healers need True BiS (--only bis, or no --only)")
    if os.environ.get("WOW_FOREVER_NO_RACIALS") != "1" and not a0.dry_run:   # (2026-11-23) the pages' numbers are made with racials off
        raise SystemExit("make_lists: STOP: WOW_FOREVER_NO_RACIALS is not 1 (the pages' numbers are made with racials off)")
    phases = [p for p in a0.phases.split(",") if p]
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    ctx = GT.rules_ctx(zones, repo)
    if a0.variant:
        v = VARIANTS[a0.variant]
        if phases != ["lists"]:
            raise SystemExit("make_lists --variant: the lists phase only (--phases lists); the passes run after it")
        fam = dict(v["family"], of=v["spec"], key=a0.variant)
        os.environ["WOW_FOREVER_WEAPON_FAMILY"] = json.dumps(fam)   # the subprocesses' gear_opt copies read it at import
        GT.G.WEAPON_FAMILY = fam
        cls_ = a0.variant.split(":")[0]
        sp = [{"cls": cls_, "spec": v["label"], "entry": v["entry"], "build": v["build"], "record": ML / f"{cls_}-{GT.SM.slug(v['label'])}.json",
               "record_best": (v["build"], v["entry"]), "page": False, "mismatch": False, "variant": a0.variant}]
    else:
        sp = specs(a0.classes, a0.spec)
    left, tanks_left = set(), set()
    if a0.exclude_fails:
        fails = json.load(open(a0.exclude_fails, encoding="utf-8"))
        for x in fails.get("page_picks") or []:
            (tanks_left.add(x["class"]) if str(x.get("spec", "")).endswith("(tank)") else left.add((x["class"], x["spec"])))
        sp = [s for s in sp if (s["cls"], s["spec"]) not in left]
    print("== left out (raid page picks failing the play check): " + ("; ".join(f"{c} {s}" for c, s in sorted(left)) or "none")
          + ("; tanks: " + ", ".join(sorted(tanks_left)) if tanks_left else ""), flush=True)
    st = load_state()
    print(f"== make_lists: {len(sp)} specs, phases {phases}, rules {GL.RULES}, budgets {vars(GT.args_ns())}"
          + (f" ({os.environ.get('WOW_FOREVER_GEAR_BUDGET')})" if os.environ.get("WOW_FOREVER_GEAR_BUDGET") else ""), flush=True)
    if a0.dry_run:
        plan(sp, st, a0.fresh, phases, db, ctx)
        return
    norec = [f"{s['cls']} {s['spec']}" for s in sp if s.get("record_best") is None]
    if norec:   # dungeon_tier.py makes Easy Pre-BiS from a spec's ML record: a page spec without one stops the run (2026-11-23)
        raise SystemExit("make_lists: STOP: page specs with no ML record (run pick_tiers.py for them first): " + ", ".join(norec))
    a = GT.args_ns()
    if "lists" in phases and not a0.variant:   # a variant run keeps the lane's snapshot (the "before the lane" competitor)
        snapshot(st)
    for phase in ("lists", "down", "nopvp", "sides", "pairs", "tanks-healers", "check", "rank"):
        if phase not in phases:
            continue
        if phase == "check":
            print("== phase check: the shown sets against their best known positive and their previous set (pick_tiers' fights)", flush=True)
            allm = []
            for s in sp:
                if not done(st, s, "check", a0.fresh):
                    allm += missed_sets(s, repo, db, zones, st, adopt=not a0.no_adopt)
                else:
                    allm += (st.get(key(s, "check")) or {}).get("misses") or []
            st["missed-sets"] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "rules": GL.RULES, "misses": allm}
            save_state(st)
            print(f"== missed sets: {len(allm)}" + "".join(f"\n   {m}" for m in allm), flush=True)
            continue
        if phase == "tanks-healers":
            # the tanks' and healers' sets (2026-11-23): their own makers, Easy Pre-BiS, True Pre-BiS and True BiS in the list pools,
            # list_guard fatal before a set is written, each list taking the list below's set when its own ends below it; not yet
            # theirs: the no-PvP and side sets, the known positives and the hit report; set steps and REWEIGH neither for the healers
            # (the healer lab's own picker). Their pages say so until the second pass.
            th = {"cls": "tanks", "spec": "healers"}
            if not done(st, th, "tanks", a0.fresh):
                tank_classes = [c for c in ("warrior", "paladin", "druid") if c not in tanks_left]
                if tank_classes:   # (tank_gear.py with no class makes all three)
                    run([str(HERE / "tank_gear.py"), *tank_classes], "the tanks' sets")
                mark(st, th, "tanks", left_out=sorted(tanks_left))
            if not done(st, th, "healers", a0.fresh):
                run([str(HERE.parent / "heallab" / "heal_gear.py"), "--fresh"], "the healers' sets")
                mark(st, th, "healers")
            continue
        print(f"== phase {phase}", flush=True)
        close_calls(sp, phase, st, header=False)
        for s in sp:
            if phase == "lists" and s.get("variant"):
                if not done(st, s, "true", a0.fresh):
                    run([str(HERE / "pick_tiers.py"), s["cls"], s["spec"], "--entry", s["entry"], "--build", s["build"], "--make", "--tiers", "prebis"],
                        f"{s['spec']}'s True Pre-BiS (weapon variant {s['variant']})")
                    kt = keep_on_tie(s, "prebis", repo, db, zones)   # (2026-12-12) the Delegator's keep-on-tie rule
                    mark(st, s, "true", variant=s["variant"], **({"keep_on_tie": {"prebis": kt}} if kt else {}))
            elif phase == "lists":
                if ONLY != "bis" and not done(st, s, "easy", a0.fresh):
                    run([str(HERE / "dungeon_tier.py"), s["cls"], "--spec", s["spec"], "--fresh", "--build", s["build"], "--entry", s["entry"]],
                        f"{s['spec']}'s Easy Pre-BiS")
                    kt = keep_on_tie(s, "dungeon", repo, db, zones)   # (2026-12-12) the Delegator's keep-on-tie rule
                    mark(st, s, "easy", **({"keep_on_tie": {"dungeon": kt}} if kt else {}))
                if not done(st, s, sk("true"), a0.fresh):
                    run([str(HERE / "pick_tiers.py"), s["cls"], s["spec"], "--entry", s["entry"], "--build", s["build"], "--make",
                         *(["--tiers", ONLY] if ONLY else [])], f"{s['spec']}'s True lists")
                    kt = {t_: keep_on_tie(s, t_, repo, db, zones) for t_ in half(("prebis", "bis"))}   # (2026-12-12) keep-on-tie
                    mark(st, s, sk("true"), **({"keep_on_tie": kt} if any(kt.values()) else {}))
            elif phase == "down" and not done(st, s, "down", a0.fresh):
                down(s, repo, db, zones, a, st)
            elif phase == "nopvp" and not done(st, s, sk("nopvp"), a0.fresh):
                nopvp(s, repo, db, zones, a, st)
            elif phase == "sides" and not done(st, s, sk("sides"), a0.fresh):
                sides(s, repo, db, zones, ctx, a, st)
            elif phase == "pairs" and not done(st, s, "pairs", a0.fresh):   # (2026-11-24) the side sets made before pair_enchants
                nts = pair_enchants(s, repo, db, zones, a)
                update_record(s, lambda rec, nts=nts: [rec["gear"].setdefault(k, {}).update(pair_enchants=v) for k, v in nts.items()])
                if nts:   # marked only when a file changed: the mark makes the spec's check and rank steps stale (done())
                    mark(st, s, "pairs", changed=sorted(nts))
            elif phase == "rank" and not done(st, s, sk("rank"), a0.fresh):
                rank_variant(s, repo, db, zones, a, st)
        close_calls(sp, phase, st)
        if phase == "nopvp":
            nopvp_factions(sp, st)
    print("== done", flush=True)


if __name__ == "__main__":
    main()
