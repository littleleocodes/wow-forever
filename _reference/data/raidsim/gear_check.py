"""Static check of the gear sets the raid tools run in (2026-11-06, page-audit.md J3; user: "Go with your recs").

    python _reference/data/raidsim/gear_check.py [classes] [--pool] [--quiet]      # exit 1 when an entry's set fails

The item database moves under the gear tools (CLAUDE.md, 2026-11-05): the 2026-10-30 update dropped a third of the items, the bench
empties the slot of an item the database lacks and reports `missing_gear`, and nothing read that report, so every raid number from
that re-pin on ran with one or two empty slots in all 14 standard sets. This reads, without a simulator run, on the checkout the
tools would use (setup.checkout(): WOW_FOREVER_SIM or the main clone):
  * every raid entry's gear set (specs.json `gear`: a project file or one of the checkout's presets): items and enchants the
    database lacks, and empty slots a complete set must fill (gear_complete's slots);
  * every tier set of the class's ML records (`raidsim/ml/<class>-*.json`, key `gear`) and of gear_sets/forever/tiers/: the same,
    and with --pool the items outside the tier's pool (gear_opt.in_pool with the tier's rules: PvP rewards, later raids' quest
    rewards, later reputations).
An entry set that fails is an error (exit 1): `run.check_bench_stderr` stops every bench run that reports missing gear since the same
day, so fix the set first (gear_opt.py <class> --write --fresh, then --apply; tank and healer sets: tank_gear.py). Tier sets are
listed only: gear_tiers.py and the ML final step re-make them. Run it after every re-pin, next to spec_check.py.
"""
import argparse
import re
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(HERE.parent)]
import gear_opt as G  # noqa: E402
import run as R  # noqa: E402

TIERS = HERE / "gear_sets" / "forever" / "tiers"
ML_DIR = HERE / "ml"


def items_of(path):
    return [x for x in json.load(open(path, encoding="utf-8")).get("items", [])]


def resolve(repo, rel):
    p = pathlib.Path(R.sim_path(rel))
    return p if p.is_absolute() else pathlib.Path(repo) / rel


LIST_FILE = re.compile(r"-(dungeon|prebis|bis)(-nopvp)?(?:-(alliance|horde))?(-rank)?\.gear\.json$")   # -rank: 2026-11-23b
_GT = {}


def list_rule(repo, items, tier, nopvp, side, cls=None, rank=False):
    """gear_tiers.list_guard on a set file (the database and the lists' context loaded once, through gear_tiers)."""
    if "GT" not in _GT:
        import gear_tiers as GT
        _GT["GT"], (_GT["db"], _GT["zones"]) = GT, GT.load_db(repo)
    return _GT["GT"].list_guard(items, tier, _GT["db"], _GT["zones"], repo, nopvp=nopvp, side=side, cls=cls, rank=rank)


def wear_rule(repo, items, cls):
    """(2026-11-24, the audit session's read: Retribution's standard set wore Onyxia Tooth Pendant with Dragonslayer's Signet, two
    rewards of one quest) gear_tiers.wear_check on a set no list rule covers: the entries' standard sets, the tank and healer sets."""
    if "GT" not in _GT:
        import gear_tiers as GT
        _GT["GT"], (_GT["db"], _GT["zones"]) = GT, GT.load_db(repo)
    return _GT["GT"].wear_check(cls, items, _GT["db"])


def check_set(path, db, edb):
    """(missing items and enchants, number of filled slots) of a gear file; (["no file"], 0) when it does not exist."""
    if not path.exists():
        return ["no file"], 0
    items = items_of(path)
    return G.missing_in(items, db, edb), sum(1 for x in items if x and x.get("id"))


def page_files():
    """{path}: every set file a record the pages read names (the ML records' gear entries, the tanks' and healers' gear records)."""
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
    for f in list(ML_DIR.glob("*.json")) + [HERE / "tank-gear.json", HERE.parent / "heallab" / "heal-gear.json"]:
        if f.exists():
            walk(json.load(open(f, encoding="utf-8")))
    return out


