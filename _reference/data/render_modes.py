"""Player pages by class, mode and spec (2026-09-29, user request: "each class has 3 modes, leveling, raid/dummy/parse and PvP; each
spec gets a build and rotation for each mode; hybrids get their own section; extremely organized for new players").

    python _reference/data/render_modes.py [classes...]

Writes, from the same data as every research page (proposed-builds.json, the raid sim, fight lab and healer lab reports,
spec-builds.json for the generated builds; spec_modes.py decides a build's spec):

  README.md                           every class and where to start (the project's own docs: _reference/README.md)
  <class>/README.md                   the sections "Pick your spec" (a grid of its specs and hybrids x the three modes, the
                                      recommended picks marked) and "Which spec is best?" (per mode); the rest is hand-written
  <class>/<mode>/README.md            one mode: its specs ranked
  <class>/<mode>/<spec>.md            one spec in one mode: the build (talentsforever.com link), talent order (leveling), what to
                                      press, the numbers (raid: also by gear tier, quests and dungeons, pre-BiS and raid BiS, from the
                                      machine-learning pipeline's records raidsim/ml/), alternatives

Everything technical stays in <class>/research/. Generated: never hand-edit (rebuild.py's regen step runs this).
"""
import datetime
import json
import os
import re
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import paths  # noqa: E402
import readme_sections  # noqa: E402
import rest_rule as RR  # noqa: E402  (the rest rule in the footers, 2026-11-21)
import client_gap as CG  # noqa: E402  (the live client against the data, 2026-11-21)
import leveling_incumbents as LI  # noqa: E402  (the leveling stability rule, 2026-12-04)
import gear_tables  # noqa: E402
import simple_rotation  # noqa: E402
import guides  # noqa: E402
import level_guides as LG  # noqa: E402  (the by-level leveling guides, 2026-11-06)
import render_rotations as rr  # noqa: E402
import render_start_here as rs  # noqa: E402
import spec_modes as SM  # noqa: E402
import sim_info as SI  # noqa: E402  (which simulator a record ran on)
from data_build import BUILD as DATA_BUILD, CAPTURED as DATA_CAPTURED, lab_date  # noqa: E402
sys.path.insert(1, str(HERE / "duellab"))
import render_pvp_pages as PP  # noqa: E402  (the PvP player pages from the duel lab, 2026-11-18)

TODAY = datetime.date.today().isoformat()
BUILD = DATA_BUILD
GEN = json.load(open(HERE / "spec-builds.json", encoding="utf-8")) if (HERE / "spec-builds.json").exists() else {}
GEN_MARK = "⚗"   # marks a generated build (spec_builds.py) wherever a player picks one
DER_MARK = "🔬"   # marks a derived build (derive_leveling.py, derive_raid.py, derive_pvp.py): searched in a simulator or from the model + community
DERIVED = {m: json.load(open(HERE / f"derived-{m}.json", encoding="utf-8")) if (HERE / f"derived-{m}.json").exists() else {}
           for m in ("leveling", "raid", "pvp")}


ML_KEYS = ("bis-dummy", "bis-raid", "prebis-dummy", "prebis-raid")   # raidsim/ml_builds.KEYS


def ml_complete(r):
    """A finished record (as raidsim/ml_builds.complete: every tier x setting searched and the comparison race run)."""
    return all(k in (r.get("search") or {}) for k in ML_KEYS) and "compare" in r


def _ml_records(d):
    out = {}
    for p in sorted(d.glob("*.json")) if d.exists() else []:
        if p.name in ("spell-probe.json", "rotations.json"):
            continue
        try:
            r = json.load(open(p, encoding="utf-8"))
        except ValueError:   # a record the pipeline is writing right now
            continue
        if r.get("class") and any(((r.get("search") or {}).get(k) or {}).get("winner") for k in ("bis-dummy", "prebis-dummy")):
            out[(r["class"], r["spec"])] = r
    return out


def ml_tiers():
    """{(class, spec): record} of the machine-learning pipeline (raidsim/ml_pipeline.py) with a pre-BiS or BiS result.
    2026-10-15 page audit B2: the same choice as raidsim/gear_links.py, so a page's tier numbers and its gear table come from one record:
    the current record when it is finished, else the finished one ml_pipeline --fresh kept in ml/prev/ (flagged `_prev`), else a
    current record still being searched (numbers without a gear table)."""
    d = HERE / "raidsim" / "ml"
    cur, prev = _ml_records(d), _ml_records(d / "prev")
    out = {}
    for k in set(cur) | set(prev):
        c, p = cur.get(k), prev.get(k)
        if c and ml_complete(c):
            out[k] = c
        elif p and ml_complete(p):
            out[k] = dict(p, _prev=True)
        else:
            out[k] = c or dict(p, _prev=True)
    return out


TIERS = ml_tiers()
OWN_ROT = (json.load(open(HERE / "fightlab" / "own-rotation.json", encoding="utf-8"))
           if (HERE / "fightlab" / "own-rotation.json").exists() else {})   # {class: {build id: {rotation, levels}}}


def unused_talents():
    """{(class, build id): [row]} of raidsim/unused_abilities.py: talents whose ability the rotation does not cast, and why they stay."""
    p = HERE / "raidsim" / "unused-abilities.json"
    out = {}
    if p.exists():
        for r in json.load(open(p, encoding="utf-8")).get("rows", []):
            out.setdefault((r["class"], r["build"]), []).append(r)
    # the play check's own verdicts fill in what that record lacks (2026-11-20: today's Frost and Prot-Ret picks hold Ice Block and
    # Templar's Bulwark, which it never measured): a talent ability the full raid never casts and the check judged defensive. A build
    # in several entries is read in its home entry (its highest full-raid number).
    pc = HERE / "raidsim" / "play-check.json"
    if pc.exists():
        home = {}
        for cls, ents in json.load(open(pc, encoding="utf-8")).items():
            for e, r in (ents or {}).items():
                for b, f in ((r or {}).get("builds") or {}).items():
                    if f.get("dps") is not None and ((cls, b) not in home or f["dps"] > home[(cls, b)][0]):
                        home[(cls, b)] = (f["dps"], f)
        for (cls, b), (_, f) in home.items():
            have = {u["talent"] for u in out.get((cls, b), [])}
            for x in f.get("abilities") or []:
                t, _, why = x.partition(": ")
                if why.startswith("situational (defensive)") and t not in have:
                    out.setdefault((cls, b), []).append({"talent": t, "kind": "situational", "advice": "a defensive for emergencies, so it has no line"})
    return out


UNUSED = unused_talents()


def _raidsim_run():
    """raidsim/run.py, loaded by its path under its own name: the fight lab's run.py may already sit in sys.modules as "run"."""
    import importlib.util
    if str(HERE / "raidsim") not in sys.path:
        sys.path.insert(0, str(HERE / "raidsim"))
    mod = sys.modules.get("raidsim_run")
    if mod is None:
        spec = importlib.util.spec_from_file_location("raidsim_run", HERE / "raidsim" / "run.py")
        mod = importlib.util.module_from_spec(spec)
        sys.modules["raidsim_run"] = mod
        spec.loader.exec_module(mod)
    return mod


# buffs a rotation can ask for that come from gear, by the enchant (effect id) that gives them (the simulator's enchants.go)
GEAR_AURAS = {"Revelation": 8217}


def gear_missing(cls, entry_name):
    """The GEAR_AURAS names the entry's gear set does not give (no item there carries the enchant)."""
    import argparse
    try:
        RUN = _raidsim_run()
        RUN.set_game("forever")
        repo = RUN.repo_path(argparse.Namespace(repo=None))
        g = RUN.SPECS[cls][entry_name].get("gear")
        gp = pathlib.Path(RUN.sim_path(g)) if g else None
        gp = gp if gp and gp.is_absolute() else (repo / g if g else None)
        items = json.load(open(gp, encoding="utf-8")).get("items") or [] if gp and gp.exists() else []
    except Exception as e:   # noqa: BLE001
        print(f"WARNING: gear_missing({cls}, {entry_name}): {type(e).__name__}: {e}", file=sys.stderr)
        return set(GEAR_AURAS)
    have = {it.get("enchant") for it in items if isinstance(it, dict)}
    return {n for n, eid in GEAR_AURAS.items() if eid not in have}


def const_named(cls, entry_name):
    """{name: True/False} for the named conditions of the entry's raid rotation that are constants (switches it keeps on or off, and
    named conditions made of them): simple_rotation reads them as always or never (2026-11-21, B10: Subtlety's "Use Backstab" line)."""
    import argparse
    try:
        RUN = _raidsim_run()
        RUN.set_game("forever")
        repo = RUN.repo_path(argparse.Namespace(repo=None))
        apl = json.load(open(RUN.apl_path(RUN.SPECS[cls][entry_name], repo, "raid"), encoding="utf-8"))
        import render_sim_presets as RSP
    except Exception as e:   # noqa: BLE001
        print(f"WARNING: const_named({cls}, {entry_name}): {type(e).__name__}: {e}", file=sys.stderr)
        return {}
    defs = {v.get("name"): v.get("value") for v in apl.get("valueVariables") or []}
    out = {}
    for n, v in defs.items():
        c = RSP.const_value(v, defs)
        if c is not None:
            out[n] = c
    return out


def timing_lines(cls, entry_name, texts, shown_spells=None):
    """The named conditions a raid page's list leans on ("(timing: see below)"), each with its definition from the rotation's
    valueVariables and the names those definitions use in turn, for a page whose guide does not explain them (2026-11-20, the audit
    session: the cat's list marked seven of its eight lines, Subtlety's four, and both guides are placeholders). Technical names (guards,
    settings) stay out, as on the list."""
    import argparse
    try:
        RUN = _raidsim_run()
        RUN.set_game("forever")
        repo = RUN.repo_path(argparse.Namespace(repo=None))
        apl = json.load(open(RUN.apl_path(RUN.SPECS[cls][entry_name], repo, "raid"), encoding="utf-8"))
        import render_sim_presets as RSP
        N = RSP.Names(repo)
    except Exception as e:   # noqa: BLE001
        print(f"WARNING: timing_lines({cls}, {entry_name}): {type(e).__name__}: {e}", file=sys.stderr)
        return []
    defs = {v.get("name"): v.get("value") for v in apl.get("valueVariables") or []}
    consts = {n: str(v["const"].get("val")) for n, v in defs.items() if isinstance(v, dict) and "const" in v}
    shown = set(shown_spells or [])
    # only the lines the page shows: single target (no "number of targets = 2"), a spell of the list, no item, potion or cleave name
    skip = re.compile(r"targets:|Cleave|[Pp]otion|Rune|Tea\b|MCP|item|Elune|Eureka", re.I)
    names = []
    for t in texts:
        m = re.search(r":\s*cast (.+?)(?: \(rank \d+\))?\s*$", t)
        if not m or (shown and m.group(1) not in shown):
            continue
        if re.search(r"number of targets (?:=|≥|>) ?[2-9]", t) and not re.search(r"not \(number of targets = [2-9]", t):
            continue
        for n in re.findall(r"“(.+?)”", t):
            if n not in names:
                names.append(n)
    out = []
    for n in names:
        if n not in defs or n in consts or simple_rotation.TECH_NAMED.search(n) or skip.search(n):
            continue
        txt = RSP.val(defs[n], N)
        for c, v in consts.items():   # a named constant written in place: "combo points ≥ “Rip target CP”" -> "combo points ≥ 4"
            txt = txt.replace(f"“{c}”", v)
        txt = re.sub(r"\(([^()]+?)(?: or \1)+\)", r"\1", txt)   # one talent's ranks: "(Boot Knife is taken or Boot Knife is taken ...)"
        if re.search(r"(?:^| and )false(?: and |$)", txt):
            txt = "never (a switch this rotation keeps off)"
        out.append(f"- “{n}”: {txt}")
        if len(out) >= 10:
            break
    if not out:
        return []
    return ["", "**The timing** (the simulator's own named conditions, in its words, until this page's guide is rewritten):", ""] + out + [""]
TIER_KEYS = (("dungeon", "Quests and dungeons"), ("prebis", "Pre-BiS"), ("bis", "Raid BiS"))   # (2026-11-18: the third tier; "Phase 1 BiS" before)
SLOTS = ["Head", "Neck", "Shoulders", "Back", "Chest", "Wrist", "Hands", "Waist", "Legs", "Feet", "Finger", "Finger", "Trinket", "Trinket",
         "Main hand", "Off hand", "Ranged/relic"]
RANKINGS = ROOT / "_reference" / "dps-rankings.md"


# the simulator the pages' other numbers come from: beta 70291 (2ce8265) with the 2026-10-09 audit (Atiesh out of the full raid, the
# downranking penalty, hit rules). Gear-tier records searched before it ran on older simulators (40be98e / b0f0df3, Atiesh in): flagged
# (2026-10-09: the mage page ranked Arcane first in a full raid and last in its tier table)
SIM_SINCE = "2026-10-09"


def tier_sim(r):
    """The simulator commit an ML record's page numbers ran on (as raidsim/ml_builds.sim_of): the comparison race's, the final search's,
    the record's own, else the pin of its date."""
    c = (r.get("compare") or {}).get("commit") or ((r.get("search") or {}).get("bis-dummy") or {}).get("commit") or r.get("commit")
    return {"commit": c[:7]} if c else {"commit": SI.commit_of_date(r.get("date"))}


def tier_names():
    """The gear tiers the ML records have searches for, in words ("pre-BiS and raid BiS"; the quests-and-dungeons tier once
    dungeon_tier.py has run, 2026-11-18)."""
    have = [name for t, name in TIER_KEYS if any(((r.get("search") or {}).get(f"{t}-raid") or {}).get("winner") for r in TIERS.values())]
    names = [n[0].lower() + n[1:] for n in have] or ["pre-BiS", "raid BiS"]
    return ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else names[0]


def tier_date(r):
    """The latest date of a record's tier searches (its own date when they carry none)."""
    ds = [((r.get("search") or {}).get(f"{t}-{w}") or {}).get("date") for t, _ in TIER_KEYS for w in ("raid", "dummy")]
    return max([d for d in ds if d] or [r.get("date") or ""])


def tier_stale_note(dates):
    old = sorted({d for d in dates if d and d < SIM_SINCE})
    if not old:
        return []
    return [f"*Gear-tier numbers searched on {', '.join(old)}, on an older simulator build than the rest of this page (before beta "
            f"70291 and the 2026-10-09 audit that took Atiesh out of the full raid): they run 3-7% high and can order the specs "
            f"differently than the full-raid ranking. The searches are queued to run again.*", ""]


def tier_not_split(r, k):
    """A hybrid's tier winner with 30 points in the tree its entry's rotation is built for (as raidsim/ml_builds.not_split): that tree's
    build, not a split, so the hybrid's page and the class index leave its number out (2026-10-16: the Elemental-Enhancement page showed
    the search's 19/32/0, an Enhancement build)."""
    s = (r.get("search") or {}).get(k) or {}
    if not r.get("spec", "").startswith("Hybrid") or not s.get("winner"):
        return ""
    own = SM.RAID_ENTRY_TREES.get((r["class"], s.get("entry")), set())
    deep = [t for t, v in s["winner"]["allocation"].items() if sum(n for _, n in v) >= 30 and t in own]
    return f"the search ended at {s['winner']['split']}, 30 points in {deep[0]}: that tree's build, not a split" if deep else ""


def tier_dps(r, k):
    w = ((r.get("search") or {}).get(k) or {}).get("winner")
    return f"{w['dps']:.0f}" if w and not tier_not_split(r, k) else "-"


def page_gear(r, tier):
    """The set a page shows for a tier (as raidsim/ml_builds.page_gear): the full-raid winner's own set when it plays another entry."""
    g = r.get("gear") or {}
    return g.get(f"{tier}-raid") or g.get(tier)


