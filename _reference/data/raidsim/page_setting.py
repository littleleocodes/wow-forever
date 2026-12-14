"""The pages' raid setting (2026-11-24, the user's word relayed by the audit session, "Go with your recommendations", on its question "Do you
want the rankings moved to True Pre-BiS gear before the first push?"): every page build of a damage spec runs in its own spec's True
Pre-BiS main set (a build of another spec in a shared entry takes its own spec's set), full raid, the entry's raid rotation and options,
10,000 fights on seeds 1 and 2, casts and shares recorded. The page number, "Other builds", the class and index rankings, the S/A/B/C
tiers, "How to play" and "Advanced", the signature verdicts, the play check and the guides' numbers read it; True BiS takes over by
PAGE_TIER on 2026-12-09 (a switch, not a rewrite). The entries' standard sets stay for searches, calibrations, rotation tuning and the
filler audits. Healers keep their own measure (the healer lab).
Since 2026-11-30 ((d2), the audit session's rulings): the tanks run too, every tank build in its class's True Pre-BiS tank list set
(tank-gear.json), its tank value against the reference build measured in that set in the same config (the record keeps the old reference
and each build's value against it: "value_old_ref"); every entry's target is a creature type no worn item's condition names (target_type:
Beast, else Undead; a paladin never Undead or Demon), so type-conditioned bonuses are excluded; a weapon variant's builds run in the
variant's own set (entry_set_file, raidsim/weapon-variants.json); every set passes the weapon-layout gate (layout_gate.py); the hunters'
bag is their list's (the block's "bag").

Per entry: <class>/research/raid/raidsim/<entry>-page.json, rows like the environments run's ({label, ours, spec, dps: {page, seed1,
seed2}, raid_spell_casts, raid_casts, raid_shares, raid_fp, gear: {file, sha}}); a build whose spec has no lists is left out with why.
The simulator's presets compete in the spec their talents make (tree points, SPEC_POINTS) and that spec's set.
    python _reference/data/raidsim/page_setting.py <class> [--entry E ...] [--iterations 10000]"""
import argparse
import datetime
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA = HERE.parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import run as R  # noqa: E402
import spec_modes as SM  # noqa: E402
import paths  # noqa: E402
import sim_info  # noqa: E402

PAGE_TIER = "prebis"   # "bis" from 2026-12-09, when the raids open (True BiS)
TIERS_DIR = HERE / "gear_sets" / "forever" / "tiers"


def set_file(cls, spec, tier=PAGE_TIER):
    return TIERS_DIR / f"{cls}-{SM.slug(spec)}-{tier}.gear.json"


VARIANTS = json.load(open(HERE / "weapon-variants.json", encoding="utf-8"))["variants"]


def target_type(cls, items_by_label):
    import layout_gate as LG
    db = LG._items()
    worn = set()
    for its in items_by_label.values():
        for x in its or []:
            if x and x.get("id") in db:
                worn |= {int(t) for t in (db[x["id"]].get("mobTypes") or [])}
    names = {1: "Beast", 2: "Demon", 3: "Dragonkin", 4: "Elemental", 5: "Giant", 6: "Humanoid", 7: "Mechanical", 8: "Undead"}
    order = [1, 8, 4] if cls != "paladin" else [1, 4]
    for t in order:
        if t not in worn:
            return names[t]
    raise SystemExit(f"page_setting: {cls}: every neutral target type is named by a worn item's condition ({sorted(worn)})")


def entry_set_file(cls, ename, spec, tier=PAGE_TIER):
    """(2026-11-30, the variant design) a build of a variant's spec in the variant's entry runs in the variant's own set (raidsim/
    weapon-variants.json; made by make_lists --variant); with none yet, the build is left out ("no list set"), never run in the main set."""
    for k, v in VARIANTS.items():
        if k.split(":")[0] == cls and v["entry"] == ename and v["spec"] == spec:
            return set_file(cls, v["label"], tier)
    return set_file(cls, spec, tier)


