"""The open talent searches' winners as builds (2026-10-06; HANDOFF: "write the open winners as builds ... -open-raid / -open-leveling
derived builds with replaces under the replacement bar").

    python _reference/data/open_builds.py [classes] [--write] [--no-tidy] [--partial]

Raid, from `raidsim/families/<class>.json` (family_search.py: every legal 51-point build, no tree rule, per damage rotation, in a full
raid): each done entry's winner (after the rotation re-tune when one happened) is compared with every build of ours of its spec
(spec_modes.spec_of: a tree with 30+ points, else the hybrid of its two largest trees; other specs' builds and the simulator's presets
raced in the entry do not count, since 2026-10-09): the builds of the spec raced with it in the entry's race
(30,000 fights, common random numbers) and the spec's other raid builds at their full-raid numbers on the pages
(render_modes.raid_numbers: each build's best entry). It becomes `<spec slug>-open-raid` (🔬, `derived: raid`) when GAIN_NEW (0.5%)
ahead of all of them, else the record says which build it confirms; `replaces` names the spec's best hand draft when the winner is
MIN_GAIN (0.5% since 2026-10-07, 2% before) ahead of it (the hand draft stays as the alternative; the pages enforce the bar on race numbers,
render_modes.DERIVED_BAR). One build per spec: the best winner across entries. The build joins its entry's `builds` in specs.json and
goes through filler_audit.py in the full raid (ml_builds.tidy) unless --no-tidy; re-race the entry afterwards (raidsim/run.py --spec
<entry> --write and --env environments --write) for the pages' numbers.
Leveling, from `fightlab/open/<class>.json` (fl_open_search.py): each done rotation's winner (picked by the 20-60 race among the
level-60 finalists, with the stats model's talent order) is compared with our leveling builds in that race (the trees that level with
the rotation) and the spec's other leveling builds at their numbers on the pages (render_modes.leveling_numbers), on level-weighted
seconds per kill; `<spec slug>-open-leveling` (`derived: leveling`, the record's order) under the same bars; one per spec (the fastest
across rotations). The pages take its numbers from the record (render_modes.leveling_numbers reads the rotation's `builds.written`).
Every `-open-raid` / `-open-leveling` build of a class is rewritten from its records on each run (a winner that no longer qualifies
goes); a class whose record has an entry or rotation still running is skipped unless --partial (which also removes the open builds of
the rotations still running: every `*-open-leveling` / `*-open-raid` build of the class is dropped and only the written ones re-added;
put them back from git when you use it, as on 2026-11-04 for the mage Frostfire build). Records: the `builds` key of each
entry / rotation ({written, why, spec, date}). A new hybrid family needs a player name in spec_modes.HYBRID_NAMES (the pages name
hybrids by it; the slug is the build id's prefix).
"""
import argparse
import datetime
import importlib.util
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE / "scorer"), str(HERE)]
import paths  # noqa: E402
import spec_modes as SM  # noqa: E402
import sim_info as SI  # noqa: E402  (which simulator a record ran on)
import data_build as DB  # noqa: E402  (the talent data's capture date: older one-tree records are skipped)
import spec_builds as SB  # noqa: E402
import render_start_here as RSH  # noqa: E402
from filelock import locked  # noqa: E402
from fmt_json import dumps  # noqa: E402
import builds_io as BIO  # noqa: E402  (locked writes of proposed-builds.json, 2026-10-24)

FAMILIES = HERE / "raidsim" / "families"
OPEN = HERE / "fightlab" / "open"
TODAY = datetime.date.today().isoformat()
GAIN_NEW = 0.005    # a winner becomes a build only this far ahead of every build of ours it is compared with (ml_builds.GAIN_NEW)
MIN_GAIN = 0.005    # the replacement bar (hand draft -> derived build): 0.5% since 2026-10-07 (2% before; a rule Claude set, not the user)
CORE_SHARE = 0.02   # raid: a talent worth this share of the build's full-raid DPS is core
CORE_SECONDS = 0.3  # leveling: a talent saving this many seconds per kill at 60 is core
CORE_MAX = 8
KEPT = {}           # {build id: why}: hybrids' open leveling builds kept as they are (leveling_candidates' keep rule, 2026-11-18)
KEPT_RAID = {}      # {build id: why}: hybrids' raid builds kept from the hybrid check (raid_kept, 2026-11-19)
STRICT = []         # [True] under --write: a record's kept order that no longer holds its winner stops the run (2026-11-23, the audit
                    # session: "a kept order that has silently stopped applying is how tonight's bug class starts")
HYBRID_CHECK = HERE / "hybrid-check.json"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def sim_commit():
    """The pinned simulator commit (raidsim/setup.py GAMES["forever"]["commit"]), short."""
    t = (HERE / "raidsim" / "setup.py").read_text(encoding="utf-8")
    m = re.search(r'"forever":\s*\{.*?"commit":\s*"([0-9a-f]{7})', t, re.S)
    return m.group(1) if m else "?"


def hand(b):
    return not b.get("generated") and not b["id"].startswith("opt-")


def flat_of(alloc):
    return {n: r for items in alloc.values() for n, r in items if r}


def is_open(b):
    return b["id"].endswith(("-open-raid", "-open-leveling"))


def load_record(p):
    try:
        return json.load(open(p, encoding="utf-8")) if p.exists() else None
    except ValueError:   # a record a running search is writing
        return None