def raid_live():
    """The raids' items of raid-sources.json as live-source records (2026-12-11): seen = sourced, else no source found."""
    p = HERE / "raid-sources.json"
    rows = json.load(open(p, encoding="utf-8")).get("items", {}) if p.exists() else {}
    return {k: dict(v, status="sourced" if v.get("seen") else "no source found", fetched=v.get("read", "")) for k, v in rows.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--pool", action="store_true", help="also list tier-set items outside the phase-1 pool (gear_opt.in_pool)")
    ap.add_argument("--quiet", action="store_true", help="print only the sets that fail")
    ap.add_argument("--lists-final", action="store_true",
                    help="after the all-class makes (make_lists.py's step 4): a list file a page reads that was made before the lists (no "
                         "\"rules\") fails too; before it such files are counted only (2026-11-23)")
    a = ap.parse_args()
    repo = R.SETUP.checkout("forever")
    (db, zones), edb = G.load_db(repo), G.enchant_db(repo)
    if a.pool:
        G.load_vetted(repo, db)
    specs = json.load(open(HERE / "specs.json", encoding="utf-8"))
    classes = a.classes or [c for c in specs if not c.startswith("_")]
    print(f"gear check on {repo} ({R.git_commit(repo)}; {len(db)} items in the database)")
    bad, older = 0, 0
    shown = page_files() if a.lists_final else set()
    for cls in classes:
        seen = {}
        for name, e in specs.get(cls, {}).items():
            if isinstance(e, dict) and e.get("gear"):
                seen.setdefault(e["gear"], []).append(name)
        for rel, names in seen.items():
            miss, n = check_set(resolve(repo, rel), db, edb)
            if miss:
                bad += 1
            wb = wear_rule(repo, items_of(resolve(repo, rel)), cls) if a.lists_final and resolve(repo, rel).exists() else []
            if wb:   # (2026-11-24) fatal like a broken list rule
                bad += 1
                print(f"    WEAR RULE BROKEN {pathlib.Path(rel).name} ({', '.join(names)}): " + "; ".join(wb))
            if miss or not a.quiet:
                print(f"  {cls} {', '.join(names)}: {pathlib.Path(rel).name}: {n} slots filled; "
                      + ("MISSING " + ", ".join(f"{m} ({G.item_name(db, int(m.split(':')[1])) if m.startswith('item:') else 'enchant'})" for m in miss)
                         if miss and miss != ["no file"] else "NO FILE" if miss else "complete"))
        tier_files = sorted(TIERS.glob(f"{cls}-*.gear.json"))
        tb, before = 0, []
        for f in tier_files:
            miss, n = check_set(f, db, edb)
            # 2026-11-23 (the audit session's rulings on the list test): a set file made under the lists (it carries "rules") passes its
            # list's rule: every item in the list's pool and every enchant in its enchant pool, a side's set only items its side can
            # use, a no-PvP set no item only PvP puts in its list (gear_tiers.list_guard, also run when the set is made); a failure is
            # fatal. A file without "rules" was made before the lists: counted, never skipped silently (after the all-class makes the
            # count must be 0 for every spec a page shows)
            m = LIST_FILE.search(f.name)
            if m:
                if json.load(open(f, encoding="utf-8")).get("rules"):
                    broken = list_rule(repo, items_of(f), m.group(1), bool(m.group(2)), (m.group(3) or "").capitalize() or None, cls=cls,
                                       rank=bool(m.group(4)))   # (2026-11-23b) a rank variant's file: its tier's honor-rank gear allowed
                    if broken:
                        bad += 1
                        print(f"    LIST RULE BROKEN {f.name}: " + "; ".join(broken))
                else:
                    before.append(f.name)
                    if f.resolve() in shown:
                        bad += 1
                        print(f"    MADE BEFORE THE LISTS, READ BY A PAGE {f.name} (--lists-final)")
            fd_ = json.load(open(f, encoding="utf-8"))
            if "recorded" not in _GT:   # the list files an ML record names (their maker_fp is in the record)
                _GT["recorded"] = {(ROOT / g_["gear"]).resolve() for mf_ in ML_DIR.glob("*.json")
                                   for g_ in (json.load(open(mf_, encoding="utf-8")).get("gear") or {}).values()
                                   if isinstance(g_, dict) and g_.get("gear") and g_.get("rules")}
            if a.lists_final and f.resolve() in shown and fd_.get("rules") and f.resolve() not in _GT["recorded"]:
                # (2026-11-25, condition 1) a list file no ML record names (tank_gear's, heal_gear's) carries its own maker_fp
                import maker_fp as MF_
                if fd_.get("maker_fp") != MF_.fingerprint():
                    bad += 1
                    print(f"    MADE WITH OTHER CODE {f.name}: maker_fp {fd_.get('maker_fp') or 'none'}, now {MF_.fingerprint()}; make it again")
                # (2026-11-28, the audit session's ruling on option (a)) the guard test reaches them too: the stamp lives in their makers'
                # records (tank-gear.json, heal-gear.json; deep-runs/tank_heal_guard_1128.py writes it), keyed by the file
                if "th_guard" not in _GT:
                    _GT["th_guard"] = {}
                    for c_, t_ in json.load(open(HERE / "tank-gear.json", encoding="utf-8")).items():
                        for g_ in (t_.values() if isinstance(t_, dict) else []):
                            if isinstance(g_, dict) and g_.get("gear"):
                                _GT["th_guard"][(ROOT / g_["gear"]).resolve()] = g_.get("guard_version")
                    for sp_ in json.load(open(HERE.parent / "heallab" / "heal-gear.json", encoding="utf-8")).get("specs", {}).values():
                        for g_ in (sp_.get("sets") or {}).values():
                            if g_.get("gear"):
                                _GT["th_guard"][(ROOT / g_["gear"]).resolve()] = g_.get("guard_version")
                if f.resolve() in _GT["th_guard"]:
                    import gear_tiers as GTg_
                    if _GT["th_guard"][f.resolve()] != GTg_.GUARD_VERSION:
                        bad += 1
                        print(f"    SET WITHOUT THE CURRENT GUARD {f.name}: guard {_GT['th_guard'][f.resolve()] or 'none'}, now "
                              f"{GTg_.GUARD_VERSION}; check it (deep-runs/tank_heal_guard_1128.py)")
                # (2026-11-28, the audit session's ruling 2 after (c)'s full screen) the live-source test reaches the list files no ML record
                # names (the tanks' and the healers' sets) as it reaches the ML blocks below: until then an item with no item-sources.json
                # record in a tank or healer set passed lists-final (nine ids, two of them adopted on 2026-11-27/28)
                if "live" not in _GT:
                    _GT["live"] = {**(json.load(open(HERE / "item-sources.json", encoding="utf-8")).get("items") or {}), **raid_live()}
                    _GT["unread"] = {}
                for i_, x_ in enumerate(items_of(f)):
                    iid_ = (x_ or {}).get("id")
                    if not iid_:
                        continue
                    rec_ = _GT["live"].get(str(iid_))
                    if rec_ is None:
                        bad += 1
                        _GT["unread"][iid_] = (db.get(iid_) or {}).get("name")
                        print(f"    NO LIVE-SOURCE RECORD {f.name} slot {i_}: {iid_} {_GT['unread'][iid_]} (to read)")
                    elif rec_.get("status") == "no source found":
                        bad += 1
                        print(f"    NO LIVE SOURCE {f.name} slot {i_}: {iid_} {rec_.get('name')} (read {str(rec_.get('fetched'))[:10]})")
            if a.lists_final and not (m and json.load(open(f, encoding="utf-8")).get("rules")):   # (2026-11-24) tank, healer, older sets
                wb = wear_rule(repo, items_of(f), cls)
                if wb:
                    bad += 1
                    print(f"    WEAR RULE BROKEN {f.name}: " + "; ".join(wb))
            out = []
            if a.pool:
                out = [db[x["id"]]["name"] for x in items_of(f) if x and x.get("id") in db and not G.in_pool(db[x["id"]], zones)]
            if miss or out:
                tb += 1
                print(f"    tier set {f.name}: " + ("missing " + ", ".join(miss) if miss else "") + ("; " if miss and out else "")
                      + ("outside the pool: " + ", ".join(out) if out else ""))
        # 2026-11-23 (the audit session's read of make_lists.py): a record made under the lists describes the set in its file (the pages
        # and gear_links read records; the side feedback rewrites a file and then its record): every list entry of the class's ML
        # records with "rules" must name the file's items slot by slot, else fatal
        for mf in sorted(ML_DIR.glob(f"{cls}-*.json")):
            rec = json.load(open(mf, encoding="utf-8"))
            for key, g in (rec.get("gear") or {}).items():
                if not isinstance(g, dict) or not g.get("rules") or not g.get("gear") or g.get("names") is None:
                    continue
                gf = ROOT / g["gear"]
                if not gf.exists():
                    bad += 1
                    print(f"    RECORD WITHOUT ITS FILE {mf.name} {key}: {g['gear']}")
                    continue
                its = items_of(gf)
                have = [(db.get(x.get("id")) or {}).get("name") if x and x.get("id") else None for x in its]
                want = list(g["names"]) + [None] * (len(have) - len(g["names"]))
                diff = [(i, w_, h_) for i, (w_, h_) in enumerate(zip(want, have)) if (w_ or None) != (h_ or None)]
                if diff:
                    bad += 1
                    print(f"    RECORD AND FILE DIFFER {mf.name} {key}: " + "; ".join(f"slot {i}: record {w_}, file {h_}" for i, w_, h_ in diff[:6]))
                if a.lists_final and gf.resolve() in shown:   # (2026-11-24, the audit session's condition 1) one guard for every set shown
                    if "GT" not in _GT:
                        import gear_tiers as GT
                        _GT["GT"], (_GT["db"], _GT["zones"]) = GT, GT.load_db(repo)
                    if g.get("guard_version") != _GT["GT"].GUARD_VERSION:
                        bad += 1
                        print(f"    SET WITHOUT THE CURRENT GUARD {mf.name} {key}: guard {g.get('guard_version') or 'none'}, "
                              f"now {_GT['GT'].GUARD_VERSION}; make it again or check it (deep-runs/guard_pass_1124.py)")
                    # (2026-11-25, the audit session's condition 1) a shown set made with other maker code or another pool (maker_fp.py)
                    if g.get("maker_fp") != _GT["GT"].MF.fingerprint():
                        bad += 1
                        print(f"    MADE WITH OTHER CODE {mf.name} {key}: maker_fp {g.get('maker_fp') or 'none'}, now "
                              f"{_GT['GT'].MF.fingerprint()}; make it again")
                    # (2026-11-24, the audit session's item 1 while paused) a page set leaning on a reputation whose reachable standing is
                    # not known yet (rep-attainable.json, max_standing null): a warning, not a failure, until the user's answer
                    import gear_lists as GLm
                    rows_ = {int(x["id"]): x for x in json.load(open(HERE / "rep-attainable.json", encoding="utf-8")).get("factions") or []}
                    ctx_ = _GT["GT"].rules_ctx(_GT["zones"], repo)
                    for i_, x_ in enumerate(items_of(gf)):
                        it_ = _GT["db"].get((x_ or {}).get("id"))
                        if not it_:
                            continue
                        f_, rk_, _ = GLm.standing(it_, ctx_["bind"].get(it_["id"]) or {})
                        if f_ is not None and rk_ is not None and int(f_) in rows_ and rows_[int(f_)].get("max_standing") is None:
                            print(f"    WARNING {mf.name} {key} slot {i_} {it_.get('name')}: needs {rows_[int(f_)]['name']} "
                                  f"{GLm.RANKS.get(rk_, rk_)}, a standing not confirmed reachable yet (rep-attainable.json)"
                                  + (f"; {rows_[int(f_)]['battleground']} not confirmed open"
                                     if rows_[int(f_)].get("battleground") and rows_[int(f_)].get("battleground_open") is None else ""))
                    # (2026-11-25, the audit session's ruling 5: the standing gate) every item of a page set has a live-source record
                    # (item-sources.json: Wowhead Forever's item page read), and the record shows a source; an item with no record is
                    # listed for the audit session to read (deep-runs/live-unread.json) and fails until read
                    if "live" not in _GT:
                        _GT["live"] = {**(json.load(open(HERE / "item-sources.json", encoding="utf-8")).get("items") or {}), **raid_live()}
                        _GT["unread"] = {}
                    for i_, x_ in enumerate(items_of(gf)):
                        iid_ = (x_ or {}).get("id")
                        if not iid_:
                            continue
                        rec_ = _GT["live"].get(str(iid_))
                        if rec_ is None:
                            bad += 1
                            _GT["unread"][iid_] = (_GT["db"].get(iid_) or {}).get("name")
                            print(f"    NO LIVE-SOURCE RECORD {mf.name} {key} slot {i_}: {iid_} {_GT['unread'][iid_]} (to read)")
                        elif rec_.get("status") == "no source found":
                            bad += 1
                            print(f"    NO LIVE SOURCE {mf.name} {key} slot {i_}: {iid_} {rec_.get('name')} (read {str(rec_.get('fetched'))[:10]})")
                if a.lists_final and g.get("budget") == "first-pass" and gf.resolve() in shown:
                    # (2026-11-24, the audit session's ruling: the first-pass budgets are retired for anything a page shows; a sample of
                    # 7 found a set 0.7% better at the full budgets, the REWEIGH variant lost to noise at 1,000 fights)
                    bad += 1
                    print(f"    FIRST-PASS SET READ BY A PAGE {mf.name} {key}: made at the first-pass budgets; make it again at the full budgets")
            if a.lists_final:   # (2026-11-23) a feedback the record names must be the set in the file
                lists = rec.get("lists") or {}
                for tier, fb in (lists.get("side_feedback") or {}).items():
                    src = str(((rec.get("gear") or {}).get(tier) or {}).get("chosen_source") or "")
                    if fb.get("taken") and not src.startswith("the side feedback"):
                        bad += 1
                        print(f"    FEEDBACK NOT IN THE RECORD {mf.name} {tier}: the side feedback took {fb['taken']}, the record says {src[:80]}")
                for tier, fb in (lists.get("down_feedback") or {}).items():
                    g = (rec.get("gear") or {}).get(tier) or {}
                    src = str(g.get("chosen_source") or "")
                    ff = json.load(open(ROOT / g["gear"], encoding="utf-8")).get("feedback") if g.get("gear") and (ROOT / g["gear"]).exists() else None
                    # (2026-11-23 night, read by the audit session) a later side feedback may replace the top-down feedback's set: the
                    # chain holds when the side race started from that set (its "full" row is the top-down race's "above" row on both
                    # seeds, same fights) and the record and the file name the side feedback and the side it took (paladin
                    # Holy/Retribution True Pre-BiS: down took the list above's set, then the side feedback took the Horde set)
                    sf = (lists.get("side_feedback") or {}).get(tier) or {}
                    chained = (bool(sf.get("taken")) and src.startswith("the side feedback") and str(sf.get("taken")) in src and bool(ff)
                               and sf.get("fights") == fb.get("fights")
                               and all(((sf.get("dps") or {}).get(sd) or {}).get("full") == ((fb.get("dps") or {}).get(sd) or {}).get("above")
                                       for sd in ("1", "2")))
                    if fb.get("taken") and not (src.startswith("the list above's set") and ff) and not chained:
                        bad += 1
                        print(f"    FEEDBACK NOT IN THE RECORD {mf.name} {tier}: the top-down feedback took the list above's set; record {src[:60]}, "
                              f"file {'has' if ff else 'lacks'} the feedback line")
        if a.lists_final and cls == "hunter":   # (2026-12-14, the Delegator) every hunter list block names its bag (quiver): stage A's
            for mf in sorted((HERE / "ml").glob("hunter-*.json")):   # and B's remakes had dropped them (deep-runs/hunter_bags_1130.py)
                for tier, blk in ((json.load(open(mf, encoding="utf-8")).get("gear") or {}).items()):
                    if isinstance(blk, dict) and blk.get("gear") and not (blk.get("bag") or {}).get("quiverBonus"):
                        bad += 1
                        print(f"    HUNTER BLOCK WITHOUT ITS BAG {mf.name} {tier} (--lists-final; hunter_bags_1130.py writes it)")
        if a.lists_final:   # (2026-11-23) a list file made under the lists that no record names: its tables would never reach a page
            for f in tier_files:
                if LIST_FILE.search(f.name) and json.load(open(f, encoding="utf-8")).get("rules") and f.resolve() not in shown:
                    bad += 1
                    print(f"    FILE WITHOUT ITS RECORD {f.name} (--lists-final)")
        if tier_files and not a.quiet:
            print(f"    {cls}: {len(tier_files)} tier sets, {tb} with a missing item" + (" or an item outside the pool" if a.pool else ""))
        if before:
            older += len(before)
            print(f"    {cls}: {len(before)} tier sets made before the lists (no \"rules\" in the file, the list rule not checked)"
                  + ("" if a.quiet else ": " + ", ".join(before)))
    print(f"tier sets made before the lists: {older}")
    if _GT.get("unread"):   # (2026-11-25) the ids the audit session reads before the push
        (HERE.parent / "deep-runs" / "live-unread.json").write_text(json.dumps([{"id": k, "name": v} for k, v in sorted(_GT["unread"].items())],
                                                                              indent=0) + chr(10), encoding="utf-8")
        print(f"items with no live-source record: {len(_GT['unread'])} (deep-runs/live-unread.json)")
    print("sets failing (entry sets missing gear, list rules broken):", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
