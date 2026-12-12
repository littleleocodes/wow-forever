"""Tests of the Delegator's confirm step and keep-on-tie rule (2026-12-12 03:16), before the remake run. Nothing in the repository is
written: keep-on-tie runs on copies in the scratch folder given as argument 1, a git-ignored folder under the repository (set paths
and the record are redirected there; removed afterwards by the caller), and the real make runs with write=False.
  python -u _reference/data/deep-runs/r1211/confirm_tests_1212.py <scratch dir> [--no-make]
Unit tests (a fake race): a change that stands, one under the bar, one ahead on one seed only, an own enchant out of the pool, from none;
apply_hold on a kept and on another item. keep-on-tie (a fake bench for its races; redescribe's hit report runs the real simulator):
kept, replaced, counterpart refused by the guard, and a second make of a kept list giving the same file bytes. Then one real make:
Survival's Easy Pre-BiS (stage A's set differs from the pushed one by the neck enchant only), write=False, with its confirm record.
Exit 1 on any failure. -> deep-runs/r1211/confirm-tests-1212.json"""
import argparse, json, os, pathlib, shutil, sys
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]; ROOT = D.parents[1]
os.environ.setdefault("WOW_FOREVER_BEFORE_DIR", str(H / "before" / "tiers"))
sys.path[:0] = [str(D / "raidsim"), str(D)]
import make_lists as M  # noqa: E402
GT, G, R = M.GT, M.G, M.R
TMP = pathlib.Path(sys.argv[1]).resolve(); TMP.mkdir(parents=True, exist_ok=True)
assert str(TMP).lower().startswith(str(ROOT).lower()), "the scratch folder must sit under the repository (an ignored folder)"
R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
fails, out = [], {}


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f": {detail}" if detail else ""), flush=True)
    out[name] = {"ok": bool(ok), "detail": str(detail)[:400]}
    if not ok:
        fails.append(name)


# ---- 1. confirm_enchants with a fake race ----------------------------------------------------------------------------------------
own, own_name = GT.counterpart(GT.set_path("hunter", "Survival", "dungeon"))
own17 = GT.norm17(own)
slots = {}
for i in range(17):
    iid = own17[i].get("id")
    if iid in db:
        pool_, _ = GT.slot_enchants("hunter", db[iid], i, "dungeon", zones)
        if pool_:
            slots[i] = [e["effectId"] for e in pool_]
picked = [i for i in slots if len(slots[i]) >= 2][:4]
assert len(picked) >= 4, f"need four enchantable slots, found {picked}"
a_, b_, c_, d_ = picked


def other(i, k=0):
    return [e for e in slots[i] if e != (own17[i].get("enchant") or 0)][k]


emap = {a_: other(a_), b_: other(b_), c_: other(c_)}
gains = {f"{a_}:{emap[a_]}": (0.003, 0.0025), f"{b_}:{emap[b_]}": (0.003, -0.0005), f"{c_}:{emap[c_]}": (0.001, 0.0012)}


def fake_race(sets, its, seed):
    assert its == GT.CONFIRM_FIGHTS and next(iter(sets)) == "own"
    return {k: 1.0 if k == "own" else 1.0 + gains.get(k, (0.0, 0.0))[seed - 1] for k in sets}   # the joint check's label: no gain


hold, rows = GT.confirm_enchants("hunter", own, {"raced": emap, "stat": {}}, "dungeon", zones, fake_race, db)
check("confirm: a change ahead on both seeds by 0.2%+ stands", hold["raced"][a_] == (own17[a_]["id"], emap[a_]), rows.get(str(a_)))
check("confirm: a change ahead on one seed only does not stand", hold["raced"][b_] == (own17[b_]["id"], own17[b_].get("enchant") or 0),
      rows.get(str(b_)))
check("confirm: a change under the 0.2% bar does not stand", hold["raced"][c_] == (own17[c_]["id"], own17[c_].get("enchant") or 0),
      rows.get(str(c_)))
check("confirm: a slot the map leaves alone holds its own enchant", hold["raced"][d_] == (own17[d_]["id"], own17[d_].get("enchant") or 0))
check("confirm: the stat map holds the own enchants", all(v == (own17[i]["id"], own17[i].get("enchant") or 0) for i, v in hold["stat"].items()))
# from none: the slot's own enchant removed in the pushed set
own_none = [dict(x) for x in own17]; own_none[d_].pop("enchant", None)
gains[f"{d_}:{other(d_, 0) if own17[d_].get('enchant') != other(d_, 0) else other(d_, 1)}"] = (0.0002, 0.0002)
dch = next(k for k in gains if k.startswith(f"{d_}:"))
hold2, rows2 = GT.confirm_enchants("hunter", own_none, {"raced": {d_: int(dch.split(":")[1])}, "stat": {}}, "dungeon", zones,
                                   lambda sets, its, seed: {k: 1.0 if k == "own" else 1.0 + gains.get(k, (0, 0))[seed - 1] for k in sets}, db)
