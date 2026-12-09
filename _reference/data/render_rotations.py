"""Rotations per build and the raid DPS ranking (2026-09-27).

    python _reference/data/render_rotations.py [classes...]

Writes, per class (paths.py):
  <class>/research/raid/rotation.md       per raid spec model: the community simulator's rotation (its APL) filtered to what each build
                                 casts, builds that cast the same lines grouped, with the casts per minute the simulator measured
                                 on the training dummy (tanks: the raid setting). Our builds and the simulator's own builds.
  <class>/research/leveling/rotation.md   per fight-lab report: the priority the fight lab plays and what each leveling build casts per
                                 kill at every level bracket, with damage shares.
  "## DPS ranking" of <class>/research/raid/README.md and "## Raid DPS ranking" of <class>/README.md: our builds and the simulator's own
                                 builds per spec model, by training-dummy DPS with the raid-setting DPS next to it (tanks: tank value).
It also gives render_builds.py the rotation and rank sections of the build pages (build_sections()). Reads the raid-sim reports
(`raidsim/run.py --write`: casts per build), the environments reports and the fight-lab reports; changes nothing else.
"""
import argparse
import datetime
import functools
import importlib.util
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import paths  # noqa: E402
import readme_sections as rs  # noqa: E402
import sim_info as SI  # noqa: E402  (which simulator a record ran on)

CLASSES = ["druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior"]
MIN_CPM = 0.05   # a line cast less than once in 20 minutes counts as not cast


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@functools.lru_cache(maxsize=None)
def raidrun():
    sys.path.insert(0, str(HERE / "scorer"))
    m = _load("raidrun", HERE / "raidsim" / "run.py")
    m.set_game("forever")
    return m


@functools.lru_cache(maxsize=None)
def presets_mod():
    return _load("render_sim_presets_mod", HERE / "render_sim_presets.py")


@functools.lru_cache(maxsize=None)
def repo():
    return raidrun().repo_path(argparse.Namespace(repo=None))


@functools.lru_cache(maxsize=None)
def names():
    return presets_mod().Names(repo())


def raid_specs(cls):
    specs = json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8"))
    return [(s, e) for s, e in (specs.get(cls) or {}).items() if isinstance(e, dict) and "apl" in e]


def _json(p):
    return json.load(open(p, encoding="utf-8")) if p.exists() else None


@functools.lru_cache(maxsize=None)
def builds(cls):
    p = paths.builds_json("forever", cls)
    return {b["id"]: b for b in json.load(open(p, encoding="utf-8"))["builds"]} if p.exists() else {}


def made_by(cls, label):
    # 2026-10-15 page audit B7: derived builds (ML and open searches) read "ours: hand draft"; label every build by how it was made
    if label.startswith("sim preset: "):
        return "community simulator"
    if label.startswith("opt-"):
        return "ours: optimizer"
    b = builds(cls).get(label)
    if b is None:
        return "ours"
    if "-ml-" in label:
        return "ours: derived (ML search)"
    if "-open-" in label:
        return "ours: derived (open search)"
    if b.get("preset"):
        return "ours: derived (simulator preset)"
    if b.get("derived"):
        return {"leveling": "ours: derived (fight-lab search)", "pvp": "ours: derived (stats model)"}.get(b["derived"], "ours: derived (simulator search)")
    if b.get("generated"):
        return "ours: generated"
    if label.endswith("-parse"):
        return "ours: parse build"
    return "ours: hand draft"


@functools.lru_cache(maxsize=None)
def page_picks(cls, mode):
    """2026-10-15 page audit B5/A6: the build each spec's player page shows first, as render_modes.py picks it (read, never re-decided
    here): [{"spec", "build", "rotation" (leveling: the fight-lab spec model it plays), "levels" ({level: seconds per kill}),
    "weighted", "recommended"}], leveling fastest first, raid in the pages' spec order. Imported late: render_modes imports this module."""
    import render_modes as M
    import spec_modes as SM
    B = builds(cls)
    g = SM.grid(cls, list(B.values()))
    nums = (M.raid_numbers(cls), M.leveling_numbers(cls), M.healer_numbers(cls))
    g = M.own_rotation_only(cls, g, nums)
    specs = SM.trees(cls) + sorted(s for s in g if s.startswith("Hybrid") and any(g[s].get(m) for m in M.PAGE_MODES))
    rec = M.recommended(cls, g, specs, mode, nums)
    out = []
    for spec in specs:
        ranked = M.rank_builds(cls, mode, g[spec][mode], nums)
        if not ranked:
            continue
        b = ranked[0]
        lv = nums[1].get(b["id"]) or {}
        out.append({"spec": spec, "name": SM.spec_name(cls, spec), "slug": SM.spec_slug(cls, spec), "build": b,
                    "rotation": M.LEVEL_MODEL.get((cls, b["id"])) if mode == "leveling" else None,
                    "levels": {int(L): v for L, v in lv.items()}, "weighted": M.weighted(lv) if lv else None,
                    "raid": nums[0].get(b["id"]), "heal": nums[2].get(b["id"]), "recommended": spec in rec})
    if mode == "leveling":
        out.sort(key=lambda x: (x["weighted"] is None, x["weighted"] or 0))
    return out


def label_md(cls, label, src=None):
    """A build's name in a table: a link to its page for ours, the simulator's name for theirs."""
    if label.startswith("sim preset: "):
        return f"*{label[len('sim preset: '):]}*"
    page = paths.build_page_by_id("forever", cls, label)
    return f"[`{label}`]({paths.rel(src, page)})" if (page and src) else f"`{label}`"


# ------------------------------------------------------------------------------------------------ raid: the simulator's data
@functools.lru_cache(maxsize=None)
def trees(cls):
    return raidrun().load_trees(repo(), cls)


def decode(cls, talents):
    """The simulator's talent string -> {talent: rank} (both ours and the presets use the same trees)."""
    out = {}
    for tr, part in zip(trees(cls), (talents or "").split("-")):
        for t, ch in zip(tr["talents"], part):
            if ch != "0":
                out[t.get("fancyName") or t["fieldName"]] = int(ch)
    return out