def file_sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def content_sha(p, bag=None):
    """(2026-11-30, the audit session's ruling) what a page number was raced on: the set's items with their enchants (the file's
    "items", trailing empty slots dropped) and the hunter's bag (its list block's quiverBonus), not the file's bytes: a carry's maker_fp
    stamp or a feedback line moves no number, so it must not stale a page record. render_rotations.page_guard compares it."""
    return items_sha(json.load(open(p, encoding="utf-8"))["items"], bag)


def items_sha(items, bag=None):
    """content_sha of a set's item list as given (a bench config's gear_json, a file read from git) (2026-12-14, the freshness gate)."""
    items = [x or {} for x in items]
    while items and not items[-1]:
        items.pop()
    return hashlib.sha256(json.dumps({"items": items, "bag": bag}, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def list_bag(cls, spec, tier=PAGE_TIER):
    """The hunter's bag of a spec's list block (quiverBonus), else None (every other class)."""
    if cls != "hunter":
        return None
    rec = HERE / "ml" / f"{cls}-{SM.slug(spec)}.json"
    bag = ((json.load(open(rec, encoding="utf-8")).get("gear") or {}).get(tier) or {}).get("bag") if rec.exists() else None
    return (bag or {}).get("quiverBonus")


def spec_of_string(cls, talents):
    """The spec a talent string makes (a preset's): tree points in the class's tree order, SM.spec_of's rule."""
    pts = [sum(int(c) for c in part if c.isdigit()) for part in (talents.split("-") + ["", "", ""])[:3]]
    names = SM.trees(cls)
    by = dict(zip(names, pts))
    top = sorted(names, key=lambda t: -by[t])
    if by[top[0]] >= SM.SPEC_POINTS:
        return top[0]
    return "Hybrid " + "/".join(t for t in names if t in top[:2])


def page_config(cls, ename, entry, repo, iterations, mob_type, bag=None):
    """The page setting's bench config for an entry, without its builds (2026-12-01: factored out of page_entry, unchanged, so the add-on's
    stat values are measured in exactly this setting): full raid, the entry's raid rotation and options and written consumables, 180 s at
    run.DURATION_VARIATION, the channel clip delay, the given target type, and for a hunter the list's bag in every classOptions block."""
    base = {"class": entry["sim_class"], "race": entry.get("race", "RaceHuman"), "apl": str(R.apl_path(entry, repo, "raid")),
            "spec": entry.get("spec", {}), "profession1": entry.get("profession1", "Engineering"), "profession2": entry.get("profession2", ""),
            "distanceFromTarget": entry.get("distance", 5), "inFrontOfTarget": entry.get("in_front", False), "reactionTimeMs": 200,
            "channelClipDelayMs": R.CLIP_MS, "iterations": iterations, "isTank": entry.get("tank", False), "gear": R.sim_path(entry["gear"]),
            "duration": R.FIGHT, **R.setting_cfg(entry, "raid")}
    base["mobType"] = mob_type
    if cls == "hunter":   # after setting_cfg, which can replace "spec" with the raid fragment: every classOptions block takes the list's bag
        base["spec"] = json.loads(json.dumps(base["spec"]))
        hit = []

        def put_bag(x):
            if isinstance(x, dict):
                if isinstance(x.get("classOptions"), dict):
                    x["classOptions"]["quiverBonus"] = bag
                    hit.append(1)
                for v in x.values():
                    put_bag(v)
        put_bag(base["spec"])
        if not hit:
            raise SystemExit(f"page_setting: {cls} {ename}: no classOptions in the spec fragment to carry the bag")
    return base


def gated_elsewhere(cls, ename, repo):
    """[(entry, preset, spec)]: the simulator's presets the weapon-layout gate leaves out of another entry of the class (2026-12-03, re-pin
    prep; search-improvements 3w: Combat Venom, skipped in the daggers entry, read +2.4% over Combat's pick in the swords entry's set and
    nothing had raced it there). page_entry races each in this entry when its spec is this entry's own tree (SM.RAID_ENTRY_TREES; a hybrid:
    either tree) and its set here passes the gate."""
    import layout_gate as LG
    out = []
    for e2, ent2 in R.SPECS[cls].items():
        if e2 == ename or not isinstance(ent2, dict) or ent2.get("tank"):
            continue
        std2 = None
        for pr in R.sim_presets(repo, ent2):
            spec = spec_of_string(cls, pr["talents"])
            f2 = entry_set_file(cls, e2, spec)
            if not f2.exists():
                continue
            if std2 is None:
                std2 = LG.standard_items(ent2, repo)
            if LG.gate(cls, e2, std2, json.load(open(f2, encoding="utf-8"))["items"]):
                out.append((e2, pr, spec))
    return out


def page_entry(cls, ename, repo, iterations, seeds=(1, 2)):
    entry = R.SPECS[cls][ename]
    trees = R.load_trees(repo, cls)
    data = {b["id"]: b for b in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}
    builds, left = [], []
    tank = bool(entry.get("tank"))
    tg = (json.load(open(HERE / "tank-gear.json", encoding="utf-8")).get(cls) or {}) if tank else {}
    if tank and tg.get("entry") != ename:
        raise SystemExit(f"page_setting: {cls} {ename}: a tank entry tank-gear.json does not hold (it holds {tg.get('entry')})")
    tank_file = (ROOT / tg[PAGE_TIER]["gear"]) if tank else None   # (2026-11-30, (d2)) a tank's builds all run in its True Pre-BiS tank list set
    for bid in entry["builds"]:
        b = data.get(bid)
        if not b:
            left.append({"label": bid, "why": "no such build"})
            continue
        spec = SM.spec_of(cls, b)
        f = tank_file if tank else entry_set_file(cls, ename, spec)
        if not f.exists():
            left.append({"label": bid, "spec": spec, "why": f"no {PAGE_TIER} list set for {spec} ({f.name})"})
            continue
        builds.append({"label": bid, "talents": R.talents_string(trees, R.alloc_of(b)), "spec": spec, "ours": True, "file": f})
    for pr in R.sim_presets(repo, entry):
        spec = spec_of_string(cls, pr["talents"])
        f = tank_file if tank else entry_set_file(cls, ename, spec)
        if not f.exists():
            left.append({"label": pr["label"], "spec": spec, "why": f"no {PAGE_TIER} list set for {spec} ({f.name})"})
            continue
        builds.append({"label": pr["label"], "talents": pr["talents"], "spec": spec, "ours": False, "file": f})
    if not tank:
        # (3w) the presets the gate leaves out of a sibling entry, raced here when this entry races their spec and admits their set
        import layout_gate as LG
        # each spec plays its own rotation (user rule 2026-10-08): only a preset whose spec is this entry's tree (a hybrid: either of its
        # two trees) is raced here; an entry also races other specs' builds for comparison, which does not make it their rotation
        own = SM.RAID_ENTRY_TREES.get((cls, ename)) or set()
        std_here, have = None, {b["label"] for b in builds}
        for e2, pr, spec in gated_elsewhere(cls, ename, repo):
            f = entry_set_file(cls, ename, spec)
            # (2026-12-03, the Delegator's finding 12) SM.rotation_allows, as the rest of the code asks it: a hybrid preset in its own
            # hybrid entry too; and an entry that names its presets (preset_names, a rotation-only tree) takes only those
            named = entry.get("preset_names")
            if (pr["label"] in have or not SM.rotation_allows(spec, own) or not f.exists()
                    or (named is not None and pr["label"][len("sim preset: "):] not in named)):
                continue
            std_here = std_here if std_here is not None else LG.standard_items(entry, repo)
            if LG.gate(cls, ename, std_here, json.load(open(f, encoding="utf-8"))["items"]):
                continue
            builds.append({"label": pr["label"], "talents": pr["talents"], "spec": spec, "ours": False, "file": f, "gated_from": e2})
            have.add(pr["label"])
    if not builds:
        return None
    items = {b["label"]: json.load(open(b["file"], encoding="utf-8"))["items"] for b in builds}
    # (2026-11-30, the step-2 pause) the weapon-layout gate: a build of ours whose set does not match the entry's weapon layout or named
    # family stops the run for this entry; a preset raced in another weapon family's entry is skipped with a note
    import layout_gate as LG
    std = LG.standard_items(entry, repo)
    for b in list(builds):
        why = LG.gate(cls, ename, std, items[b["label"]])
        if why and b["ours"]:
            raise SystemExit(f"page_setting: {cls} {ename}: {b['label']}'s set fails the weapon-layout gate ({why}); the run stops for this entry")
        if why:
            left.append({"label": b["label"], "spec": b["spec"], "why": f"weapon-layout gate: {why} (a preset of another weapon family)"})
            builds.remove(b)
            del items[b["label"]]
    if not builds:
        return None
    if cls == "hunter":
        # (2026-11-30, the step-2 pause) the hunter's bag is the list's own (deep-runs/hunter_bags_1130.py: the Alterac Valley quiver or
        # bandolier, 15%, in the True lists; Ribbly's, 14%, in Easy and no-PvP), read from each build's spec's list block
        bags = set()
        for b in builds:
            rec = HERE / "ml" / f"{cls}-{SM.slug(b['spec'])}.json"
            bag = ((json.load(open(rec, encoding="utf-8")).get("gear") or {}).get(PAGE_TIER) or {}).get("bag") if rec.exists() else None
            if not bag:
                raise SystemExit(f"page_setting: {cls} {ename}: no {PAGE_TIER} bag recorded for {b['spec']} ({rec.name})")
            bags.add(bag["quiverBonus"])
        if len(bags) > 1:
            raise SystemExit(f"page_setting: {cls} {ename}: the builds' {PAGE_TIER} lists hold different bags {sorted(bags)}")
    # (2026-11-30, (d2) a; the audit session's plan) the target: a creature type on which no worn item's condition is on, so type-
    # conditioned bonuses are excluded (gear_lists.type_conditioned): Beast, else Undead where a worn item is Beast-conditioned; a paladin
    # never on Undead or Demon (Exorcism, Holy Wrath); the hunters' Improved Tracking counts on both. type-test-1129.json: every True
    # Pre-BiS block reads the same on Beast as on Undead except the paladins' (their spells on Undead)
    base = page_config(cls, ename, entry, repo, iterations, target_type(cls, items), next(iter(bags)) if cls == "hunter" else None)
    exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
    refs = {}
    if tank:
        # (2026-11-30, (d2) amended: tank references move to their True Pre-BiS list sets) the reference build in the tanks' list set, at the
        # old reference's own budget (20,000 fights, seed 77), in this page run's config; the old reference is kept for the comparison
        old = tg["reference"]
        trees_ = R.load_trees(repo, cls)
        rb = data[old["build"]]
        rcfg = dict(base, iterations=old.get("fights", 20000), seed=old.get("seed", 77),
                    builds=[{"label": "reference", "talents": R.talents_string(trees_, R.alloc_of(rb)),
                             "gear_json": {"items": json.load(open(tank_file, encoding="utf-8"))["items"]}}])
        cp = repo / "bench" / f"page-{cls}-{ename}-reference.json"
        cp.write_text(json.dumps(rcfg, indent=1), encoding="utf-8")
        r = subprocess.run([str(exe), "--config", str(cp), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", cwd=str(repo))
        if r.returncode:
            raise SystemExit(f"page_setting: the reference run failed for {cls} {ename}: {r.stderr[-800:]}")
        R.check_bench_stderr(r, f"{cls} {ename} (page reference)")
        row = next(json.loads(ln) for ln in r.stdout.splitlines() if ln.startswith("{") and '"reference"' in ln)
        refs = {"new": {"build": old["build"], "threat": row["threat"], "dtps": row["dtps"], "fights": rcfg["iterations"], "seed": rcfg["seed"],
                        "gear": tank_file.relative_to(ROOT).as_posix(), "gear_sha": file_sha(tank_file), "target": base["mobType"]},
                "old": old}
    tv = {b["label"]: {} for b in builds}
    names = R.spell_names(repo, cls)
    dps = {b["label"]: {} for b in builds}
    casts, shares = {}, {}

    def row_cfg(b):   # a build's own consumables when its set's main hand is a staff and the entry has a mage's scroll (2026-12-11)
        return {"label": b["label"], "talents": b["talents"], "gear_json": {"items": items[b["label"]]}, **R.scroll_build(entry, repo, items[b["label"]])}

    for sd in seeds:
        cfg = dict(base, seed=R.sim_seed(sd), builds=[row_cfg(b) for b in builds])
        cp = repo / "bench" / f"page-{cls}-{ename}-{sd}.json"
        cp.write_text(json.dumps(cfg, indent=1), encoding="utf-8")
        r = subprocess.run([str(exe), "--config", str(cp), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", cwd=str(repo))
        if r.returncode:
            raise SystemExit(f"page_setting: bench failed for {cls} {ename} seed {sd}: {r.stderr[-800:]}")
        R.check_bench_stderr(r, f"{cls} {ename} (page, seed {sd})")
        for ln in r.stdout.splitlines():
            if ln.startswith("{"):
                d = json.loads(ln)
                if d["label"] in dps:
                    dps[d["label"]][f"seed{sd}"] = d.get("dps")
                    if tank:
                        tv[d["label"]][f"seed{sd}"] = {"threat": d.get("threat"), "dtps": d.get("dtps"),
                                                       "value": R.tank_value(d, refs["new"]), "value_old_ref": R.tank_value(d, refs["old"])}
                    if sd == seeds[0]:
                        casts[d["label"]] = R.action_casts(d.get("actions"), names)
                        shares[d["label"]] = {k: round(v, 4) for k, v in R.action_shares(d.get("actions"), names, "damage").items()} \
                            if d.get("actions") else {}
    commit = R.git_commit(repo)
    rows = []
    for b in builds:
        d = dps[b["label"]]
        mean = sum(d.values()) / len(d) if d else None
        fp = R.cfg_fingerprint(dict(base, seed=R.sim_seed(seeds[0]), builds=[row_cfg(b)]), exe, repo, commit)
        c = casts.get(b["label"]) or ({}, {})
        rows.append({"label": b["label"], "ours": b["ours"], "spec": b["spec"], "talents": b["talents"],   # talents: 3z, render reads them
                     **({"gated_from": b["gated_from"]} if b.get("gated_from") else {}),   # 3w: a preset the gate left out of that entry
                     "dps": {"page": round(mean, 2) if mean else None, **d},
                     "raid_spell_casts": c[0], "raid_casts": c[1], "raid_shares": shares.get(b["label"]) or {}, "raid_fp": fp,
                     "gear": {"file": b["file"].relative_to(ROOT).as_posix(), "sha": file_sha(b["file"]),
                              "content_sha": content_sha(b["file"], list_bag(cls, b["spec"])), "tier": PAGE_TIER}})
        if tank:
            t = tv[b["label"]]
            vals = [x["value"] for x in t.values() if x.get("value") is not None]
            olds = [x["value_old_ref"] for x in t.values() if x.get("value_old_ref") is not None]
            rows[-1]["value"] = {"page": round(sum(vals) / len(vals), 5) if vals else None, **{k: x for k, x in t.items()}}
            rows[-1]["value_old_ref"] = round(sum(olds) / len(olds), 5) if olds else None
    return {"class": cls, "entry": ename, "date": datetime.date.today().isoformat(), "setting": f"each build in its spec's {PAGE_TIER} list's main set",
            "target": base["mobType"], "duration_variation": base.get("durationVariation"),
            **({"tank": True, "reference": refs} if tank else {}),
            "sim": {"repo": sim_info.display_path(repo), "commit": commit, **R.sim_switches(repo), "iterations": iterations, "seeds": list(seeds)},
            "rotation": rotation_stamp(entry, repo), "results": rows, "left_out": left}


def rotation_stamp(entry, repo):
    """The raid rotation a page record was raced on, by content (2026-12-14, E-lite stop 2: Lone Wolf's raid rotation, upstream's
    turret.apl.json, was re-converted after its record was raced, and the stale test, which read the sets alone, called it current)."""
    f = pathlib.Path(R.apl_path(entry, repo, "raid"))
    f = f if f.is_absolute() else ROOT / f
    return {"file": f.relative_to(ROOT).as_posix() if f.is_relative_to(ROOT) else f.as_posix(),
            "sha": file_sha(f) if f.exists() else None}


CLASSES = ("druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior")


def stale_entries(classes=CLASSES):
    """{class: {entry: [labels]}}: every page record whose rows were raced in a set whose content (items, enchants, the hunter's bag) has
    changed since (2026-12-03, re-pin prep; search-improvements 4i: a set change stales every page record that races a build in that set,
    not only the pick's entry; deep-runs/stale_pages_1201.py made standing). A row with no content_sha is read by file_sha, as the record
    stores it (the narrow re-pin of 2026-12-04 holds the CRLF switch back: lf_bytes comes with the re-make)."""
    # (2026-12-14, E-lite stop 2) a record is stale as a whole when its raid rotation's content or the simulator commit moved since it was
    # raced: the stored rotation sha against the file now; a record from before the stamp, by the file's time against the record's
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    commit = R.git_commit(repo)
    out = {}
    for cls in classes:
        d = paths.raidsim_dir(cls)
        for f in sorted(d.glob("*-page.json")) if d.exists() else []:
            p = json.load(open(f, encoding="utf-8"))
            ename = p.get("entry") or f.name[:-len("-page.json")]
            entry = (R.SPECS.get(cls) or {}).get(ename)
            whole = None
            if (p.get("sim") or {}).get("commit") != commit:
                whole = "simulator commit"
            elif isinstance(entry, dict):
                now = rotation_stamp(entry, repo)
                was = p.get("rotation") or {}
                if was.get("sha"):
                    if was.get("file") != now["file"] or was["sha"] != now["sha"]:
                        whole = "raid rotation"
                else:
                    rf = ROOT / now["file"]
                    if not rf.exists() or rf.stat().st_mtime > f.stat().st_mtime:
                        whole = "raid rotation (no stamp; the file is newer than the record)"
            for r in p.get("results") or []:
                if whole:
                    out.setdefault(cls, {}).setdefault(ename, []).append(f"{r['label']} ({whole})")
                    continue
                g = r.get("gear") or {}
                gf = ROOT / (g.get("file") or "")
                if not g.get("file") or not gf.exists():
                    stale = True
                elif g.get("content_sha"):
                    stale = content_sha(gf, list_bag(cls, r.get("spec") or "", g.get("tier") or PAGE_TIER)) != g["content_sha"]
                else:
                    stale = file_sha(gf) != g.get("sha")
                if stale:
                    out.setdefault(cls, {}).setdefault(p.get("entry") or f.name[:-len("-page.json")], []).append(r["label"])
    return out


TIER_LABELS = {"dungeon": "Easy Pre-BiS", "prebis": "True Pre-BiS", "bis": "True BiS"}


def stale_tiers(classes=CLASSES, rec=None, table=None, pin=None):
    """[(class|spec, why)]: every page pick whose tier record (raidsim/page-tiers.json, page_tiers.py) is not current (2026-12-14, the
    Delegator: render must never read a stale tier record; fatal before render with the page records): no row, a row for another build,
    a row measured on another simulator pin (the row's own pin; a row without one is stale, the record's pin is stamped at every run), a
    tier whose set has another content than the file on disk (a hunter's with that list's bag), or a True Pre-BiS figure from another
    set than the pick's page record raced."""
    if rec is None:
        f = HERE / "page-tiers.json"
        rec = json.load(open(f, encoding="utf-8")) if f.exists() else {"rows": {}}
    if table is None:
        table = json.load(open(DATA / "deep-runs" / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"]
    if pin is None:
        import setup as SETUP
        pin = SETUP.GAMES["forever"]["commit"][:9]
    out = []
    for key, row in sorted(table.items()):
        cls, spec = key.split("|")
        pk = row.get("pick") or {}
        if not pk.get("build") or cls not in classes:
            continue
        r = (rec.get("rows") or {}).get(key)
        if not r:
            out.append((key, "no row"))
            continue
        if r.get("build") != pk["build"]:
            out.append((key, f"row for {r.get('build')}, the pick is {pk['build']}"))
            continue
        if r.get("pin") != pin:
            out.append((key, f"row on pin {r.get('pin') or 'none (no row pin)'}, now {pin}"))
            continue
        tank = "(tank)" in key
        for tier, t in sorted((r.get("tiers") or {}).items()):
            if t.get("missing"):
                continue
            f = ROOT / (t.get("set") or "")
            if not t.get("set") or not f.exists():
                out.append((key, f"{TIER_LABELS.get(tier, tier)}: set {t.get('set')} is gone"))
                continue
            bag = list_bag(cls, spec, tier) if cls == "hunter" and not tank else None
            if content_sha(f, bag) != t.get("content_sha"):
                out.append((key, f"{TIER_LABELS.get(tier, tier)}: {t['set']} changed since it was measured"))
        if not tank:
            pf = paths.raidsim_dir(cls) / f"{pk['entry']}-page.json"
            pr = next((x for x in (json.load(open(pf, encoding="utf-8")).get("results") or []) if x["label"] == pk["build"]), None) \
                if pf.exists() else None
            pt = (r.get("tiers") or {}).get("prebis") or {}
            if not pr or (pr.get("gear") or {}).get("content_sha") != pt.get("content_sha"):
                out.append((key, "True Pre-BiS: not the set the page record raced"))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cls", nargs="?", help="a class, or none with --list-stale (every class)")
    ap.add_argument("--entry", nargs="*", default=[])
    ap.add_argument("--iterations", type=int, default=10000)
    ap.add_argument("--list-stale", action="store_true", help="list every stale page record (4i) and exit 1 if any; runs nothing")
    ap.add_argument("--stale", action="store_true", help="run only the class's stale entries (after a set change, before a render)")
    a = ap.parse_args()
    if a.list_stale:
        st = stale_entries((a.cls,) if a.cls else CLASSES)
        for cls, es in sorted(st.items()):
            for en, labels in sorted(es.items()):
                print(f"STALE {cls} {en}: {', '.join(labels)}")
        print(f"{sum(len(v) for v in st.values())} stale page records")
        sti = stale_tiers((a.cls,) if a.cls else CLASSES)   # (2026-12-14, the Delegator) the tier record too, as fatal
        for key, why in sti:
            print(f"STALE TIER {key}: {why}")
        print(f"{len(sti)} stale tier rows (raidsim/page-tiers.json: run page_tiers.py)")
        raise SystemExit(1 if st or sti else 0)
    if not a.cls:
        ap.error("a class (or --list-stale)")
    if a.stale:
        a.entry = sorted((stale_entries((a.cls,)).get(a.cls) or {}))
        print(f"== {a.cls}: stale entries {a.entry or 'none'}", flush=True)
        if not a.entry:
            return
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    for ename, e in R.SPECS[a.cls].items():
        if not isinstance(e, dict) or (a.entry and ename not in a.entry):
            continue
        rec = page_entry(a.cls, ename, repo, a.iterations)
        if not rec:
            print(f"== {a.cls} {ename}: no build with a list set", flush=True)
            continue
        out = paths.raidsim_dir(a.cls) / f"{ename}-page.json"
        out.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        key_ = (lambda r: (r.get("value") or {}).get("page") or 0) if rec.get("tank") else (lambda r: r["dps"]["page"] or 0)
        print(f"== {a.cls} {ename}: " + ", ".join(f"{r['label']} {key_(r)}" for r in sorted(rec["results"], key=lambda r: -key_(r))[:5])
              + (f"; left out {len(rec['left_out'])}" if rec["left_out"] else ""), flush=True)


if __name__ == "__main__":
    main()