ch = (rows2.get(str(d_)) or {}).get("changes") or [{}]
check("confirm: from none, +0.02% stays empty, the record keeps the enchant and both gains",
      hold2["raced"][d_] == (own17[d_]["id"], 0) and ch[0].get("kind") == "from none" and ch[0].get("gain_seed1") == 0.0002, rows2.get(str(d_)))
# an own enchant out of the pool: a weapon enchant on a ring slot's item is never in its pool; use an enchant id of another slot kind
own_bad = [dict(x) for x in own17]
foreign = next(e for i in slots for e in slots[i] if e not in slots[a_])
own_bad[a_]["enchant"] = foreign
hold3, rows3 = GT.confirm_enchants("hunter", own_bad, {"raced": emap, "stat": {}}, "dungeon", zones, fake_race, db)
check("confirm: an own enchant out of the pool gets no confirm and no hold",
      a_ not in hold3["raced"] and "not in the pool" in (rows3.get(str(a_)) or {}).get("why", ""), rows3.get(str(a_)))
# apply_hold: the kept item takes the hold, another item in the slot does not
x = [dict(y) for y in own17]; x[b_]["enchant"] = emap[b_]
y = GT.apply_hold(x, hold["raced"])
check("apply_hold: a kept item wears the held enchant", y[b_].get("enchant") == own17[b_].get("enchant"))
other_item = next(it["id"] for it in db.values() if it.get("type") == db[own17[c_]["id"]].get("type") and it["id"] != own17[c_]["id"])
x[c_] = {"id": other_item, "enchant": emap[c_]}
check("apply_hold: another item in the slot keeps its enchant", GT.apply_hold(x, hold["raced"])[c_].get("enchant") == emap[c_])

# ---- 2. keep_on_tie on copies ------------------------------------------------------------------------------------------------------
s = next(z for z in M.specs([], []) if (z["cls"], z["spec"]) == ("hunter", "Survival"))
real_set_path, real_run_bench = GT.set_path, G.run_bench
FAKE = {"new": 1.0}


def fake_run_bench(repo_, cfg, tag):
    if not str(tag).startswith("keep-"):
        return real_run_bench(repo_, cfg, tag)
    return {b["label"]: {"dps": 1000.0 * (FAKE.get(b["label"], 1.0) if b["label"] in ("new", "pushed") else FAKE.get("swap", 1.0))}
            for b in cfg["builds"]}


def setup(case, new_items, pushed_items):
    d = TMP / case; shutil.rmtree(d, ignore_errors=True); (d / "before").mkdir(parents=True)
    rec = json.load(open(s["record"], encoding="utf-8"))
    p = d / GT.set_path("hunter", "Survival", "dungeon").name
    rel = p.relative_to(ROOT).as_posix() if str(p).startswith(str(ROOT)) else None
    p.write_text(json.dumps({"items": new_items, "list": "Easy Pre-BiS", "rules": M.GL.RULES}, indent=1) + "\n", encoding="utf-8")
    (d / "before" / p.name).write_text(json.dumps({"items": pushed_items}, indent=1) + "\n", encoding="utf-8")
    return d, p, rec, rel


def run_case(case, new_items, pushed_items, fake):
    d, p, rec, rel = setup(case, new_items, pushed_items)
    os.environ["WOW_FOREVER_BEFORE_DIR"] = str(d / "before")
    GT.set_path = lambda *a_, **k_: p if a_[2] == "dungeon" and not k_ else real_set_path(*a_, **k_)
    rec["gear"]["dungeon"]["gear"] = p.relative_to(ROOT).as_posix()   # (the scratch folder sits under the repository, git-ignored)
    rp = d / s["record"].name; rp.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    ss = dict(s, record=rp)
    FAKE.clear(); FAKE.update(fake); G.run_bench = fake_run_bench
    try:
        res = M.keep_on_tie(ss, "dungeon", repo, db, zones)
    finally:
        G.run_bench, GT.set_path = real_run_bench, real_set_path
        os.environ["WOW_FOREVER_BEFORE_DIR"] = str(H / "before" / "tiers")
    return res, p, json.load(open(rp, encoding="utf-8"))["gear"]["dungeon"], d