def save_record(p, st):
    p.write_text(json.dumps(st, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def spec_of_alloc(cls, alloc):
    return SM.spec_of(cls, {"allocation": alloc, "role": "dps"})


def entry_hybrid(cls, entry, data):
    """The hybrid spec an entry's rotation showcases (its builds carry a `spec` override: Frostfire's frostfire-raid, Shockadin's
    shockadin-raid), or None. A winner found in such a rotation is filed under that hybrid whatever its split: a build played around
    Frostfire Bolt is Frostfire although one tree has 30 points (spec_modes, 2026-09-29)."""
    specs = json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8"))
    ids = ((specs.get(cls) or {}).get(entry) or {}).get("builds") or []
    by = {b["id"]: b for b in data["builds"]}
    found = {SM.spec_of(cls, by[i]) for i in ids if i in by and not is_open(by[i])}   # every build of ours in the entry
    one = next(iter(found)) if len(found) == 1 else None
    return one if one and one.startswith("Hybrid") else None   # frost-raid hosts Frost and Arcane-Frost builds: by split there


def raid_spec(cls, entry, alloc, data):
    """The spec a raid winner belongs to: the entry's hybrid when the rotation showcases one and the split sits in its trees, else by split."""
    spec = spec_of_alloc(cls, alloc)
    hyb = entry_hybrid(cls, entry, data)
    if hyb and (spec == hyb or spec in hyb.replace("Hybrid ", "").split("/")):
        return hyb
    if spec.startswith("Hybrid ") and (cls, spec) not in SM.HYBRID_NAMES:
        # no hybrid slot from a search winner (2026-11-20, rule 5, recommended by the audit session and accepted by the user): a split no
        # named hybrid takes is written for its biggest tree, where the pages list it as an alternative (spec_modes.grid)
        pts = {t: sum(r for _, r in items) for t, items in (alloc or {}).items()} if isinstance(alloc, dict) and alloc and \
            isinstance(next(iter(alloc.values())), list) else SM.tree_points(cls, {"allocation": alloc})
        return max(pts, key=lambda t: (pts[t], -SM.trees(cls).index(t)))
    return spec


def family_text(cls, spec):
    """'Beast-Survival (a Beast Mastery/Survival hybrid)' or the tree name."""
    name = SM.spec_name(cls, spec)
    if not spec.startswith("Hybrid"):
        return name
    pair = spec.split(' ', 1)[1]
    return f"{name} ({'an' if pair[0] in 'AEIOU' else 'a'} {pair} hybrid)"   # 2026-10-15 page audit B17: "a Affliction/Destruction"


# ------------------------------------------------------------------------------------------------ raid
_RAIDSIM = []


def raidsim_mods():
    """(raid_signature, apl_opt, run, repo) for the raid signature check, loaded once."""
    if not _RAIDSIM:
        sys.path.insert(0, str(HERE / "raidsim"))
        import raid_signature as RSG
        A = _load("aplopt_openbuilds", HERE / "raidsim" / "apl_opt.py")
        A.R.set_game("forever")
        _RAIDSIM.append((RSG, A, A.R, A.R.repo_path(argparse.Namespace(repo=None))))
    return _RAIDSIM[0]


def raid_sig(cls, entry, e, w, spec):
    """The open winner's signature-spell check in a full raid, for the spec it is filed under (user rule 2026-10-22: "make sure that the
    specs we're testing are actually using the spells for that spec ... Especially the hybrid ones"; signature_spells.json): the record's
    `sig_check` (family_search.py, since 2026-10-22) when it was made for this winner, else measured now (raid_signature.measure, 6,000
    fights) and kept in the record. None when the check is switched off (WOW_FOREVER_SIGNATURE=0)."""
    try:
        RSG, A, R, repo = raidsim_mods()
    except Exception as ex:   # noqa: BLE001 - no simulator here: the strict answer is no build
        return {"ok": False, "why": f"signature check unavailable ({type(ex).__name__}: {ex})"}
    if not RSG.enabled():
        return None
    flat = flat_of(w["allocation"])
    try:
        talents = R.talents_string(R.load_trees(repo, cls), flat)
        chk = e.get("sig_check")
        if not chk or chk.get("talents") != talents or chk.get("shares") is None:
            chk, _ = RSG.measure(cls, entry, flat, repo, R, A, iterations=6000, seed=9)
            chk = dict(chk, talents=talents)
            e["sig_check"] = chk   # saved with the record on --write
    except (Exception, SystemExit) as ex:   # noqa: BLE001 - a winner from older trees (a talent the simulator no longer has)
        return {"ok": False, "why": f"cannot be checked in the current simulator ({str(ex)[:120]})"}
    if chk.get("spec") != spec:
        chk = dict(RSG.recheck(cls, spec, chk, flat) or chk, talents=talents)
    return chk


def raid_candidates(cls, st, data, RM):
    """Per done entry: (entry, spec, dps, build or None, why). The build is made only for winners that qualify."""
    nums = RM.raid_numbers(cls)
    specs = json.load(open(HERE / "raidsim" / "specs.json", encoding="utf-8")).get(cls) or {}
    out = []
    variants = {}   # entry -> the variant's build (weapon or stance variants, 2026-10-08)
    for entry, e in st["entries"].items():
        if not e.get("done"):
            continue
        if entry not in specs or e.get("same_as"):   # a retired entry (the paladin's Seal of Fury and Shockadin showcases, 2026-10-07) or a duplicate
            print(f"  raid {entry}: {'retired' if entry not in specs else 'the same search as ' + e['same_as']}, skipped")
            continue
        w = (e.get("again") or e["first"])["winner"]
        spec = raid_spec(cls, entry, w["allocation"], data)
        race = e["race"]
        wd = race["open winner"]["dps"]
        own = SM.RAID_ENTRY_TREES.get((cls, entry))
        if own and not SM.rotation_allows(spec, own):
            # user decision 2026-10-08: "I don't want classes specs taking other specs rotations or builds or anything just because it's
            # faster": a winner of another spec found in this entry's rotation is not written for that spec
            out.append((entry, spec, wd, None, f"found in {entry}, a rotation built for {'/'.join(sorted(own))}, not {SM.spec_name(cls, spec)}'s own: "
                                               "not written (each spec plays its own rotation)"))
            continue
        chk = raid_sig(cls, entry, e, w, spec)
        if chk is not None and not chk.get("ok"):
            # user rule 2026-10-22 ("The specs should use the spells that make that spec, that spec"): a winner that does not play its spec's
            # signature spells as its main damage is no build of that spec (a hybrid winner does not count for that hybrid)
            out.append((entry, spec, wd, None, f"fails {SM.spec_name(cls, spec)}'s signature-spell check in a full raid ({chk.get('why')}; "
                                               "signature_spells.json): not written"))
            continue
        raced = {k: v["dps"] for k, v in race.items() if k != "open winner" and v.get("dps")}   # raced with it: the same fights
        byid = {b["id"]: b for b in data["builds"]}
        # the bar is the spec's own builds (until 2026-10-09 every build raced in the entry counted, other specs' and the simulator's
        # presets too: the hunter's Beast-Survival winner "confirmed" a Survival hand draft and the hybrid's raid page went empty);
        # the build's notes still list every raced build
        # 2026-10-24 audit: a build without its spec's signature talents (the Assassination builds without Mutilate) is no bar either
        try:
            RSG = raidsim_mods()[0]
            sig_ok = lambda b: RSG.talents_ok(cls, spec, b["allocation"], own)
        except Exception:   # noqa: BLE001 - no simulator here: every build counts, as before
            sig_ok = lambda b: True
        rivals = {k: v for k, v in raced.items() if k in byid and SM.spec_of(cls, byid[k]) == spec and sig_ok(byid[k])}
        same = [b for b in data["builds"] if SM.mode_of(b) == "raid" and b.get("role", "dps") == "dps" and not is_open(b)
                and SM.spec_of(cls, b) == spec and sig_ok(b)]
        pages = {b["id"]: nums[b["id"]]["group"] for b in same if b["id"] not in rivals and (nums.get(b["id"]) or {}).get("group")}
        allr = {**rivals, **pages}
        best = max(allr, key=allr.get) if allr else None
        why = None
        if best is not None and wd < allr[best] * (1 + GAIN_NEW):
            why = (f"confirms {best} ({wd / allr[best] - 1:+.2%} in a full raid, "
                   + ("raced together" if best in rivals else "against the pages' number") + ")")
        hands = {b["id"]: allr[b["id"]] for b in same if hand(b) and b["id"] in allr}
        bh = max(hands, key=hands.get) if hands else None
        replaces = bh if bh and wd >= hands[bh] * (1 + MIN_GAIN) else None
        if why and best.endswith("-open-raid"):
            # the search confirms the spec's open build (2026-10-09: the writer deleted it, and the hunter's Beast-Survival page went
            # empty): rewrite it from this record, its notes measured against our other builds
            allr2 = {k: v for k, v in allr.items() if not k.endswith("-open-raid")}
            best2 = max(allr2, key=allr2.get) if allr2 else None
            if best2 is not None and wd < allr2[best2] * (1 + GAIN_NEW):
                # it no longer clears the bar against our other builds: dropped like any winner that only confirms a build
                why = (f"confirms {best2} ({wd / allr2[best2] - 1:+.2%} in a full raid, "
                       + ("raced together" if best2 in rivals else "against the pages' number") + "); the spec's open build no longer clears the bar")
                b = None
            else:
                b = make_raid_build(cls, entry, e, st, spec, w, allr2, best2, {k: v for k, v in raced.items() if not k.endswith("-open-raid")},
                                    bh, hands.get(bh), replaces)
                why = None
        else:
            b = None if why else make_raid_build(cls, entry, e, st, spec, w, allr, best, raced, bh, hands.get(bh), replaces)
        # the entry's variant (weapon or stance): its own builds only are the bar, 0.5% (spec_modes.RAID_ENTRY_VARIANT)
        vname = SM.RAID_ENTRY_VARIANT.get((cls, entry))
        if b is not None and vname:
            # the spec's main open build must also lead the spec's builds at their page numbers (their best entry, maybe another
            # variant's gear); else it is this variant's build (2026-10-09: the rogue's swords winner, 746.6 DPS, would have been written
            # as Combat's open build next to combat-ml-raid's 770 with daggers)
            pg = {x["id"]: nums[x["id"]]["group"] for x in same if (nums.get(x["id"]) or {}).get("group")}
            top = max(pg, key=pg.get) if pg else None
            if top and wd < pg[top] * (1 + GAIN_NEW):
                b, why = None, f"behind {top} on the pages ({wd / pg[top] - 1:+.2%} against its best entry's full-raid number)"
        own_rivals = {k: v for k, v in rivals.items() if not k.startswith("sim preset")}
        if vname and own_rivals:
            vbest = max(own_rivals, key=own_rivals.get)
            if wd >= own_rivals[vbest] * (1 + GAIN_NEW):
                vb = make_raid_build(cls, entry, e, st, spec, w, own_rivals, vbest, own_rivals, None, None, None)
                vb["id"] = f"{SM.spec_slug(cls, spec)}-{SM.slug(vname)}-open-raid"
                vb["name"] = f"{SM.spec_name(cls, spec)} — {vname} (open talent search)"
                vb["notes"].insert(0, f"The best {vname.lower()} build: {wd / own_rivals[vbest] - 1:+.1%} over {vbest}, the best of our builds in "
                                      f"{entry}. The spec's raid pick may be another variant; the page lists this one among the spec's other builds.")
                variants[entry] = vb
        out.append((entry, spec, wd, b, why))
    # one build per spec: among the spec's own rotations (a tree's weapon or stance variants: the rogue's swords and daggers, the hunter's
    # Lone Wolf) the best winner; a hybrid's winners first from a rotation built for the hybrid or its lead tree (never the faster tree)
    def pref(entry, spec, b):
        if not spec.startswith("Hybrid ") or b is None:
            return 0
        own = SM.RAID_ENTRY_TREES.get((cls, entry)) or set()
        pts = {t: sum(k for _, k in items) for t, items in b["allocation"].items()}
        lead = max(spec[len("Hybrid "):].split("/"), key=lambda t: pts.get(t, 0))
        return 0 if (spec in own or lead in own) else 1
    keyed = [(pref(e2, s2, b2), -d2, e2, s2, d2) for e2, s2, d2, b2, w2 in out if b2 is not None]
    for i, (entry, spec, wd, b, why) in enumerate(out):
        if b is None:
            continue
        mine = (pref(entry, spec, b), -wd)
        better = sorted(k for k in keyed if k[3] == spec and k[2] != entry and (k[0], k[1]) < mine)
        if better:
            p2, _, e2, _, d2 = better[0]
            out[i] = (entry, spec, wd, None, f"the {e2} rotation's winner of the same spec comes first ({d2:.1f} against {wd:.1f} DPS"
                      + ("; built for the hybrid or its lead tree" if p2 < mine[0] else "") + ")")
    # a variant entry whose winner is not the spec's written build keeps its own best build (the swords build next to the daggers pick)
    main_from = {s2: e2 for e2, s2, d2, b2, w2 in out if b2 is not None}
    for i, (entry, spec, wd, b, why) in enumerate(out):
        vb = variants.get(entry)
        if b is None and vb is not None and main_from.get(spec) != entry:
            out[i] = (entry, spec, wd, vb, f"{why}; kept as the {vb['name'].split(' — ')[1].split(' (')[0].lower()} variant's build")
    return out


def raid_kept(cls, data, rc):
    """The raid side of the keep rule (2026-11-19; the hybrid check found the hunter's Beast-Survival 16/11/24, Summon Hawk and Lone
    Wolf, 804.6 DPS in a full raid against the Survival page's 739.0 in the same fights, with no raid page since 2026-10-25; user: "Go
    with your recs"). An open search writes one build per entry, filed under the winner's spec, so a hybrid that loses a shared entry
    keeps no raid build. A hybrid with no raid build at all (none written from an entry here, none in the builds file) keeps the best
    family the hybrid check raced for it (hybrid_check.py: the searches' cached families, raced in a full raid on the current simulator
    together with the entry's best build of ours) when that family passes the raid signature check and is no more than GAIN_NEW behind
    the entry's best build of ours in the same fights (a hybrid page that loses to its rotation's build is no lead: the hunter's 5/21/25
    Marksmanship/Survival split, 5.6% behind Survival, stays out). Hybrids with raid builds are left
    to the searches: the check found none of their families more than 0.7% ahead of a build their page or entry shows. Returns
    (entry, spec, dps, build, why) tuples like raid_candidates; a kept build's id is in KEPT_RAID."""
    if not HYBRID_CHECK.exists():
        return []
    rec = json.loads(HYBRID_CHECK.read_text(encoding="utf-8"))
    written = {spec for _, spec, _, b, _ in rc if b is not None}
    have = {SM.spec_of(cls, b) for b in data["builds"] if SM.mode_of(b) == "raid" and b.get("role", "dps") == "dps" and not is_open(b)}
    best = {}
    for r in rec.get("rows", []):
        if r.get("class") != cls or r.get("mode") != "raid" or not r.get("allocation") or not (r.get("signature") or {}).get("ok"):
            continue
        h = r["hybrid"]
        if h in written or h in have:
            continue
        if h not in best or r["value"] > best[h]["value"]:
            best[h] = r
    out = []
    for h, r in sorted(best.items()):
        name = SM.spec_name(cls, h)
        if r.get("vs_ref") is not None and r["vs_ref"] < -GAIN_NEW:
            print(f"  raid {r['where']}: {name} {r['value']:.1f} DPS (hybrid check) is {r['vs_ref']:+.1%} against {r['ref']}: no raid build kept",
                  flush=True)
            continue
        flat = flat_of(r["allocation"])
        bid = f"{SM.spec_slug(cls, h)}-open-raid"
        why = (f"{name}'s raid build, kept from the hybrid check of {r['date']}: no raid build of its own (an open search writes each entry's "
               f"winner only), {r['value']:.1f} DPS in a full raid in the {r['where']} rotation against {r['ref']} {r['ref_value']:.1f} in the "
               f"same {r['fights']:,} fights ({r['vs_ref']:+.1%})")
        b = {"id": bid, "name": f"{name} — Raid (open talent search)", "role": "dps", "content": "raid", "tier": "draft", "spec": h,
             "generated": TODAY, "derived": "raid",
             "summary": (f"The {family_text(cls, h)} raid build: the best {r['family']} family of the {r['where']} open search (raidsim/"
                         f"family_search.py: every pair of keystones of two trees polished by a short hill climb), raced again on "
                         f"{r['date']} in a full raid (every raid buff and debuff) on the current simulator by the hybrid check: "
                         f"{r['value']:.1f} DPS, {r['vs_ref']:+.1%} against {r['ref']}, the best of our builds in that rotation."),
             "allocation": r["allocation"], "core": [], "flex": [],
             "notes": [f"Kept from the hybrid check ({r['date']}, `_reference/hybrid-check.md`): an open search writes one build per raid entry, "
                       f"filed under its winner's spec, and the {r['where']} entry's winner was another spec's, so {name} had no raid build. "
                       f"This family passed the raid signature check (core share {r['signature'].get('core_share', 0):.0%}).",
                       f"Simulator numbers are the community's model of the beta ({SI.label(sim_commit(), short=True)} with this project's "
                       "patches), not in-game measurements."],
             "open_questions": [f"An open-search {name} build: check it against the community's {name} builds at launch."],
             "sources": [RSH.tf_link(cls, flat)]}
        KEPT_RAID[bid] = why
        out.append((r["where"], h, r["value"], b, None))
    return out


def core_raid(vals):
    core = []
    for n, v in vals.items():
        if v.get("share", 0) >= CORE_SHARE and len(core) < CORE_MAX:
            core.append({"talent": n, "why": f"{v['lost']:.0f} DPS lost without it ({v['share']:.0%} of the build in a full raid; removal, 12,000 fights)."})
    return core


def make_raid_build(cls, entry, e, st, spec, w, allr, best, rivals, best_hand, hand_dps, replaces):
    name = SM.spec_name(cls, spec)
    run = e.get("again") or e["first"]
    wd = e["race"]["open winner"]["dps"]
    ob = e.get("ours_best")
    known = {**rivals, **allr}   # every build raced in the entry and the spec's builds on the pages
    vals = e.get("values") or {}
    zero = [n for n, v in vals.items() if abs(v.get("lost", 0)) < 0.05]
    b = {"id": f"{SM.spec_slug(cls, spec)}-open-raid", "name": f"{name} — Raid (open talent search)",
         "role": "dps", "content": "raid", "tier": "draft", "spec": spec, "generated": TODAY, "derived": "raid",
         "summary": (f"The {family_text(cls, spec)} raid build the open talent search found on {TODAY}: every legal 51-point build with no "
                     f"tree rule, searched in the community simulator's {entry} rotation in a full raid (every raid buff and debuff: the group "
                     f"setting; raidsim/family_search.py: every pair of keystones polished by a short hill climb first, then the machine-learning "
                     f"search, the winner raced against the rotation's builds over 30,000 fights). "
                     + (f"{wd / known[ob] - 1:+.1%} over {ob}, the best of our builds in that rotation." if ob in known else "")),
         "allocation": w["allocation"], "core": core_raid(vals), "flex": [],
         "notes": [f"Open search result ({entry}, full raid): {w['split']} ({family_text(cls, spec)}) at {wd:.1f} DPS; "
                   + ", ".join(f"{k} {v:.1f}" for k, v in sorted(rivals.items(), key=lambda kv: -kv[1])) + " in the same fights"
                   + (f"; {run.get('simulated_builds', 0):,} builds simulated, {run.get('runs_agree', 0)} independent runs reached the top" if run.get("simulated_builds") else "")
                   + "."],
         "open_questions": [f"An open-search {name} build: check it against the community's {name} builds at launch."],
         "sources": ["https://github.com/ElliotWood/Forever", e.get("link") or RSH.tf_link(cls, flat_of(w["allocation"]))]}
    pages = {k: v for k, v in allr.items() if k not in rivals}
    if pages:
        b["notes"].append("The spec's other builds on the pages (their best entry, full raid): " + ", ".join(f"{k} {v:.1f}" for k, v in sorted(pages.items(), key=lambda kv: -kv[1])) + ".")
    if replaces:
        b["replaces"] = replaces
        b["notes"].insert(0, f"{wd / hand_dps - 1:+.1%} over the best hand draft of the spec, {replaces}, over the replacement bar: this build is the "
                             f"spec's raid pick, the hand draft stays as the alternative.")
    elif best_hand:
        b["notes"].append(f"Against the spec's best hand draft {best_hand}: {wd / hand_dps - 1:+.1%} (under the replacement bar: the hand draft stays the pick "
                          f"unless the re-race says otherwise).")
    if e.get("rotation_changed"):
        b["notes"].append(f"The {entry} raid rotation was re-tuned on this build (a pass in its rotation-search record); the numbers use it.")
    cr = (st.get("cross") or {}).get(entry)
    if cr and cr.get("tested"):
        lab = (cr.get("adopted") or {}).get("build") or "open winner"
        b["notes"].append("Sibling rotations tried on it (10,000 fights): " + ", ".join(f"{sib} {v.get(lab, 0):+.1%}" for sib, v in cr["tested"].items())
                          + (f"; {cr['adopted']['from']}'s rotation adopted ({cr['adopted']['gain']:+.1%})" if cr.get("adopted") else "; none adopted") + ".")
    og = (st.get("own_gear") or {}).get(entry)
    if og and og.get("gear"):
        better = og["dps_own_bis"] > og["dps_standard"]
        b["notes"].append(f"A phase-1 BiS set picked for this family ({og['gear']}, item level {og.get('ilvl')}): {og['dps_own_bis']:.1f} DPS against "
                          f"{og['dps_standard']:.1f} in the rotation's standard set" + (": a lead for the gear sets (not applied)." if better else ": the standard set stays."))
    if cls == "hunter" and "Improved Tracking" in zero:   # a search run before the bench's target had a creature type (2026-10-06)
        zero.remove("Improved Tracking")
        b["notes"].append("The search ran before 2026-10-06, when the bench's target got a creature type (an Elemental): Improved Tracking measured 0 "
                          "in it and is +5% damage against every raid creature type but Mechanical since (+4.9% for this build in a full raid). The "
                          "search's numbers above are from that run; the page's numbers come from the re-race. Re-run the search (family_search.py "
                          "--fresh) to value the talent in the search itself.")
    if zero:
        b["notes"].append("Talents the simulator measures at 0 DPS in this build (tier fillers; the filler audit may move them): " + ", ".join(zero) + ".")
    b["notes"].append(f"Simulator numbers are the community's model of the beta ({SI.label(sim_commit(), short=True)} with this project's patches), "
                      "not in-game measurements.")
    return b


# ------------------------------------------------------------------------------------------------ leveling
_LEV = []


def lev_sig():
    """fightlab/fl_signature.py (the leveling signature checks), loaded once."""
    if not _LEV:
        sys.path.insert(0, str(HERE / "fightlab"))
        import fl_signature
        _LEV.append(fl_signature)
    return _LEV[0]


_LEV_POOL = []


def _lev_init():
    """Pool worker setup: the fight lab's folder first (its run.py is `run`), green gear."""
    sys.path.insert(0, str(HERE / "fightlab"))
    import run
    run.apply_gear("greens")


def leveling_sig(cls, rot, r):
    """The open leveling winner's signature-spell check at levels 20-60 (user rule 2026-10-22; fightlab/fl_signature.check_build): the
    record's `signature` (fl_open_search.set_signature) when it was made for this winner, order and rotation rules, else measured now
    (a small pool, fl_signature.CHECK_FIGHTS per level) and kept in the record. None when the checks are off (WOW_FOREVER_SIGNATURE=0)."""
    FS = lev_sig()
    if not FS.enabled():
        return None
    b = {"allocation": r["winner"]["allocation"], "order": r.get("order") or []}
    fp = FS.build_fingerprint(cls, b, rot)
    sg = r.get("signature")
    if not sg or sg.get("fingerprint") != fp:
        if not _LEV_POOL:
            import multiprocessing
            _LEV_POOL.append(multiprocessing.Pool(3, initializer=_lev_init))
        sg = dict(FS.check_build(_LEV_POOL[0], cls, rot, b), fingerprint=fp)
        r["signature"] = sg   # saved with the record on --write
    return sg


def leveling_candidates(cls, st, data, RM):
    """Per done rotation: (rotation, spec, weighted seconds, build or None, why)."""
    nums = RM.leveling_numbers(cls)
    out = []
    for spec_rot, r in st["rotations"].items():
        if not r.get("done"):
            continue
        # the spec it plays there (fl_signature.spec_for: a rotation built for one hybrid alone files the hybrid's trees under it)
        spec = lev_sig().spec_for(cls, spec_rot, flat_of(r["winner"]["allocation"]))
        race = r["race"]
        wt = race["open winner"]["weighted"]
        own = SM.leveling_rotation_trees(cls).get(spec_rot)
        if not SM.leveling_rotation_ok(cls, spec, spec_rot, own):
            # user decision 2026-10-08: no spec takes another spec's rotation because it is faster (the paladin's Holy rotation had
            # found a Protection/Retribution build, written as Prot-Ret's leveling build); 2026-10-22: a hybrid levels only with its
            # spec_modes.HYBRID_LEVELING_ROTATION (the Frostfire winner of the Fire rotation had been written as Frostfire's build)
            out.append((spec_rot, spec, wt, None, f"found in the {spec_rot} rotation, "
                                                  + (f"built for {'/'.join(sorted(own))}" if own else "a hybrid's") + ", not "
                                                  f"{SM.spec_name(cls, spec)}'s own: not written (each spec plays its own rotation)"))
            continue
        sg = leveling_sig(cls, spec_rot, r)
        if sg is not None and not sg.get("ok"):
            # user rule 2026-10-22 ("The specs should use the spells that make that spec, that spec"): a winner that does not play its
            # spec's signature spells at levels 20-60 is no build of that spec
            out.append((spec_rot, spec, wt, None, f"fails {SM.spec_name(cls, spec)}'s signature-spell check in the fight lab "
                                                  f"({sg.get('verdict')}; signature_spells.json): not written"))
            continue
        raced = {k: v["weighted"] for k, v in race.items() if k != "open winner" and not k.startswith("finalist ") and v.get("weighted")}
        byid = {b["id"]: b for b in data["builds"]}
        # the bar is the spec's own builds (2026-10-09, as for raid); the build's notes list every raced build
        rivals = {k: v for k, v in raced.items() if k in byid and SM.spec_of(cls, byid[k]) == spec}
        same = [b for b in data["builds"] if SM.mode_of(b) == "leveling" and not is_open(b) and SM.spec_of(cls, b) == spec]
        pages = {}
        for b in same:
            if b["id"] in rivals:
                continue
            wv = RM.weighted(nums.get(b["id"]) or {})
            if wv:
                pages[b["id"]] = wv
        allr = {**rivals, **pages}
        # 2026-10-25 audit (as raid's sig_ok): a build that fails its spec's signature check (signature-audit.json) is no bar; it had kept
        # Subtlety's 5/16/30 draft without Hemorrhage on its page. The notes still list it.
        sigfail = {k for k in allr if k in byid and not ((RM.lev_sig_check(cls, byid[k]) or {}).get("ok", True))}
        allr = {k: v for k, v in allr.items() if k not in sigfail}
        best = min(allr, key=allr.get) if allr else None   # the fastest: the fewest seconds per kill
        why = None
        if best is not None and allr[best] / wt - 1 < GAIN_NEW:
            why = (f"confirms {best} ({allr[best] / wt - 1:+.2%} faster per kill, levels 20-60, "
                   + ("raced together" if best in rivals else "against the pages' number") + ")")
        hands = {b["id"]: allr[b["id"]] for b in same if hand(b) and b["id"] in allr}
        bh = min(hands, key=hands.get) if hands else None
        replaces = bh if bh and hands[bh] / wt - 1 >= MIN_GAIN else None
        if why and best.endswith("-open-leveling"):
            # the search confirms the spec's open leveling build: rewrite it from this record (2026-10-09, as for raid)
            allr2 = {k: v for k, v in allr.items() if not k.endswith("-open-leveling")}
            best2 = min(allr2, key=allr2.get) if allr2 else None
            if best2 is not None and allr2[best2] / wt - 1 < GAIN_NEW:
                why = (f"confirms {best2} ({allr2[best2] / wt - 1:+.2%} faster per kill, levels 20-60, "
                       + ("raced together" if best2 in rivals else "against the pages' number") + "); the spec's open build no longer clears the bar")
                b = None
            else:
                b = make_leveling_build(cls, spec_rot, r, spec, allr2, {k: v for k, v in raced.items() if not k.endswith("-open-leveling")},
                                        bh, hands.get(bh), replaces)
                why = None
        else:
            b = None if why else make_leveling_build(cls, spec_rot, r, spec, allr, raced, bh, hands.get(bh), replaces)
        out.append((spec_rot, spec, wt, b, why))
    # 2026-11-18 (user: "Keep 23/3/25 (Recommended)"): a hybrid whose own leveling rotation (spec_modes.HYBRID_LEVELING_ROTATION) a build
    # of another spec won keeps its open build when that build raced in the rotation's 20-60 race (fl_open_search.py races the rotation's
    # hybrids too since the same day), plays its signature spells and clears the bar against the hybrid's other builds. It stays as it
    # is (allocation and order); its numbers are its own race row, so the record lists it under builds.kept, not written (a written
    # build reads the winner's row). The hunter's 23/3/25 Beast-Survival had been dropped once Survival's 3/17/31 won the melee rotation.
    byid = {b["id"]: b for b in data["builds"]}
    for (c, hyb), rot in SM.HYBRID_LEVELING_ROTATION.items():
        r = st["rotations"].get(rot) if c == cls and not st.get("tree") else None   # (a one-tree record files its own tree only)
        if not r or not r.get("done") or any(s == hyb and b is not None for _, s, _, b, _ in out):
            continue
        race = r.get("race") or {}
        for bid, b in byid.items():
            row = race.get(bid) or {}
            if not (bid.endswith("-open-leveling") and SM.spec_of(cls, b) == hyb and row.get("weighted")):
                continue
            wt = row["weighted"]
            name = SM.spec_name(cls, hyb)
            if not (RM.lev_sig_check(cls, b) or {}).get("ok", True):
                print(f"  leveling {rot}: {bid} fails {name}'s signature-spell check: not kept", flush=True)
                break
            rivals = {k: v["weighted"] for k, v in race.items() if k in byid and k != bid and SM.spec_of(cls, byid[k]) == hyb and v.get("weighted")}
            pages = {x["id"]: RM.weighted(nums.get(x["id"]) or {}) for x in data["builds"]
                     if SM.mode_of(x) == "leveling" and not is_open(x) and SM.spec_of(cls, x) == hyb and x["id"] not in rivals}
            allr = {k: v for k, v in {**rivals, **pages}.items() if v}
            best = min(allr, key=allr.get) if allr else None
            if best is not None and allr[best] / wt - 1 < GAIN_NEW:
                print(f"  leveling {rot}: {bid} {wt:.2f} s is not {GAIN_NEW:.1%} faster than {best} ({allr[best]:.2f} s): not kept", flush=True)
                break
            KEPT[bid] = (f"{name}'s open build, kept: the {rot} rotation's winner is another spec's; {wt:.2f} s per kill in its race (levels "
                         f"20-60)" + (f", {allr[best] / wt - 1:+.1%} faster than {best}" if best else ""))
            out.append((rot, hyb, wt, b, None))
            break
    # one build per spec: the winner from the spec's own leveling rotation (spec_modes.own_leveling_rotation: the tree's, a hybrid's lead
    # tree's); until 2026-10-08 the fastest rotation's winner was taken (the rogue's Daggers split from the swords rotation)
    for i, (rot, spec, wt, b, why) in enumerate(out):
        if b is None:
            continue
        mine = 0 if rot == SM.own_leveling_rotation(cls, spec, b["allocation"]) else 1
        first = [r2 for r2, s2, t2, b2, w2 in out if b2 is not None and s2 == spec and r2 != rot
                 and (0 if r2 == SM.own_leveling_rotation(cls, s2, b2["allocation"]) else 1) < mine]
        twin = [r2 for r2, s2, t2, b2, w2 in out[:i] if b2 is not None and s2 == spec
                and (0 if r2 == SM.own_leveling_rotation(cls, s2, b2["allocation"]) else 1) == mine]
        if first or twin:
            r2 = (first or twin)[0]
            out[i] = (rot, spec, wt, None, f"the {r2} rotation is {SM.spec_name(cls, spec)}'s own leveling rotation: its winner is the one written"
                      if first else f"the {r2} rotation's winner of the same spec is written first")
    return out


def core_leveling(vals):
    core = []
    for n, v in vals.items():
        if v.get("seconds", 0) >= CORE_SECONDS and len(core) < CORE_MAX:
            core.append({"talent": n, "why": f"{v['seconds']:+.1f} s per kill at level 60 without it (removal, 3,000 fights)."})
    return core


def filler_applies(fr, r):
    """Whether a written leveling filler pass (fightlab/fl_filler_pass.py --write) carries over to a build rewritten from record r: the
    pass started from the record's order, or the record's winner is a state its chain of one-point moves went through. 2026-11-18: the
    refresh of 2026-11-17 had raced our survival-open-leveling as it stood after the first of two chained passes, so the record's order
    matched neither the chain's start nor its end, and a rewrite would have dropped the second pass's four moves. The replay must end on
    the written build, else the moves are not what this reads them as."""
    if fr.get("start_order") == r["order"]:
        return True
    try:
        cur = {k: v for k, v in dict(lev_sig().SG.order_alloc(fr["start_order"])).items() if v}
    except Exception:  # noqa: BLE001  (a start order the trees no longer allow)
        return False
    target = {k: v for k, v in flat_of(r["winner"]["allocation"]).items() if v}
    end = {k: v for k, v in flat_of(fr["written"]["allocation"]).items() if v}
    seen = cur == target
    for mv in fr.get("moves") or []:
        cur[mv["from"]] = cur.get(mv["from"], 0) - 1
        if cur[mv["from"]] <= 0:
            cur.pop(mv["from"])
        cur[mv["to"]] = cur.get(mv["to"], 0) + 1
        seen = seen or cur == target
    return seen and cur == end


def make_leveling_build(cls, rot, r, spec, allr, rivals, best_hand, hand_t, replaces):
    name = SM.spec_name(cls, spec)
    wt = r["race"]["open winner"]["weighted"]
    ob = r.get("ours_best")
    known = {**rivals, **allr}   # every build raced with it and the spec's builds on the pages
    b = {"id": f"{SM.spec_slug(cls, spec)}-open-leveling", "name": f"{name} — Leveling (open talent search)",
         "role": "dps", "content": "leveling", "tier": "draft", "spec": spec, "generated": TODAY, "derived": "leveling",
         "summary": (f"The {family_text(cls, spec)} leveling build the open leveling search found on {r.get('date') or TODAY}: every legal 51-point build with no tree "
                     f"rule, searched at level 60 in the fight lab (this project's solo leveling simulator: same-level mobs, eating, drinking and "
                     f"deaths included) playing the {rot} rotation, the winner picked by a race at levels 20-60 among the level-60 finalists "
                     f"(fightlab/fl_open_search.py); the talent order is the stats model's ({r.get('model')}). "
                     + (f"{known[ob] / wt - 1:+.1%} faster per kill than {ob}, the fastest of our leveling builds in that race." if ob in known else "")),
         "allocation": r["winner"]["allocation"], "order": r["order"], "core": core_leveling(r.get("values") or {}), "flex": [],
         "notes": [f"Race at levels 20-60 (seed 3, 3,000 fights per level; level-weighted seconds per kill, lower is faster): this build {wt:.2f}; "
                   + ", ".join(f"{k} {v:.2f}" for k, v in sorted(rivals.items(), key=lambda kv: kv[1])) + "."
                   + (f" The search simulated {r['simulated_builds']:,} builds." if r.get("simulated_builds") else "")],
         "open_questions": [f"An open-search {name} leveling build: check it while leveling at launch."],
         "sources": ["https://talentsforever.com/" + cls, r.get("link") or RSH.tf_link(cls, flat_of(r["winner"]["allocation"]))]}
    pages = {k: v for k, v in allr.items() if k not in rivals}
    if pages:
        b["notes"].append("The spec's other leveling builds on the pages: " + ", ".join(f"{k} {v:.2f} s" for k, v in sorted(pages.items(), key=lambda kv: kv[1])) + ".")
    if replaces:
        b["replaces"] = replaces
        b["notes"].insert(0, f"{hand_t / wt - 1:+.1%} faster than the hand draft {replaces}, over the replacement bar: this build is the spec's "
                             f"leveling pick, the hand draft stays as the alternative.")
    elif best_hand:
        b["notes"].append(f"Against the spec's fastest hand draft {best_hand}: {hand_t / wt - 1:+.1%} (under the replacement bar: the hand draft stays the pick).")
    if r.get("order_signature_first"):   # fl_levels.pick_order (2026-11-06): the order was changed for the signature rule
        b["notes"].append("The talent order takes the spec's signature talents at the earliest level their tree allows (the signature "
                          "rule since 2026-11-06, fl_signature.sig_order), then follows the order the fight lab raced fastest.")
    b["notes"].append("Fight-lab numbers are a model of the beta (the assumptions in fightlab/tables.py), not in-game measurements.")
    # 2026-11-23 (the audit session's ruling on Frostfire): a record may keep the page's order (`order_kept` {date, order, why, race}) when
    # the record's own order is no 0.5% faster on two seeds; the build is written with it while it holds the winner's allocation
    kept = r.get("order_kept") or {}
    if kept.get("order"):
        try:
            ka = {k: v for k, v in dict(lev_sig().SG.order_alloc(kept["order"])).items() if v}
        except Exception:  # noqa: BLE001  (an order the trees no longer allow)
            ka = None
        if ka == {k: v for k, v in flat_of(r["winner"]["allocation"]).items() if v}:
            b["order"] = kept["order"]
            print(f"  {b['id']}: the page's order kept ({kept.get('date')}: {kept.get('why')})")
        else:
            msg = (f"{b['id']}: the record's kept order of {kept.get('date')} does not hold the winner's allocation (the record changed since "
                   "it was kept): remove `order_kept` or keep the new winner's order")
            if STRICT:
                raise SystemExit(f"open_builds: FATAL {msg}")
            print(f"  {b['id']}: WARNING: {msg}; the record's order is written")
    # 2026-11-09: a leveling filler pass written onto this build (fightlab/fl_filler_pass.py --write: points that measured nothing moved to
    # talents that do something, at no measured cost) survives the rewrite while it started from the order the record still carries
    for f in sorted((HERE / "fightlab" / "filler").glob(f"{cls}-*.json")):
        fr = json.load(open(f, encoding="utf-8"))
        if fr.get("build") == b["id"] and fr.get("written") and filler_applies(fr, r):
            b["notes"].insert(0, fr["written"]["note"])
            end = {k: v for k, v in flat_of(fr["written"]["allocation"]).items() if v}
            if end == {k: v for k, v in flat_of(r["winner"]["allocation"]).items() if v}:
                # 2026-11-23: the record's winner is the pass's end state, so its moves are in the winner already, and the build's order
                # (the record's, raced after the pass and perhaps polished, or the order the record keeps) stays. Taking the pass's
                # written order had dropped the order polish of druid Balance (Nature's Grace 30, Eclipse 31-33: 31.40 against 31.57 s
                # per kill at 20-60) and mage Fire's own-tree-first order (32.83 against 33.34).
                if fr["written"]["order"] != b["order"]:
                    print(f"  {b['id']}: the leveling filler pass of {fr['date']} is in the record's winner already ({len(fr['moves'])} moves); "
                          + ("the kept order stays" if kept.get("order") and b["order"] == kept["order"] else "the record's order stays"))
                continue
            b["allocation"], b["order"] = fr["written"]["allocation"], fr["written"]["order"]
            print(f"  {b['id']}: the leveling filler pass of {fr['date']} re-applied ({len(fr['moves'])} moves)")
    return b


# ------------------------------------------------------------------------------------------------ main
def complete(st, key):
    return all(v.get("done") for v in (st or {}).get(key, {}).values()) and bool((st or {}).get(key))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--write", action="store_true", help="write the builds (else print the verdicts)")
    ap.add_argument("--no-tidy", action="store_true", help="skip filler_audit.py on the written raid builds")
    ap.add_argument("--partial", action="store_true", help="use a record whose search is still running (its done entries only)")
    ap.add_argument("--only", choices=["raid", "leveling"], help="one kind of record only (raid while the class's leveling search still runs)")
    ap.add_argument("--race", action="store_true", help="re-race the entries that got a build (raidsim/run.py --write and --env environments --write)")
    ap.add_argument("--regen", action="store_true", help="rebuild.py <class> --steps regen afterwards (the pages)")
    ap.add_argument("--kept-only", action="store_true", help="write only the hybrids' raid builds the keep rule keeps (raid_kept), "
                    "leaving every other build and verdict as it is (2026-11-19: a full write would also rewrite builds from older records)")
    a = ap.parse_args()
    if a.write:
        STRICT.append(True)
    import render_modes as RM
    ML = _load("ml_builds_open", HERE / "raidsim" / "ml_builds.py")
    for cls in a.classes or SM.CLASSES:
        KEPT.clear()
        fam = load_record(FAMILIES / f"{cls}.json") if a.only != "leveling" else None
        lvl = load_record(OPEN / f"{cls}.json") if a.only != "raid" else None
        use_fam = fam and (complete(fam, "entries") or (a.partial and fam.get("entries")))
        use_lvl = lvl and (complete(lvl, "rotations") or (a.partial and lvl.get("rotations")))
        if not use_fam and not use_lvl:
            if fam or lvl:
                print(f"== {cls}: record not complete (an entry or rotation still running); --partial uses the done ones")
            continue
        bp = paths.builds_json("forever", cls)
        data = json.load(open(bp, encoding="utf-8"))
        if a.write and a.only != "raid" and lev_sig().enabled():
            # 2026-11-06: the bar a leveling winner must clear leaves out the rivals that fail their signature check, read from
            # fightlab/signature-audit.json (RM.lev_sig_check), which only the regen step refreshed. A rival whose verdict changed since
            # (a rule changed, its order was repaired) counted on the old verdict, and after a change to the check itself every row is
            # stale and no rival was left out at all. The class's audit is measured again first (about a minute).
            import subprocess
            subprocess.run([sys.executable, "-u", str(HERE / "fightlab" / "signature_audit.py"), cls, "--write", "--jobs", "3"],
                           check=False, stdout=subprocess.DEVNULL)
            RM._LEV_SIG.clear()
        KEPT_RAID.clear()
        rc = raid_candidates(cls, fam, data, RM) if use_fam else []
        if use_fam:
            rc += raid_kept(cls, data, rc)   # 2026-11-19: hybrids with no raid build keep the hybrid check's best family
        if a.kept_only:
            rc = [x for x in rc if x[3] is not None and x[3]["id"] in KEPT_RAID]
        lc = [(OPEN / f"{cls}.json", lvl, x) for x in leveling_candidates(cls, lvl, data, RM)] if use_lvl else []
        if a.only != "raid":   # the one-tree searches (fl_open_search.py --tree, 2026-10-25): a pure spec whose rotation a hybrid won
            for pf in sorted(x for x in (OPEN / "pure").glob(f"{cls}-*.json") if not x.stem.endswith((".pre-mutilate", ".pre-fix", ".prev"))):
                pr = load_record(pf)
                # (2026-12-10, R4; search-improvements 4v) the record's date is its rotations' newest: fl_open_search.py --tree and
                # refresh_keys.py date each rotation and never the record, so the top-level date had skipped every one-tree record
                # since the data of 2026-12-08 although its rotations were redone that day
                when = max([str(v.get("date", "")) for v in (pr.get("rotations") or {}).values()] + [str(pr.get("date", ""))]) if pr else ""
                if pr and when < DB.lab_date(cls):
                    # 2026-11-03: a one-tree record from before the current data (the shaman's 10-26 Elemental record wrote a build
                    # holding Lava Burst after the 11-02 patch): re-run fl_open_search.py --tree first
                    print(f"  {pf.stem}: one-tree record of {when}, before the data of {DB.lab_date(cls)} ({DB.BUILD}): skipped "
                          f"(fl_open_search.py {cls} --tree {pr.get('tree')} --fresh)")
                    continue
                if pr and (complete(pr, "rotations") or (a.partial and pr.get("rotations"))):
                    # only the record's own tree (2026-10-26 audit: the Survival search's finalists race let in the 17/10/24 Beast-Survival
                    # known positive, which won and was filed under the hybrid)
                    lc += [(pf, pr, x) for x in leveling_candidates(cls, pr, data, RM) if not pr.get("tree") or x[1] == pr["tree"]]
        # one build per spec across the records: the fastest record's (the main search's winner of the spec, or the one-tree search's)
        for i, (pf, pr, (rot, spec, wt, b, why)) in enumerate(lc):
            if b is None:
                continue
            faster = [(pf2, r2) for j, (pf2, pr2, (r2, s2, t2, b2, w2)) in enumerate(lc)
                      if j != i and b2 is not None and s2 == spec and (t2 < wt or (t2 == wt and j < i))]
            if faster:
                pf2, r2 = faster[0]
                lc[i] = (pf, pr, (rot, spec, wt, None, f"the {r2} rotation's record ({pf2.name}) has a faster {SM.spec_name(cls, spec)} build: "
                                                      "that one is written"))
        if a.kept_only:   # the kept hybrids' raid builds only: no leveling build is written or rewritten
            lc, use_lvl = [], False
        use_lvl = use_lvl or bool(lc)
        print(f"== {cls}")
        for entry, spec, wd, b, why in rc:
            print(f"  raid {entry}: {SM.spec_name(cls, spec)} {wd:.1f} DPS -> " + ((f"kept {b['id']} ({KEPT_RAID[b['id']]})" if b["id"] in KEPT_RAID
                  else f"new build {b['id']}" + (f" (replaces {b['replaces']})" if b.get("replaces") else "")) if b else why))
        for pf, _, (rot, spec, wt, b, why) in lc:
            print(f"  leveling {rot}" + (f" ({pf.stem})" if pf.parent.name == "pure" else "") + f": {SM.spec_name(cls, spec)} {wt:.2f} s per kill -> "
                  + ((f"kept {b['id']} ({KEPT[b['id']]})" if b["id"] in KEPT else f"new build {b['id']}" + (f" (replaces {b['replaces']})" if b.get("replaces") else ""))
                     if b else why))
        if not a.write:
            continue
        new = [b for *_, b, _ in rc if b] + [x[3] for *_, x in lc if x[3]]
        kinds = ("-open-raid",) if a.only == "raid" else ("-open-leveling",) if a.only == "leveling" else ("-open-raid", "-open-leveling")
        old = [b["id"] for b in data["builds"] if b["id"].endswith(kinds)]   # rewritten from the records (the other kind stays with --only)
        if a.kept_only:
            old = [b["id"] for b in data["builds"] if b["id"] in KEPT_RAID]
        data = BIO.update(cls, remove=old, add=new)   # locked, on the file as it is now (2026-10-24 audit)
        with locked(HERE / "raidsim" / "specs.json.lock"):   # a running search of another class may point an entry at a new rotation
            if old:
                ML.drop_from_entries(cls, set(old))
            if use_fam:
                for entry, spec, wd, b, why in rc:
                    if b:
                        SB.add_to_entry(cls, entry, b["id"])
        gone = sorted(set(old) - {b["id"] for b in new})
        print(f"  wrote {bp.relative_to(ROOT).as_posix()}: {', '.join(b['id'] for b in new) or 'no open build'}" + (f"; removed {', '.join(gone)}" if gone else ""))
        raced = []
        if use_fam:
            for entry, spec, wd, b, why in rc:
                if b is not None and b["id"] in KEPT_RAID:   # a hybrid's kept build joins its entry's record, never replaces its verdict
                    continue
                fam["entries"][entry]["builds"] = {"written": [b["id"]] if b else [], "why": why, "spec": spec, "date": TODAY}
            for entry, spec, wd, b, why in rc:
                if b is not None and b["id"] in KEPT_RAID:
                    fam["entries"][entry].setdefault("builds", {"written": [], "date": TODAY}).setdefault("kept", []).append(
                        {"id": b["id"], "spec": spec, "why": KEPT_RAID[b["id"]]})
            save_record(FAMILIES / f"{cls}.json", fam)
            for entry, spec, wd, b, why in rc:
                if b:
                    raced.append(entry)
                    if not a.no_tidy:
                        ML.tidy(cls, entry, b["id"])
        if use_lvl:
            recs, seen = {}, set()
            for pf, pr, (rot, spec, wt, b, why) in lc:   # each rotation's own entry, once; a hybrid's kept build joins it below
                if (b is not None and b["id"] in KEPT) or (pf, rot) in seen:
                    continue
                seen.add((pf, rot))
                pr["rotations"][rot]["builds"] = {"written": [b["id"]] if b else [], "why": why, "spec": spec, "date": TODAY}
                recs[pf] = pr
            for pf, pr, (rot, spec, wt, b, why) in lc:
                if b is not None and b["id"] in KEPT:
                    pr["rotations"][rot].setdefault("builds", {"written": [], "date": TODAY}).setdefault("kept", []).append(
                        {"id": b["id"], "spec": spec, "why": KEPT[b["id"]]})
                    recs[pf] = pr
            for pf, pr in recs.items():
                save_record(pf, pr)
        if a.race or a.regen:
            import subprocess
            steps = [[sys.executable, str(HERE / "validate_builds.py"), cls]]
            if a.race:
                for entry in raced:
                    steps += [[sys.executable, str(HERE / "raidsim" / "run.py"), cls, "--spec", entry, "--write"],
                              [sys.executable, str(HERE / "raidsim" / "run.py"), cls, "--spec", entry, "--env", "environments", "--write"]]
            if a.regen:
                steps.append([sys.executable, str(HERE / "rebuild.py"), cls, "--steps", "regen"])
            for args in steps:
                r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
                last = (r.stdout.strip().splitlines() or [""])[-1]
                print(f"  [rc={r.returncode}] {' '.join(pathlib.Path(x).name if '/' in x or chr(92) in x else x for x in args[1:])} | {last[:160]}", flush=True)
                if r.returncode:
                    print("    " + r.stderr[-600:].replace("\n", "\n    "), flush=True)
    if a.write and not (a.race and a.regen):
        print("next: validate_builds.py and render_builds.py; re-race the entries that got a build (raidsim/run.py --spec <entry> --write and "
              "--env environments --write); rebuild.py --steps regen (or --race --regen here)")


if __name__ == "__main__":
    main()