def talent_of_spell(cls, entry):
    """{spell id: the talent that grants it} from the simulator's spell data (a talent's ability or proc aura carries its name)."""
    sd = raidrun().spelldata_names(repo(), entry)
    pascal = {}
    for tr in trees(cls):
        for t in tr["talents"]:
            f = t.get("fieldName") or ""
            pascal[f[:1].upper() + f[1:]] = t.get("fancyName") or f
    out = {}
    for sid, nm in sd.items():
        if nm in pascal:
            out[sid] = pascal[nm]
        else:
            for suf in raidrun().AURA_SUFFIXES:
                if nm.endswith(suf) and nm[: -len(suf)] in pascal:
                    out[sid] = pascal[nm[: -len(suf)]]
    return out


def spell_ids(x):
    """Spell ids an APL action casts (its castSpell / multidot / sequence contents; conditions are not casts)."""
    ids = []
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "condition":
                continue
            if k in ("castSpell", "castFriendlySpell", "multidot", "strictMultidot", "multishield") and isinstance(v, dict):
                sid = (v.get("spellId") or {}).get("spellId")
                if sid:
                    ids.append(int(sid))
            ids += spell_ids(v)
    elif isinstance(x, list):
        for v in x:
            ids += spell_ids(v)
    return ids


# Spells whose casts the simulator records under other ids: a paladin's Judgement (20271) is counted as the judged seal's judgement
# (Judgement of Righteousness 20187/20280-20286, of Command 20425/20961-20968, of the Crusader, Wisdom, Light, Justice), so the
# rotation's Judgement lines read as never used and the Retribution page lost Judgement (2026-10-09, the paladin's guide review).
CAST_ALIASES = {20271: [20187, 20280, 20281, 20282, 20283, 20284, 20285, 20286, 20425, 20961, 20962, 20963, 20964, 20965, 20966, 20967, 20968,
                        20184, 20185, 20186, 20188, 20300, 20301, 20302, 20303, 21183, 20344, 20345, 20346, 20354, 20355]}


def cast_ids(ids):
    out = []
    for i in ids:
        out += [i] + CAST_ALIASES.get(i, [])
    return out


def named_shares(shares):
    """2026-10-15 page audit B17: a race report written before raidsim/id-names.json knew an id keeps "spell N" as an ability name (the
    shaman's Windfury Weapon, spell 439440); name it now (raidsim/id_names.py), summing shares that end up under one name."""
    sys.path.insert(0, str(HERE / "raidsim"))
    import id_names
    out = {}
    for k, v in (shares or {}).items():
        m = re.fullmatch(r"spell (\d+)", k)
        k = id_names.spell(int(m.group(1))) if m else k
        if re.fullmatch(r"spell \d+", k):   # (2026-12-01, the audit session) an id with no name of its own is an item's or a
            k = "Item and consumable procs"   # consumable's proc (Enhancement: 350026, 27655, 23687): one line, never a bare id
        out[k] = out.get(k, 0) + v
    return out


def prepull_items(apl):
    """[(time, action)] of the pre-pull list, a group reference replaced by its group's actions at the reference's time (2026-12-09, the
    Delegator's second read, item 13: the hunter's "at -24s: groupReference")."""
    groups = {g.get("name"): g.get("actions") or [] for g in apl.get("groups") or []}
    out = []
    for p in apl.get("prepullActions") or []:
        if p.get("hide"):
            continue
        at = p.get("doAtValue", {}).get("const", {}).get("val")
        a = p.get("action", {})
        ref = a.get("groupReference")
        if ref and ref.get("groupName") in groups:
            out += [(at, (x.get("action") or {})) for x in groups[ref["groupName"]] if not x.get("hide")]
        else:
            out.append((at, a))
    return out


def expand_groups(apl, depth=4):
    """The priority list with every group reference replaced by the group's actions, each under the reference's condition and its own
    (2026-11-20: the official simulator's rotations keep core spells in groups: Destruction's "Single Target DoT Logic" holds Corruption
    and Bane of Agony, 17% of the build's damage, and the pages' lists had dropped every "groupReference" line). Hidden lines stay out."""
    groups = {g.get("name"): g.get("actions") or [] for g in apl.get("groups") or []}
    out = []

    def add(item, outer, d):
        if item.get("hide"):
            return
        act = item.get("action") or {}
        both = [c for c in (outer, act.get("condition")) if c]
        cond = {"and": {"vals": both}} if len(both) > 1 else (both[0] if both else None)
        ref = act.get("groupReference")
        if ref and d > 0 and ref.get("groupName") in groups:
            for sub in groups[ref["groupName"]]:
                add(sub, cond, d - 1)
            return
        a = {k: v for k, v in act.items() if k != "condition"}
        out.append(dict(item, action=({"condition": cond} if cond else {}) | a, **({"_group": True} if d < depth else {})))

    for it in apl.get("priorityList", []):
        add(it, None, depth)
    # a group's copy of a spell the main list casts later with no condition goes (the line's use is read from the spell's casts, so a
    # copy under a condition that rarely holds read as used, came first, and the plain filler below it was dropped: Destruction's
    # Incinerate "when Bane of Doom has under 15 seconds left")
    plain_later = set()
    keep = []
    for it in reversed(out):
        act = it.get("action") or {}
        ids = tuple(sorted(spell_ids(act)))
        if it.get("_group") and ids and ids in plain_later:
            continue
        if not it.get("_group") and ids and not act.get("condition"):
            plain_later.add(ids)
        keep.append(it)
    return [{k: v for k, v in it.items() if k != "_group"} for it in reversed(keep)]


PAGE_SETTING = True   # (2026-11-24) the raid pages read <entry>-page.json (each build in its spec's list set) when it exists


def _page_setting():
    """raidsim/page_setting.py for its content hash, loaded so that it leaves sys.modules["run"] and sys.path as they were (2026-12-01:
    page_setting imports the simulator's run.py as `run`; left in sys.modules, render_sim_presets' `from run import MODULES` (the fight
    lab's run) failed, raid_rows swallowed the error and render had no raid numbers: every raid page ranked by hand-draft order)."""
    if "page_setting" in sys.modules:
        return sys.modules["page_setting"]
    prev, path = sys.modules.get("run"), list(sys.path)
    sys.path.insert(0, str(HERE / "raidsim"))
    try:
        import page_setting as m
    finally:
        sys.path[:] = path
        if prev is None:
            sys.modules.pop("run", None)
        else:
            sys.modules["run"] = prev
    return m