newA = [dict(x) for x in own17]
swap_slot = next(i for i in range(10) if own17[i].get("id"))
alt = next(it["id"] for it in db.values() if it.get("type") == db[own17[swap_slot]["id"]].get("type") and it["id"] != own17[swap_slot]["id"]
           and not GT.list_guard([dict(z) if j != swap_slot else {"id": it["id"]} for j, z in enumerate(own17)], "dungeon", db, zones, repo, cls="hunter")
           and not GT.wear_check("hunter", [dict(z) if j != swap_slot else {"id": it["id"]} for j, z in enumerate(own17)], db))
newA[swap_slot] = {"id": alt}
res, p, g, d = run_case("kept", newA, own, {"new": 1.0005, "pushed": 1.0})
check("keep-on-tie: a new main +0.05% keeps the pushed set", res == "kept" and M.same_set(json.load(open(p, encoding="utf-8"))["items"], own)
      and g.get("keep_on_tie", {}).get("result") == "the pushed set is kept" and g.get("names") == [
          (db.get(z.get("id")) or {}).get("name") if z.get("id") else None for z in GT.norm17(own)],
      {k: g.get("keep_on_tie", {}).get(k) for k in ("result", "gains", "swaps")})
b1 = p.read_bytes()
res2, p2, g2, _ = run_case("kept", newA, own, {"new": 1.0005, "pushed": 1.0})
check("keep-on-tie: a second make of the kept list gives the same file bytes", res2 == "kept" and p2.read_bytes() == b1)
res, p, g, _ = run_case("replaced", newA, own, {"new": 1.005, "pushed": 1.0})
check("keep-on-tie: a new main +0.5% on both seeds replaces the pushed set", res == "replaced"
      and M.same_set(json.load(open(p, encoding="utf-8"))["items"], newA), g.get("keep_on_tie", {}).get("result"))
horde_main = json.load(open(H / "before" / "tiers" / "hunter-survival-prebis.gear.json", encoding="utf-8"))["items"]
bad = GT.list_guard(horde_main, "dungeon", db, zones, repo, cls="hunter")
res, p, g, _ = run_case("refused", newA, horde_main, {"new": 0.99, "pushed": 1.0})
check("keep-on-tie: a pushed set the rules refuse is not kept (even when the new main is behind)", bool(bad) and res == "refused"
      and M.same_set(json.load(open(p, encoding="utf-8"))["items"], newA), (bad or ["(the guard passed: the case does not test)"])[0])

# ---- 3. a real make: Survival's Easy Pre-BiS, write=False ---------------------------------------------------------------------------
if "--no-make" not in sys.argv:
    trees = R.load_trees(repo, "hunter")
    known = {R.talent_key(t) for tr in trees for t in tr["talents"]}
    pick = {x["id"]: x for x in json.loads((ROOT / "hunter/research/talents/forever/proposed-builds.json").read_text(encoding="utf-8"))["builds"]}[s["build"]]
    import dungeon_tier as DT
    base = {n: r_ for n, r_ in DT.flat(pick["allocation"]).items() if n in known}
    ga = GT.args_ns()
    r = GT.make("hunter", "Survival", "dungeon", s["entry"], R.talents_string(trees, base), f"the page's pick ({s['build']})", repo, db, zones, ga,
                write=False)
    cf = (r.get("enchants") or {}).get("confirm") or {}
    fin = GT.norm17(r["items"])
    kept_ok = all(fin[int(k)].get("enchant", 0) == v[1] or fin[int(k)].get("enchant") == v[1]
                  for k, v in (cf.get("hold") or {}).get("raced", {}).items() if fin[int(k)].get("id") == v[0])
    check("real make: the confirm ran against the pushed set and every kept item wears its hold", bool(cf) and kept_ok,
          {"against": cf.get("against"), "slots": cf.get("slots"), "raced_after": len(cf.get("raced_after") or [])})
    check("real make: no enchant moved after the race", not r.get("enchant_hold_after_make"), r.get("enchant_hold_after_make"))
    out["real_make"] = {"chosen": r.get("chosen"), "confirm": cf, "items": r["items"],
                        "same_as_pushed": M.same_set(r["items"], own)}
    print("real make: chosen", r.get("chosen"), "same as the pushed set:", out["real_make"]["same_as_pushed"], flush=True)

(H / "confirm-tests-1212.json").write_text(json.dumps({"fails": fails, "tests": out}, indent=1, default=str) + "\n", encoding="utf-8")
print("FAILED: " + ", ".join(fails) if fails else "all tests passed", flush=True)
sys.exit(1 if fails else 0)