def setup_line(cls, entry, held, named=()):
    """What the simulator sets up from the entry's class options and the rotation never casts (2026-11-08 full page read WL1, H7: the
    warlock's Imp sacrifice, about 10% of the damage, and the Lone Wolf hunter's missing pet were only in the guide text; 2026-11-09 W27:
    the Fury page never named Berserker Stance, the entry's starting stance, because its rotation never casts a stance). `named`: the
    spells the page's pre-pull and keep-up lines already name."""
    spec = ((json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8")).get(cls) or {}).get(entry) or {}).get("spec") or {}
    co = ((spec.get(cls) or next(iter(spec.values()), {}) or {}).get("options") or {}).get("classOptions") or {}
    stance = {"WarriorStanceBerserker": "Berserker Stance", "WarriorStanceBattle": "Battle Stance",
              "WarriorStanceDefensive": "Defensive Stance"}.get(co.get("defaultStance"))
    if cls == "warrior" and stance and not any("Stance" in x for x in named):
        return f"**Setup, before the pull:** **{stance}**: the simulator starts the fight in it, and the rotation below assumes it."
    s = co.get("summon")
    if cls == "warlock" and (s or co.get("sacrificedDemon")):
        armor = {"DemonArmor": "Demon Armor", "DemonSkin": "Demon Skin"}.get(co.get("armor"))
        arm = f" Keep **{armor}** on you." if armor else ""
        # the official simulator's options (2026-11-21, the audit session's B11: the Wrack page had no setup line and no Demon Armor):
        # sacrificedDemon, a demon sacrificed and none out; pactSacrifice, one sacrificed and another out under Demonic Pact
        sd = co.get("sacrificedDemon")
        if sd and "Demonic Sacrifice" in held:
            return (f"**Setup, before the pull:** **Summon {sd}**, then **Demonic Sacrifice** it: you fight with its buff and no demon, "
                    "which the rotation below assumes." + arm)
        ps = co.get("pactSacrifice")
        if s and ps and "Demonic Sacrifice" in held:
            return (f"**Setup, before the pull:** **Summon {ps}** and **Demonic Sacrifice** it, then **Summon {s}** and keep it out all "
                    "fight" + (": **Demonic Pact** keeps the sacrifice's buff while it is out." if "Demonic Pact" in held else ".") + arm)
        if not s:
            return None
        if co.get("sacrificeSummon") and "Demonic Sacrifice" in held:
            return (f"**Setup, before the pull:** **Summon {s}**, then **Demonic Sacrifice** it: you fight with its buff and no demon, which the "
                    "rotation below assumes." + arm)
        return f"**Setup, before the pull:** **Summon {s}** and keep it out all fight." + arm
    if cls == "hunter" and co.get("petType") == "PetNone" and "Lone Wolf" in held:
        return "**Setup, before the pull:** **Dismiss Pet**: **Lone Wolf** only works while you have no pet out."
    pet = co.get("petType")
    if cls == "hunter" and pet and pet != "PetNone":
        # (2026-12-09, the Delegator's read A3/R3) the entry fights with a pet the rotation never summons: a player following How to
        # play alone had no pet out on the Marksmanship pet build
        tsa = " Turn on **Trueshot Aura** too." if "Trueshot Aura" in held and "Trueshot Aura" not in named else ""
        return (f"**Setup, before the pull:** **Call Pet** (your {re.sub(r'^Pet', '', pet).lower()}) and send it at the boss as the "
                "fight starts; it attacks on its own, and the numbers on this page count it out all fight." + tsa)
    return None


def idle_note(cls, b, text, entry=None, spec=None):
    """Talents of the page's build that do nothing on this page (2026-11-08, user: "the resto druid talent spec says to take Improved
    Wrath. Why would that ever be a thing? ... Check things like that constantly"). Since 2026-11-21 (the audit session's B13) from one
    source, a removal run (zero_talents.py: the raid play check's zero talents; the leveling filler pass's record on the build's order),
    never from a reading of the tooltips (the Marksmanship page had listed Trueshot Aura, whose removal changes the result). The page says
    in one line which points are there for a deeper talent and which found no more useful legal home; a raid utility point says so."""
    import zero_talents as ZT
    if b.get("content") in ("raid", "dungeon"):
        zero = ZT.raid(cls, b["id"], entry)
    else:
        zero = ZT.leveling(cls, None, b.get("order"), spec=spec, build=b.get("id"))
    held = {n: r for items in (b.get("allocation") or {}).values() for n, r in items if r}
    zero = {t: w for t, w in zero.items() if t in held}
    if not zero:
        return []
    names = lambda xs: (", ".join(xs[:-1]) + " and " + xs[-1]) if len(xs) > 1 else xs[0]   # noqa: E731
    gates, needs, stays, util = {}, {}, [], []
    raid = b.get("content") in ("raid", "dungeon")
    import trash_tags as UTG   # (2026-11-23) not utility_tags: the leveling play check fingerprints that file

    import page_lint as PLB
    book_ = set(PLB.LG.book(cls))

    def pt(t, r):   # (2026-11-23) a raid page names what a boss-dead point does on trash, or that it is a defensive button
        tu = UTG.trash_use(cls, t, r) if raid else None   # the build's own rank (the second read, item 33)
        if tu:
            return f"**{t}** ({r}; on trash: {tu})"
        if raid and UTG.raid_utility(cls, t):   # (2026-12-04) raid value the simulator does not play: Dreamstate's Innervate on a healer
            return f"**{t}** ({r}; {UTG.raid_utility(cls, t)})"
        if raid and t in book_ and UTG.defensive_button(cls, t):
            return f"**{t}** ({r}; a defensive button you press)"
        return f"**{t}** ({r})"
    # a gate is named by the function the talent tables use (gate_kind on the page's own build), so the line and the table agree; the
    # play check of 2026-11-20 wrote its gates as the validator's errors ("gate: Death Wish (tier 5) needs 20 points ...") (2026-11-21)
    import gate_kind as GK
    import validate_builds as VB
    trees, st = VB.load_forever()[cls], GK.state_of(b.get("allocation") or {})
    for t, w in sorted(zero.items()):
        r = held[t]
        kind = GK.gate_kind(trees, st, t) if (w.startswith("gate:") or "tier point" in w or "prerequisite" in w) else None
        mt = re.match(r"tier point for (.+?) \(tier \d+\)", kind or "") or re.search(r"tier point for (.+?) \(tier \d+\)", w)
        mp = re.match(r"prerequisite of (.+)", kind or "") or re.search(r"prerequisite of (.+?)(?:;|$)", w)
        mu = re.search(r"utility filler \((.+?)\)", w)
        if not mu and w.startswith("recorded filler") and b.get("content") in ("raid", "dungeon"):   # with a raid utility tag (Feral Charge's interrupt)
            import page_lint as PL
            u = PL.raid_utility(cls, t)
            mu = re.match(r"(.+)", u) if u else None
        if mt:
            gates.setdefault(mt.group(1), []).append(pt(t, r))
        elif mp:
            needs.setdefault(mp.group(1).strip(), []).append(pt(t, r))
        elif mu:
            import page_lint as PL
            if t in set(PL.LG.book(cls)):   # a talent ability (Silence, Feral Charge)
                util.append(f"**{t}** ({r}) is not in the rotation: it is there for {mu.group(1)}, which the raid simulator does not measure")
            else:   # a passive (Martyrdom, Flame Throwing): nothing to press (2026-11-21)
                util.append(f"**{t}** ({r}) changes nothing the raid simulator measures: it is there for {mu.group(1)}")
        elif re.search(r"the raid's .+ itself|ability: |kept: utility", w):
            continue   # the raid's own buff, a situational ability, a value the lab cannot see: not "nothing"
        else:
            stays.append(pt(t, r))
    if raid:   # (2026-11-23) "no effect on a boss"; "tier point" stays the reason; never "does nothing" for a point that works on trash
        parts = [f"{names(v)} {'is a tier point' if len(v) == 1 else 'are tier points'} for **{k}**" for k, v in gates.items()]
        parts += [f"{names(v)} {'is' if len(v) == 1 else 'are'} needed for **{k}**" for k, v in needs.items()]
        if stays:
            parts.append(f"{names(stays)}: no more useful legal talent was found for "
                         f"{('its point' if stays[0].split(';')[0].endswith('(1)') or stays[0].endswith('(1)') else 'its points') if len(stays) == 1 else 'their points'}")
        out = [f"{PL_BOSS_LINE} " + "; ".join(parts) + ".", ""] if parts else []
        if util:
            out += ["**Taken for raid utility:** " + "; ".join(util) + ".", ""]
        return out
    parts = [f"{names(v)} only count{'s' if len(v) == 1 else ''} toward the points the tree needs before **{k}**" for k, v in gates.items()]
    parts += [f"{names(v)} {'is' if len(v) == 1 else 'are'} needed for **{k}**" for k, v in needs.items()]
    if stays:
        parts.append(f"{names(stays)} {'does' if len(stays) == 1 else 'do'} nothing here, and no more useful legal talent was found for "
                     f"{('its point' if stays[0].endswith('(1)') else 'its points') if len(stays) == 1 else 'their points'}")
    out = [f"{PL_IDLE_LINE} " + "; ".join(parts) + ".", ""] if parts else []
    if util:
        out += ["**Taken for raid utility:** " + "; ".join(util) + ".", ""]
    return out


PL_IDLE_LINE = "**Points the fight lab measures at nothing:**"   # page_lint.IDLE_LINE (the check reads around it)
PL_BOSS_LINE = "**Points with no effect on a boss:**"   # (2026-11-23) the raid pages' header: page_lint.BOSS_LINE


def tree_legal(cls, alloc):
    """True when an allocation ({tree: [[talent, ranks], ...]}) is legal on today's trees (gating, prerequisites, caps, 51 points)."""
    import validate_builds as VB
    state = {t: {n: k for n, k in items if k} for t, items in alloc.items()}
    errors = []
    VB.check_state(VB.load_forever()[cls], state, "tier", errors)
    return not errors and sum(sum(v.values()) for v in state.values()) <= VB.TOTAL_POINTS


TIER_BEST_FILE = HERE / "raidsim" / "tier-best.json"
TIER_BEST = json.load(open(TIER_BEST_FILE, encoding="utf-8")) if TIER_BEST_FILE.exists() else {}
SET_NAME = {"dungeon": "the Quests and dungeons set", "prebis": "the Pre-BiS set", "bis": "the Raid BiS set",
            "standard": "the standard set (the number at the top of the page)"}


def tier_best_lines(cls, spec, src, top, tb, r):
    """The tier table from raidsim/tier_best.py (2026-11-21, the audit session's interim fix): this build in the best set each tier
    allows, and which set that is, with the gear table of the tier sets below it."""
    o = [f"**By gear tier** (this build in the best set each tier allows, full raid, {tb.get('fights', 0):,} fights; "
         f"[every spec]({paths.rel(src, RANKINGS)})):", "", "| Gear | Full raid DPS | In |", "|---|---|---|"]
    worse = []
    for t, name in TIER_KEYS:
        v = (tb.get("tiers") or {}).get(t)
        if not v:
            continue
        where = "its own set" if v["set"] == t else SET_NAME.get(v["set"], v["set"])
        if v["set"] != t and v.get("own"):
            where += f" (its own set: {v['own']:.0f})"
            worse.append(f"{name} ({v['own']:.0f} in its own set, {v['dps']:.0f} in {SET_NAME.get(v['set'], v['set']).split(' (')[0]})")
        o.append(f"| {name} | {v['dps']:.0f} | {where} |")
    o += ["", "*Each tier's number is this build in its own tier set, in a lower tier's set, or in the standard set when every item of "
          "it is allowed in the tier, whichever is best. The tier sets were chosen for the builds and rotations of before 2026-11-20 and "
          "are being made again for this build.*", ""]
    gt = gear_tables.table(cls, spec) if r else []
    if gt:
        il = "; ".join(f"{name} {(page_gear(r, t) or {}).get('ilvl', '-')}" for t, name in TIER_KEYS if page_gear(r, t))
        o += [f"**The gear** (each tier's own set; average item level: {il}; each item opens its Wowhead page, with where it drops and its "
              "enchant):", ""] + gt + [""]
        if worse:
            o += ["*This build does better outside its own set in " + "; ".join(worse) + ": those columns show the set made for an "
                  "earlier build.*", ""]
        o += gear_tables.raid_note(cls, spec)   # (2026-11-22: no raid is in Forever yet; Molten Core is not coming)
        sl = gear_tables.sim_line(cls, spec)
        if sl:
            o += [sl, ""]
    return o


def tier_lines(cls, spec, src, top):
    """A spec raid page's DPS by gear tier: the best talents per tier and setting in the spec's own gear, and that gear."""
    if gear_tables.has_lists(cls, spec):   # (2026-11-23) the three gear lists replace the tier table and the tier sets
        o = ["**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item "
             "opens its Wowhead page):", ""] + gear_tables.lists_section(cls, spec)
        sl = gear_tables.sim_line(cls, spec)
        return o + ([sl, ""] if sl else []) + page_text_lines(cls, spec)
    r = TIERS.get((cls, spec))
    tb = (TIER_BEST.get(cls) or {}).get(spec)
    if tb and tb.get("build") == top.get("id") and tb.get("tiers"):
        return tier_best_lines(cls, spec, src, top, tb, r)
    if not r:
        return []
    flat = lambda a: {n: k for items in a.values() for n, k in items}   # noqa: E731
    o = ["**By gear tier** (the spec's best talents for each tier and setting in its own gear, found by this project's machine-learning "
         f"search in the community simulator, {SI.label(tier_sim(r), short=True)}; [every spec]({paths.rel(src, RANKINGS)})):", "",
         "| Gear | Full raid DPS | Best talents |", "|---|---|---|"]
    for t, name in TIER_KEYS:
        w = ((r.get("search") or {}).get(f"{t}-raid") or {}).get("winner")
        if not w:
            continue
        ns = tier_not_split(r, f"{t}-raid")
        if ns:
            o.append(f"| {name} | - | none as a split ({ns}) |")
            continue
        # the talents ml_builds.shown() gives: moved out of abilities the winner never casts (tidy_winners), else the BiS raid winner
        # with its free points following the hand draft (the written build), else the winner
        al = ((r.get("tidied") or {}).get(f"{t}-raid") or ((r.get("aligned_raid") or {}) if t == "bis" and (r.get("aligned_raid") or {}).get("moves") else None)
              or w)
        same = {n: k for n, k in flat(al["allocation"]).items() if k}
        if not tree_legal(cls, al["allocation"]):   # 2026-11-08 (page audit O5): a winner of the trees before a patch opens another build
            o.append(f"| {name} | - | being searched again: the talents found before the latest talent change are no longer legal |")
            continue
        tl = "this build" if rs.flat(top) == same else f"[{al['split']}]({rs.tf_link(cls, same)})"
        if tl != "this build" and t == "bis" and f"confirms {top['id']} " in ((r.get("builds") or {}).get("why") or ""):
            tl += " (as good as this build in this gear)"
        o.append(f"| {name} | {tier_dps(r, f'{t}-raid')} | {tl} |")
    # a table whose tiers read out of order (a higher tier allows every item of a lower one) is held back, not the page (2026-11-21,
    # the audit session; page_lint's "tiers" check reads the same rows)
    nums_ = [int(m.group(2)) for m in (re.match(r"\| (Quests and dungeons|Pre-BiS|Raid BiS) \| (\d+)", x) for x in o) if m]
    if any(b_ < a_ for a_, b_ in zip(nums_, nums_[1:])):
        return ["**By gear tier:** being made again for this build (its tier sets were chosen for earlier builds and their numbers read out of "
                "order).", ""]
    o += ["", "*Each row is in that tier's own gear set; the DPS at the top of the page is this build in the standard set, so the two do "
          "not match.*"]   # 2026-11-08 full page read S9
    ng = (r.get("pick_tiers") or {}).get("note_gear")
    if ng:   # 2026-11-20 (the audit): the pick and the search's winner swap places between gear sets
        o += ["", f"*{ng}*"]
    o.append("")
    if r.get("_prev"):   # 2026-10-15 page audit B2: the previous run keeps the stale caveat when it predates the current simulator
        o += [f"*From the previous search run (searched {tier_date(r) or 'on an earlier date'}); a new run is under way and will replace "
              "these numbers and the gear.*", ""]
    o += tier_stale_note([tier_date(r)])
    gt = gear_tables.table(cls, spec)   # every item and enchant linked to Wowhead, where it drops (raidsim/gear_links.py)
    if gt:
        il = "; ".join(f"{name} {(page_gear(r, t) or {}).get('ilvl', '-')}" for t, name in TIER_KEYS if page_gear(r, t))
        o += [f"**The gear** (average item level: {il}; each item opens its Wowhead page, with where it drops and its enchant):", ""] + gt + [""]
        o += gear_tables.raid_note(cls, spec)   # (2026-11-22: no raid is in Forever yet; Molten Core is not coming)
        sl = gear_tables.sim_line(cls, spec)
        if sl:
            o += [sl, ""]
        return o
    for t, name in TIER_KEYS:
        g = page_gear(r, t) or {}
        if g.get("names"):
            o.append(f"- **{name} gear** (average item level {g.get('ilvl', '-')}): "
                     + "; ".join(f"{SLOTS[i] if i < len(SLOTS) else '?'}: {n}" for i, n in enumerate(g["names"]) if n))
    return o + [""]


SUPPORT_LACKS = {
    "tank": "Tank sets are chosen on tank value (threat and damage taken) in the community simulator, with the lists' pools and rules, "
            "the set bonuses and each list taking the list below's set when that is better; not yet for tanks: no-PvP and faction sets, "
            "a check against published lists, the hit line and the effect race (the next pass).",
    "heal": "Healer sets are chosen by the stat weights of this project's healer lab (healers are in no community simulator), with the "
            "lists' pools and rules and each list taking the list below's set when that is better; not yet for healers: set bonuses and "
            "item effects (the lab does not value them), no-PvP and faction sets, a check against published lists (the next pass)."}


def support_gear(cls, spec, role):
    """A healer or tank raid page's pre-BiS and BiS sets (2026-10-15, user decision of 2026-10-14: real sets for both, the same linked
    table as the damage pages). Tanks: chosen in the community simulator on tank value (raidsim/tank_gear.py); healers: chosen by stat
    weights measured in this project's healer lab (heallab/heal_gear.py)."""
    if gear_tables.has_lists(cls, spec, role):   # (2026-11-23) the three lists, with what the tank's or healer's maker does not apply yet
        return (["**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):", ""]
                + gear_tables.lists_section(cls, spec, role, lacks=SUPPORT_LACKS[role])
                + (page_text_lines(cls, spec, tank=True) if role == "tank" else []))
    gt = gear_tables.table(cls, spec, role)
    if not gt:
        return []
    s = gear_tables.spec(cls, spec, role) or {}
    il = "; ".join(f"{name} {s['ilvl'][t]}" for t, name in TIER_KEYS if (s.get("ilvl") or {}).get(t))
    how = ("chosen in the community simulator on tank value, threat and damage taken, for this build in a full raid. The simulator's item "
           "database lists base armor for only about one armor item in five; this project's patch fills in the rest from Classic's values "
           "(our assumption: Forever may have changed some)" if role == "tank" else
           "chosen by the stat weights this project's healer lab measures for this build, the healing capacity each stat adds; "
           "healers are in no community simulator, so this is our model")
    o = [f"**The gear** (average item level: {il}; {how}; each item opens its Wowhead page, with where it drops and its enchant):", ""] + gt + [""]
    if (cls, spec, role) in GEAR_REMAKE:
        o += [f"*{GEAR_REMAKE[(cls, spec, role)]}*", ""]
    o += gear_tables.raid_note(cls, spec, role)   # (2026-11-22: no raid is in Forever yet; Molten Core is not coming)
    sl = gear_tables.sim_line(cls, spec, role=role)
    return o + ([sl, ""] if sl else [])


# a tank or healer page whose pick changed after its gear sets were chosen (2026-11-22, the audit session: the bear's gear table carries
# the "being made again" note while its sets are remade for the new pick); remove the entry when the new sets are in
GEAR_REMAKE = {("druid", "Feral Combat", "tank"): "These sets were chosen for the bear's earlier pick, and before the tanks stood in front of "
                                                  "the boss (so they likely undervalue Expertise); they are being made again for this build, "
                                                  "the simulator's Bear preset (2026-11-22).",
               # (2026-11-22, the audit session: the tank sets predate the options check of 2026-11-20, which put every tank in front of
               # the boss, where it dodges, parries and blocks their attacks: Expertise about twice the value, Haste less)
               ("warrior", "Protection", "tank"): "These sets were chosen before the tanks stood in front of the boss (2026-11-20), so they "
                                                  "likely undervalue Expertise; they are being made again.",
               ("paladin", "Protection", "tank"): "These sets were chosen before the tanks stood in front of the boss (2026-11-20), so they "
                                                  "likely undervalue Expertise; they are being made again."}


def tier_table(cls, specs, src):
    """A class raid index's DPS by gear tier for its damage specs. (2026-12-01, the audit session's read, finding 1) from the one measurement
    in the page setting (raidsim/page-tiers.json: True Pre-BiS is each page's own number), labelled as the lists are; the machine-learning
    records' older tier numbers only for a spec page-tiers.json does not hold."""
    pts = [(spec, gear_tables.page_tiers(cls, spec)) for spec in specs]
    pts = [(spec, t) for spec, t in pts if t]
    if pts:
        names = (("dungeon", "Easy Pre-BiS"), ("prebis", "True Pre-BiS"), ("bis", "True BiS"))
        pts.sort(key=lambda x: -((x[1].get("prebis") or {}).get("dps") or 0))
        o = ["**By gear list**: each damage spec's page build in each list's set (DPS in a full raid, the page setting, 10,000 fights on two "
             f"seeds; True Pre-BiS is the number on its page; [every class]({paths.rel(src, RANKINGS)})):", "",
             "| Spec | " + " | ".join(n for _, n in names) + " |", "|---" * (len(names) + 1) + "|"]
        low = 0
        for spec, t in pts:
            cells = []
            for i, (k, _) in enumerate(names):
                d = (t.get(k) or {}).get("dps")
                prev = (t.get(names[i - 1][0]) or {}).get("dps") if i else None
                # (2026-12-09, the Delegator's second read, item 47) a better list that measures lower is marked and explained
                star = "*" if d and prev and d < prev else ""
                low = max(low, (1 - d / prev) if star else 0)
                cells.append(f"{d:.0f}{star}" if d else "-")
            o.append(f"| [{SM.spec_name(cls, spec)}]({SM.spec_slug(cls, spec)}.md) | " + " | ".join(cells) + " |")
        if low:
            o += ["", r"\*" + " Lower than the list before it" + (f" (by {low:.1%} at most)" if low >= 0.0005 else "") + ": both sets were chosen "
                  "on the earlier simulator version (03b1a2c, client 71037) and measured again on the current one, which moved them unevenly. "
                  "The lists are made again with the raids' loot."]
        return o + [""]
    rows = [(spec, TIERS[(cls, spec)]) for spec in specs if (cls, spec) in TIERS]
    if not rows:
        return []
    rows.sort(key=lambda x: 0 if tier_not_split(x[1], "bis-raid") else
              -((((x[1].get("search") or {}).get("bis-raid") or {}).get("winner") or {}).get("dps") or 0))
    # a tier no spec of the class has a search for yet stays out (2026-11-18: the quests-and-dungeons tier until dungeon_tier.py has run)
    keys = [(t, name) for t, name in TIER_KEYS if any(((r.get("search") or {}).get(f"{t}-raid") or {}).get("winner") for _, r in rows)]
    o = ["**By gear tier**: each damage spec with its best talents for each tier, in its own gear (DPS in a full raid; "
         f"[every class]({paths.rel(src, RANKINGS)})):", "", "| Spec | " + " | ".join(name for _, name in keys) + " |",
         "|---" * (len(keys) + 1) + "|"]
    for spec, r in rows:
        o.append(f"| [{SM.spec_name(cls, spec)}]({SM.spec_slug(cls, spec)}.md) | " + " | ".join(tier_dps(r, f"{t}-raid") for t, _ in keys) + " |")
    o.append("")
    if any(name == "Raid BiS" for _, name in keys) and gear_tables.any_mc(cls, [s for s, _ in rows]):   # (2026-11-22)
        o += ["*The Raid BiS column still counts Molten Core gear, which is not in Forever. The gear lists "
              "are being made again.*", ""]
    return o + tier_stale_note([tier_date(r) for _, r in rows])


def mark(b):
    return f" {DER_MARK}" if b.get("derived") else f" {GEN_MARK}" if b.get("generated") else ""
PAGE_MODES = ("leveling", "raid")   # 2026-10-04, user decision: "I just want a raid DPS build and a leveling build ... clean up the pages to only have leveling and raid builds"; PvP stays in research/
BADGE = "✅ Recommended"
DERIVED_BAR = 0.005   # a derived build leads its slot only while this much better than the best other build (2% from 2026-09-30, a rule
                      # Claude set and the notes misattributed to the user; 0.5% since 2026-10-07: the user's principle is the highest DPS
                      # in a raid, and 0.5% is above the noise between separate page races)
LEVELING_STABLE = 0.005   # the leveling stability rule (2026-12-04, the user's): a pushed leveling pick stays unless another build is this much faster
TIE = 0.03   # specs within 3% of the best share the recommendation: the simulations cannot separate them
# the spell numbers' client: the newest live tooltip pull applied (live_spells.py; 2026-11-21: the footer had named the talent snapshot's
# 70753 for both while the spell numbers stood on the 70938 pull)
SPELLS_BUILD = CG.data_side().get("spells")


def foot(sims=None, cls=None, mode=None, leveling=False):
    """The page footer: the talent and spell data's client build and, for a page that prints raid numbers, the simulator, commit and
    client build of the records behind them (2026-10-22, sim-port: the raid numbers came from the ElliotWood/Forever fork at 2ce8265,
    client 70291, while the footer named only the talent data's 70425). 2026-11-21 (the audit session): the rest rule and its source on
    a page with leveling numbers (rest_rule.py), and, while the live client is newer than the data (client_gap.py), a line saying so
    with the differences already known for the page's class and mode (client-gap-known.json)."""
    raid = SI.summary(sims or [])
    rest = f" {RR.note()}" if (leveling or mode == "leveling") else ""
    gap = CG.footer_line()
    known = CG.known(cls, mode) if cls and mode else []
    pf = (page_texts(cls).get("footer") if (raid and mode == "raid") else None) or ""
    return (f"*Generated by `_reference/data/render_modes.py` on {TODAY} from this project's builds and simulations of the WoW: Forever beta "
            f"(talent data: client build {BUILD}" + (f"; spell numbers: client {SPELLS_BUILD}" if SPELLS_BUILD and SPELLS_BUILD != BUILD else "")
            + (f"; raid numbers: {raid}" if raid else "") + "). Simulations, not in-game "
            "measurements." + (f" {RANKS_NOTE}" if raid and RANKS_NOTE else "") + rest + " Do not hand-edit.*"
            + (f"\n\n*{pf}*" if pf else "")
            # (2026-12-14, the Delegator: "the pages must say plainly what data they stand on") the gap line after the page-texts
            # footer too: that footer names the pin's client only, so a raid page had said nothing of a newer live client
            + (f"\n\n*{gap}" + "".join(f" {k}" for k in known) + "*" if gap else ""))


PAGE_TEXTS_FILE = HERE / "raidsim" / "page-texts.json"
_PAGE_TEXTS = {}
TIER_LABEL = {"prebis": "True Pre-BiS", "bis": "True BiS", "dungeon": "Easy Pre-BiS"}


def page_texts(cls, spec=None, tank=False):
    """(2026-12-01, stage (e): the audit session's read of deep-runs/m1125/stage-e-texts-v2-1201.md) a raid page's texts from
    raidsim/page-texts.json (deep-runs/stage_e_texts_v2_1201.py): {"footer", "pages": {"class|spec[ (tank)]": {...}}}; spec None gives the
    whole record."""
    if "t" not in _PAGE_TEXTS:
        try:
            _PAGE_TEXTS["t"] = json.loads(PAGE_TEXTS_FILE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _PAGE_TEXTS["t"] = {}
    t = _PAGE_TEXTS["t"]
    if spec is None:
        return t
    return ((t.get("pages") or {}).get(f"{cls}|{spec}" + (" (tank)" if tank else "")) or {})


def page_text_lines(cls, spec, tank=False):
    """The page's consumables, what changed in the game since its data, and the notes on its lists (dated items, the waist, the hunter's
    bag and ammo, the auction costs, the lists note, the weapon variant, the simulator's preset)."""
    t = page_texts(cls, spec, tank)
    o = []
    if t.get("consumables"):
        o += [f"**Consumables:** {t['consumables']}", ""]
    if t.get("changed"):
        o += ["**Changed in the game since this page's data:**", ""] + [f"- {x}" for x in t["changed"]] + [""]
    notes = [t[k] for k in ("lists_note", "note") if t.get(k)] + list(t.get("dated") or [])
    notes += [f"{TIER_LABEL.get(k, k)}: {x}" for k, x in (t.get("bags") or {}).items()]
    notes += [f"Easy Pre-BiS: {t['waist']}" if not t["waist"].startswith("Waist (Horde)") else f"Easy Pre-BiS, Horde: {t['waist'][len('Waist (Horde): '):]}"
              for _ in [0] if t.get("waist")]
    notes += [f"{TIER_LABEL.get(k, k)}: {x}" for k, x in (t.get("costs") or {}).items()]
    # (2026-12-14, the Delegator's stage E texts: the warrior and bear tanks' True BiS against the pushed set) a tank page's True BiS words
    notes += [f"True BiS: {t['tank_bis']}" for _ in [0] if t.get("tank_bis")]
    notes += [t[k] for k in ("variant", "preset", "pierce") if t.get(k)]
    if notes:
        o += ["**Notes on the lists:**", ""] + [f"- {x}" for x in notes] + [""]
    return o


def _ranks_note():
    """The trainer-ranks assumption (2026-11-19, the audit's H18: raidsim/trainer_ranks.py), printed under every page with raid numbers."""
    p = HERE / "raidsim" / "trainer-ranks.json"
    try:
        return json.loads(p.read_text(encoding="utf-8")).get("assumption", "")
    except (OSError, ValueError):
        return ""


RANKS_NOTE = _ranks_note()


FOOT = foot()   # pages without raid numbers


def raid_sims(R, ids=None):
    """The simulator blocks behind raid_numbers rows (the environments run's for the full-raid numbers, else the race's), for the build
    ids given or every row."""
    out = []
    for bid, r in R.items():
        if ids is not None and bid not in ids:
            continue
        d = r.get("d") or {}
        # a tank row's numbers are the race's, unless the page setting holds them (render_rotations: `tank_page`, the env block is then
        # the <entry>-page.json record; 2026-12-04, the narrow re-pin: the tank footers named the old dummy race's simulator)
        s = d.get("sim_env") if (not r.get("tank") or d.get("tank_page")) and d.get("sim_env") else d.get("sim")
        if s:
            out.append(s)
    return out


# ------------------------------------------------------------------------------------------------ numbers
STALE_BENCH = set()   # (class, entry) whose full-raid record was raced on another patch set (raid_numbers)
# Unstamped full-raid records left out too (the audit session, 2026-11-20): switched on at the stage-1 regen, once race-all has written
# stamped records for every entry, so a record race-all does not rewrite cannot slip through. WOW_FOREVER_REQUIRE_STAMP=1 turns it on.
REQUIRE_STAMP = os.environ.get("WOW_FOREVER_REQUIRE_STAMP") == "1"
_PATCH = {}


def current_patch_hash():
    """The current simulator patch set (raidsim/setup.py's patch_hash), or None."""
    if "h" not in _PATCH:
        try:
            if str(HERE / "raidsim") not in sys.path:
                sys.path.insert(0, str(HERE / "raidsim"))
            import setup as _setup
            _PATCH["h"] = _setup.patch_hash()
        except Exception:   # noqa: BLE001
            _PATCH["h"] = None
    return _PATCH["h"]


def raid_numbers(cls):
    """{build id: {"dps", "raid", "group", "value", "entry", "d", "row"}} over every raid entry: a build's best entry by full-raid DPS.
    Since 2026-10-02 (user decision: "raid/parse builds should assume a group setting ... the recommendations should always be what offers
    the highest DPS in a raid/group setting") raid pages rank by `group` = DPS in a full raid (every raid buff and debuff), the training
    dummy's DPS when a build has no raid number; `d`/`row` carry the raid rotation's lines (render_rotations.spec_data, raid view)."""
    out = {}
    B = rr.builds(cls)
    cur_patch = current_patch_hash()
    for x in rs.raid_rows(cls, "raid"):
        se = (x.get("d") or {}).get("sim_env") or {}
        if (se.get("patch_hash") and cur_patch and se["patch_hash"] != cur_patch) or (REQUIRE_STAMP and not se.get("patch_hash")):
            # a record raced on another patch set (2026-11-20, search-improvements 0x: a stale bench had made numbers that read as current)
            if (cls, x["spec"]) not in STALE_BENCH:
                STALE_BENCH.add((cls, x["spec"]))
                print(f"WARNING: {cls} {x['spec']}: its full-raid record was raced on patch set {se.get('patch_hash') or '(no stamp)'}, now {cur_patch}: "
                      "left out of the pages until it is raced again", flush=True)
            continue
        r = x["row"]
        lab = r["label"]
        own = SM.RAID_ENTRY_TREES.get((cls, x["spec"]))
        if lab in B and own and not SM.rotation_allows(SM.spec_of(cls, B[lab]), own):
            continue   # 2026-10-08 (user decision): a build counts only in an entry built for its own spec, never in a faster sibling's
        if lab in B and r.get("split") and r["split"] != rs.split_of(cls, {n: k for t in B[lab]["allocation"].values() for n, k in t}):
            continue   # 2026-10-26 audit: a report made before a repair or tidy changed the build's talents under the same id (the shaman's
                       # 15/24/12 hybrid showed the 17/26/8 build's 713 from 2026-10-16) is not this build's number
        grp = r.get("value") if x["tank"] else (r.get("raid") or r.get("dps"))
        cur = out.get(lab)
        if cur is None or (grp or 0) > (cur["group"] or 0):
            out[lab] = {"dps": r.get("dps"), "raid": r.get("raid"), "group": grp, "value": r.get("value"), "entry": x["spec"], "d": x["d"], "row": r,
                        "tank": x["tank"]}
    return out


def current_record(rec, cls=None):
    """Audit 2026-10-18 row 75: a record's numbers count only from the day the current data were captured, like the reports (B13).
    derived-leveling.json, spec-builds.json, own-rotation.json and the open-search records carry a `date`; one older than
    data_build.CAPTURED (or without a date) is ignored, so a 2026-09-30 race never overrides a report on the current data."""
    return not DATA_CAPTURED or (rec.get("date") or "")[:10] >= (lab_date(cls) if cls else DATA_CAPTURED)


def leveling_numbers(cls):
    """{build id: {level: seconds per kill}} from the fight lab reports (main build and the compared ones) and spec-builds.json."""
    out = {}
    d = paths.fightlab_dir(cls)
    # 2026-10-15 page audit B13: the newest report first, and none older than the data the fight lab now runs on. Before, setdefault over
    # the sorted file names let a stale variant report win (Elemental leveling 38 s from elemental-dps-opt.json, a 70009 run of
    # 2026-09-29, ahead of elemental-dps.json of 2026-10-09). The reports carry no date or data build of their own (their .md said
    # "70009" whatever the data until 2026-10-09), so a report's date is its last commit (its file time while uncommitted), and it
    # counts only from the day the current talent and spell data were captured (data_build.CAPTURED).
    cands = {}   # build id -> [(sort key, levels, the rotation it played)]
    for f in (d.glob("*.json") if d.exists() else []):
        if f.stem.endswith(("-aoe", "sensitivity", "-calibration")):
            continue
        fd = report_date(f)
        if DATA_CAPTURED and fd < lab_date(cls):
            continue
        try:
            rep = json.load(open(f, encoding="utf-8"))
        except ValueError:
            continue
        if not isinstance(rep, dict) or "levels" not in rep or "build" not in rep or rep.get("mob_level_offset") or rep.get("gear", "greens") != "greens":
            continue
        rows = [(rep["build"], rep["levels"], True)] + [(bid, lv, False) for bid, lv in (rep.get("compare") or {}).items()]
        for bid, lv, main in rows:
            # an optimizer build plays under its own model (fightlab/run.py spec_of_build): opt-<model>-<profile>
            own = next((m for m in STEPS.get(cls, {}) if bid.startswith(f"opt-{m}-")), None)
            per = {int(L): r["time_per_kill"] for L, r in lv.items() if isinstance(r, dict) and "time_per_kill" in r}
            # the newest report; on one date the report of the build's own rotation (mage: frostfire-leveling.json also runs
            # opt-frost-leveling-leveling-st), then the one it is the main build of, then the file name
            key = (fd, own is None or own == rep.get("spec"), main, [-ord(c) for c in f.name])
            cands.setdefault(bid, []).append((key, per, (own if not main else None) or rep.get("spec")))
    for bid, cs in cands.items():
        _, per, model = max(cs, key=lambda x: x[0])
        out[bid] = per
        LEVEL_MODEL.setdefault((cls, bid), model)
    for tree, rec in (DERIVED["leveling"].get(cls) or {}).items():   # derived builds: the race's numbers (seed 3)
        if rec.get("verdict") in ("replaces", "new") and rec.get("levels") and current_record(rec, cls):
            bid = f"{SM.slug(tree)}-leveling"
            out[bid] = {int(Lv): v for Lv, v in rec["levels"].items()}
            LEVEL_MODEL[(cls, bid)] = rec["spec"]
    for whole, spec, rec in open_leveling_rows(cls):   # open-search builds (open_builds.py): the 20-60 race's numbers (seed 3)
        if not current_record({"date": rec.get("date") or whole.get("date")}, cls):   # a rotation's own date, else the record's (its start)
            continue
        lv = ((rec.get("race") or {}).get("open winner") or {}).get("levels") or {}
        model = spec   # the rotation it was found in: a faster sibling rotation (fl_synergy.cross_rotations) is research only since
                       # 2026-10-08 (user decision: no spec takes another spec's rotation because it is faster)
        for bid in (rec.get("builds") or {}).get("written") or []:
            if lv:
                out[bid] = {int(Lv): v for Lv, v in lv.items()}
                LEVEL_MODEL[(cls, bid)] = model
        # 2026-10-22: the race's other rows are our builds of the trees that level with this rotation, raced in it (seed 3, 20-60).
        # Only the winner's row was read, so a spec whose own build lost to a hybrid (Demonology, Destruction, Subtlety after the
        # leveling re-run) had no current number and its page fell back to a stale record's model (the Affliction steps on Demonology).
        for bid, row in (rec.get("race") or {}).items():
            if bid in ("open winner",) or bid.startswith("finalist") or bid in out or not isinstance(row, dict) or not row.get("levels"):
                continue
            out[bid] = {int(Lv): v for Lv, v in row["levels"].items()}
            LEVEL_MODEL[(cls, bid)] = model
    for bid, info in (GEN.get(cls) or {}).items():
        if info.get("levels") and current_record(info, cls):
            out.setdefault(bid, {int(L): v for L, v in info["levels"].items()})
        if info.get("model"):   # setdefault (2026-10-08): a stale generated record (arcane-leveling from 2026-09-29, the borrowed
            LEVEL_MODEL.setdefault((cls, bid), info["model"])   # frost-leveling model) had overwritten the derived build's own rotation
    for bid, rec in (OWN_ROT.get(cls) or {}).items():   # fightlab/own_rotation_race.py: page builds raced with their spec's own rotation
        if rec.get("levels") and current_record(rec, cls):
            out[bid] = {int(L): v for L, v in rec["levels"].items()}
            LEVEL_MODEL[(cls, bid)] = rec["rotation"]
    return out


_DIRTY = []


def report_date(f):
    """A report's date (YYYY-MM-DD): its last commit, or its file time when it is new or changed since (a regenerated report)."""
    import subprocess
    if not _DIRTY:   # files changed or untracked in the working tree, read once
        try:
            st = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT, capture_output=True, text=True,
                                encoding="utf-8").stdout
        except OSError:
            st = ""
        _DIRTY.append({(ROOT / ln[3:].strip().strip('"')).resolve() for ln in st.splitlines() if len(ln) > 3})
    mtime = datetime.date.fromtimestamp(f.stat().st_mtime).isoformat()
    if f.resolve() in _DIRTY[0]:
        return mtime
    try:
        cd = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(f)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        cd = ""
    return cd or mtime


def open_leveling(cls, whole=False):
    """The open leveling search's record (fightlab/open/<class>.json): {rotation: record} (whole=True: the record itself); {} while a
    search is writing it."""
    f = HERE / "fightlab" / "open" / f"{cls}.json"
    try:
        st = json.load(open(f, encoding="utf-8")) if f.exists() else {}
    except ValueError:
        return {}
    return st if whole else (st.get("rotations") or {})


def open_leveling_rows(cls):
    """(record, rotation, rotation record) of the open leveling search: the main record, then the one-tree searches
    (fightlab/open/pure/<class>-<tree>.json, fl_open_search.py --tree, 2026-10-25)."""
    out = []
    wholes = [open_leveling(cls, whole=True)]
    for f in sorted((HERE / "fightlab" / "open" / "pure").glob(f"{cls}-*.json")):
        try:
            wholes.append(json.load(open(f, encoding="utf-8")))
        except ValueError:   # a search is writing it
            continue
    for whole in wholes:
        for rot, rec in (whole.get("rotations") or {}).items():
            out.append((whole, rot, rec))
    return out


_TALENT_SPELLS = {}


def talent_spells(cls):
    """Names of the class's active spells that a talent grants (Holy Shock, Mortal Strike, Summon Hawk ...): the spellbook's active
    spells whose name is a talent name."""
    if cls not in _TALENT_SPELLS:
        talents = {t["name"] for tr in json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8"))["trees"] for t in tr["talents"]}
        out = set()
        sp = HERE / "forever-spells" / f"{cls}.json"
        for tab in (json.load(open(sp, encoding="utf-8")).get("tabs", []) if sp.exists() else []):
            if tab.get("name") == "Pets":
                continue
            for s in tab.get("spells", []):
                ranks = [r for r in s.get("ranks", []) if r.get("id")]
                if s.get("name") in talents and ranks and "Passive" not in (ranks[-1].get("rank") or ""):
                    out.add(s["name"])
        _TALENT_SPELLS[cls] = out
    return _TALENT_SPELLS[cls]


_ENV = {}


def env_info(cls, entry, label):
    """(ladder steps, DPS-over-time windows) of a build in its entry's environments report, or (None, None)."""
    if (cls, entry) not in _ENV:
        f = paths.raidsim_dir(cls) / f"{entry}-environments.json"
        rows = json.load(open(f, encoding="utf-8"))["results"] if f.exists() else []
        R = rr.raidrun()
        _ENV[(cls, entry)] = (R.ladder_steps(rows), R.curve_windows(rows))
    lad, cur = _ENV[(cls, entry)]
    return lad.get(label), cur.get(label)


_CASTS = {}


def casts_of(cls, entry, label):
    """Casts per fight of a build in its entry's race report ({} when missing)."""
    if (cls, entry) not in _CASTS:
        f = paths.raidsim_dir(cls) / f"{entry}.json"
        _CASTS[(cls, entry)] = {x["label"]: x.get("casts") or {} for x in json.load(open(f, encoding="utf-8"))["results"]} if f.exists() else {}
    return _CASTS[(cls, entry)].get(label, {})


_RAID_CASTS = {}


def raid_record(cls, entry):
    """The record the raid pages read for an entry's full-raid casts, shares and verdicts: <entry>-page.json (each build in its spec's
    list set, raidsim/page_setting.py; 2026-11-24) when render_rotations.PAGE_SETTING is on and the file exists, else the environments run."""
    p = paths.raidsim_dir(cls) / f"{entry}-page.json"
    return p if rr.PAGE_SETTING and p.exists() else paths.raidsim_dir(cls) / f"{entry}-environments.json"


def raid_casts_of(cls, entry, label):
    """Casts per fight of a build in a full raid (the environments run's `raid_casts`, recorded since 2026-10-02; {} when missing)."""
    if (cls, entry) not in _RAID_CASTS:
        f = raid_record(cls, entry)
        _RAID_CASTS[(cls, entry)] = {x["label"]: x.get("raid_casts") or {} for x in json.load(open(f, encoding="utf-8"))["results"]} if f.exists() else {}
    return _RAID_CASTS[(cls, entry)].get(label, {})


_RAID_SIG = {}


SIG_STORE_FILE = HERE / "raidsim" / "signature-verdicts.json"
try:
    _SIG_STORE = json.load(open(SIG_STORE_FILE, encoding="utf-8")) if SIG_STORE_FILE.exists() else {}
except (OSError, ValueError):
    _SIG_STORE = {}


def _save_sig_store():
    tmp = SIG_STORE_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(_SIG_STORE, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    tmp.replace(SIG_STORE_FILE)


_SPECS_CACHE = {}


def _stale(cls, entry, rec_path):
    """True when a share record (`rec_path`) is older than the entry's raid rotation or gear file (2026-11-20, the audit session: a drift
    scan had read records older than the entry's rotation). For records made before the races fingerprinted their configs (run.py's
    raid_fp); a fingerprinted row is judged by its fingerprint."""
    if "d" not in _SPECS_CACHE:
        _SPECS_CACHE["d"] = json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8"))
    e = (_SPECS_CACHE["d"].get(cls) or {}).get(entry) or {}
    if not rec_path.exists():
        return True
    t = rec_path.stat().st_mtime
    for x in (e.get("apl_opt_raid") or e.get("apl"), e.get("gear")):
        q = ROOT / x if isinstance(x, str) and x.startswith("_reference/") else None
        if q is not None and q.exists() and q.stat().st_mtime > t:
            return True
    return False


STALE_WHY = "not judged: the last full-raid race of this build predates the entry's current rotation or gear"


_PICK_DEC = {}


def pick_checked(cls, b, entry):
    """How a raid page's pick was checked (2026-11-20, the audit session: each pick says "full search" or "short check" with its date):
    ("short check" | "full search", date, words) or None. A short check is raidsim/talent_opt.py's two rounds from the pick in its entry
    (candidates/check-<entry>.json, "Simulator build first"); a full search is the talent search that found the build (its summary's
    date) or, for the simulator's own build, the search whose best it was raced against (raidsim/pick-decisions.json); the newer wins."""
    import re as _re
    if not entry:
        return None
    if "d" not in _PICK_DEC:
        f = HERE / "raidsim" / "pick-decisions.json"
        _PICK_DEC["d"] = json.load(open(f, encoding="utf-8")) if f.exists() else {}
    found = []
    f = paths.raidsim_dir(cls) / "candidates" / f"check-{entry}.json"
    if f.exists():
        s = (json.load(open(f, encoding="utf-8")).get("search") or {})
        # a check started from the simulator's preset counts for the build made of it (2026-11-22: the bear's pick is the Bear preset)
        if s.get("start") in (b["id"], f"sim preset: {b.get('preset')}" if b.get("preset") else None):
            day = datetime.date.fromtimestamp(f.stat().st_mtime).isoformat()
            g = s.get("gain") or 0.0
            n = len(s.get("moves") or [])
            moves = f"{n} move{'s' if n != 1 else ''}"
            found.append(("short check", day, ("the simulator's build; " if b.get("preset") else "")
                          + "every one-move and chain-move neighbour raced in a full raid, two rounds"
                          + (f"; it found {g:+.2%} in {moves}, above the 0.5% bar: a full search follows" if g >= 0.005 else
                             f"; the best kept move is {g:+.1%}, under the 0.5% bar" if g > 0 else "; nothing better")))
    B = rr.builds(cls)
    dec = _PICK_DEC["d"].get(f"{cls}/{entry}") or {}

    def search_day(x):
        m = _re.search(r"(?:found|search(?:ed)?)[^.]*? on (20\d\d-\d\d-\d\d)", (x or {}).get("summary") or "")
        return m.group(1) if (x or {}).get("derived") == "raid" and m else None
    d0 = search_day(b)
    if d0:
        found.append(("full search", d0, "the talent search that found this build"))
    if dec.get("pick") == b["id"] and dec.get("best_ours"):
        d1 = search_day(B.get(dec["best_ours"]))
        gs = dec.get("gain") or []
        if d1:
            # (2026-11-20, the audit session: "full search" is kept for a search's own winner; a simulator build judged against one reads so)
            verdict = ("the simulator's build ahead" if gs and max(gs) < 0 else "a tie under the 0.5% bar")
            found.append(("raced", d1, f"{bname(cls, B[dec['best_ours']])}: ours " + " and ".join(f"{x:+.2%}" for x in gs)
                          + f" on two seeds, {dec.get('fights', 0):,} fights, {verdict}"))
    if not found:
        return None
    strength = {"full search": 2, "raced": 1, "short check": 0}
    return max(found, key=lambda x: (x[1], strength[x[0]]))


_QUEST2 = {}


def quest_twice(cls, entry):
    """Whether a raid entry's standard gear set (specs.json `gear`, the set the page's number is made in) wears a quest reward twice or
    two rewards of one quest (raidsim/gear_opt.unique_keys' quest keys; 2026-11-24, the audit session: Retribution's standard set held
    Onyxia Tooth Pendant with Dragonslayer's Signet). False when anything is missing."""
    try:
        if "G" not in _QUEST2:
            import importlib.util
            spec_ = importlib.util.spec_from_file_location("gear_opt_quest2", HERE / "raidsim" / "gear_opt.py")
            G = importlib.util.module_from_spec(spec_)
            spec_.loader.exec_module(G)
            if str(HERE / "raidsim") not in sys.path:
                sys.path.insert(0, str(HERE / "raidsim"))
            import setup as SETUP
            _QUEST2["G"] = G
            _QUEST2["db"] = {i["id"]: i for i in json.load(open(pathlib.Path(SETUP.checkout()) / "assets" / "database" / "db.json",
                                                                encoding="utf-8"))["items"]}
        e = json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8")).get(cls, {}).get(entry) or {}
        rel = (e.get("gear") or "").replace("\\", "/")
        if not rel.startswith("_reference/"):
            return False
        items = json.load(open(HERE.parents[1] / rel, encoding="utf-8")).get("items") or []
        held = set()
        for x in items:
            k = {q for q in _QUEST2["G"].unique_keys(_QUEST2["db"].get(x.get("id"))) if q[0] == "quest"} if x and x.get("id") else set()
            if k & held:
                return True
            held |= k
    except Exception as ex:   # the page renders without the line rather than failing, loudly
        print(f"render_modes.quest_twice {cls} {entry}: {ex}", file=sys.stderr)
        return False
    return False


_SETUP_DAY = {}


def setup_day(cls, entry):
    """(2026-12-01, the audit session's read, finding 7) the date the entry's current setup began: the simulator pin's commit date and its
    raid rotation file's last change (its last commit, or its file date while it has uncommitted changes), the later of the two. A search
    from before it was made in another setup."""
    import argparse
    import subprocess
    if entry in _SETUP_DAY:
        return _SETUP_DAY[entry]
    days = []
    try:
        RUN = _raidsim_run()
        RUN.set_game("forever")
        repo = RUN.repo_path(argparse.Namespace(repo=None))
        import setup as SETUP
        pin = subprocess.run(["git", "show", "-s", "--format=%cs", SETUP.GAMES["forever"]["commit"]], cwd=repo, capture_output=True,
                             text=True).stdout.strip()
        if pin:
            days.append(pin)
        rot = pathlib.Path(RUN.apl_path(RUN.SPECS[cls][entry], repo, "raid"))
        dirty = subprocess.run(["git", "status", "--porcelain", "--", str(rot)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        last = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(rot)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        days.append(datetime.date.fromtimestamp(rot.stat().st_mtime).isoformat() if dirty or not last else last)
    except Exception as e:   # noqa: BLE001
        print(f"WARNING: setup_day({cls}, {entry}): {type(e).__name__}: {e}", file=sys.stderr)
    _SETUP_DAY[entry] = max(days) if days else None
    return _SETUP_DAY[entry]


def pick_checked_lines(cls, b, entry):
    pc = pick_checked(cls, b, entry)
    sd = setup_day(cls, entry) if pc else None
    if pc and sd and pc[1] < sd:
        what = (f"a full search on {pc[1]}" if pc[0] == "full search" else f"raced against a full search's best of {pc[1]}"
                if pc[0] == "raced" else f"a short check on {pc[1]} ({pc[2]})")
        # a point moved by hand after the search (a dated note saying so; 2026-12-09, the Delegator's read H43: the Assassination/
        # Subtlety hybrid's Vile Poisons point went to Improved Gouge on 2026-12-08 and the line named only the search of 2026-11-10)
        hand = sorted(m.group(1) for nt in b.get("notes") or [] for m in [re.match(r"(20\d\d-\d\d-\d\d)\b", nt)]
                      if m and m.group(1) > pc[1] and re.search(r"\bmoved?\b", nt))
        what += " (under that date's simulator and rotation)"
        what += f", then a point moved by hand on {hand[-1]} (the build's notes say why)" if hand else ""
        # (2026-12-09, the Delegator's second read, item 9: "under the simulator and rotation of that date" after two dates)
        return [f"**How this pick was checked:** {what}; no talent search or short check yet in the current setup "
                f"(since {sd}): one follows in the optimality pass.", ""]
    if not pc:
        return ["**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in "
                "the optimality pass.", ""]
    kind, day, how = pc
    if kind == "raced":
        return [f"**How this pick was checked:** raced against a full search's best ({day}, {how}).", ""]
    return [f"**How this pick was checked:** a {kind} on {day} ({how})."
            + (" A full search, talents and rotation in turns until stable, follows in the optimality pass."
               if kind == "short check" and "a full search follows" not in how else
               " The full search, talents and rotation in turns until stable, runs in the optimality pass." if kind == "short check" else ""), ""]


def raid_sig_check(cls, spec, b, entry):
    """A raid build's signature-spell check (user rule 2026-10-22: "The specs should use the spells that make that spec, that spec";
    signature_spells.json, raidsim/raid_signature.py) in its page entry: the environments run's full-raid shares and casts (recorded since
    2026-10-22), else the raid audit's measured row (raidsim/signature-audit.json, signature_audit.py --measure). None without a rule or data."""
    if not entry:
        return None
    if "mod" not in _RAID_SIG:
        sys.path.insert(0, str(HERE / "raidsim"))
        import raid_signature
        _RAID_SIG["mod"] = raid_signature
        p = HERE / "raidsim" / "signature-audit.json"
        _RAID_SIG["audit"] = json.load(open(p, encoding="utf-8")).get("classes", {}) if p.exists() else {}
    RSG = _RAID_SIG["mod"]
    if not RSG.enabled() or (b.get("role") == "tank" and cls == "druid"):   # the druid's Feral Combat rule is the cat's
        return None
    held = rs.flat(b)
    key = (cls, entry)
    if key not in _RAID_SIG:
        f = raid_record(cls, entry)
        _RAID_SIG[key] = {x["label"]: x for x in json.load(open(f, encoding="utf-8"))["results"]} if f.exists() else {}
    row = _RAID_SIG[key].get(b["id"]) or {}
    stale = {"spec": spec, "ok": True, "stale": True, "core_share": None, "min_share": None, "uncast": [], "missing_talents": [],
             "why": STALE_WHY}
    # One verdict per build (2026-11-20, recommended by the audit session, accepted by the user): a build's full-raid shares are judged
    # once per setup and stored (raidsim/signature-verdicts.json), keyed by the race's config fingerprint (run.cfg_fingerprint: the
    # config as sent with its rotation and gear files' content, the bench binary, the simulator commit and the WOW_FOREVER_* switches;
    # the audit session's guard of the same day), so a verdict lasts exactly as long as everything that made its shares
    fp = row.get("raid_fp")
    if row.get("raid_shares") and fp:
        sk = f"{cls}/{entry}/{b['id']}"
        st = _SIG_STORE.get(sk)
        if not (st and st.get("fingerprint") == fp and st.get("shares")):
            st = {"fingerprint": fp, "shares": row["raid_shares"], "casts": row.get("raid_casts"), "judged": datetime.date.today().isoformat()}
            _SIG_STORE[sk] = st
            _save_sig_store()
        return RSG.check_shares(cls, spec, st["shares"], st.get("casts"), held)
    if row.get("raid_shares"):   # a race from before the fingerprints: judged only when newer than the entry's rotation and gear
        f = raid_record(cls, entry)
        return stale if _stale(cls, entry, f) else RSG.check_shares(cls, spec, row["raid_shares"], row.get("raid_casts"), held)
    m = ((((_RAID_SIG["audit"].get(cls) or {}).get("entries") or {}).get(entry) or {}).get("builds") or {}).get(b["id"]) or {}
    if m.get("raid_measured_shares"):   # re-checked against the rule as it is now (the audit's own verdict may predate a rule change)
        if _stale(cls, entry, HERE / "raidsim" / "signature-audit.json"):
            return stale
        return RSG.check_shares(cls, spec, m["raid_measured_shares"], m.get("raid_measured_casts"), held)
    return None


def sig_text(cls, spec, chk):
    rl = _RAID_SIG["mod"].rule(cls, spec) or {}
    parts = ([", ".join(f"**{x}**" for x in rl["required"]) + " cast every fight"] if rl.get("required") else []) \
        + ([f"{', '.join(rl['core'])} carrying {rl['min_share']:.0%} of the damage"] if rl.get("core") and rl.get("min_share") else [])         + ([f"{', '.join(rl['on_cooldown'])} cast on at least {float(rl.get('min_cd_use') or 0):.0%} of its cooldowns"] if rl.get("on_cooldown") else [])
    return f"{chk['why']}; {SM.spec_name(cls, spec)} is defined by " + " and ".join(parts) if parts else chk["why"]


def late_dps(cls, r):
    """Average DPS over a 6-minute fight (the curve's longest) for a raid_numbers row, or None."""
    return (list((env_info(cls, r["entry"], r["row"]["label"])[1] or {}).values()) or [None])[-1] if r else None


LEVEL_MODEL = {}   # (class, build id) -> the fight-lab spec model the build plays
STEPS = {k: v for k, v in json.load(open(HERE / "leveling-steps.json", encoding="utf-8")).items() if not k.startswith("_")}
OFF_GCD = json.load(open(HERE / "fightlab" / "spell_gcd.json", encoding="utf-8")).get("off_gcd", {})   # spells off the global cooldown


def healer_numbers(cls):
    return {r["id"]: r for r in rs.healer_rows(cls)}


# what a spec's leveling signature rule costs where the fight lab measured it (hand-kept; 2026-11-22, the audit session's ruling (a) on
# Marksmanship: the rule stays, and the signature line says what it costs, so the player has what was measured)
SIG_COST = {("hunter", "Marksmanship"): "The rule costs about 4% a kill here, all of it drinking: **Aimed Shot** shortens the fight, but its "
                                        "mana adds more drinking than that saves (the fight lab, levels 20-60, 2026-11-22)."}


def lev_sig_lines(cls, spec, top):
    """The leveling page's signature-spell lines (2026-10-22, user rule; signature_spells.json): the share the spec's core spells carry
    at level 60 in the fight lab, and a warning when the page's build fails the check (rank_builds puts passing builds first, so a
    failing build is shown only when no build of the spec passes)."""
    import signature as SGN
    rl = SGN.rule(cls, spec, "leveling")
    if not rl:
        return []
    c = lev_sig_check(cls, top)
    req = ", ".join(f"**{x}**" for x in rl["required"])
    core = ", ".join("your pet" if x == "pet" else x for x in rl["core"])
    if c is None:
        # (2026-12-09, search-improvements 4k; the Delegator's read E30) a page whose check is missing or stale is not rendered as if
        # checked: the render stops, as the raid self-check does. Run fightlab/signature_audit.py (rebuild.py's regen step runs it) first.
        # WOW_FOREVER_ALLOW_UNCHECKED_SIG=1 renders the old "not checked" line (a research render, never a page push).
        if os.environ.get("WOW_FOREVER_ALLOW_UNCHECKED_SIG") != "1":
            raise SystemExit(f"render: {cls} {spec}: the leveling pick {top.get('id')} has no current signature check "
                             f"(run fightlab/signature_audit.py {cls} --write, or rebuild.py --steps regen, first)")
        return [f"*Signature spells{' (' + req + ')' if req else ''}: not checked for this build in its rotation yet "
                f"(fightlab/signature_audit.py).*", ""]
    share = f"{c['core_share']:.0%}" if c.get("core_share") is not None else "?"
    if c.get("ok"):   # 2026-11-08 full page read S13: the core set is the spec's, not a list of what this build casts
        rule = [f"the spec's rule: at least {rl['min_share']:.0%}"] if rl.get("min_share") else []
        if rl.get("demon") and not rl.get("min_share"):   # (2026-11-22, N3: Demonology's rule in words; the user's of 2026-10-23)
            rule = ["the spec's rule: the demon out and fighting; no share floor"]
        rule += [f"{req} cast at level 60"] if req else []
        # 2026-11-09 (S13): the core spells this build never casts at 60 (the guide's measured casts), named apart, so the line does not
        # count Primal Bite for a 29-point Feral build or Devouring Plague for a Shadow page that says to skip it
        never = []
        try:
            import level_guides as LG
            b, order, _, rot = LG.pick(cls, spec)
            m = LG.measured(cls, spec, b, order, rot) if b and b["id"] == top["id"] else None
            casts = ((m or {}).get("levels", {}).get("60") or {}).get("casts") if m else None
            if casts is not None:
                # only spells you press: a proc or passive source (Venom, Ignite, Deep Wounds, Vengeance) or a poison is never "cast"
                bk = LG.book(cls)
                never = [x for x in rl["core"] if x not in ("pet", "melee") and x in bk and "Poison" not in x and casts.get(x, 0) < 0.05]
        except Exception:   # the line stays the spec's core set when the guide's numbers are not there
            never = []
        try:   # a core name today's data no longer has (Frost Blast, gone in 70753) is not printed
            import signature as SGN2
            alive = set(LG.book(cls)) | set(SGN2.talent_names(cls)) | {"pet", "melee"}
        except Exception:
            alive = set(rl["core"])
        shown = ", ".join("your pet" if x == "pet" else x for x in rl["core"] if x not in never and x in alive)
        tail = f"; this build never casts {', '.join(never)}" if never else ""
        # (2026-12-09, the Delegator's second read, item 11) one sentence, not two parentheses back to back
        return [f"**Signature spells:** {share} of the damage at level 60 in the fight lab comes from the spec's core spells ({shown}{tail})"
                + (f". {'; '.join(rule)[0].upper()}{'; '.join(rule)[1:]}" if rule else "") + "."
                + (f" {SIG_COST[(cls, spec)]}" if (cls, spec) in SIG_COST else ""), ""]
    return [f"> **Signature spells: this build fails the check** in the fight lab ({c.get('verdict', '').replace('FAIL: ', '')}). "
            f"{SM.spec_name(cls, spec)} is defined by " + (f"{req} cast in every fight and " if req else "")
            + f"{core} carrying {rl['min_share']:.0%} of the damage at level 60. No leveling build of this spec passes yet; it stays on the "
            "page until one does (the leveling searches since 2026-10-22 look only for such builds).", ""]


_FOREVER = {}
FOREVER_GEAR_NOTE = ("**In good Forever gear**: the same build in the best greens and blues Forever's own item list offers at each level "
                     "(its random-suffix greens such as \"of Frozen Wrath\" included, which the fight lab's standard Classic-style gear leaves "
                     "out), raced the same way (`characters/forever_race.py`, 3,000 fights x 2 seeds, levels 20-60) and scaled to this "
                     "page's numbers. How much faster depends on the spec: compare the two columns. A \"-\" marks a build that race has not run "
                     "(it ran on 2026-11-13, on that day's fight lab; a pick made since has no row yet). The ranking stays on the standard gear, "
                     "the same gear for every spec; real gear sits in between.")   # (2026-12-09, the second read, items 51-52: the ranges
                     # had not matched the tables beside them)


def forever_gear(cls, bid):
    """The leveling build in the best Forever set each level offers against the lab's standard gear (characters/forever_race.py,
    record characters/weights/forever-race.json; 2026-11-13: the pages keep ranking on the standard gear and show this next to it):
    {"ratio": weighted best / weighted standard, "by_level": {level: best / standard}}, or None when the race has no row for the build."""
    if "rec" not in _FOREVER:
        f = HERE / "characters" / "weights" / "forever-race.json"
        _FOREVER["rec"] = (json.load(open(f, encoding="utf-8")).get("builds") or {}) if f.exists() else {}
    row = _FOREVER["rec"].get(f"{cls}-{bid}")
    if not row or not row.get("best") or not row.get("standard") or not row["standard"].get("weighted"):
        return None
    sb, bb = row["standard"]["by_level"], row["best"]["by_level"]
    return {"ratio": row["best"]["weighted"] / row["standard"]["weighted"],
            "by_level": {int(L): bb[L] / sb[L] for L in sb if L in bb and sb[L]}}


def weighted(per):
    """Level-weighted seconds per kill at levels 20-60, the levels the pages and every race state. 2026-11-06 (page-audit K4): the druid's
    fight-lab reports carry a level-15 row (Bear Form) that entered the mean of report builds only, so a build read from a report and
    one read from an open-search race (20-60) were ranked on different level sets: 23.6 against 23.1 s for the same Feral build."""
    per = {int(L): v for L, v in per.items() if 20 <= int(L) <= 60}
    tot = sum(L / 10 for L in per)
    return sum(v * L / 10 for L, v in per.items()) / tot if tot else None


# ------------------------------------------------------------------------------------------------ picking builds
def level_rotation(cls, b):
    """The fight-lab rotation a leveling build plays on the pages (LEVEL_MODEL after leveling_numbers; the generated record's model; the
    spec's own leveling rotation; the class pipeline's spec). 2026-11-04: a build without a current record had fallen through to the
    class pipeline's spec, so the priest Holy, Discipline and Smite leveling pages printed the Shadow list and the Frostfire page the
    Frost one (and the signature audit failed them for never casting Smite or Frostfire Bolt); the own-rotation rule (user, 2026-10-08)
    says a spec plays its own rotation, so spec_modes.own_leveling_rotation comes before the class fallback."""
    return (LEVEL_MODEL.get((cls, b["id"])) or (GEN.get(cls, {}).get(b["id"], {}) or {}).get("model")
            or SM.own_leveling_rotation(cls, SM.spec_of(cls, b), b.get("allocation")) or rs.leveling_pick(cls)[1])


_LEV_SIG = {}


def lev_sig_check(cls, b):
    """A leveling build's signature-spell check (user rule 2026-10-22: "The specs should use the spells that make that spec, that spec";
    signature_spells.json) from fightlab/signature-audit.json (fightlab/signature_audit.py, rebuild.py's regen step): its row while the
    fingerprint (allocation, order, the rotation the page shows and its tuned rules) still matches, else None (not checked)."""
    if "mod" not in _LEV_SIG:
        sys.path.insert(0, str(HERE / "fightlab"))
        import fl_signature
        _LEV_SIG["mod"] = fl_signature
        p = HERE / "fightlab" / "signature-audit.json"
        _LEV_SIG["audit"] = (json.load(open(p, encoding="utf-8")).get("builds") or {}) if p.exists() else {}
    FS = _LEV_SIG["mod"]
    if not FS.enabled():
        return None
    row = ((_LEV_SIG["audit"].get(cls) or {}).get(b["id"])) or None
    if not row:
        return None
    rot = level_rotation(cls, b)
    if row.get("rotation") != rot or row.get("fingerprint") != FS.build_fingerprint(cls, b, rot):
        return None
    return row


def rank_builds(cls, mode, builds, nums, signature=True, use_table=True):
    """Builds of one spec and mode, best first: raid by DPS in a full raid (tanks: tank value; healers: healing capacity), leveling by
    level-weighted time per kill (solo), PvP hand drafts before generated ones. Leveling (2026-10-22, the signature rule): a build that
    fails its spec's signature-spell check (lev_sig_check) ranks after every build that passes or is not checked."""
    R, L, H = nums

    def raid_chk(b):   # raid (2026-10-22): the build's full-raid signature check in its page entry (raid_sig_check)
        if b.get("role") == "healer":
            return None
        return raid_sig_check(cls, SM.spec_of(cls, b), b, (R.get(b["id"]) or {}).get("entry"))

    def sig_fail(b):
        if not signature or mode not in ("leveling", "raid"):
            return 0
        c = lev_sig_check(cls, b) if mode == "leveling" else raid_chk(b)
        return 1 if c is not None and not c.get("ok") else 0

    if mode == "raid" and signature:
        # a raid build without the talent that grants its spec's required spell (the Arms Battle Stance draft without Mortal Strike, the
        # Protection paladin draft without Holy Shield) is no build of that spec: not shown; one that fails otherwise ranks after the passing
        builds = [b for b in builds if not ((raid_chk(b) or {}).get("missing_talents"))]

    def key(b):
        bid = b["id"]
        gen = 1 if b.get("generated") else 0
        alt = 1 if b.get("_alternative") else 0   # a split no named hybrid takes (spec_modes.grid, rule 5 of 2026-11-20): never the pick
        if mode == "raid":
            if b.get("role") == "healer":
                return (alt, 0, -(H.get(bid, {}).get("capacity") or 0), gen)
            r = R.get(bid) or {}
            # a build with no full-raid number ranks after the measured ones (2026-10-30 self-audit: the Shockadin page recommended
            # opt-ret-dps-parse, a Retribution export with no number and no signature check, over the measured shockadin-open-raid)
            return (alt, 0 if r.get("group") else 1, sig_fail(b), -(r.get("group") or 0), gen)
        if mode == "leveling":
            w = weighted(L.get(bid) or {})
            return (alt, 0 if w else 1, sig_fail(b), w or 0, gen)
        return (0 if b.get("replaces") else 1 + gen, b.get("tier") != "primary", bid)
    parse_ids = set() if mode == "raid" else {b["id"] for b in builds if b["id"].endswith("-parse")}   # raid: a parse build is a raid build
    main = sorted([b for b in builds if b["id"] not in parse_ids], key=key)
    # the user's rule (2026-09-30): a derived build is the pick only while it beats the best other build by 2%+ (DERIVED_BAR);
    # a re-race that shrinks the gap (the equal-tier gear: Enhancement +3.1% -> +1.5%) puts that build back on top
    if mode in ("raid", "leveling") and main and main[0].get("derived"):
        def metric(b):
            if mode == "leveling":
                w = weighted(L.get(b["id"]) or {})
                return 1 / w if w else None
            r = R.get(b["id"]) or {}
            return r.get("group")
        others = [b for b in main[1:] if not b.get("generated") and metric(b) and not sig_fail(b)]
        if others and metric(main[0]) and metric(main[0]) < metric(others[0]) * (1 + DERIVED_BAR):
            main.remove(others[0])
            main.insert(0, others[0])
    # the simulator's own build first (2026-11-20, "Simulator build first" in CLAUDE.md; the audit session on the Lone Wolf tie): a credited
    # simulator build of the slot (`preset`) within DERIVED_BAR of a pick of ours leads it, whether ours is derived (handled above) or not
    if mode == "raid" and signature and main and not main[0].get("preset"):
        def grp(b):
            return (R.get(b["id"]) or {}).get("group")
        pre = [b for b in main[1:] if b.get("preset") and not b.get("generated") and grp(b) and not sig_fail(b)]
        if pre and grp(main[0]) and grp(main[0]) < grp(pre[0]) * (1 + DERIVED_BAR):
            main.remove(pre[0])
            main.insert(0, pre[0])
    # the leveling stability rule (2026-12-04, the user: "Go with your recommendations", relayed by the Delegator): a leveling pick stays
    # unless another build is 0.5% faster (LEVELING_STABLE), as the raid pick table's stability rule. The incumbents are the pushed pages'
    # picks (leveling_incumbents.py, leveling-incumbents.json). It replaced DERIVED_BAR alone, which on client 71139 would have moved the
    # Feral Combat page from the pushed feral-combat-open-leveling (22.20 s a kill) to opt-feral-cat-dps-solo-60 (22.26 s, 0.27% slower)
    if mode == "leveling" and signature and main:
        inc_ids = LI.ids(cls)
        inc = [b for b in main if b["id"] in inc_ids and weighted(L.get(b["id"]) or {}) and not sig_fail(b)]
        w0 = weighted(L.get(main[0]["id"]) or {})
        if inc and inc[0] is not main[0] and w0 and not sig_fail(main[0]):
            wi = weighted(L.get(inc[0]["id"]) or {})
            if (1 / w0) < (1 / wi) * (1 + LEVELING_STABLE):
                main.remove(inc[0])
                main.insert(0, inc[0])
    # the user's rule (2026-09-30: "the healer and tank leveling order should really just be what the raid specs are"): a healer or tank
    # spec's leveling pick is its raid-path build even when a search build levels faster (2026-11-09 audit W22: the Protection warrior and
    # Discipline priest pages showed their open-leveling winners; those stay under "Other builds" with their times)
    if mode == "leveling":
        rp = [b for b in main if b.get("raid_path")]
        if rp and main[0] is not rp[0]:
            main.remove(rp[0])
            main.insert(0, rp[0])
    # (2026-12-01, (d2) f and the audit session's ruling 5) the raid pick is the pick table's (deep-runs/m1125/pick-table-1201.json: the best
    # build of ours shown for the spec that passes its stored verdict and play check, the 0.5% stability rule), read here so that every
    # tool that takes a page's pick from this function (the pages, page_stat_weights --list and through it make_lists and GearCheck's raid
    # rows, the tier list, raid_path_leveling, fight_variety) reads the same build; this function's own order is kept for the alternatives
    if mode == "raid" and signature and use_table and main:
        tp = table_pick(cls, main)
        if tp is not None and tp is not main[0]:
            main.remove(tp)
            main.insert(0, tp)
    return main + [b for b in builds if b["id"] in parse_ids]


_PICK_TABLE = {}


def table_pick(cls, builds):
    """The pick table's build among `builds` (one spec's raid list), or None: the damage row of the builds' spec, or its tank row when every
    build is a tank (the druid's Feral Combat cat and bear share a tree's name)."""
    if "t" not in _PICK_TABLE:
        _PICK_TABLE["t"] = (json.loads(PICK_TABLE.read_text(encoding="utf-8")).get("table") or {}) if PICK_TABLE.exists() else None
    t = _PICK_TABLE["t"]
    if not t:
        return None
    specs = {SM.spec_of(cls, b) for b in builds}
    tank = all(b.get("role") == "tank" for b in builds)
    for spec in specs:
        row = t.get(f"{cls}|{spec}" + (" (tank)" if tank else "")) or {}
        bid = (row.get("pick") or {}).get("build")
        hit = next((b for b in builds if b["id"] == bid), None)
        if hit is not None:
            return hit
    return None


def derived_text(mode, top):
    """Where a derived build comes from, for the page's note."""
    if top.get("preset"):   # the community simulator's own preset talents, raced ahead of our builds (2026-10-09: Feral Cat 9/35/7)
        return (f"the community simulator's own preset talents ({top['preset']}), raced against this project's builds in a full raid, where "
                "they came out ahead")
    if top["id"].endswith("-open-raid"):
        return ("found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, "
                "raced against the rotation's builds)")
    if top["id"].endswith("-open-leveling"):
        return ("found by this project's open leveling search (every legal build, no tree rule, in the fight lab, this project's leveling "
                "simulator; the winner picked by a race at levels 20-60)")
    if top["id"].endswith("-ml-heal"):   # 2026-10-14 page audit: healer builds read "community's raid simulator"
        return ("found by this project's deep search over every legal build of the spec in the healer lab (this project's healing "
                "model; healers are not in the community simulator), then raced against the spec's builds")
    if top["id"].endswith("-ml-tank"):
        return ("found by this project's deep search over every legal build of the spec in the community's raid simulator, on tank value "
                "(threat and damage taken), then raced against the spec's builds")
    return {"leveling": "searched in the fight lab (this project's leveling simulator) from the spec's builds and the stats model's best one",
            "raid": ("found by this project's machine-learning search over every legal build of the spec in the community's raid "
                     "simulator (raid BiS gear, then raced against the spec's builds)" if top["id"].endswith("-ml-raid")
                     else "searched in the community's raid simulator from the spec's best build"),
            "pvp": "the stats model's best PvP build, with the community's most-picked talents where the model rates talents alike"}[mode]


# (2026-12-01, the audit session: two builds on one page must never share a display name) names ruled by hand where two of a page's
# builds share both the name and the talent split
NAME_RULED = {("rogue", "combat-venom-preset-raid"): "Combat — Venom, swords", ("rogue", "combat-ml-raid"): "Combat — daggers"}
_NAME_CLASH = {}


def bname(cls, b):
    """A build's player name (_bname_base), made unique among the builds of its spec's pages: a name another build of the same spec shares
    takes its talent split, "Combat — Raid (21/30/0)"; where the split is shared too, NAME_RULED's name."""
    if (cls, b["id"]) in NAME_RULED:
        return NAME_RULED[(cls, b["id"])]
    n = _bname_base(cls, b)
    if cls not in _NAME_CLASH:
        _NAME_CLASH[cls] = set()
        try:
            B = rr.builds(cls)
            g = SM.grid(cls, page_list(B))
            for spec, modes in g.items():
                for mode, bs in (modes or {}).items():
                    seen = {}
                    for x in bs or []:
                        if (cls, x["id"]) in NAME_RULED:
                            continue
                        seen.setdefault(_bname_base(cls, x), []).append(x["id"])
                    for ids in seen.values():
                        if len(ids) > 1:
                            _NAME_CLASH[cls].update(ids)
                            splits = {}
                            for i in ids:
                                splits.setdefault(rs.split_of(cls, rs.flat(B[i])), []).append(i)
                            for same in splits.values():
                                if len(same) > 1:   # the split is shared too: the raw name's own bracket tells them apart
                                    _NAME_CLASH.setdefault((cls, "split"), set()).update(same)
        except Exception:   # noqa: BLE001 - a name is still printable without the clash check
            pass
    if b["id"] in _NAME_CLASH[cls]:
        extra = rs.split_of(cls, rs.flat(b))
        if b["id"] in _NAME_CLASH.get((cls, "split"), set()):
            m = re.findall(r"\(([^()]*)\)", b.get("name") or "")
            if m:
                extra = f"{extra}, {m[-1]}"
        n = f"{n} ({extra})"
    return n


def _bname_base(cls, b):
    """A build's player name; an optimizer build whose name is only a damage breakdown reads "<spec> (optimized)" instead of a tree name."""
    n = rs.display_name(cls, b)
    if b["id"].startswith("opt-"):
        spec = SM.spec_of(cls, b)
        # 2026-10-08: an optimizer build is named after its scorer model ("Raid Combat swords"); when that model is another spec's
        # rotation (its points put it elsewhere: an Assassination page showed "Raid Combat swords") the page names it after its own spec
        rest = b["id"][len("opt-"):]
        lev = SM.leveling_rotation_trees(cls)
        models = [m for m in list(lev) + [e for c, e in SM.RAID_ENTRY_TREES if c == cls] if rest.startswith(m + "-")]
        model = max(models, key=len) if models else None
        trees_ = (lev.get(model) if SM.mode_of(b) == "leveling" else SM.RAID_ENTRY_TREES.get((cls, model))) if model else None
        # 2026-10-09 (the class reviews): always the spec's name, never the scorer model's ("Two-handed Retribution", "Raid Frostbolt with
        # Ice Lance on Fingers of Frost charges" had read as other specs); the weapon variant and the scenario keep two apart
        prof = rest[len(model) + 1:] if model else ""
        if not model:   # a model no rotation map names (the mage's frost-aoe): its profile from the id's end (2026-10-15 page audit B9: the
                        # AoE grinding build read "Frost (optimized)" like the single-target one)
            prof = max((p for p in OPT_PROFILE if rest.endswith("-" + p)), key=len, default="")
        parts = [SM.RAID_ENTRY_VARIANT.get((cls, model), "").lower()] if model and SM.mode_of(b) != "leveling" else []
        parts = [x for x in parts if x and x not in SM.spec_name(cls, spec).lower()]   # "Shadow Bolt hybrid", not "... (optimized, shadow bolt)"
        parts.append(OPT_PROFILE.get(prof, "") or ("tank" if prof == "raid-tank" and "Protection" not in spec else ""))   # the bear beside the cat
        parts = [x for x in parts if x]
        sn = SM.spec_name(cls, spec)
        m = re.fullmatch(r"(.+) \((.+)\)", sn)
        if m:   # "Melee (split, optimized)", not "Melee (split) (optimized)" (2026-10-15 page audit B9)
            sn, parts = m.group(1), [m.group(2) + ", optimized"] + parts
            return f"{sn} ({', '.join(parts)})"
        return f"{sn} (optimized{', ' + ', '.join(parts) if parts else ''})"
    return n


# the scorer profile an optimizer build was exported for, as the pages say it (empty: the mode's main profile)
OPT_PROFILE = {"raid-dps": "", "raid-tank": "", "raid-heal": "", "leveling-st": "", "parse": "parse", "raid-dps-extwc": "another mage's Winter's Chill",
               "leveling-aoe": "AoE pulls", "solo-60": "solo at 60"}


def link(cls, b, src):
    page = paths.build_page_by_id("forever", cls, b["id"])
    name = bname(cls, b)
    return f"[{name}]({paths.rel(src, page)})" if page else name


def tree_link(cls, b):
    return f"[open the talent tree]({rs.tf_link(cls, rs.flat(b))})"


def spec_title(cls, spec):
    return f"{SM.spec_name(cls, spec)} {cls.capitalize()}"


def recommended(cls, g, specs, mode, nums):
    """The specs a new player should pick for a mode: leveling and raid damage within TIE of the best. PvP has no ranking, so none."""
    R, L, H = nums
    tops = {spec: rank_builds(cls, mode, g[spec][mode], nums) for spec in specs}
    if mode == "leveling":   # a spec that levels as another by choice (SM.LEVEL_AS_CHOICE, 2026-11-21) is never the leveling pick
        w = {spec: weighted(L.get(r[0]["id"]) or {}) for spec, r in tops.items() if r and (cls, spec) not in SM.LEVEL_AS_CHOICE}
        w = {k: v for k, v in w.items() if v}
        return {k for k, v in w.items() if v <= min(w.values()) * (1 + TIE)} if w else set()
    if mode == "raid":
        d = {spec: (R.get(r[0]["id"]) or {}).get("group") for spec, r in tops.items() if r and r[0].get("role") != "healer" and not (R.get(r[0]["id"]) or {}).get("tank")}
        d = {k: v for k, v in d.items() if v}
        return {k for k, v in d.items() if v >= max(d.values()) * (1 - TIE)} if d else set()
    return set()


# ------------------------------------------------------------------------------------------------ pages
def variant_best(cls, top, builds, nums):
    """Weapon and stance setups of a spec's raid play (2026-10-08, the improvement log's "weapon variants on the pages"; user: "Do all of
    them"): for each setup of the spec (spec_modes.RAID_ENTRY_VARIANT) other than the pick's, the spec's best build raced in that setup's
    entries, by full-raid DPS (own-rotation rule kept), so a player with swords, a two-hander or no pet sees the build for it."""
    R = nums[0]
    own_var = SM.RAID_ENTRY_VARIANT.get((cls, (R.get(top["id"]) or {}).get("entry")))
    ids = {b["id"]: b for b in builds if not b["id"].endswith("-parse")}
    best = {}
    for x in rs.raid_rows(cls, "raid"):
        v = SM.RAID_ENTRY_VARIANT.get((cls, x["spec"]))
        lab = x["row"]["label"]
        if x["tank"] or not v or v == own_var or lab not in ids:
            continue
        own = SM.RAID_ENTRY_TREES.get((cls, x["spec"]))
        if own and not SM.rotation_allows(SM.spec_of(cls, ids[lab]), own):
            continue
        g = x["row"].get("raid")
        if g and (v not in best or g > best[v][1]):
            best[v] = (lab, g)
    return own_var, best, ids


# (2026-12-09, the second read, item 36) setups that differ by pet, for the page's words only: the Destruction pick's entry (destro-raid,
# no variant of its own) plays Incinerate with the Succubus out, and incinerate-raid plays it with the Imp sacrificed; the page had listed
# "Incinerate" as another setup of an Incinerate build
OWN_SETUP = {("warlock", "destro-raid"): "Incinerate, Succubus out"}
SETUP_SHOWN = {("warlock", "Incinerate"): "Incinerate, Imp sacrificed"}


def variant_lines(cls, top, builds, nums, src):
    """The "Other setups" lines of variant_best."""
    own_var, best, ids = variant_best(cls, top, builds, nums)
    if not best:
        return []
    own_var = own_var or OWN_SETUP.get((cls, (nums[0].get(top["id"]) or {}).get("entry")))
    o = ["**Other setups of this spec.** " + (f"This build is the {own_var} setup. " if own_var else "")
         + "The spec's best build for each other setup, in a full raid:", ""]
    for v, (lab, g) in sorted(best.items(), key=lambda kv: -kv[1][1]):
        b = ids[lab]
        # the same form as "Other builds" (2026-10-15 page audit B9), where these builds are no longer listed a second time
        o.append(f"- {SETUP_SHOWN.get((cls, v), v) if own_var in OWN_SETUP.values() else v}: "
                 + (f"this build too ({g:.0f} DPS in a full raid)" if lab == top["id"]
                               else f"{link(cls, b, src)} ({rs.split_of(cls, rs.flat(b))}, {g:.0f} DPS in a full raid)")
                 + f" — {tree_link(cls, b)}")
    return o + [""]


def variant_ids(cls, top, builds, nums):
    """The builds the "Other setups" lines list (kept out of "Other builds", 2026-10-15 page audit B9)."""
    return {lab for lab, _ in variant_best(cls, top, builds, nums)[1].values()}


# mana potions by item id (Minor to Major, the Superior and Greater ones): a potion bought for mana, not for the cooldowns
MANA_POTIONS = {2455, 3385, 3827, 6149, 13443, 13444, 18841}


def talent_names(cls):
    """Every talent name of the class's Forever trees."""
    import validate_builds as VB
    return {n for tree in VB.load_forever()[cls].values() for n in tree["talents"]}


def fastest_damage_leveling(cls, spec, nums):
    """(spec, build, level-weighted seconds per kill) of the class's fastest leveling damage spec: every spec with a leveling page but
    the healing and tanking ones (LEVEL_AS keys, HEAL_TREES), each by its page pick (2026-11-20)."""
    g = own_rotation_only(cls, SM.grid(cls, page_list(rr.builds(cls))), nums)
    best = None
    for s2, modes in g.items():
        if s2 == spec or (cls, s2) in SM.LEVEL_AS or (cls, s2) in SM.LEVEL_AS_CHOICE or s2 in SM.HEAL_TREES.get(cls, ()):
            continue
        ranked = rank_builds(cls, "leveling", modes.get("leveling") or [], nums)
        if not ranked:
            continue
        w = weighted(nums[1].get(ranked[0]["id"]) or {})
        if w and (best is None or w < best[2]):
            best = (s2, ranked[0], w)
    return best


# --- points without effect (2026-11-21, the audit session: a point that does nothing and stays, because no legal talent that helps can
# take it, is marked on the page with what it is there for, so a reader knows why it is in the build)
def _idle_text(cls, alloc, t):
    import gate_kind as GK
    import validate_builds as VB
    kind = GK.gate_kind(VB.load_forever()[cls], GK.state_of(alloc), t)
    m = re.match(r"tier point for (.+?) \(tier \d+\)", kind or "")
    if m:
        return f"tier point: needed to reach {m.group(1)}"
    m = re.match(r"prerequisite of (.+)", kind or "")
    if m:
        return f"needed for {m.group(1)}"
    return "no effect in the fight lab; the talent order needs a point here"


def idle_points(cls, spec, top, mode):
    """{talent: note} for the page's build: the points the filler pass (leveling: fightlab/fl_filler_pass.py's record made on this
    build's order) or the raid play check (raidsim/play-check.json, its zero talents and never-cast abilities that are gates) found to
    do nothing, with no legal home that helps."""
    out = {}
    try:
        if mode == "leveling":
            import zero_talents as ZT   # by the names fl_filler_pass.py writes (2026-11-21: no hybrid's record had been found)
            x = ZT.filler_record(cls, top.get("order"), spec=spec, build=top.get("id")) or {}
            if x.get("final_order") == top.get("order"):
                for t, e in (x.get("no_better_home") or {}).items():   # only a removal that leaves the times identical marks a point
                    if e.get("exact", e.get("kind") != "zero point") and any(n == t and r for items in top["allocation"].values() for n, r in items):
                        out[t] = _idle_text(cls, top["allocation"], t)
        elif mode == "raid":
            rec = json.load(open(HERE / "raidsim" / "play-check.json", encoding="utf-8")).get(cls) or {}
            for e in rec.values():
                b = (e.get("builds") or {}).get(top["id"])
                for line in (b or {}).get("zero_talents") or []:
                    t, _, why = line.partition(": ")
                    t = re.sub(r" \d+$", "", t)
                    if why.startswith("gate:") or "NO RECORD OF ITS HOMES" in why:
                        out.setdefault(t, _idle_text(cls, top["allocation"], t))
    except (OSError, ValueError, KeyError):
        return {}
    return out


# a spec that levels as another by the user's choice (SM.LEVEL_AS_CHOICE, 2026-11-21): the record that prices its own spell while leveling
CHOICE_RECORDS = {("mage", "Hybrid Fire/Frost"): HERE / "fightlab" / "frostfire-choice.json"}


def choice_current(cls, d):
    """True when every pick a choice record measured is still the page's pick, with the same order and rules (level_guides.fingerprint)."""
    for var in (d.get("variants") or {}).values():
        b, order, prov, rot = LG.pick(cls, var["spec"])
        if not b or b["id"] != var.get("build") or LG.fingerprint(cls, b, order, rot) != var.get("fingerprint"):
            return False
    return True


def choice_order_note(cls, spec, order, spell):
    """Why the Frostfire alternative's order spends one point on Wand Specialization before its Fire points (2026-11-22, the audit
    session's N4: "a player will ask why"). Accelerant shortens only Fireball, Frostfire Bolt and Arcane Wrath, none of which the build
    casts before Frostfire Bolt at 40, and from the first Fire point every level goes to Fire until Pyroblast has the 10 Fire points it
    needs: the one point before them is free for the wand. Written only while the order has exactly that shape."""
    if (cls, spec) != ("mage", "Hybrid Fire/Frost"):
        return []
    lv = []
    for st in order:
        a, _, z = str(st["levels"]).partition("-")
        lv += [(n, st["talent"], st["tree"]) for n in range(int(a), int(z or a) + 1)]
    wand = next((n for n, t, _ in lv if t == "Wand Specialization"), None)
    fire = next((n for n, _, tr in lv if tr == "Fire"), None)
    pyro = next((n for n, t, _ in lv if t == "Pyroblast"), None)
    if not (wand and fire and pyro) or wand != fire - 1 or pyro != fire + 10 \
            or any(tr != "Fire" for n, _, tr in lv if fire <= n < pyro) or next(t for n, t, _ in lv if n == fire) != "Accelerant":
        return []
    return [f"Why **Wand Specialization** at {wand}: **Accelerant** shortens only **Fireball**, **{spell}** and Arcane Wrath, and this build "
            f"casts none of them before **{spell}** at 40; from {fire} every point goes to Fire so that **Pyroblast** has the 10 Fire points "
            f"it needs at {pyro}. The one point before them goes to your wand, whose finishing hits it makes 13% stronger.", ""]


def level_as_choice(cls, spec, ranked, nums, src):
    """The leveling page of a spec that levels as another by the user's choice (SM.LEVEL_AS_CHOICE: Frostfire, 2026-11-21, relayed by the
    audit session): level as that spec and switch at 60; then a short section with what playing the spec's own spell while leveling costs
    (fightlab/frostfire_choice.py's record) and the build that plays it. The by-level guide is the other spec's (level-guides `same_as`)."""
    other = SM.LEVEL_AS_CHOICE[(cls, spec)]
    spell = SM.CHOICE_SPELL.get((cls, spec), "its own spells")
    name = SM.spec_name(cls, spec)
    o = [f"Level as **{other}** ([{other} leveling]({SM.spec_slug(cls, other)}.md)) and switch your talents to {name} at 60 "
         f"([{name} in a raid](../raid/{SM.spec_slug(cls, spec)}.md); a respec at a class trainer). {other} kills faster on the way up; "
         f"{spell} is the raid spell.", ""]
    o += [f"## If you want to play {spell} while leveling", ""]
    if ranked:
        top = ranked[0]
        o += [f"The build that plays it: **{link(cls, top, src)}** ({rs.split_of(cls, rs.flat(top))}) — {tree_link(cls, top)}.", ""]
        if top.get("order"):
            o += ["<details><summary>Its talent order (one point per level from 10)</summary>", "", "| Levels | Talent | Points |", "|---|---|---|"]
            o += [f"| {s['levels']} | {s['talent']} ({s['tree']}) | {s['points']} |" for s in top["order"]] + ["", "</details>", ""]
            o += choice_order_note(cls, spec, top["order"], spell)
    rec = CHOICE_RECORDS.get((cls, spec))
    d = json.load(open(rec, encoding="utf-8")) if rec and rec.exists() else None
    v = (d or {}).get("variants") or {}
    if all(k in v for k in ("frost", "ffb40", "ffb48")):
        fr = v["frost"]["per_level"]

        def cellv(var, lv):
            x, base = v[var]["per_level"].get(str(lv)), fr.get(str(lv))
            if x is None:
                return "-"
            return f"{x:.1f}" if var == "frost" or not base else f"{x:.1f} ({x / base - 1:+.0%})"
        o += ["What it costs, in seconds per kill (lower is faster):", "",
              f"| Level | As {other} | {spell} from 40 | {spell} from 48 |", "|---|---|---|---|"]
        for lv in (40, 44, 48, 52, 56, 60):
            o.append(f"| {lv} | " + " | ".join(cellv(var, lv) for var in ("frost", "ffb40", "ffb48")) + " |")
        wf = v["frost"]["weighted"]
        o.append("| 20-60, higher levels count more | " + " | ".join(
            f"{v[var]['weighted']:.1f}" + ("" if var == "frost" else f" ({v[var]['weighted'] / wf - 1:+.0%})") for var in ("frost", "ffb40", "ffb48"))
            + " |")
        o += ["", f"{spell} is trained at 40; \"from 48\" keeps Frostbolt until 48. The fight lab: same-level mobs one at a time, "
              f"quest greens, each build's tuned rules; seeds {' and '.join(map(str, d['seeds']))}, {d['fights']:,} fights a level, {d['date']}."
              + ("" if choice_current(cls, d) else " These numbers were measured on earlier builds or rules."), ""]
    return o


def mode_section(cls, spec, mode, builds, nums, src):
    """The body of one spec x mode page."""
    R, L, H = nums
    o = []
    timing_src = None   # (entry, used texts) when the press list marks lines "(timing: see below)"
    ranked = rank_builds(cls, mode, builds, nums)
    if mode == "leveling" and (cls, spec) in SM.LEVEL_AS_CHOICE:   # levels as another spec by the user's choice (2026-11-21)
        return level_as_choice(cls, spec, ranked, nums, src)
    # 2026-10-15 page audit B10: a hybrid without a leveling build takes the hybrid branch below (the Smite priest's leveling page had
    # read "No leveling build for this spec yet")
    if mode == "leveling" and not ranked and not spec.startswith("Hybrid "):
        other = SM.LEVEL_AS.get((cls, spec))
        if other:
            o += [f"{spec} is a {'healing' if cls in SM.HEAL_TREES and spec in SM.HEAL_TREES[cls] else 'tanking'} spec: level as **{other}** "
                  f"([{other} leveling](../leveling/{SM.spec_slug(cls, other)}.md)) and switch your talents to {spec} at 60 (a respec at a class trainer).", ""]
        else:
            o += ["No leveling build for this spec yet.", ""]
        return o
    if not ranked:
        if spec.startswith("Hybrid "):   # a split found in one mode only: point to where it has a build and to its two trees (2026-10-09)
            word = SM.MODE_TITLE[mode].split(" (")[0].lower()
            other = next((m for m in PAGE_MODES if m != mode), None)
            own = [t for t in spec[len("Hybrid "):].split("/") if t in SM.trees(cls)]
            o += [f"No {word} build of this split: the searches found {SM.spec_name(cls, spec)} for "
                  f"[{SM.MODE_TITLE[other].split(' (')[0].lower()}](../{other}/{SM.spec_slug(cls, spec)}.md) only. "
                  + (f"For {word}, play one of its trees: " + " or ".join(f"[{t}]({SM.spec_slug(cls, t)}.md)" for t in own) + "." if own else ""), ""]
            return o
        return ["No build for this spec in this mode yet.", ""]
    top = ranked[0]
    # healer and tank leveling pages lead with the faster option (2026-11-20, recommended by the audit session, accepted by the user):
    # which damage spec of the class levels fastest and by how much, then this page's build, to level as the healer or tank itself
    if mode == "leveling" and (cls, spec) in SM.LEVEL_AS:
        fl = fastest_damage_leveling(cls, spec, nums)
        wm = weighted(L.get(top["id"]) or {})
        if fl and wm:
            fspec, _, fw = fl
            job = "healer" if spec in SM.HEAL_TREES.get(cls, ()) else "tank"
            r = wm / fw
            how = f"about {r:.1f} times as fast" if r >= 1.5 else f"{r - 1:.0%} faster" if r > 1 else f"{1 - r:.0%} slower"
            o += [f"> **The fastest way to level:** as **{fspec}** ([{fspec} leveling](../leveling/{SM.spec_slug(cls, fspec)}.md)), "
                  f"{fw:.0f} s a kill (level-weighted, 20-60) against {wm:.0f} s for this {job} build: {how}. Switch your talents to {spec} "
                  f"at 60 (a respec at a class trainer). The build below is to level as the {job} itself.", ""]
    o += [f"**{link(cls, top, src)}** ({rs.split_of(cls, rs.flat(top))}) — {tree_link(cls, top)}", ""]
    link_at = len(o)   # (2026-11-23) the note on the points with no effect goes directly under the talent link
    B = rr.builds(cls)
    if top.get("raid_path"):   # a healer or tank spec levels straight into its raid build (user decision, 2026-09-30)
        dv = (DERIVED["leveling"].get(cls) or {}).get(spec) or {}
        ords = dv.get("orders") or {}
        rp = B.get(top["raid_path"])
        # 2026-10-15 page audit B8: the raid build's player name, not its id; and say so when the raid page now recommends another build
        rtop = rank_builds(cls, "raid", SM.grid(cls, page_list(B)).get(spec, {}).get("raid", []), nums)
        rtop = rtop[0] if rtop else None
        same = rp is not None and (rtop is None or rs.flat(rtop) == rs.flat(rp))
        o += [f"> {DER_MARK} These are " + ("your **raid talents**" if same else "the talents of a **raid build**")
              + f" ([{bname(cls, rtop if same and rtop else rp) if rp else top['raid_path']}](../raid/{SM.spec_slug(cls, spec)}.md)"
              + ("" if same else f"; the raid page now recommends {bname(cls, rtop)}") + "), taken in the order "
              f"that levels fastest: the fight lab raced three orders to them"
              + (" (" + "; ".join(f"{k}: {v['weighted']:.0f} s per kill" for k, v in sorted(ords.items(), key=lambda kv: kv[1]['weighted'])) + ")"
                 if ords else "") + ". A model of the beta, to check at launch.", ""]
    elif top.get("derived"):
        o += [f"> {DER_MARK} Derived build: " + derived_text(mode, top)
              + (f"; it beat the hand-made build ({bname(cls, B[top['replaces']]) if top['replaces'] in B else 'no longer listed'})"
                 + (", which stays below as the alternative" if top["replaces"] in {b["id"] for b in ranked[1:]} else "")
                 if top.get("replaces") else "")   # 2026-10-15 page audit B8: its player name, not its id
              + ". A model of the beta, to check at launch.", ""]
    elif top.get("generated"):
        o += [f"> {GEN_MARK} Generated build: no hand-made {spec} build exists for this mode yet, so this is the stats model's best {spec} build"
              + (", refined in the raid simulator" if mode == "raid" and (GEN.get(cls, {}).get(top["id"], {}).get("entry")) else "")
              + ". A starting point, not a proven build.", ""]
    if mode == "raid":
        sc = raid_sig_check(cls, spec, top, (R.get(top["id"]) or {}).get("entry")) if top.get("role") != "healer" else None
        if sc and sc.get("stale"):   # 2026-11-20: a verdict older than the entry's rotation or gear is not shown as a pass
            o += [f"> **Signature spells:** {STALE_WHY}; the next race judges it.", ""]
        if sc and not sc.get("ok"):   # the signature-spell rule (2026-10-22): the page says when its build fails it
            o += [f"> **Signature spells: this build fails the check** in a full raid ({sig_text(cls, spec, sc)}). It stays on the page until a build "
                  "of this spec that passes is found; the raid searches since 2026-10-22 look only for such builds (signature_spells.json).", ""]
        o += variant_lines(cls, top, builds, nums, src)
    if mode == "leveling":
        o += lev_sig_lines(cls, spec, top)
    play, talents, numbers = [], [], []   # the page reads: build, how to play, talents while leveling, the numbers, other builds
    if mode == "raid":   # 2026-11-09 audit S16: a raid page showed only the tree link and the split, while its guide talks about talents
        rows = [(t, [(n, r) for n, r in items if r]) for t, items in (top.get("allocation") or {}).items()]
        rows = [(t, xs) for t, xs in rows if xs]
        if rows:
            idle = idle_points(cls, spec, top, "raid")
            talents += ["## Talents", "", "| Tree | Points | Talents (ranks) |", "|---|---|---|"]
            talents += [f"| {t} | {sum(r for _, r in xs)} | " + ", ".join(f"{n} {r}" + (f" ({idle[n]})" if n in idle else "") for n, r in xs) + " |"
                        for t, xs in rows] + [""]
            if any(v.startswith("tier point") for v in idle.values()):   # (2026-11-22, N2: only when a row carries the mark)
                talents += ["A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier "
                            "it opens (or the talent it is needed for).", ""]
    if mode == "leveling":
        if top.get("order"):
            idle = idle_points(cls, spec, top, "leveling")
            talents += ["## Talents while leveling", "", "One point per level from 10, in this order:", "", "| Levels | Talent | Points |", "|---|---|---|"]
            first = {}
            for s in top["order"]:
                first.setdefault(s["talent"], int(str(s["levels"]).split("-")[0]))

            import validate_builds as VB
            ftrees = VB.load_forever()[cls]
            # tree points at each order row (before it), for which deeper talent a later gate point opens
            before, run = [], {}
            for s in top["order"]:
                before.append(dict(run))
                run[s["tree"]] = run.get(s["tree"], 0) + int(s["points"])

            def mark(s):   # a gate's later points, taken after the talent it opens (2026-12-09, the Delegator's read D26: Shadow's
                t = idle.get(s["talent"])   # Dark Inspiration at 43-44 read "needed to reach Early Demise", taken at 35)
                m = re.match(r"tier point: needed to reach (.+)", t or "")
                lv = int(str(s["levels"]).split("-")[0])
                if m and first.get(m.group(1), 99) < lv:
                    # (2026-12-09, the Delegator's second read) say what the point really opens: the next deeper talent of its tree
                    # taken later, whose row needs these points; else that the search's order put a point here that does nothing
                    i = top["order"].index(s)
                    tal = ftrees.get(s["tree"], {}).get("talents", {})
                    # a later talent of the tree whose row would be out of reach at its turn without this row's points
                    opens = next((x["talent"] for j, x in enumerate(top["order"][i + 1:], i + 1) if x["tree"] == s["tree"]
                                  and before[j].get(s["tree"], 0) - int(s["points"])
                                  < 5 * tal.get(x["talent"], {}).get("row", 0) <= before[j].get(s["tree"], 0)), None)
                    if opens:
                        return f" (tier point: needed to reach {opens})"
                    return (f" (no effect in the fight lab; it counts toward the tier points for {m.group(1)}, taken at "
                            f"{first[m.group(1)]}, and the search's order puts it here)")
                return f" ({t})" if t else ""
            talents += [f"| {s['levels']} | {s['talent']} ({s['tree']})" + mark(s) + f" | {s['points']} |" for s in top["order"]] + [""]
            if any(v.startswith("tier point") for v in idle.values()):   # (2026-11-22, N2: only when a row carries the mark)
                talents += ["A talent marked as a tier point does nothing in the fight lab's leveling fights; it is in the build because no legal "
                            "talent that helps can take that point.", ""]
        spec_model = level_rotation(cls, top)   # (2026-11-04: one rule for the steps, the signature lines and signature_audit.py)
        st = STEPS.get(cls, {}).get(spec_model)
        if st:
            play += ["## How to play", ""]
            # abilities the steps name that this build cannot have (a talent grants them and the build lacks it): the paladin's Prot-Ret
            # leveling split came out of the Holy rotation's search without Holy Shock (2026-10-07)
            held = {n for items in top["allocation"].values() for n, r in items if r}
            named = {m for x in (st.get("before") or []) + list(st.get("steps") or []) + (st.get("between") or []) for m in re.findall(r"\*\*(.+?)\*\*", x)}
            # 2026-10-15 page audit B11: every talent the steps name, passive ones too (Maelstrom Weapon, Renewed Hope, Missile Barrage
            # had stayed in the steps of builds without them); before, only talents that grant an active spell counted
            lacking = sorted(n for n in named if (n in talent_spells(cls) or n in simple_rotation.talent_names(cls)) and n not in held)
            # 2026-11-08 (the full page read, S2): a line whose first bold name, the thing it tells you to press, is a talent the build
            # lacks is left out; a line that names it only as one condition among others stays, under the banner
            lead_name = lambda x: (re.findall(r"\*\*(.+?)\*\*", x) or [None])[0]   # noqa: E731
            st = dict(st, before=[x for x in (st.get("before") or []) if lead_name(x) not in lacking],
                      steps=[x for x in (st.get("steps") or []) if lead_name(x) not in lacking])
            # (2026-12-09, the Delegator's read G34) "**X** (if your build has it)" on a build that takes X: the hedge goes
            has_it = lambda x: re.sub(r"\*\*([^*]+)\*\* \(if your build has it\)",   # noqa: E731
                                      lambda m: f"**{m.group(1)}**" if m.group(1) in held else m.group(0), x)
            st = dict(st, before=[has_it(x) for x in st["before"]], steps=[has_it(x) for x in st["steps"]])
            # (2026-12-09, the Delegator's second read of G34) a later clause of a step ("; with **Boot Knife** also ...", "; if it is on
            # cooldown, **Preparation** resets it") that names a talent the build lacks goes, rather than standing under the banner
            def drop_lacking(x):
                parts = x.split("; ")
                keep = [parts[0]] + [c for c in parts[1:] if not any(n in lacking for n in re.findall(r"\*\*(.+?)\*\*", c))]
                if len(keep) == len(parts):
                    return x
                y = "; ".join(keep)
                return y if y.endswith((".", ")", ":")) else y.rstrip(",;") + "."
            st = dict(st, before=[drop_lacking(x) for x in st["before"]], steps=[drop_lacking(x) for x in st["steps"]])
            kept = {m for x in st["before"] + st["steps"] + (st.get("between") or []) for m in re.findall(r"\*\*(.+?)\*\*", x)}
            lacking = [n for n in lacking if n in kept]
            if lacking:
                play += ["**Not in this build:** " + ", ".join(f"**{n}**" for n in lacking) + (" is a talent this build does not take" if len(lacking) == 1 else " are talents this build does not take")
                         + ": where a line below names " + ("it" if len(lacking) == 1 else "them") + ", that part does not apply. The fight lab "
                         "played the build without " + ("it" if len(lacking) == 1 else "them") + ".", ""]
            if st.get("before"):
                play += ["**Before the fight:** " + " ".join(st["before"]), ""]
            play += ["**In the fight**, top to bottom:", ""] + [f"{i}. {x}" for i, x in enumerate(st["steps"], 1)] + [""]
            if st.get("between"):
                play += ["**Between fights:** " + " ".join(st["between"]), ""]
        else:
            try:
                desc = rr.fl_description(cls, spec_model)
            except Exception:   # noqa: BLE001
                desc = ""
            if desc:
                play += ["## How to play", "", " ".join(desc.split()), ""]
        per = L.get(top["id"])
        other = SM.LEVEL_AS.get((cls, spec))
        if per and other:   # a healing or tanking spec's own leveling build, next to the damage spec it could level as instead
            ob = rank_builds(cls, mode, SM.grid(cls, page_list(rr.builds(cls)))[other]["leveling"], nums)
            wo, wm = weighted(L.get(ob[0]["id"]) or {}) if ob else None, weighted(per)
            if wo and wm:
                r = wm / wo
                how = (f"about {r:.1f} times as slow" if r >= 1.5 else f"{r - 1:.0%} slower" if r > 1 else f"{1 - r:.0%} faster")
                job = "heal" if spec in SM.HEAL_TREES.get(cls, ()) else "tank"
                # when the tree's own points arrive in the order (a borrowed damage model orders the talents: damage first)
                own = {n for n, _ in top["allocation"].get(spec, [])}
                first = next((st["levels"].split("-")[0] for st in top.get("order", []) if st["talent"] in own), None)
                o += [f"**Leveling as {spec} or as {other}?** This build takes {wm:.0f} s per kill (level-weighted, 20-60), "
                      f"[{other}](../leveling/{SM.spec_slug(cls, other)}.md) {wo:.0f} s: {spec} is {how}."
                      + (f" The fastest order puts its first point into {spec} at level {first}: the damage talents come first." if first and int(first) >= 25
                         else f" Your first {spec} point comes at level {first}." if first else "")
                      + f" Level this way if you want to {job} dungeons later on the way; otherwise level as {other} and switch at 60 "
                        f"(a respec at a class trainer).", ""]
        if per:
            fgl = (forever_gear(cls, top["id"]) or {}).get("by_level") or {}
            if fgl:
                numbers += ["## The numbers", "", "| Level | Seconds per kill (same-level mobs, eating and drinking included) | In good Forever gear |",
                            "|---|---|---|"]
                numbers += [f"| {Lv} | {v:.0f} | " + (f"{v * fgl[int(Lv)]:.0f}" if int(Lv) in fgl else "-") + " |" for Lv, v in sorted(per.items())]
                numbers += ["", FOREVER_GEAR_NOTE, ""]
            else:
                numbers += ["## The numbers", "", "| Level | Seconds per kill (same-level mobs, eating and drinking included) |", "|---|---|"]
                numbers += [f"| {Lv} | {v:.0f} |" for Lv, v in sorted(per.items())] + [""]
    elif mode == "raid":
        r = R.get(top["id"]) if top.get("role") != "healer" else None
        if top.get("role") == "healer":
            h = H.get(top["id"])
            if h:
                numbers += ["## The numbers", "", f"Healing capacity {h['capacity']:.2f} (the raid damage it heals through in this project's healer lab), "
                            f"{h['hps']:.0f} healing per second. Healers are not in the community simulator.", ""]
            numbers += support_gear(cls, spec, "heal")
        elif r and r.get("tank"):
            tl = page_texts(cls, spec, tank=True).get("tank")
            if not tl:   # (2026-12-01, the audit session's read, finding 5) every tank section prints the page-texts tank line
                raise SystemExit(f"render: {cls} {spec}: a tank section with no page-texts tank line (deep-runs/stage_e_texts_v2_1201.py)")
            numbers += ["## The numbers", "", tl, ""]
            numbers += pick_checked_lines(cls, top, r.get("entry"))
            numbers += support_gear(cls, spec, "tank")
        elif r:
            numbers += ["## The numbers", ""] + pick_checked_lines(cls, top, r.get("entry")) + ["| Setting | DPS |", "|---|---|"]
            nn = (json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8")).get(cls, {}).get(r["entry"]) or {}).get("numbers_note")
            if (paths.raidsim_dir(cls) / f"{r['entry']}-page.json").exists():
                nn = None   # (2026-12-09, the second read, item 9) a note on the entry's standard set: the page's number is in its list set
            if r.get("raid"):
                numbers.append(f"| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | {r['raid']:.0f} |")
            numbers.append("")
            if quest_twice(cls, r["entry"]):   # (2026-11-24, the audit session's ruling) from the set itself: gone once the set passes
                numbers += ["This number's gear set wears two rewards of one quest and is being made again; the three lists below are not "
                            "affected.", ""]
            if nn:
                numbers += [f"> Note: {nn}", ""]
            numbers += tier_lines(cls, spec, src, top)
            lad, cur = None, None   # dummy-based (buff ladder, fight-length curve): off the player pages since 2026-10-04
            if lad:
                numbers += ["**Where the raid damage comes from** (the same build, adding the raid's buffs one group at a time; percent of the dummy DPS):", "",
                            f"Dummy {lad['dummy']:.0f} → " + " → ".join(f"{k if k != 'rest' else 'everything else'} {v:+.0%}" for k, v in lad["steps"].items())
                            + f" → raid {lad['raid']:.0f}", "",
                            "(*mana*: Blessing of Wisdom, Mana Spring; *armor*: Sunder Armor, Faerie Fire, Curse of Recklessness; *physical*: Battle Shout, "
                            "Blessing of Might, Windfury, Leader of the Pack, Trueshot Aura; *spell*: Curse of the Elements, Arcane Brilliance, Moonkin Aura; "
                            "*everything else*: Kings, stamina, spirit, auras and the raid rotation.)", ""]
            if cur:
                numbers += ["**DPS by fight length** (training dummy; your average DPS if the fight lasts this long):", "",
                            "| " + " | ".join(cur) + " |", "|" + "---|" * len(cur), "| " + " | ".join(f"{v:.0f}" for v in cur.values()) + " |", "",
                            "Falling numbers mean cooldowns used at the pull, or mana running out in long fights.", ""]
        if r:
            texts = [ln["text"] for ln, pl in zip(r["d"]["lines"], r["row"]["lines"]) if pl["used"]]
            late, twists = [], []   # end-of-fight extras after the filler; seal twisting (simple_rotation.simplify)
            simple_rotation.CONST_NAMED = const_named(cls, r["entry"])   # switches the rotation keeps on or off (2026-11-21)
            simple_rotation.GEAR_MISSING = gear_missing(cls, r["entry"])   # gear buffs the entry's set does not have
            held = {n for items in top["allocation"].values() for n, k in items if k}
            simple_rotation.LACKING = talent_names(cls) - held   # talent abilities this build lacks: never ready (2026-12-09, A6)
            keep, prio = simple_rotation.simplify(cls, texts, late, twists)
            pre = simple_rotation.pre_pull(cls, r["d"]["pre"], held)
            names_kept = [x.split("|")[0] for x in keep]
            # a form or self-buff put up before the pull is kept up all fight (Moonkin Form, Shadowform): said once, not left out
            keep += [x for x in pre if simple_rotation.is_self(x) and not x.startswith("Seal of") and x not in names_kept]
            keep_names = [x.split("|")[0] for x in keep]   # an item may carry "|<how to keep it up>" (Slice and Dice's combo points)
            keep_text = ", ".join(f"**{x.split('|')[0]}**" + (f" ({x.split('|', 1)[1]})" if "|" in x else "") for x in keep)
            play += ["## How to play", ""]
            su = setup_line(cls, r["entry"], held, keep_names + list(pre))
            if su:
                play += [su, ""]
            if pre and set(pre) == set(keep_names):   # totems and self-buffs: one line instead of the same list twice
                play += ["**Before the pull, then keep up all fight:** " + keep_text + ".", ""]
            else:
                if pre:
                    play += ["**Before the pull:** " + ", ".join(f"**{x}**" for x in pre) + ".", ""]
                if keep:
                    play += ["**Keep up all fight:** " + keep_text + ".", ""]
            quiet, seen = [], set()
            # a form, stance or aura the build plays in, or anything the setup lines above already name, is no idle talent (2026-11-20, the
            # audit session: Balance's page listed Moonkin Form "a defensive for emergencies" under the line that says to keep it up)
            setup_named = set(pre) | set(keep_names)
            for u in UNUSED.get((cls, top["id"]), []):   # one line per talent: a build raced in two entries has a row in each
                if u["talent"] in setup_named or re.search(r"(?:Form|Stance|Aura|Presence)$", u["talent"]):
                    continue
                if u["kind"] != "wasted" and u["talent"] not in seen:   # (2026-11-18: Trueshot Aura twice on the Marksmanship page)
                    seen.add(u["talent"])
                    quiet.append(u)
            if quiet:   # talents the build takes whose ability has no line in the rotation (2026-10-02, user report on unused abilities)
                play += ["**Talents with no line below:** " + "; ".join(f"**{u['talent']}**: {u['advice']}" for u in quiet) + ".", ""]
            if prio:   # "Then" only after a pre-pull, keep-up or talent line (2026-10-15 page audit B9)
                # a line off the global cooldown is no step that waits its turn (2026-11-08 full page read S6: Fury's Heroic Strike and
                # Bloodrage under an always-ready Hamstring read as never pressed)
                off = set(OFF_GCD.get(cls, []))
                prio = [x + ("; no global cooldown, so press it alongside the others" if (re.findall(r"\*\*(.+?)\*\*", x) or [""])[0] in off
                             and "no global cooldown" not in x else "") for x in prio]
                then = play[-2:] != ["## How to play", ""]
                play += [("**Then press" if then else "**Press") + " the first one that is ready**, top to bottom:", ""] + [f"{i}. {x}" for i, x in enumerate(prio, 1)]
                if any("(timing: see below)" in x for x in prio):
                    timing_src = (r["entry"], texts, [m for x in prio for m in re.findall(r"\*\*(.+?)\*\*", x)])
                mv = simple_rotation.moving_line()   # the melee hunter's shots out of melee (2026-11-20, the audit session)
                if mv:
                    play += ["", mv]
                # the filler: the last line when it has no condition and no cooldown (2026-10-09: Bloodrage, Aimed Shot, Fire Nova had been
                # called fillers); else what fills the gaps on its own (Auto Shot, white swings)
                fill = simple_rotation.filler(cls, prio)
                shown = (set(pre) | set(keep_names) | {m for x in prio for m in re.findall(r"\*\*(.+?)\*\*", x)} | {x for x, _, _ in late}
                         | set(simple_rotation.MOVING))   # the out-of-melee shots have their own line (2026-11-20)
                # the build's casts in the full raid the page ranks on (the dummy race's when the environments run has none)
                casts = raid_casts_of(cls, r["entry"], top["id"]) or casts_of(cls, r["entry"], top["id"])
                if not fill:   # the build's most-cast always-ready spell the list left out is its filler (2026-11-08 full page read S7:
                    nocd = simple_rotation.cooldowns(cls)   # Subtlety's Hemorrhage, 30 casts a fight, sat under "Advanced")
                    cand = [(n, sp) for sp, n in (casts or {}).items() if n >= 8 and nocd.get(sp) is False and sp not in shown
                            and sp not in ("Auto Shot", "Attack", "Shoot") and not simple_rotation.is_self(sp)]
                    if cand:
                        fill = max(cand)[1]
                        # its own line, with its conditions (2026-11-21, the audit session's B10: Subtlety's Hemorrhage, cast only below 5
                        # combo points, had read as an unconditional filler): the first line of the list that casts it
                        ftxt = next((x[1] for t in texts for x in [simple_rotation._parse(cls, t)] if x and x[0] == [fill]
                                     and not x[1].startswith(("LATE:", "KEEP:", "TWIST:"))), f"**{fill}**")
                        prio.append(ftxt)
                        play.append(f"{len(prio)}. {ftxt}")
                        shown.add(fill)
                        if ftxt != f"**{fill}**":   # a line with conditions is no filler that fills every gap
                            fill = None
                # (2026-12-01, the audit session's read, finding 6) one line per end-of-fight spell; a spell that is its own filler at
                # another rank (Smite: rank 4 until the last 10 seconds, then the top rank or rank 7) says so instead of "another Smite"
                extra = []
                for x, n, f in dict.fromkeys(late):
                    t_ = (f"**{x}** at its other ranks: in the last {n:g} seconds of the fight they take over from the rank the list casts "
                          "until then" if x == f else
                          f"**{x}**: at the very end of the fight, when another **{f}** would no longer land in time" if not n else
                          f"**{x}**: in the last {n:g} seconds of the fight, when there is no time left for another **{f}**")
                    if t_ not in extra:
                        extra.append(t_)
                extra += twists
                extra += simple_rotation.advanced(cls, casts, shown, simple_rotation.mcd_window(texts),
                                                  simple_rotation.mcd_when(cls, texts))
                if fill:
                    play += ["", f"**{fill}** is your filler: cast it whenever nothing above is ready.", ""]
                else:
                    auto = simple_rotation.auto_line(cls, r["d"].get("entry"))
                    play += ["", auto, ""] if auto else [""]
                if extra:
                    play += ["**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:", ""] + [f"- {x}" for x in extra]
                    if any("cooldown" in x or "once a fight" in x for x in extra):
                        # a mana potion is drunk for mana, not with the cooldowns (2026-12-09 page read D24: Enhancement's Major Mana Potion
                        # goes below 80% mana, and the line had told players to save it for the cooldowns)
                        pot = (((r["d"].get("entry") or {}).get("consumables") or {}).get("potId"))
                        # (2026-12-09, the second read, item 22) when the list drinks it, from its own line: Fire's is the list's top
                        # line with no condition, "whenever it is ready"
                        pl = next((t.strip() for t in texts if re.search(r"cast [A-Z][\w ]*Mana Potion\s*$", t.strip())), None)
                        pm_ = re.match(r"^if mana % (?:≤|<) ([\d.]+)%: cast", pl or "")
                        when_pot = ("whenever it is ready" if pl and not pl.startswith("if ") else
                                    f"when your mana is below {float(pm_.group(1)):g}%" if pm_ else "for when your mana runs low")
                        play += [f"- Use your trinkets together with your big cooldowns; your potion is a mana potion: drink it {when_pot}."
                                 if pot in MANA_POTIONS else "- Use your trinkets and a potion together with your big cooldowns.", ""]
                    else:
                        play += [""]
                play += [f"*The simulator's full rotation for this build, with every condition: [research rotation page]"
                         f"({paths.rel(src, paths.rotation_page(cls, 'raid'))}).*", ""]
        # the build with the most DPS alone (training dummy), when it is not the pick: for players who play without a raid's buffs
        solo = None   # the training dummy build: off the player pages since 2026-10-04 (the user's decision: raid and leveling only)
        if solo and ranked and solo["id"] != ranked[0]["id"] and (R.get(ranked[0]["id"]) or {}).get("dps"):
            gap = R[solo["id"]]["dps"] / R[ranked[0]["id"]]["dps"] - 1
            if gap > 0.005:
                numbers += [f"**Alone instead of in a raid?** {link(cls, solo, src)} ({rs.split_of(cls, rs.flat(solo))}) does {R[solo['id']]['dps']:.0f} DPS on "
                            f"the training dummy with only your own buffs ({gap:+.0%} over this build there) — {tree_link(cls, solo)}.", ""]
    else:
        play += ["## How to play", "", "PvP has no fixed rotation: it depends on who you fight. No simulator plays PvP, so this build rests on the talents' "
                 "descriptions and the community's PvP builds.", "", "**Why these talents:** " + rs.short(top.get("summary"), 400), ""]
        dv = (DERIVED["pvp"].get(cls) or {}).get(spec)
        if dv and top.get("derived"):
            sk = [f"**{x['talent']}** ({x['pick']:.0f}% of {spec} builds take it)" for x in dv["skipped_consensus"]]
            ra = [f"**{x['talent']}** (only {x['pick']:.0f}% take it)" for x in dv["rare"]]
            if sk or ra:
                play += ["**Where this build and the community disagree** (talentsforever.com pick rates of builds leading in "
                         f"{spec}, {dv['builds_behind_picks']} builds, all content):", ""]
                play += ([f"- Most take {', '.join(sk)}: the stats model rates it below this build's weakest point for PvP."] if sk else [])
                play += ([f"- This build takes {', '.join(ra)}: the stats model rates it for PvP (control, survival or burst)."] if ra else [])
                play += [""]
            else:
                play += [f"The community agrees: every talent most {spec} builds take is in this build.", ""]
    gl = []   # the hand-written rotation guide (guides.py, 2026-10-09 user request), under How to play
    if mode == "raid":
        if top.get("role") == "healer":
            gl = guides.render(cls, spec, mode, "healer-policy", guides.healer_fingerprint(cls), title="How to heal")
        else:
            ent = (R.get(top["id"]) or {}).get("entry")
            gl = guides.render(cls, spec, mode, ent, guides.raid_fingerprint(cls, ent) if ent else None)
    elif mode == "leveling":
        mdl = LEVEL_MODEL.get((cls, top["id"])) or (GEN.get(cls, {}).get(top["id"], {}) or {}).get("model") or rs.leveling_pick(cls)[1]
        gl = guides.render(cls, spec, mode, f"leveling:{mdl}", guides.leveling_fingerprint(cls, mdl))
    if timing_src and (not gl or any("Guide being rewritten" in x for x in gl)):
        play += timing_lines(cls, *timing_src)   # the named conditions, where no guide text below explains them
    o += play + gl + talents + numbers
    if not (mode == "leveling" and top.get("raid_path")):   # a healer's or tank's leveling build is its raid build: the raid page explains it
        o[link_at:link_at] = idle_note(cls, top, "\n".join(o), entry=(R.get(top["id"]) or {}).get("entry") if mode == "raid" else None, spec=spec)
    if mode == "raid" and not (R.get(top["id"]) or {}).get("tank"):
        # a damage spec that also holds the class's tank builds (the druid's bear in Feral Combat, 2026-10-15): the best tank build with
        # its numbers and gear, as on the Protection pages
        tb = [b for b in builds if (R.get(b["id"]) or {}).get("tank")]
        if tb:
            # (2026-12-01, the audit session's read, finding 5) the pick table's tank pick and the page-texts tank line, as the
            # Protection pages: the old line took the largest tank value of the race record, not the page record's
            want = ((json.loads(PICK_TABLE.read_text(encoding="utf-8")).get("table") or {}).get(f"{cls}|{spec} (tank)") or {}).get("pick")                 if PICK_TABLE.exists() else {}
            bt = next((b for b in tb if b["id"] == (want or {}).get("build")), None) or max(tb, key=lambda b: R[b["id"]].get("value") or 0)
            rt = R[bt["id"]]
            tl = page_texts(cls, spec, tank=True).get("tank")
            if not tl:
                raise SystemExit(f"render: {cls} {spec}: a tank section with no page-texts tank line (deep-runs/stage_e_texts_v2_1201.py)")
            o += ["## Tanking", "", f"**{link(cls, bt, src)}** ({rs.split_of(cls, rs.flat(bt))}) — {tree_link(cls, bt)}", "", tl, ""]
            o += pick_checked_lines(cls, bt, rt.get("entry"))   # (2026-11-22, the audit session: the bear's pick says how it was checked)
            o += support_gear(cls, spec, "tank")
    alts = [b for b in ranked[1:] if not b["id"].endswith("-parse")]
    # one entry per talent set (2026-10-09: an optimizer that reproduced a hand draft, or its raid and solo exports, listed twice)
    same = {json.dumps(sorted(rs.flat(top).items()))}
    uniq = []
    shown_setups = variant_ids(cls, top, builds, nums) if mode == "raid" else set()
    # 2026-11-08 full page read R22: a build with the talents of one under "Other setups" was listed again as another build
    same |= {json.dumps(sorted(rs.flat(b).items())) for b in builds if b["id"] in shown_setups}
    for b in alts:
        if b["id"] in shown_setups:   # already under "Other setups of this spec" (2026-10-15 page audit B9)
            continue
        k = json.dumps(sorted(rs.flat(b).items()))
        if k not in same:
            same.add(k)
            uniq.append(b)
    alts = uniq
    if alts:
        o += ["## Other builds of this spec", ""]
        for b in alts:
            extra = ""
            if mode == "raid" and (R.get(b["id"]) or {}).get("group") and not (R.get(b["id"]) or {}).get("tank"):
                extra = f", {R[b['id']]['group']:.0f} DPS in a full raid"   # no dummy number on the pages (user decision, 2026-10-04)
                sc = raid_sig_check(cls, spec, b, R[b["id"]].get("entry"))
                if sc and not sc.get("ok"):   # the signature-spell rule (2026-10-22)
                    extra += f"; fails the signature-spell check: {sc['why']}"
                elif sc and sc.get("stale"):
                    extra += "; signature check pending (raced before the entry's current rotation or gear)"
            if mode == "leveling" and weighted(L.get(b["id"]) or {}):
                extra = f", {weighted(L[b['id']]):.0f} s per kill, level-weighted"   # no nested parentheses (2026-10-15 page audit B17)
            if not extra and not (R.get(b["id"]) or {}).get("tank") and b.get("role") not in ("healer", "tank"):
                extra = ", not raced on this simulator version" if mode == "raid" else ", not measured in the fight lab"   # (2026-12-09, G37)
            o.append(f"- {link(cls, b, src)} ({rs.split_of(cls, rs.flat(b))}{extra}) — {tree_link(cls, b)}")
        o.append("")
    # builds with 30+ points in this tree that play as a hybrid (their `spec` field: a build played around another tree's spells is a
    # hybrid although one tree has 30 points; 2026-11-20, the audit session: the affliction-raid entry's builds play upstream's SM/Ruin
    # rotation, Shadow Bolt half their damage): listed here only as pointers to the hybrid's page
    if not spec.startswith("Hybrid "):
        mv = [b2 for b2 in page_list(rr.builds(cls)) if str(b2.get("spec") or "").startswith("Hybrid ") and SM.mode_of(b2) == mode
              and spec in b2["spec"][len("Hybrid "):].split("/") and SM.tree_points(cls, b2).get(spec, 0) >= SM.SPEC_POINTS]
        if mv:
            o += ["## Builds that play as a hybrid", ""]
            # (2026-12-09, the second read, item 53) a name that already ends in its split does not print it twice
            o += [f"- {bname(cls, b2)}" + ("" if bname(cls, b2).endswith(f"({rs.split_of(cls, rs.flat(b2))})") else
                                            f" ({rs.split_of(cls, rs.flat(b2))})") + f": {SM.SPEC_POINTS}+ points in {spec}, but it plays as the "
                  f"[{SM.spec_name(cls, b2['spec'])}]({SM.spec_slug(cls, b2['spec'])}.md); it is ranked there" for b2 in mv]
            o.append("")
    return o


def build_suffix(cls, spec, b, mode):
    """The build's name after its spec's link in a ranking, without repeating the spec (2026-10-15 page audit B17: "Frost — Frost —
    Leveling", "Feral Combat — Feral Combat (optimized)"): " — Arcane Blast", " (optimized)", "" for "<spec> — Leveling"."""
    n, sn = bname(cls, b), SM.spec_name(cls, spec)
    if n == sn:
        return ""
    if n.startswith(sn + " — "):
        rest = n[len(sn) + 3:]
        return "" if rest.lower() in (mode, SM.MODE_TITLE[mode].split(" (")[0].lower()) else f" — {rest}"
    if n.startswith(sn + " ("):
        return n[len(sn):]
    return f" — {n}"


def gap_text(x):
    """A gap behind the best: one decimal under 1% (a 0.3% gap had printed as "-0%")."""
    # rounded before the test (2026-10-15 page audit B9: 0.997% printed "+1.0%" next to "+1%")
    return f"{x:+.1%}" if round(abs(x) * 100, 1) < 1 else f"{x:+.0%}"


def support_picks(cls, g, specs, nums):
    """(tanks [(spec, build)], healers [(-capacity, spec, build)] best first) of a class's raid pages: each spec's raid pick when it is a
    tank or healer build, and a damage spec's tank build (the druid's bear in Feral Combat)."""
    R, L, H = nums
    tanks, heals = [], []
    for spec in specs:
        ranked = rank_builds(cls, "raid", g[spec]["raid"], nums)
        if not ranked:
            continue
        b = ranked[0]
        if b.get("role") == "healer":
            heals.append((-(H.get(b["id"], {}).get("capacity") or 0), spec, b))
        elif (R.get(b["id"]) or {}).get("tank"):
            tanks.append((spec, b))
    for spec in specs:   # a spec whose pick is a damage build can hold the class's tank build too (the druid's bear in Feral Combat)
        if any(s2 == spec for s2, _ in tanks):
            continue
        tb = [b for b in (g.get(spec) or {}).get("raid", []) if (R.get(b["id"]) or {}).get("tank")]
        if tb:
            tanks.append((spec, max(tb, key=lambda b: R[b["id"]].get("value") or 0)))
    heals.sort(key=lambda x: x[0])
    return tanks, heals


def ranking(cls, g, specs, mode, nums, prefix=""):
    """One mode's specs, best first, as markdown lines. Leveling: level-weighted seconds per kill (fight lab, the same simulator for every
    spec, so specs compare). Raid: damage specs by training-dummy DPS, then tanks and healers (other jobs, their own measures). PvP: no
    simulator plays PvP, so it is a list, not a ranking."""
    R, L, H = nums
    rows = []
    for spec in specs:
        if mode == "leveling" and (cls, spec) in SM.LEVEL_AS_CHOICE:
            continue   # levels as another spec by the user's choice (2026-11-21): out of the leveling ranking, named below it
        ranked = rank_builds(cls, mode, g[spec][mode], nums)
        if ranked:
            rows.append((spec, ranked[0]))
    page = lambda spec: f"{prefix}{SM.spec_slug(cls, spec)}.md"   # noqa: E731
    held = leveling_hold(cls) if mode == "leveling" else {}   # held picks are marked (2026-11-22, the audit session)
    name = lambda spec, b: (f"[{SM.spec_name(cls, spec)}]({page(spec)}){build_suffix(cls, spec, b, mode)}" + mark(b)   # noqa: E731
                            + (" (being checked)" if spec in held else ""))
    o = []
    if mode == "leveling":
        scored = sorted(((weighted(L.get(b["id"]) or {}), spec, b) for spec, b in rows if weighted(L.get(b["id"]) or {})), key=lambda x: x[0])
        if not scored:
            return ["No leveling numbers yet.", ""]
        best = scored[0][0]
        fg = {b["id"]: forever_gear(cls, b["id"]) for _, _, b in scored}
        if any(fg.values()):
            o += ["Ranked by time per kill in the fight lab (levels 20-60, higher levels count more; lower is faster):", "",
                  "| # | Spec and build | Seconds per kill | Behind the fastest | In good Forever gear |", "|---|---|---|---|---|"]
            o += [f"| {i} | {name(spec, b)} | {w:.0f} | {'fastest' if i == 1 else gap_text(w / best - 1)} | "
                  + (f"{w * fg[b['id']]['ratio']:.0f}" if fg[b["id"]] else "-") + " |" for i, (w, spec, b) in enumerate(scored, 1)]
            o += ["", FOREVER_GEAR_NOTE]
        else:
            o += ["Ranked by time per kill in the fight lab (levels 20-60, higher levels count more; lower is faster):", "",
                  "| # | Spec and build | Seconds per kill | Behind the fastest |", "|---|---|---|---|"]
            o += [f"| {i} | {name(spec, b)} | {w:.0f} | {'fastest' if i == 1 else gap_text(w / best - 1)} |" for i, (w, spec, b) in enumerate(scored, 1)]
        lv = [spec for spec in specs if not g[spec][mode] and SM.LEVEL_AS.get((cls, spec))]
        if lv:
            o += ["", "Healing and tanking specs level as a damage spec and switch at 60: "
                  + ", ".join(f"{spec} levels as {SM.LEVEL_AS[(cls, spec)]}" for spec in lv) + "."]
        ch = [spec for spec in specs if (cls, spec) in SM.LEVEL_AS_CHOICE]
        if ch:
            o += ["", " ".join(f"[{SM.spec_name(cls, spec)}]({page(spec)}) levels as {SM.LEVEL_AS_CHOICE[(cls, spec)]} and switches at 60: "
                               f"playing {SM.CHOICE_SPELL.get((cls, spec), 'its own spells')} while leveling is slower (its page says by how much)."
                               for spec in ch)]
        o.append("")
    elif mode == "raid":
        dps = []
        for spec, b in rows:
            if b.get("role") != "healer" and not (R.get(b["id"]) or {}).get("tank") and (R.get(b["id"]) or {}).get("group"):
                dps.append((-R[b["id"]]["group"], spec, b))
        tanks, heals = support_picks(cls, g, specs, nums)
        if dps:
            dps.sort(key=lambda x: x[0])
            best = -dps[0][0]
            o += ["**Damage**, ranked by DPS in a full raid over a 3-minute fight (every raid buff and debuff: the group setting).", "",
                  "| # | Spec and build | Full raid DPS | Behind the best |", "|---|---|---|---|"]
            for i, (d, spec, b) in enumerate(dps, 1):
                o.append(f"| {i} | {name(spec, b)} | {-d:.0f} | {'best' if i == 1 else gap_text(-d / best - 1)} |")
            o.append("")
            cn = (page_texts(cls).get("class_notes") or {}).get(cls)   # (2026-12-09, the Delegator's R35) a bias the whole class's numbers carry
            if cn:
                o += [f"> **Note:** {cn}", ""]
        if tanks:
            o += ["**Tanking**: " + ", ".join(name(spec, b) for spec, b in tanks) + ".", ""]
        if heals:
            o += ["**Healing**" + (" (ranked by the healer lab's capacity: the multiple of the lab's standard raid damage the healer keeps "
                                   "up with)" if len(heals) > 1 else "") + ": "
                  + ", ".join(name(spec, b) + (f" (capacity {-c:.2f})" if len(heals) > 1 and c else "") for c, spec, b in heals) + ".", ""]
    else:
        o += ["Not ranked: no simulator plays PvP, so there is nothing fair to rank on. The builds below rest on the talents' descriptions "
              "and the community's PvP builds.", ""]
        o += [f"- {name(spec, b)}: {rs.split_of(cls, rs.flat(b))}" for spec, b in rows]
        o.append("")
    return o


def cell(cls, spec, mode, builds, nums, src, rec=False):
    R, L, H = nums
    ranked = rank_builds(cls, mode, builds, nums)
    page = f"{mode}/{SM.spec_slug(cls, spec)}.md"
    if mode == "leveling" and (cls, spec) in SM.LEVEL_AS_CHOICE:   # levels as another spec by the user's choice (2026-11-21)
        return f"[level as {SM.LEVEL_AS_CHOICE[(cls, spec)]}]({page})"
    if not ranked:
        other = SM.LEVEL_AS.get((cls, spec)) if mode == "leveling" else None
        return f"[level as {other}]({page})" if other else "-"
    top = ranked[0]
    note = ""
    if mode == "raid":
        if top.get("role") == "healer":
            note = "healer"
        else:
            r = R.get(top["id"]) or {}
            note = "tank" if r.get("tank") else (f"{r['group']:.0f} DPS (raid)" if r.get("group") else "")
    elif mode == "leveling":
        w = weighted(L.get(top["id"]) or {})
        note = f"{w:.0f} s/kill" if w else ""
    gen = mark(top)
    return (f"**{BADGE}**<br>" if rec else "") + f"[{bname(cls, top)}]({page}){gen}" + (f"<br>{note}" if note else "")


def own_rotation_only(cls, g, nums):
    """Leveling builds whose numbers come from another spec's rotation leave their spec's page (user decision 2026-10-08: "I don't want
    classes specs taking other specs rotations or builds or anything just because it's faster"): kept only with a rotation built for the
    spec's tree (a hybrid: either tree; since 2026-10-22 a hybrid only with its spec_modes.HYBRID_LEVELING_ROTATION, the rotation that
    plays its signature spells: the Frostfire build had been shown with the Fire rotation's Fireball). fightlab/own_rotation_race.py gives
    such builds their own rotation's numbers first."""
    for spec, modes in g.items():
        keep = []
        for b in modes.get("leveling") or []:
            rot = LEVEL_MODEL.get((cls, b["id"]))
            if not weighted(nums[1].get(b["id"]) or {}) or rot is None or SM.leveling_rotation_ok(cls, spec, rot):
                keep.append(b)
        modes["leveling"] = keep
    return g


# Raid searches still running when pages are pushed (2026-11-20, the audit's two-stage push): {class: {spec: note}} in
# raid-pending.json, hand-kept for the push and emptied when the searches end. A spec listed there gets a one-line notice on its raid
# page and in its class's raid index; the note says what is still running (and, for an entry not raced on its committed state, that its
# number is from before the audit).
PENDING_FILE = ROOT / "_reference" / "data" / "raid-pending.json"


def raid_pending(cls):
    try:
        return (json.load(open(PENDING_FILE, encoding="utf-8")).get(cls) or {}) if PENDING_FILE.exists() else {}
    except (OSError, ValueError):
        return {}


_PLAY = {}


def play_checking(cls):
    """{build: [failures]} of the class's builds a page may show whose current play check failed (raidsim/play-check.json through
    run.play_check_fails: a record of the entry as it is now). Their raid page says "being checked" (2026-11-20, the user's decision
    on the audit session's recommendations: no build a page shows may fail the play check)."""
    if cls not in _PLAY:
        try:
            import argparse
            import importlib.util
            if str(HERE / "raidsim") not in sys.path:
                sys.path.insert(0, str(HERE / "raidsim"))
            # by its path under its own name (2026-11-20): the leveling pages import the fight lab's run.py first, so `import run` here
            # returned that module, play_check_fails failed, and the except below dropped every notice (the held tanks showed none)
            RUN = sys.modules.get("raidsim_run")
            if RUN is None:
                spec = importlib.util.spec_from_file_location("raidsim_run", HERE / "raidsim" / "run.py")
                RUN = importlib.util.module_from_spec(spec)
                sys.modules["raidsim_run"] = RUN
                spec.loader.exec_module(RUN)
            RUN.set_game("forever")
            repo = RUN.repo_path(argparse.Namespace(repo=None))
            out = {}
            for fails in RUN.play_check_fails(cls, repo).values():
                for b, f in fails.items():
                    out.setdefault(b, []).extend(f)
            _PLAY[cls] = out
        except Exception as e:   # noqa: BLE001  (no simulator checkout here: no notice, the push gate still holds)
            print(f"WARNING: play_checking({cls}): {type(e).__name__}: {e}", file=sys.stderr)
            _PLAY[cls] = {}
    return _PLAY[cls]


def leveling_hold(cls):
    """{spec: why} of the class's leveling picks held by hand (fightlab/play-check-hold.json, 2026-11-22, the audit session's ruling on
    the leveling play check: a lead the forced runs found, or a pick slower on a talent's arrival, is fixed before the page is cleared)."""
    p = HERE / "fightlab" / "play-check-hold.json"
    try:
        return {k: v for k, v in (json.load(open(p, encoding="utf-8")).get(cls) or {}).items()} if p.exists() else {}
    except (OSError, ValueError):
        return {}


def page_list(B):
    """The builds a player page may show: all but those marked `player_page: false` (2026-11-20, the play check's rule for alternatives,
    the audit session's ruling: a build that fails the check and trails its page's pick by far, or keeps a dead point with no legal home,
    leaves the player pages and stays in research; its `player_page_why` says why)."""
    return [b for b in B.values() if b.get("player_page", True) is not False]


PICK_TABLE = pathlib.Path(os.environ.get("WOW_FOREVER_PICK_TABLE") or (HERE / "deep-runs" / "m1125" / "pick-table-1201.json"))


def raid_self_check(cls, g, nums):
    """(2026-12-01, the audit session's ruling with search-improvements 3y) before a class's pages are written: every raid page spec with a
    damage or tank pick has a full-raid number for the build it shows, and that build is the pick table's (deep-runs/m1125/pick-table-1201.json,
    (d2) f; WOW_FOREVER_PICK_TABLE elsewhere); a mismatch stops the render."""
    table = (json.loads(PICK_TABLE.read_text(encoding="utf-8")).get("table") or {}) if PICK_TABLE.exists() else None
    bad = []
    for spec in sorted(g):
        bs = (g.get(spec) or {}).get("raid") or []
        if not bs:
            continue
        top = rank_builds(cls, "raid", bs, nums)
        if not top or top[0].get("role") == "healer":
            continue
        if not (nums[0].get(top[0]["id"]) or {}).get("group"):
            bad.append(f"{spec}: shows {top[0]['id']} with no full-raid number")
            continue
        want = ((table or {}).get(f"{cls}|{spec}") or {}).get("pick") or {}
        if table is not None and want.get("build") and want["build"] != top[0]["id"]:
            bad.append(f"{spec}: shows {top[0]['id']}, the pick table names {want['build']} (the table's pick is not in this page's list)")
        # (2026-12-01, the audit session's read, finding 1) one number for one thing: the page's True Pre-BiS figure in "This build in each
        # list's set" and the README's gear table (raidsim/page-tiers.json) is the page's own number
        pt = gear_tables.page_tiers(cls, spec)
        if pt and top[0].get("role") != "tank":
            if (want.get("build") or top[0]["id"]) != top[0]["id"] or round((pt.get("prebis") or {}).get("dps") or 0) != round(nums[0][top[0]["id"]]["group"]):
                bad.append(f"{spec}: page-tiers.json's True Pre-BiS {(pt.get('prebis') or {}).get('dps')} is not the page number "
                           f"{nums[0][top[0]['id']]['group']} (run raidsim/page_tiers.py again)")
        own = rank_builds(cls, "raid", bs, nums, use_table=False)
        if own and own[0]["id"] != top[0]["id"]:
            print(f"NOTE: {cls} {spec}: the pick table's {top[0]['id']} leads; this function's own order would have led with {own[0]['id']}",
                  flush=True)
    # (2026-12-01, the audit session's ruling) a build numbered in an entry's page record that render's rows lack (the rows come from the race
    # record, filtered by the page record) would vanish from its page: every one must be there (search-improvements 3z)
    for _spec, entry in rr.raid_specs(cls):
        pf = paths.raidsim_dir(cls) / f"{entry}-page.json"
        if not pf.exists():
            continue
        d = rr.spec_data(cls, entry, "raid")
        have = {r["label"] for r in (d or {}).get("rows") or []}
        for x in json.loads(pf.read_text(encoding="utf-8")).get("results") or []:
            num = (x.get("value") if "value" in x else x.get("dps")) or {}
            if num.get("page") is not None and x["label"] not in have:
                bad.append(f"{entry}: {x['label']} is numbered in the page record ({num['page']}) but has no row in render (no race row: race the entry)")
    if table is None:
        print(f"WARNING: {cls}: no pick table at {PICK_TABLE}: the raid picks are checked for numbers only", flush=True)
    if bad:
        raise SystemExit(f"render: {cls}: the raid self-check failed: " + "; ".join(bad))


def class_pages(cls):
    B = rr.builds(cls)
    g = SM.grid(cls, page_list(B))
    nums = (raid_numbers(cls), leveling_numbers(cls), healer_numbers(cls))
    g = own_rotation_only(cls, g, nums)
    raid_self_check(cls, g, nums)
    # a hybrid gets pages only with a build in a mode the pages show (2026-10-09: the paladin's Shockadin had pages from its PvP build alone)
    specs = SM.trees(cls) + sorted(s for s in g if s.startswith("Hybrid") and any(g[s].get(m) for m in PAGE_MODES))
    rec = {m: recommended(cls, g, specs, m, nums) for m in SM.MODES}
    readme = ROOT / cls / "README.md"
    import shutil
    # player pages of a mode no longer shown; pvp/ is the duel lab's since 2026-11-18 (render_pvp_pages.py, written below)
    for gone in set(SM.MODES) - set(PAGE_MODES) - {"pvp"}:
        shutil.rmtree(ROOT / cls / gone, ignore_errors=True)
    for mode in PAGE_MODES:
        d = ROOT / cls / mode
        d.mkdir(parents=True, exist_ok=True)
        for old in d.glob("*.md"):
            if old.name != LG.KEYBINDS:   # 2026-11-07: the hand-written keybinds page lives here, next to the by-level guide
                old.unlink()   # generated folder: pages of specs that no longer have builds go away
        for spec in specs:
            if spec.startswith("Hybrid") and not g[spec][mode]:
                continue   # 2026-10-15 page audit D7: a hybrid's page in a mode it has no build for was a stub no page linked to
            src = d / f"{SM.spec_slug(cls, spec)}.md"
            o = [f"# {spec_title(cls, spec)} — {SM.MODE_TITLE[mode]}", "",
                 f"[{cls.capitalize()}](../README.md) > [{SM.MODE_TITLE[mode]}](README.md) > {SM.spec_name(cls, spec)}", ""]
            if mode == "raid" and page_texts(cls, spec).get("banner"):   # (2026-12-01, stage (e)) Balance's rework
                o += [f"> **{page_texts(cls, spec)['banner']}**", ""]
            if mode == "leveling" and page_texts(cls, spec).get("leveling_banner"):   # (2026-12-10, R4: the pets' auto attack cut)
                o += [f"> {page_texts(cls, spec)['leveling_banner']}", ""]
            if mode == "raid" and spec in raid_pending(cls):
                o += [f"> **Raid search still running:** {raid_pending(cls)[spec]} The build and numbers on this page will change when it "
                      "ends.", ""]
            if mode == "leveling" and spec in leveling_hold(cls):   # held by hand (fightlab/play-check-hold.json, 2026-11-22)
                why = leveling_hold(cls)[spec]
                o += [f"> **Being checked:** {why[0].upper() + why[1:]}. The build and numbers on this page may change when it is done.", ""]
            checking = [b for b in g[spec][mode] if b["id"] in play_checking(cls)] if mode == "raid" else []
            if checking:
                raw = play_checking(cls)[checking[0]["id"]][0]
                first = raw.split(": ", 1)[-1]
                if raw.startswith("held: "):   # held by hand (raidsim/play-check-hold.json): a re-run on its way, not a failure found
                    o += [f"> **Being checked:** {first[0].upper() + first[1:]}. The builds and numbers on this page may change when it is done.", ""]
                else:
                    o += [f"> **Being checked:** the play check (what each build presses, and what does nothing) found a problem in "
                          f"{', '.join(rs.display_name(cls, b) for b in checking)} ({first}). The builds and numbers on this page may change "
                          "when it is fixed.", ""]
            if (cls, spec) in SM.HYBRID_NAMES:
                o += [f"*{SM.hybrid_line(cls, spec, mode)}* (a hybrid: {spec.split(' ', 1)[1]}).", ""]   # a line per mode (2026-10-15, audit C5)
            if spec in rec[mode]:
                o += [f"**{BADGE}** for {SM.MODE_TITLE[mode].split(' (')[0].lower()} (the best {cls} spec here, or within {TIE:.0%} of it).", ""]
            if mode == "leveling" and LG.link_line(cls, spec):   # 2026-11-06: the spec has a level-by-level guide (level_guides.py)
                o += [LG.link_line(cls, spec), ""]
            o += mode_section(cls, spec, mode, g[spec][mode], nums, src)
            o += ["---", foot(raid_sims(nums[0], {b["id"] for b in g[spec][mode]}) if mode == "raid" else None, cls=cls, mode=mode), ""]
            text = "\n".join(o) + "\n"
            if mode == "raid":   # (2026-12-11) the consumables section: raidsim/consumables_section.py
                sys.path.insert(0, str(HERE / "raidsim"))
                import consumables_section as CS
                text = CS.apply(text, src.relative_to(ROOT).as_posix())
                import page_layout as PL   # (2026-12-12) the layout pass after it: _reference/data/page_layout.py
                text = PL.apply(text)
            src.write_text(text, encoding="utf-8")
        idx = [f"# {cls.capitalize()} — {SM.MODE_TITLE[mode]}", "", f"[{cls.capitalize()}](../README.md) > {SM.MODE_TITLE[mode]}", ""]
        if mode == "raid" and raid_pending(cls):
            idx += ["> **Raid searches still running** for " + ", ".join(f"[{SM.spec_name(cls, sp)}]({SM.spec_slug(cls, sp)}.md)"
                                                                     for sp in raid_pending(cls)) + ": their numbers below will change.", ""]
        idx += ranking(cls, g, specs, mode, nums)
        if mode == "leveling" and LG.load(cls):   # 2026-11-06 (user request): the rotation from level 1 as each spell arrives
            idx += ["**Level by level:** " + ", ".join(f"[{SM.spec_name(cls, g_['spec'])}]({LG.page_name(cls, g_['spec'])})" for g_ in LG.own_guides(LG.load(cls)))
                    + " (what to press from level 1 as each spell and talent arrives).", ""]
        if mode == "leveling" and LG.keybinds_line(cls):   # 2026-11-07 (user: the folder should show it)
            idx += [LG.keybinds_line(cls), ""]
        if LG.macros_line(cls):   # 2026-11-07 (user: macros for each spec, what they replace, what fills the freed keys)
            idx += [LG.macros_line(cls), ""]
        if mode == "raid":
            # only specs with a raid page (2026-10-25: Beast-Survival kept its tier row from the ML record after its raid build left)
            # 2026-11-08 full page read R12: a spec without a raid page (rogue Assassination) kept its row: every spec needs its raid page
            idx += tier_table(cls, [s for s in specs if g[s]["raid"]], d / "README.md")
        idx += [f"{DER_MARK} = a derived build (searched in a simulator). "
                f"{GEN_MARK} = a generated build (no hand-made build for that spec and mode yet). Differences under 2-3% are within the "
                "simulations' noise and assumptions: treat them as a tie.", "", "---", foot(raid_sims(nums[0]) if mode == "raid" else None,
                                                                                       cls=cls, mode=mode), ""]
        (d / "README.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
        if mode == "leveling":   # the by-level guides live in this generated folder, emptied above: written again at every regen
            LG.write(cls, d)
    # 2026-11-18 (user, 2026-11-17: "Go with all your recommendations": PvP player pages after the duel lab's round 2)
    PP.write(cls)
    # the class README: two generated sections on top, the hand-written overview and the research index below
    o = ["## Pick your spec", "",
         "Pick what you want to do (the columns) and the spec you want to play (the rows). Every link opens a page with the talents "
         "(and a link that shows them in a talent calculator), the talent order while leveling, what to press, and the numbers behind the choice.", "",
         "| Spec | Leveling (solo) | Raid (group: full raid DPS) | PvP (duels) |", "|---|---|---|---|"]
    for spec in SM.trees(cls):   # the three specs: every cell filled (spec_builds.py)
        o.append(f"| **{SM.spec_name(cls, spec)}** | " + " | ".join(cell(cls, spec, m, g[spec][m], nums, readme, rec=spec in rec[m]) for m in PAGE_MODES)
                 + f" | {PP.cell(cls, spec)} |")
    o += ["", f"**{BADGE}**: the best spec for that column, or within {TIE:.0%} of it (a tie in the simulations). "
          f"{DER_MARK}: a derived build (searched in a simulator). "
          f"{GEN_MARK}: a generated build, a starting point until someone drafts that spec by hand. "
          "**PvP:** the share of duels the build wins in this project's duel lab against one PvP build of every class; no spec is "
          "marked recommended there (the lab's AI against itself in an open field is a model of PvP, not PvP).", ""]
    hyb = [spec for spec in specs if spec.startswith("Hybrid")]
    if hyb:
        # hybrids exist for one purpose each (a raid build, a leveling build...): listed apart with only the modes they are built for,
        # so the grid above never shows empty cells (2026-09-30, user report)
        o += ["### Hybrid builds", "", "Builds that spend their points across two trees, each made for a particular job. They are listed only for the "
              "modes they are built for.", "", "| Hybrid | What it is | Builds |", "|---|---|---|"]
        for h in hyb:
            # the line of each mode it is built for, once when they agree (2026-10-15, audit C5: a hybrid's line may differ by mode)
            lines = {m: SM.hybrid_line(cls, h, m) for m in PAGE_MODES if g[h][m]} if (cls, h) in SM.HYBRID_NAMES else {}
            what = (next(iter(lines.values())) if len(set(lines.values())) == 1
                    else "<br>".join(f"{SM.MODE_TITLE[m].split(' (')[0]}: {x}" for m, x in lines.items()) if lines
                    else f"points split between {h.split(' ', 1)[1]}")
            cells = [f"{SM.MODE_TITLE[m].split(' (')[0]}: " + cell(cls, h, m, g[h][m], nums, readme, rec=h in rec[m]).replace("<br>", " · ")
                     for m in PAGE_MODES if g[h][m]]
            o.append(f"| **{SM.spec_name(cls, h)}** | {what} | " + "<br>".join(cells) + " |")
        o.append("")
    o += [f"*Generated by `_reference/data/render_modes.py` on {TODAY}. Do not hand-edit this section.*"]
    readme_sections.splice_ordered(readme, "class", "## Pick your spec", "\n".join(o))
    o = ["## Which spec is best?", ""]
    for m in PAGE_MODES:
        o += [f"### {SM.MODE_TITLE[m]}", ""] + ranking(cls, g, specs, m, nums, prefix=f"{m}/")
    pv = PP.ranking(cls, prefix="pvp/")
    if pv:
        o += [f"### {PP.TITLE}", ""] + pv
    o += ["Differences under 2-3% are within the simulations' noise and assumptions: treat them as a tie. Everything is a simulation of the "
          "beta, not a measurement in the game. Leveling: " + RR.note(), ""]
    if CG.footer_line():   # 2026-11-21 (the audit session): the live client is newer than the data
        o += [f"> **{CG.footer_line()}**" + "".join(f" {k}" for m in PAGE_MODES for k in CG.known(cls, m)), ""]
    o += [f"*Generated by `_reference/data/render_modes.py` on {TODAY}. Do not hand-edit this section.*"]
    readme_sections.splice_ordered(readme, "class", "## Which spec is best?", "\n".join(o))
    old = ROOT / cls / "START-HERE.md"
    if old.exists():
        old.unlink()   # the class README took its place (2026-09-29)
    R, L, H = nums
    best = lambda m, key: sorted(((key(rank_builds(cls, m, g[sp][m], nums)[0]), sp) for sp in rec[m]), key=lambda x: x[0])   # noqa: E731
    lvl = best("leveling", lambda b: weighted(L.get(b["id"]) or {}))
    raid = best("raid", lambda b: -((R.get(b["id"]) or {}).get("group") or 0))
    roles = ["damage"] + (["tank"] if cls in SM.TANK_TREE else []) + (["healer"] if cls in SM.HEAL_TREES else [])
    solo = lambda sp: (R.get(rank_builds(cls, "raid", g[sp]["raid"], nums)[0]["id"]) or {}).get("dps")   # noqa: E731
    tanks, heals = support_picks(cls, g, specs, nums)
    # the tank and healer picks for the index (2026-10-15 page audit B18): (spec, the build's name when it is not the spec page's pick)
    tank_rows = [(sp, None if rank_builds(cls, "raid", g[sp]["raid"], nums)[0]["id"] == b["id"] else bname(cls, b)) for sp, b in tanks]
    return {"cls": cls, "lvl": [(sp, v) for v, sp in lvl], "raid": [(sp, -v, solo(sp)) for v, sp in raid], "roles": roles,
            "tank": tank_rows, "heal": [(sp, -c) for c, sp, _ in heals], "sims": raid_sims(R), "pvp": PP.best(cls)}


def root_page(infos):
    o = ["# WoW: Forever class guides", "",
         "The best talents and the best way to play every class in **World of Warcraft: Forever** (the Classic+ release, launching "
         "2026-11-04), worked out from the beta's talent trees and simulations: the community's combat simulator for raids and this "
         "project's own simulators for leveling and healing.", "",
         "**How to use it:** pick your class below. Its page has a grid of every spec against leveling, raid and PvP, the "
         "recommended picks marked, and a ranking of the specs for each. Every link in the grid opens a build page: the talents (with a "
         "talent calculator link), the order to take them while leveling, and what to press.", "",
         "| Class | Roles | Fastest leveling (solo) | Most raid damage (DPS in a full raid) | Raid healing | Raid tanking | PvP (the community's build; classes not read yet: most duels won) |",
         "|---|---|---|---|---|---|---|"]
    for i in infos:
        cls = i["cls"]
        lvl = ", ".join(f"[{SM.spec_name(cls, sp)}]({cls}/leveling/{SM.spec_slug(cls, sp)}.md) ({v:.0f} s/kill)" for sp, v in i["lvl"]) or "-"
        raid = ", ".join(f"[{SM.spec_name(cls, sp)}]({cls}/raid/{SM.spec_slug(cls, sp)}.md) ({v:.0f} DPS)"
                         for sp, v, pv in i["raid"]) or "-"
        # healer and tank picks, as on the class pages (2026-10-15 page audit B18): healers by the healer lab's capacity, tanks listed
        heal = ", ".join(f"[{SM.spec_name(cls, sp)}]({cls}/raid/{SM.spec_slug(cls, sp)}.md)" + (f" (capacity {c:.2f})" if len(i["heal"]) > 1 and c else "")
                         for sp, c in i["heal"]) or "-"
        tank = ", ".join(f"[{SM.spec_name(cls, sp)}]({cls}/raid/{SM.spec_slug(cls, sp)}.md)" + (f" ({n})" if n else "")
                         for sp, n in i["tank"]) or "-"
        o.append(f"| [**{cls.capitalize()}**]({cls}/README.md) | {', '.join(i['roles'])} | {lvl} | {raid} | {heal} | {tank} | {i.get('pvp') or '-'} |")
    o += ["", "Several specs in one damage or leveling cell share the recommendation: each is within 3% of the class's best spec in that "
          "column, a tie in the simulations. Leveling times compare across classes: every class runs in the same fight simulator, solo "
          "against same-level mobs. Raid numbers assume a group: every raid buff and debuff is up, which is where classes that live on raid "
          "buffs (warriors' rage, hunters' and shamans' mana) do their real damage. Healers are ranked within their class by the healer "
          "lab's capacity (this project's healing model; healers are not in the community simulator); tanks are listed, not ranked.", "",
          "## How to read the numbers", "",
          "- **Full raid DPS** (what raid pages rank and recommend on): your personal damage against a raid boss over a 3-minute fight with "
          "every raid buff and debuff up, as in a real raid group. Each spec's raid page shows where its raid gain comes from (mana, armor "
          "debuffs, physical buffs, spell buffs).",
          "- **Seconds per kill** (leveling): a whole kill cycle against same-level mobs, including eating and drinking. " + RR.note(),
          "- **Duels won** (PvP): the share of level-60 one-against-one duels a build wins in this project's duel lab against nine "
          "opponents, each class's most-tagged PvP build on talentsforever.com. The lab's AI against itself in an open field: a model of "
          "PvP, so no PvP pick is marked recommended; the cell lists the class's best spec and any within 3 points of it.",
          f"- **{BADGE}**: the best spec for that mode in its class, or within 3% of it. **{GEN_MARK}**: a generated build (a starting point).",
          "- Everything is a simulation of the beta, not a measurement in the game. Treat differences under 2-3% as a tie.", "",
          "## Everything else", "",
          "- [Raids: Hyjal Summit](_raids/hyjal-summit.md): a raid leader's call sheet for every boss, from Blizzard's hotfix notes, "
          "Wowhead's spell tooltips and the published guides, each line marked by how sure it is (hand-written, 2026-12-12).",
          "- [Tier list](tier-list.md): every spec of every class in S/A/B/C tiers for raid damage and healing (the tanks listed), from "
          "the same picks and numbers as the class pages.",
          f"- [Raid DPS rankings by gear tier](_reference/dps-rankings.md): every raid damage spec in {tier_names()} gear, in a "
          "full raid, with its best talents and gear for each.",
          "- [_reference/README.md](_reference/README.md): how the project works, its tools and its rules.",
          "- [_reference/](_reference/): cross-class reports (simulator summaries, the talentsforever.com comparison, launch checklists).",
          "- Each class's `research/` folder: every build, report and simulation behind its pages.", "",
          "---", foot([s for i in infos for s in i.get("sims", [])], leveling=True), ""]
    (ROOT / "README.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    old = ROOT / "START-HERE.md"
    if old.exists():
        old.unlink()


def main():
    classes = [c for c in sys.argv[1:] if c in SM.CLASSES] or SM.CLASSES
    infos = [class_pages(c) for c in classes]
    for i in infos:
        print(f"{i['cls']}: README.md sections and {len(SM.MODES)} mode folders written")
    if classes == SM.CLASSES:
        root_page(infos)
        print("wrote README.md")
    # (2026-12-14, the Delegator's cleanup brief, item 3) a page whose only change is its generator date (or its line endings) keeps the
    # committed file, so its date moves only with its content (page_dates.py)
    import page_dates as PD
    kept = PD.keep(folders=tuple(classes) + (("README.md",) if classes == SM.CLASSES else ()))
    print(f"page dates: {len(kept)} page(s) kept as committed (only the date changed)")


if __name__ == "__main__":
    main()