def page_guard(cls, spec, page):
    """(2026-11-24, the audit session's guard) a page number's set must be its spec's current list file: each row's gear sha against the
    file now; fatal at render when one moved (the set was made again after the page run)."""
    import hashlib
    root = HERE.parents[1]
    for x in page.get("results") or []:
        g = x.get("gear") or {}
        f = root / (g.get("file") or "")
        if not g.get("file") or not f.exists():
            raise SystemExit(f"render: {cls} {spec}-page.json: {x['label']} has no set file ({g.get('file')}); run raidsim/page_setting.py {cls} --entry {spec}")
        if g.get("content_sha"):   # (2026-11-30, the audit session's ruling) the set's items, enchants and hunter bag, not the file's bytes
            PS_ = _page_setting()
            now = PS_.content_sha(f, PS_.list_bag(cls, x.get("spec") or ""))
            if now == g["content_sha"]:
                continue
            raise SystemExit(f"render: {cls} {spec}-page.json: {x['label']} was raced in {g['file']} at content {g['content_sha']}, its "
                             f"items, enchants or bag are now {now}; run raidsim/page_setting.py {cls} --entry {spec}")
        now = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
        if now != g.get("sha"):
            raise SystemExit(f"render: {cls} {spec}-page.json: {x['label']} was raced in {g['file']} at {g.get('sha')}, the file is now {now}; "
                             f"run raidsim/page_setting.py {cls} --entry {spec}")


@functools.lru_cache(maxsize=None)
def spec_data(cls, spec, setting="dummy"):
    """Everything the raid pages need for one spec model: the rotation lines and, per build, its lines, casts and damage.
    setting "raid" (2026-10-02, user decision: raid pages are about the group setting): the entry's raid rotation, each line's use from
    the build's casts in the environments run's raid column (falls back to the dummy race's casts for a report without them), rows ranked
    by full-raid DPS. Tanks always use the race (their race runs in the raid setting)."""
    entry = dict(raid_specs(cls))[spec]
    rep = _json(paths.raidsim_dir(cls) / f"{spec}.json")
    if not rep:
        return None
    env = _json(paths.raidsim_dir(cls) / f"{spec}-environments.json") or {"results": []}
    env_by = {x["label"]: x["dps"] for x in env["results"]}
    env_casts = {x["label"]: x.get("raid_spell_casts") for x in env["results"] if x.get("raid_spell_casts")}
    # (2026-11-24, the user's word relayed by the audit session: "Go with your recommendations") the pages' raid setting: each page
    # build in its own spec's True Pre-BiS main set (raidsim/page_setting.py, <entry>-page.json), when the entry has that record
    page = _json(paths.raidsim_dir(cls) / f"{spec}-page.json") if PAGE_SETTING and setting == "raid" and not entry.get("tank") else None
    if page:
        page_guard(cls, spec, page)
        env = page
        env_by = {x["label"]: {"raid": x["dps"].get("page")} for x in page["results"]}
        env_casts = {x["label"]: x.get("raid_spell_casts") for x in page["results"] if x.get("raid_spell_casts")}
    # (2026-12-01, the audit session's ruling: one path for a tank page's number) a tank entry's page number, ranking and casts come from
    # its page record (page_setting.py: the class's True Pre-BiS tank list set, tank value against the reference build in that same set,
    # the page target and consumables), never from run.py's race (the entry's standard set against the old reference)
    tpage = _json(paths.raidsim_dir(cls) / f"{spec}-page.json") if PAGE_SETTING and setting == "raid" and entry.get("tank") else None
    tval = {}
    if tpage:
        page_guard(cls, spec, tpage)
        env = tpage
        tval = {x["label"]: (x.get("value") or {}).get("page") for x in tpage["results"]}
        env_casts = {x["label"]: x.get("raid_spell_casts") for x in tpage["results"] if x.get("raid_spell_casts")}
    raid_view = setting == "raid" and not entry.get("tank") and bool(env_casts)
    apl = json.load(open(raidrun().apl_path(entry, repo(), "raid" if raid_view else None), encoding="utf-8"))   # ours when apl_opt.py found a better one
    N = names()
    pm = presets_mod()
    defs = {v.get("name"): v.get("value") for v in apl.get("valueVariables") or []}
    lines = [{"text": pm.action(it.get("action", {}), N), "ids": spell_ids(it.get("action", {})),
              "kind": next(iter(k for k in it.get("action", {}) if k != "condition"), ""),
              "never": pm.const_value(it.get("action", {}).get("condition"), defs) is False}
             for it in expand_groups(apl)]
    pre = [(at, pm.action(a, N)) for at, a in prepull_items(apl)]
    grant = talent_of_spell(cls, entry)
    dur = float(rep["sim"].get("duration") or 120.0)
    tank = any(x.get("value") is not None for x in rep["results"])
    rows = []
    # (2026-12-03, re-pin prep; search-improvements 3z) a page record is the row source: every build it numbers is a row, with the race
    # record only for what the page record lacks (split, threat, the dummy's casts and shares). A build the page record numbers and the
    # race record lacks (Balance's pick and the Beast/Survival hybrid's, 2026-11-30) had vanished from its page.
    race_by = {x["label"]: x for x in rep["results"] if not x.get("removal")}
    src = tpage if tpage else (page if (page and raid_view) else None)
    if src:
        order = []
        for pr in src["results"]:
            raced = pr["label"] in race_by
            x = dict(race_by.get(pr["label"]) or {}, label=pr["label"])
            x.setdefault("talents", pr.get("talents"))
            if not raced and x.get("talents"):   # a build the race record lacks: its split from its talents
                x["split"] = "/".join(str(sum(int(c) for c in part if c.isdigit())) for part in (x["talents"].split("-") + ["", "", ""])[:3])
            if not x.get("dps"):
                x["dps"] = (pr.get("dps") or {}).get("page")
            x.setdefault("shares", pr.get("raid_shares"))
            order.append(x)
        results = order
    else:
        results = rep["results"]
    for x in results:
        if x.get("removal") or x["label"].startswith("cand-") or not x.get("dps"):
            continue
        if page and raid_view and x["label"] not in env_by:   # no number in the pages' setting (its spec has no list set): not ranked
            continue
        if tpage and tval.get(x["label"]) is None:   # a tank build with no page-setting number: not ranked
            continue
        casts = {int(k): v for k, v in ((env_casts.get(x["label"]) if (raid_view or tpage) else None) or x.get("spell_casts") or {}).items()}
        alloc = decode(cls, x.get("talents"))
        per_line = []
        for ln in lines:
            if ln.get("never"):   # a switch the rotation keeps off: the line never fires, whatever its spell's casts elsewhere
                per_line.append({"used": False, "cpm": 0.0, "why": "a switch this rotation keeps off"})
                continue
            if not ln["ids"]:
                per_line.append({"used": True, "cpm": None, "why": ""})
                continue
            cpm = sum(casts.get(i, 0.0) for i in cast_ids(ln["ids"])) / dur * 60
            need = [grant[i] for i in ln["ids"] if i in grant and grant[i] not in alloc]
            # (2026-12-09) a line of several spells (a sequence: the Marksmanship turret's Summon Hawk, Summon Hawk, Arcane Shot) cannot fire
            # without a talent one of them needs; its other spells' casts come from other lines, so the casts alone had read it as used
            used = cpm >= MIN_CPM and not (need and len(set(ln["ids"])) > 1)
            per_line.append({"used": used, "cpm": cpm, "why": f"needs the {need[0]} talent" if need else "its condition never held in these fights"})
        rows.append({"label": x["label"], "by": made_by(cls, x["label"]), "split": x.get("split") or "", "dps": x["dps"], "value": tval[x["label"]] if tpage else x.get("value"),
                     "threat": x.get("threat"), "dtps": x.get("dtps"), "oom": x.get("oom_seconds"), "shares": named_shares(x.get("shares")),
                     "raid": (env_by.get(x["label"]) or {}).get("raid"), "lines": per_line})
    key = (lambda r: -(r["value"] or 0)) if tank else ((lambda r: -(r["raid"] or r["dps"] or 0)) if raid_view else (lambda r: -(r["dps"] or 0)))
    rows.sort(key=key)
    return {"spec": spec, "entry": entry, "apl": raidrun().apl_label(entry, repo(), "raid" if raid_view else None), "lines": lines, "pre": pre, "rows": rows,
            "tank": tank, "view": "raid" if raid_view else "dummy",
            "tank_reference": (tpage or {}).get("reference"), "tank_page": bool(tpage),
            "setting": rep["sim"].get("setting", "raid"), "commit": rep["sim"].get("commit", "?"), "iterations": rep["sim"].get("iterations"), "duration": dur,
            # the records' simulator blocks (2026-10-22, sim_info): the race's and the environments run's (the full-raid numbers the pages show)
            "sim": dict(rep["sim"], date=rep.get("date")), "sim_env": dict(env["sim"], date=env.get("date")) if env.get("sim") else None}


# ------------------------------------------------------------------------------------------------ rotation searches
def raid_search(cls, spec):
    """{setting: record} from raidsim/apl_opt.py (the raid rotation search), or {}."""
    rec = _json(paths.raidsim_dir(cls) / f"{spec}-rotation-search.json") or {}
    return {rec.get("setting", "dummy"): rec} if "changes" in rec else rec


def raid_tuning_lines(cls, spec, setting):
    """What the rotation search did to a spec's rotation in one kind of setting, for a page."""
    rec = raid_search(cls, spec).get(setting)
    where = "the training dummy" if setting == "dummy" else "a fully buffed raid"
    if not rec:
        return [f"- **{where.capitalize()}:** the simulator's own rotation (no rotation search recorded)."]
    # 2026-11-21 (the audit session's A9): a search's history describes the file it tuned; when the entry no longer plays that file (its
    # base became the official simulator's rotation, 2026-11-20: the cat, Subtlety), the history is the earlier rotation's, said so
    ent = (raidrun().SPECS.get(cls) or {}).get(spec) or {}
    if not ent.get("apl_opt_raid" if setting == "raid" else "apl_opt") and rec.get("changes"):
        base = ent.get("apl") or "the simulator's preset rotation"
        return [f"- **{where.capitalize()}:** the entry's base rotation (`{base}`), untuned. The rotation search of "
                f"{rec.get('first_date', rec.get('date', '?'))} to {rec.get('date', '?')} ({len(rec['changes'])} changes, "
                f"`{spec}-rotation-search.json`) tuned an earlier base that this entry no longer plays."]
    fin = rec.get("final", {}).get(setting, {})
    gains = ", ".join(f"{b} {v['before']:.0f} -> {v['after']:.0f} DPS ({v['after'] / v['before'] - 1:+.1%})" for b, v in fin.items() if v.get("before") and v.get("after"))
    if not rec.get("changes"):
        return [f"- **{where.capitalize()}:** the simulator's own rotation: no single change (and no pair of changes) beat it on two seeds "
                f"(`raidsim/apl_opt.py`, {rec.get('date', '?')})."]
    passes = rec.get("passes", 1)
    when = f"{rec.get('first_date', rec.get('date', '?'))}, {passes} passes, the last {rec.get('date', '?')}" if passes > 1 else rec.get("date", "?")
    o = [f"- **{where.capitalize()}:** our tuned rotation (`raidsim/apl_opt.py`, {when}, {len(rec['changes'])} changes to the base rotation; "
         f"third-seed check: {gains}):"]
    for c in rec["changes"]:
        g2, g1 = c.get("gain_seed2"), c.get("gain_seed1")   # a rotation adopted whole (the open search's cross-race) records one seed only
        gain = f"{g2:+.1%}" if isinstance(g2, (int, float)) else (f"{g1:+.1%} on one seed" if isinstance(g1, (int, float)) else "gain not re-measured")
        o.append(f"  {c['round']}. {c['change']} ({gain}" + (f", pass {c['pass']}" if passes > 1 else "") + ")")
    return o


def fl_rotation(cls, spec):
    p = HERE / "fightlab" / "rotations" / f"{cls}-{spec}.json"
    return _json(p) if p.exists() else None


def fl_tuning_text(cls, spec):
    r = fl_rotation(cls, spec)
    if not r or not r.get("changes"):
        return None
    rules = "; ".join(c["change"] for c in r["changes"])
    return (f"**Tuned rules** (`fightlab/rotation_opt.py`, {r.get('date', '?')}, on top of the priority below): {rules}. Together "
            f"{1 - r['weighted_after'] / r['weighted_before']:+.1%} time per kill saved for `{r['build']}` (level-weighted, a third seed "
            f"of {r.get('confirm', '?')} fights per level).")


# ------------------------------------------------------------------------------------------------ raid: ranking tables
def ranking_table(cls, d, src, highlight=None):
    rows = d["rows"]
    o = []
    if d["tank"]:
        best = rows[0]["value"] or 1.0
        o += ["| Rank | Build | By | Split | Tank value | vs best | Threat/s | Damage taken/s |", "|---|---|---|---|---|---|---|---|"]
        for i, r in enumerate(rows, 1):
            name = label_md(cls, r["label"], src)
            name = f"**{name}**" if r["label"] == highlight else name
            o.append(f"| {i} | {name} | {r['by']} | {r['split'] or '-'} | {(r['value'] or 0):.3f} | {((r['value'] or 0) - best) / best * 100:+.1f}% | "
                     f"{(r['threat'] or 0):.0f} | {(r['dtps'] or 0):.0f} |")
        return o
    best = rows[0]["dps"] or 1.0
    best_raid = max((r["raid"] or 0 for r in rows), default=0) or 1.0
    o += ["| Rank | Build | By | Split | Dummy DPS | vs best | Raid DPS | vs best in a raid | Out of mana on the dummy |", "|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        name = label_md(cls, r["label"], src)
        name = f"**{name}**" if r["label"] == highlight else name
        raid = f"{r['raid']:.0f} | {(r['raid'] - best_raid) / best_raid * 100:+.1f}%" if r["raid"] else "- | -"
        oom = f"{r['oom']:.0f} s" if r.get("oom") is not None else "-"
        o.append(f"| {i} | {name} | {r['by']} | {r['split'] or '-'} | {r['dps']:.0f} | {(r['dps'] - best) / best * 100:+.1f}% | {raid} | {oom} |")
    return o


def sims_text(cls):
    """The simulators and commits behind a class's raid reports (sim_info.summary: the official wowsims/forever simulator, or the
    ElliotWood/Forever fork deleted on 2026-10-18 for records made before the port)."""
    sims = []
    for spec, _ in raid_specs(cls):
        rep = _json(paths.raidsim_dir(cls) / f"{spec}.json")
        if rep and rep.get("sim"):
            sims.append(dict(rep["sim"], date=rep.get("date")))
    return SI.summary(sims) or "no report yet"


def ranking_section(cls):
    readme = paths.scenario_readme(cls, "raid")
    o = ["## DPS ranking", "",
         "Our builds and the community simulator's own builds, run through the same simulator with the same gear and rotation "
         f"({sims_text(cls)}). DPS specs are ranked on the boss-level training dummy with only your own buffs; the raid column is the same "
         "build in a fully buffed raid. Tanks are ranked by tank value in the raid setting (threat and damage taken, relative to our tank draft). "
         "The rotation each build plays is on the [rotation page](rotation.md). Simulations of the community's model of the beta, not "
         f"measurements. Generated by `_reference/data/render_rotations.py` on {datetime.date.today().isoformat()}.", ""]
    n = 0
    for spec, _ in raid_specs(cls):
        d = spec_data(cls, spec)
        if not d or not d["rows"]:
            continue
        n += 1
        o += [f"**{spec}**" + (" (tank)" if d["tank"] else ""), ""] + ranking_table(cls, d, readme) + [""]
    if not n:
        o += ["No raid spec of this class runs in the community simulator (healers are measured in the healer lab).", ""]
    return "\n".join(o)


def class_ranking_section(cls):
    readme = ROOT / cls / "README.md"
    o = ["## Raid DPS ranking", "",
         "The top build of every raid spec on the training dummy and in a fully buffed raid, ours or the community simulator's "
         f"([full ranking]({paths.rel(readme, paths.scenario_readme(cls, 'raid'))}), generated by `_reference/data/render_rotations.py`).", "",
         "| Spec model | Best on the training dummy | DPS | Best in a raid | DPS |", "|---|---|---|---|---|"]
    n = 0
    for spec, _ in raid_specs(cls):
        d = spec_data(cls, spec)
        if not d or not d["rows"] or d["tank"]:
            continue
        n += 1
        b = d["rows"][0]
        br = max(d["rows"], key=lambda r: r["raid"] or 0)
        o.append(f"| {spec} | {label_md(cls, b['label'], readme)} ({b['by']}) | {b['dps']:.0f} | {label_md(cls, br['label'], readme)} ({br['by']}) | "
                 + (f"{br['raid']:.0f}" if br["raid"] else "-") + " |")
    if not n:
        return None
    return "\n".join(o)


# ------------------------------------------------------------------------------------------------ raid: rotations
def _groups(d):
    groups = {}
    for r in d["rows"]:
        k = tuple(i for i, pl in enumerate(r["lines"]) if pl["used"])
        groups.setdefault(k, []).append(r)
    return list(groups.items())


def rotation_block(cls, d, rows, src, heading="###"):
    """The priority lines a group of builds casts, with each build's casts per minute; the lines they skip and why; damage shares."""
    used = [i for i, pl in enumerate(rows[0]["lines"]) if pl["used"]]
    o = []
    if d["pre"]:
        o.append("Before the pull: " + "; ".join((f"at {t}: " if t else "") + a for t, a in d["pre"]) + ".")
        o.append("")
    head = "| # | Priority (the first line whose condition holds is cast) | " + " | ".join(label_md(cls, r["label"], src) + " casts/min" for r in rows) + " |"
    o += [head, "|---|---|" + "---|" * len(rows)]
    for n, i in enumerate(used, 1):
        cells = []
        for r in rows:
            c = r["lines"][i]["cpm"]
            cells.append(f"{c:.1f}" if c is not None else "as ready")
        o.append(f"| {n} | {d['lines'][i]['text']} | " + " | ".join(cells) + " |")
    skipped = {}
    for i, pl in enumerate(rows[0]["lines"]):
        if not pl["used"]:
            skipped.setdefault(pl["why"], []).append(d["lines"][i]["text"])
    if skipped:
        o.append("")
        o.append("Lines of the simulator's rotation these builds never cast: " + "; ".join(
            f"{', '.join(dict.fromkeys(t.split(': ', 1)[-1] for t in texts))} ({why})" for why, texts in skipped.items()) + ".")
    abil = []
    for r in rows:
        for k in r["shares"]:
            if k not in abil:
                abil.append(k)
    top = sorted(abil, key=lambda k: -max(r["shares"].get(k, 0) for r in rows))[:10]
    if top:
        o += ["", "Damage by ability" + (" (threat for tanks)" if d["tank"] else "") + ":", "",
              "| Ability | " + " | ".join(label_md(cls, r["label"], src) for r in rows) + " |", "|---|" + "---|" * len(rows)]
        for k in top:
            o.append(f"| {k} | " + " | ".join(f"{r['shares'].get(k, 0) * 100:.0f}%" for r in rows) + " |")
    return o


def raid_rotation_page(cls):
    page = paths.rotation_page(cls, "raid")
    o = [f"# {cls.title()} — raid rotations (generated)", "",
         f"> Generated by `_reference/data/render_rotations.py` on {datetime.date.today().isoformat()} from the raid simulator's "
         f"rotation files and its runs of every build ({sims_text(cls)}): each build's rotation is the simulator's priority list with the lines that build never "
         "casts removed, and the casts per minute measured on the training dummy (tanks: in the raid setting). Our builds and the simulator's own "
         "builds; builds that cast the same lines share a table. A line's condition reads left to right (spell names from the simulator's "
         "database). The leveling priority the fight lab plays is on the [leveling rotation page](../leveling/rotation.md). Models of the beta, "
         "not measurements. Do not hand-edit.", ""]
    # (2026-12-09, the Delegator's second read, item 13) the runs behind the casts may predate the pin the rotation files are read under
    runs = [_json(paths.raidsim_dir(cls) / f"{sp}.json") or {} for sp, _ in raid_specs(cls)]
    old = sorted({((r.get("sim") or {}).get("commit") or "?")[:7] for r in runs if r.get("sim")} - {SI.pin()})
    if old:
        dates = sorted({r.get("date") for r in runs if r.get("sim") and (r["sim"].get("commit") or "?")[:7] in old and r.get("date")})
        o += [f"> The priority lists are the rotation files as they are now (the simulator pinned at {SI.pin()}); the casts per minute and the "
              f"rankings in the tables come from the training-dummy races named above ({', '.join(dates)}), which were not repeated after the "
              "re-pin: the player pages' full-raid numbers are the current ones.", ""]
    n = 0
    for spec, entry in raid_specs(cls):
        d = spec_data(cls, spec)
        if not d or not d["rows"]:
            continue
        n += 1
        ours = d["apl"].startswith("_reference/")
        base_ours = entry["apl"].startswith("_reference/")   # our own base rotation (the note below says what it adds)
        o += [f"## {spec}" + (" (tank)" if d["tank"] else ""), "",
              (f"Our rotation `{pathlib.Path(d['apl']).name}`" + (f" (our base rotation `{pathlib.Path(entry['apl']).name}` with the changes below)"
                                                                  if pathlib.Path(d["apl"]).name != pathlib.Path(entry["apl"]).name else "") if base_ours
               else f"Our tuned rotation `{pathlib.Path(d['apl']).name}` (the simulator's `{pathlib.Path(entry['apl']).name}` with the changes below)" if ours
               else f"The simulator's rotation file `{pathlib.Path(d['apl']).name}`")
              + f" ({SI.label(d['sim'], short=True)}), {d['iterations']} fights of {d['duration']:.0f} s per build "
              + ("on the training dummy." if d["setting"] == "dummy" else "in the raid setting.") + " Ranking: [raid README](README.md).", ""]
        if entry.get("rotation_note"):
            o += [entry["rotation_note"], ""]
        o += ["**Rotation search** (every change kept had to win on two random seeds and cost none of the tuning builds more than 0.1%):", ""]
        o += (raid_tuning_lines(cls, spec, "raid") if d["tank"] else raid_tuning_lines(cls, spec, "dummy") + raid_tuning_lines(cls, spec, "raid")) + [""]
        raid_apl = raidrun().apl_path(entry, repo(), "raid")
        if not d["tank"] and raid_apl != raidrun().apl_path(entry, repo(), "dummy"):
            pm = presets_mod()
            N = names()
            ra = json.load(open(raid_apl, encoding="utf-8"))
            o += ["The raid rotation (a fully buffed raid: Blessing of Wisdom and Mana Spring change what mana is worth), top priority first:", ""]
            o += [f"{i}. {pm.action(it.get('action', {}), N)}" for i, it in enumerate(expand_groups(ra), start=1)] + [""]   # groups inlined (2026-12-09, item 13)
            o += ["The tables below are the training-dummy rotation, filtered per build:", ""]
        for k, rows in _groups(d):
            o += [f"### " + ", ".join(label_md(cls, r["label"], page) + f" ({r['by']}, {r['dps']:.0f} DPS)" for r in rows), ""]
            o += rotation_block(cls, d, rows, page) + [""]
    if not n:
        o += ["No raid spec of this class runs in the community simulator: healers are measured in the healer lab, whose priorities are in "
              "`_reference/data/heallab/`.", ""]
    return "\n".join(o).rstrip("\n") + "\n"


# ------------------------------------------------------------------------------------------------ leveling
@functools.lru_cache(maxsize=None)
def fl_module(cls):
    sys.path.insert(0, str(HERE / "fightlab"))
    fr = _load("fightlab_run_for_rotations", HERE / "fightlab" / "run.py")
    return __import__(fr.MODULES[cls][0])


SPECIAL = {("shaman", "elemental-dps"): "decide_elemental", ("druid", "balance-dps"): "decide_balance", ("hunter", "melee-dps"): "decide_melee"}


def fl_description(cls, spec, aoe=False):
    cm = fl_module(cls)
    fn = SPECIAL.get((cls, spec))
    txt = None
    if fn:
        for c in [v for v in vars(cm).values() if isinstance(v, type)]:
            if hasattr(c, fn) and getattr(c, fn).__doc__:
                txt = " ".join(getattr(c, fn).__doc__.split())
                break
    txt = txt or cm.DESCRIPTION
    if aoe:
        txt = ("Pulls of several mobs: area attacks when enough mobs stand in reach, then damage over time spread over the pull, else the "
               "single-target priority below. " + txt)
    return txt


def fl_reports(cls):
    out = []
    for p in sorted(paths.fightlab_dir(cls).glob("*.json")):
        if p.name.endswith("-calibration.json"):
            continue
        r = _json(p)
        if r and r.get("levels"):
            out.append((p, r))
    return out


def fl_build_table(r, bid, per):
    levels = sorted(per, key=int)
    abil = []
    for L in levels:
        for k in per[L].get("casts") or {}:
            if k not in abil:
                abil.append(k)
    top = levels[-1]
    kills = {L: max(per[L].get("kills") or 1, 1) for L in levels}
    abil.sort(key=lambda k: -(per[top].get("casts") or {}).get(k, 0))
    o = ["| Ability | " + " | ".join(f"L{L} casts/kill" for L in levels) + f" | Damage at L{top} |", "|---|" + "---|" * (len(levels) + 1)]
    for k in abil:
        cells = [f"{(per[L].get('casts') or {}).get(k, 0) / kills[L]:.1f}" for L in levels]
        o.append(f"| {k} | " + " | ".join(cells) + f" | {(per[top].get('shares') or {}).get(k, 0) * 100:.0f}% |")
    return o


@functools.lru_cache(maxsize=None)
def fl_runner():
    sys.path.insert(0, str(HERE / "fightlab"))
    return _load("fightlab_run_for_rotations", HERE / "fightlab" / "run.py")


@functools.lru_cache(maxsize=None)
def leveling_steps():
    return {k: v for k, v in json.load(open(HERE / "leveling-steps.json", encoding="utf-8")).items() if not k.startswith("_")}


def leveling_rotation_page(cls):
    """2026-10-15 page audit B5: the page opens with the build each player leveling page picks and the rotation it plays; every such
    rotation gets a section (the arcane-, subtlety-, demonology-, destruction-leveling rotations have no fight-lab report: their section
    gives the priority in the player page's words, the tuned rules and the page builds' times per kill); the remaining fight-lab reports
    follow as research. A compared build that plays another rotation than the report's says so in its heading (the frostfire report
    compares its build with itself under the Frost rotation: two identical headings before)."""
    page = paths.rotation_page(cls, "leveling")
    o = [f"# {cls.title()} — leveling rotations (generated)", "",
         f"> Generated by `_reference/data/render_rotations.py` on {datetime.date.today().isoformat()} from the fight lab (`_reference/data/fightlab/`): "
         "the priority each class module plays against same-level mobs, and what every simulated leveling build casts per kill at each level "
         "bracket (talent abilities appear from the level the build takes them). A model of the beta, not a measurement. Do not hand-edit.", ""]
    picks = page_picks(cls, "leveling")
    reports = fl_reports(cls)
    by_spec = {}
    for p, r in reports:
        if not p.stem.endswith("-aoe"):
            by_spec.setdefault(r["spec"], (p, r))
    levels = sorted({L for x in picks for L in x["levels"]})
    if picks:
        o += ["## The player pages' builds", "",
              "The build each spec's [leveling page](../../leveling/README.md) shows first, the fight-lab rotation it plays and its time per kill "
              "(seconds; the level-weighted mean counts higher levels more). Each spec plays a rotation built for its own tree.", "",
              "| Spec | Page build | Rotation | " + " | ".join(f"L{L}" for L in levels) + " | Weighted |", "|---|---|---|" + "---|" * (len(levels) + 1)]
        for x in picks:
            rot = x["rotation"]
            o.append(f"| [{x['name']}](../../leveling/{x['slug']}.md){' ✅' if x['recommended'] else ''} | {label_md(cls, x['build']['id'], page)} | "
                     + (f"[{rot}](#{rot})" if rot else "-") + " | " + " | ".join(f"{x['levels'][L]:.1f}" if L in x["levels"] else "-" for L in levels)
                     + (f" | {x['weighted']:.1f} |" if x["weighted"] else " | - |"))
        o += ["", "✅ = a recommended spec for leveling (the fastest, or within 3% of it).", ""]
    fr = fl_runner()
    steps = leveling_steps().get(cls, {})

    def report_section(p, r, aoe):
        spec = r["spec"]
        out = [f"Report: [fightlab/{p.stem}.md](fightlab/{p.stem}.md).", ""]
        for i, (bid, per) in enumerate([(r["build"], r["levels"])] + list(r.get("compare", {}).items())):
            if not per:
                continue
            played = fr.spec_of_build(cls, bid, spec) if i else spec
            own = fr.spec_of_build(cls, bid, None)
            head = label_md(cls, bid, page) + (f" (played with the `{played}` rotation, for comparison)" if played != spec
                                               else f" (played with the `{played}` rotation)" if own and own != played else "")
            if head in seen:   # the same build and rotation in two reports (an AoE variant, an extra report): name the report
                head += f" ({p.stem} report)"
            if head in seen:
                continue
            seen.add(head)
            out += [f"### {head}", ""] + fl_build_table(r, bid, per) + [""]
        return out

    done, seen = set(), set()   # seen: the page's build headings, unique across sections
    for rot in dict.fromkeys(x["rotation"] for x in picks if x["rotation"]):
        users = [x for x in picks if x["rotation"] == rot]
        o += [f"## {rot}", "", "Played by the page build" + ("s" if len(users) > 1 else "") + " of "
              + ", ".join(f"[{x['name']}](../../leveling/{x['slug']}.md) ({label_md(cls, x['build']['id'], page)})" for x in users) + ".", ""]
        if rot in by_spec:
            o += [fl_description(cls, rot), ""]
        st = steps.get(rot)
        if st:
            o += ["The priority in the player page's words:", ""] + (["Before the fight: " + " ".join(st["before"]), ""] if st.get("before") else [])
            o += [f"{i}. {t}" for i, t in enumerate(st.get("steps") or [], 1)] + [""]
            if st.get("between"):
                o += ["Between fights: " + " ".join(st["between"]), ""]
        if fl_tuning_text(cls, rot):
            o += [fl_tuning_text(cls, rot), ""]
        if rot in by_spec:
            p, r = by_spec[rot]
            o += report_section(p, r, False)
            done.add(p)
            in_rep = {r["build"]} | {b for b in (r.get("compare") or {}) if fr.spec_of_build(cls, b, rot) == rot}   # played with this rotation
            missing = [x for x in users if x["build"]["id"] not in in_rep]
        else:
            missing = users
        if missing:
            o += ["Casts per kill of " + ", ".join(label_md(cls, x["build"]["id"], page) for x in missing)
                  + ": not recorded (" + ("its times per kill come from the race records of the search that found it"
                                          if len(missing) == 1 else "their times per kill come from the race records of the searches that found them")
                  + ", which keep times only; the table above has them).", ""]
    for p, r in reports:
        if p in done:
            continue
        spec = r["spec"]
        aoe = p.stem.endswith("-aoe")
        o += [f"## {spec}" + (" in pulls of several mobs" if aoe else "") + (" (research)" if f"## {spec}" in o else ""), "",
              fl_description(cls, spec, aoe), ""]
        if fl_tuning_text(cls, spec):
            o += [fl_tuning_text(cls, spec), ""]
        o += report_section(p, r, aoe)
    return "\n".join(o).rstrip("\n") + "\n"


# ------------------------------------------------------------------------------------------------ build pages
@functools.lru_cache(maxsize=None)
def build_index(cls):
    """build id -> ('raid', spec) for builds in a raid report, and -> ('leveling', report path) for builds in a fight-lab report."""
    idx = {}
    for spec, _ in raid_specs(cls):
        d = spec_data(cls, spec)
        for r in (d or {}).get("rows", []):
            idx.setdefault(("raid", r["label"]), spec)
    # 2026-10-15 page audit B23: a leveling build's page takes the report of its own rotation (the spec's own, or for a hybrid either of
    # its trees' rotations: CLAUDE.md "each spec plays its own rotation"), the build's own report first; before, the first report that
    # listed the build won, whichever rotation played it there
    import spec_modes as SM
    B = builds(cls)
    rots = SM.leveling_rotation_trees(cls)
    cands = {}
    for p, r in fl_reports(cls):
        for bid in [r["build"]] + list(r.get("compare", {})):
            cands.setdefault(bid, []).append((p, r))
    for bid, lst in cands.items():
        b = B.get(bid)
        spec = SM.spec_of(cls, b) if b else None
        lst.sort(key=lambda x: (not (spec and SM.rotation_allows(spec, rots.get(x[1].get("spec"), set()))), x[1].get("build") != bid,
                                x[0].stem.endswith(("-aoe", "-opt"))))
        idx[("leveling", bid)] = lst[0][0]
    return idx


def build_sections(cls, build):
    """Markdown sections for a Forever build page: its DPS rank and rotation (raid) or its leveling rotation."""
    page = paths.build_page("forever", cls, build)
    bid = build["id"]
    idx = build_index(cls)
    o = []
    spec = idx.get(("raid", bid))
    if spec:
        d = spec_data(cls, spec)
        r = next(x for x in d["rows"] if x["label"] == bid)
        rank = [x["label"] for x in d["rows"]].index(bid) + 1
        what = "tank value" if d["tank"] else "training-dummy DPS"
        o += ["## Rank among our builds and the community simulator's", "",
              f"**{rank} of {len(d['rows'])}** for `{spec}` by {what} in the community simulator ({SI.label(d['sim'], short=True)}); "
              f"full ranking and the other builds' rotations: [raid README]({paths.rel(page, paths.scenario_readme(cls, 'raid'))}), "
              f"[raid rotations]({paths.rel(page, paths.rotation_page(cls, 'raid'))}).", ""] + ranking_table(cls, d, page, highlight=bid) + [""]
        o += ["## Rotation (community simulator, " + ("training dummy" if d["setting"] == "dummy" else "raid setting") + ")", ""]
        o += (raid_tuning_lines(cls, spec, "raid") if d["tank"] else raid_tuning_lines(cls, spec, "dummy") + raid_tuning_lines(cls, spec, "raid")) + [""]
        o += rotation_block(cls, d, [r], page) + [""]
    lp = idx.get(("leveling", bid))
    if lp:
        r = _json(lp)
        per = r["levels"] if r["build"] == bid else r["compare"][bid]
        o += ["## Leveling rotation (fight lab)", "", fl_description(cls, r["spec"], lp.stem.endswith("-aoe")), ""]
        if fl_tuning_text(cls, r["spec"]):
            o += [fl_tuning_text(cls, r["spec"]), ""]
        o += [
              f"What this build casts per kill ([report]({paths.rel(page, lp.with_suffix('.md'))}), all leveling builds: "
              f"[leveling rotations]({paths.rel(page, paths.rotation_page(cls, 'leveling'))})):", ""] + fl_build_table(r, bid, per) + [""]
    if not o and paths.scenario_of(build) == "leveling":
        o += ["## Leveling rotation", "", "Not simulated in the fight lab; the class's leveling priority is on the "
              f"[leveling rotation page]({paths.rel(page, paths.rotation_page(cls, 'leveling'))}).", ""]
    if not o and paths.scenario_of(build) == "raid":
        o += ["## Rotation", "", ("A healer: not in the community simulator, see the healer lab section of the "
                                  if build.get("role") == "healer" else "Not simulated in the community simulator (no spec model of this playstyle there); see the ")
              + f"[raid README]({paths.rel(page, paths.scenario_readme(cls, 'raid'))}).", ""]
    return "\n".join(o)


# ------------------------------------------------------------------------------------------------ main
def main():
    classes = [c for c in (sys.argv[1:] or CLASSES) if c in CLASSES]
    for cls in classes:
        rp = paths.rotation_page(cls, "raid")
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(raid_rotation_page(cls), encoding="utf-8")
        lp = paths.rotation_page(cls, "leveling")
        lp.parent.mkdir(parents=True, exist_ok=True)
        lp.write_text(leveling_rotation_page(cls), encoding="utf-8")
        rs.splice_ordered(paths.scenario_readme(cls, "raid"), "raid", "## DPS ranking", ranking_section(cls))
        # the class README's ranking is render_modes.py's "Which spec is best?" since 2026-09-29
        rs.drop(ROOT / cls / "README.md", "## Raid DPS ranking")
        print(f"{cls}: raid and leveling rotations, DPS ranking written")


if __name__ == "__main__":
    main()
