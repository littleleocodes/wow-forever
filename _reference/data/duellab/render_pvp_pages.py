"""PvP player pages from the duel lab (2026-11-18; user, 2026-11-17, on the PvP report's recommendations: "Go with all your
recommendations": the duel lab's results on the research pages, PvP player pages after round 2, each with the duel build and the
battleground version, the latter labelled as judged by duels only).

    python _reference/data/duellab/render_pvp_pages.py [classes]      (render_modes.py calls write() at every regen)

Writes <class>/pvp/README.md (the class's specs ranked by the duels they win against the field) and <class>/pvp/<spec>.md (the duel
build, its battleground version, how it plays in the lab's duels, its matchups, the talents real PvP rates that it leaves out, the
limits), and gives render_modes.py the PvP column of the class page's grid, the class page's PvP ranking and the player index's column.
Every number comes from the records render_pvp_research.py reads: duellab/search/, duellab/blind-spots.json and the newest
duellab/results-*.json. No spec is marked recommended: the lab's AI against the lab's AI in an open field is a model of PvP, not PvP.
"""
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA), str(HERE)]
import pvp_community as PC  # noqa: E402  (the community's builds, 2026-12-07)
import render_pvp_research as RP  # noqa: E402
import render_start_here as RS  # noqa: E402
import spec_modes as SM  # noqa: E402

TODAY = datetime.date.today().isoformat()
MARK = "🔬"
TITLE = "PvP (duels)"
WHITE = {"Melee", "Melee (off-hand)", "Auto Shot", "Wand", "Shoot"}   # auto attacks: named once, not as presses
PET = {"hunter": {"Claw", "Bite", "Growl"}}   # the pet's own abilities in a hunter's casts (fightlab/hunter.py's pet decisions)
EVENTS = {"Shield block"}
# (2026-12-04, the narrow re-pin; the Delegator's design answer: "a page that opens the wrong talents is worse than a banner") a spec
# whose duel builds the talent data no longer allows: the page carries a banner and no talent links until the duel lab runs it again
HOLD = {}   # Balance released 2026-12-04: the duel lab ran it again on client 71139 (round "r3-balance-1204")
HELD_LINK = "talent link withheld while this page is being checked"   # counters, not presses (fightlab/paladin.py on_block counts blocks there)
_cache = {}


def records():
    if not _cache:
        recs = {}
        for f in sorted((HERE / "search").glob("*.json")):
            r = RP.load(f)
            recs[f"{r['class']}:{r['tree']}"] = r
        _cache["recs"] = recs
        _cache["bs"] = (RP.load(HERE / "blind-spots.json", {"trees": {}}) or {}).get("trees", {})
        _cache["extra"] = RP.newest_results()
        src = RP.load(DATA / "pvp-community-builds.json", {"builds": []}) or {"builds": []}
        _cache["field"] = {b["class"]: b for b in src["builds"] if f"community:{b['key']}" in {r for _, r in field()}}
    return _cache["recs"], _cache["bs"], _cache["extra"], _cache["field"]


def field():
    """pvp_field.FIELD without importing the duel engine: [(class, community ref)]."""
    import ast
    src = (HERE / "pvp_field.py").read_text(encoding="utf-8")
    line = src[src.index("FIELD = "):]
    return ast.literal_eval(line[len("FIELD = "):line.index("]\n") + 1])


def rows(cls):
    """Each tree of the class with a duel-lab record: the duel build (the blind-spot check's improved build when it adopted one, else
    the search's winner, as render_pvp_research.py), its wins, matchups and battleground version; best first."""
    recs, bs, extra, _ = records()
    imp = {k: v for k, v in (extra.get("improved") or {}).items() if v.get("adopt")}
    bg = extra.get("battleground") or {}
    out = []
    for tree in SM.trees(cls):
        k = f"{cls}:{tree}"
        r = recs.get(k)
        if not r:
            continue
        e = bs.get(k) or {}
        im = imp.get(k)
        duel = im["allocation"] if im else {n: v for n, v in r["final"].items() if v}
        out.append({"tree": tree, "slug": SM.spec_slug(cls, tree), "name": SM.spec_name(cls, tree), "duel": duel,
                    "split": RP.split_of(cls, duel), "link": RS.tf_link(cls, duel),
                    "win": im["win3"] if im else (e.get("win") or r["win"]),
                    "by": (im or {}).get("by") or e.get("by") or r["by"], "improved": im, "search": r, "blind": e, "bg": bg.get(k)})
    return sorted(out, key=lambda x: -x["win"])


def pct(x):
    return f"{round(x * 100)}%"


def cell(cls, spec):
    """The class page grid's PvP cell for a tree, or '-'."""
    if PC.has(cls):
        if spec not in PC.specs(cls):
            return "-"
        a = PC.agreement(cls, spec)
        lead = f"{a['lead']['name']}'s {a['lead']['split']}" if a["lead"] else "thin, no agreed build"
        return f"[{SM.spec_name(cls, spec)} — PvP](pvp/{SM.spec_slug(cls, spec)}.md)<br>community: {lead}"
    x = next((x for x in rows(cls) if x["tree"] == spec), None)
    if not x:
        return "-"
    return f"[{x['name']} — PvP](pvp/{x['slug']}.md) {MARK}<br>{pct(x['win'])} of duels"


def ranking(cls, prefix=""):
    """The class's specs ranked by duels won (class page "Which spec is best?" and the PvP index); a class with community builds: its
    specs' community builds (no ranking: the lab no longer picks)."""
    if PC.has(cls):
        return ["The builds the community agrees on (no spec is ranked; the duel lab adds a note on each page):", ""] + community_index(cls, prefix)
    rr = rows(cls)
    if not rr:
        return []
    o = ["Ranked by the share of duels the spec's best build wins against the field (nine opponents, one PvP build per class; "
         "level 60, one against one):", "", "| # | Spec and build | Wins vs the field | Easiest matchup | Hardest matchup |",
         "|---|---|---|---|---|"]
    for i, x in enumerate(rr, 1):
        by = sorted(x["by"].items(), key=lambda kv: -kv[1][0])
        o.append(f"| {i} | [{x['name']}]({prefix}{x['slug']}.md) {MARK} {x['split']} | {pct(x['win'])} | {by[0][0].capitalize()} "
                 f"{pct(by[0][1][0])} | {by[-1][0].capitalize()} {pct(by[-1][1][0])} |")
    return o + [""]


def best(cls, tie=0.03):
    """The player index's PvP cell: the class's best spec in duels and any within `tie` (3 points of win rate) of it; a class with
    community builds: its agreed specs (the thin ones are on its PvP page)."""
    if PC.has(cls):
        ag = [(sp, PC.agreement(cls, sp)) for sp in PC.specs(cls)]
        ag = [(sp, a) for sp, a in ag if a["status"] == "agreed"]
        return ", ".join(f"[{SM.spec_name(cls, sp)}]({cls}/pvp/{SM.spec_slug(cls, sp)}.md) (community: {a['lead']['split']})" for sp, a in ag) or             f"[community builds thin]({cls}/pvp/README.md)"
    rr = rows(cls)
    if not rr:
        return "-"
    top = rr[0]["win"]
    return ", ".join(f"[{x['name']}]({cls}/pvp/{x['slug']}.md) ({pct(x['win'])} of duels)" for x in rr if x["win"] >= top - tie)


def caveat(cls):
    """The class's limit of the duel lab, as of the newest records (render_pvp_research.CAVEAT, round 2's wording)."""
    return RP.caveat_text(cls, records()[0], records()[2])


def white_text(names):
    """The auto attacks a build keeps up, in words."""
    s = set(names)
    out = []
    if {"Melee", "Melee (off-hand)"} <= s:
        out.append("white swings with both weapons")
    elif "Melee" in s:
        out.append("white swings")
    if "Auto Shot" in s:
        out.append("Auto Shot")
    if s & {"Wand", "Shoot"}:
        out.append("the wand")
    return " and ".join(out)


def plays(cls, x):
    r, e = x["search"], x["blind"]
    allc = r.get("casts") or e.get("casts") or {}
    pet = PET.get(cls, set())
    casts = [(k, v) for k, v in allc.items() if k not in WHITE | pet | EVENTS and v >= 0.1]
    pets = [(k, v) for k, v in allc.items() if k in pet and v >= 0.1]
    white = [k for k, v in allc.items() if k in WHITE and v >= 1]
    o = ["## How it plays", "", "In the lab's duels (averages a duel, against the whole field):", ""]
    if casts:
        o.append("- **Presses:** " + ", ".join(f"{k} {v:.1f}" for k, v in casts[:10])
                 + (f"; between them, {white_text(white)}" if white else "") + ".")
    if pets:
        o.append("- **Your pet:** " + ", ".join(f"{k} {v:.1f}" for k, v in pets) + ".")
    dm = sorted((e.get("dmg_share") or {}).items(), key=lambda kv: -kv[1])[:5]
    if dm:
        o.append("- **Damage:** " + ", ".join(f"{k[:-6] + ' on the foe' + chr(39) + 's pet' if k.endswith(' (pet)') else k} {round(v * 100)}%"
                                              for k, v in dm) + ".")
    cc = sorted((e.get("foe_cc") or {}).items(), key=lambda kv: -kv[1])[:4]
    o.append("- **Control on the foe:** " + (", ".join(f"{k} {v:.1f} s" for k, v in cc) if cc else "none") + ".")
    sig = r.get("signature") or {}
    if sig:
        o.append(f"- **Signature:** {' and '.join(f'**{k}**' for k in sig)}, cast {' and '.join(f'{v:.1f}' for v in sig.values())} times a "
                 "duel: every PvP build here keeps its spec's signature talents and casts their spells.")
    if r.get("gear"):
        o.append(f"- **Gear:** {r['gear']} gear, the better of melee and caster gear in its duels.")
    if x["improved"]:
        o.append(f"- Measured on the search's winner; the duel build adds {', '.join(x['improved']['added'])} to it.")
    return o + [""]


def matchups(x):
    _, _, _, fb = records()
    o = ["## Matchups", "", "| Against | Their build | Wins | Health margin |", "|---|---|---|---|"]
    for c, _ in field():
        v = x["by"].get(c)
        if not v:
            continue
        b = fb.get(c) or {}
        their = f"[{b['split']}](https://{b['link']})" if b.get("link") else "-"
        o.append(f"| {c.capitalize()} | {their} | {pct(v[0])}{f' ({pct(v[1])} draws)' if v[1] >= 0.005 else ''} | {round(v[2] * 100):+d} |")
    return o + ["", "**Their build:** the class's most-tagged PvP build on talentsforever.com (the field). **Health margin:** your share of "
                "health left at the end minus theirs, in points, averaged over the duels (above 0: you end healthier).", ""]


def leaves_out(cls, x):
    e = x["blind"]
    if not e:
        return []
    rr = [t for t in RP.rows_of(e, ((records()[2].get("repay") or {}).get(f"{cls}:{x['tree']}"))) if RP.known(cls, t["talent"])][:6]
    if not rr:
        return []
    o = ["## Talents real PvP rates that it leaves out", "",
         "What taking each would change in the duels (points of win rate, its points taken from the build's cheapest talents), and who "
         "rates it:", ""]
    o += [f"- **{t['talent']}** {t['held']} -> {t['rank']}: {RP.pts(t['dwin'])} ({RP.evidence(t)}); {RP.row_link(cls, t['allocation'], 'that build')}"
          for t in rr]
    return o + [""]


def page(cls, x, rank, n):
    held = HOLD.get((cls, x["name"]))
    o = [f"# {x['name']} {cls.capitalize()} — {TITLE}", "", f"[{cls.capitalize()}](../README.md) > [{TITLE}](README.md) > {x['name']}", ""]
    if held:
        o += [f"> **Being checked:** {held}", ""]
    o += [f"**Duel build** {MARK} ({x['split']}) — " + (HELD_LINK if held else f"[open the talent tree]({x['link']})") + f". It wins {pct(x['win'])} of its duels against the "
         f"field, number {rank} of the {n} {cls} specs.", ""]
    b = x["bg"]
    if b:
        o += [f"**Battleground version** ({RP.split_of(cls, b['allocation'])}) — "
              + (HELD_LINK if held else f"[open the talent tree]({RS.tf_link(cls, b['allocation'])})") + ": "
              f"the duel build with {', '.join(f'**{t}**' for t in b['added'])} put back, talents for escapes, defense and control that "
              f"duels undervalue. It wins {abs(b['dwin']) * 100:.1f} points {'fewer' if b['dwin'] < 0 else 'more'} of its duels. Judged "
              "by duels only: no battleground is simulated yet.", ""]
    else:
        o += ["**Battleground version:** the same build (no talent duels undervalue fits within a point of its win rate).", ""]
    o += plays(cls, x) + matchups(x) + leaves_out(cls, x)
    lim = ["## Limits", "",
           "- The duel lab: level-60 one-against-one duels in an open field (no line of sight, no terrain), dungeon-blue gear, no "
           "consumables, racials or trinkets, 240 duels a matchup with both start orders; the lab's AI against the lab's AI. A model of "
           "stated assumptions, not a measurement."]
    cv = caveat(cls)
    if cv:
        lim.append(f"- {cv}")
    o += lim + ["", "More: [the research page](../research/pvp/README.md) (every tree's search, the blind-spot check, the never-cast "
                "talents) and [every matchup of the field](../../_reference/pvp-matchups.md)."]
    mac = (ROOT / cls / "macros.md").exists()
    if mac:
        o += ["", "**Macro ideas:** [every spec's macros](../macros.md), with the keys each one frees."]
    return o + ["", "---", foot(), ""]


def foot():
    ex = records()[2]
    return (f"*Generated by `_reference/data/duellab/render_pvp_pages.py` on {TODAY} from the duel lab's records (the newest: "
            f"{ex.get('date') or 'round 1'}). Do not hand-edit.*")


def write(cls, out=None):
    """<class>/pvp/ (or <out>/<class>/pvp/, a draft): emptied, then the index and one page per tree with a record, or the community's
    pages for a class in pvp-community.json. Returns the pages written."""
    d = (pathlib.Path(out) / cls / "pvp") if out else ROOT / cls / "pvp"
    rr = rows(cls)
    if d.exists():
        for old in d.glob("*.md"):
            old.unlink()
    if PC.has(cls):
        d.mkdir(parents=True, exist_ok=True)
        return write_community(cls, d)
    if not rr:
        return []
    d.mkdir(parents=True, exist_ok=True)
    out = []
    for i, x in enumerate(rr, 1):
        p = d / f"{x['slug']}.md"
        p.write_text("\n".join(page(cls, x, i, len(rr))) + "\n", encoding="utf-8")
        out.append(p)
    idx = [f"# {cls.capitalize()} — {TITLE}", "", f"[{cls.capitalize()}](../README.md) > {TITLE}", "",
           "Each spec's best build in this project's duel lab. Every page has the duel build, a battleground version, how it plays, its "
           "matchups and what it leaves out.", ""]
    idx += ranking(cls)
    cv = caveat(cls)
    if cv:
        idx += [cv, ""]
    idx += [f"No spec is marked recommended: duels between the lab's AI in an open field are a model of PvP, not PvP, and battlegrounds "
            f"are not simulated. {MARK}: a build searched in the duel lab.", ""]
    if (ROOT / cls / "macros.md").exists():
        idx += ["**Macro ideas:** [every spec's macros](../macros.md), with the keys each one frees.", ""]
    idx += ["---", foot(), ""]
    (d / "README.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    return out + [d / "README.md"]




# ---------------------------------------------------------------------------------------------- the community's builds (2026-12-07)
# The user, 2026-12-07: "lean more heavily on community agreed builds and what people like and then why they like them"; the method
# approved the same day (_reference/pvp-community-method-draft.md; lead: "PvP specialist's build"). A class in pvp-community.json gets
# community pages: the agreed build and why people take its talents lead, the duel lab adds one note, and the lab's own best build
# stays on the research page. Classes not yet read keep the duel-lab pages above.

CTITLE = "PvP"


def kind_label(k):
    return ((PC.load().get("kinds") or {}).get(k) or {}).get("label", k)


def who(srcs, cls=None):
    """The sources a reason names; a source that is not counted carries "(not counted)" (the Delegator, 2026-12-07)."""
    if not srcs:
        return "no source gives one: ours"
    if cls is None:
        return "; ".join(srcs)
    counted = [s["name"] for s in PC.sources(cls) if s.get("counted") and not s.get("errors")]
    base = {n.split(" (")[0] for n in counted}

    def mark(n):
        if n.startswith(("every", "ours", "most")) or any(n.startswith(b) for b in base):
            return n
        return n + " (not counted)"
    return "; ".join(mark(n) for n in srcs)


def talent_rows(cls, spec, rows, m, single=False):
    """Talent rows grouped by the hand-kept reasons: [(talents text, count text, why, who)]. single (the flex): one row a talent with
    its own reason, highest count first (the Delegator, 2026-12-07)."""
    rs = PC.reasons(cls, spec)
    if single:
        own = PC.own_reasons(cls, spec)
        order = list(dict.fromkeys(v[2] for v in rs.values()))
        out = []
        for n, k, rr in rows:
            r = own.get(n) or rs.get(n)
            out.append((-k, order.index(rs[n][2]) if n in rs else len(order),
                        (f"**{n}** {rr}", f"{k} of {m}", r[0] if r else "No source says why.", who(r[1], cls) if r else "-")))
        return [t[2] for t in sorted(out, key=lambda t: (t[0], t[1]))]
    out, seen = [], set()
    for n, k, rr in rows:
        if n in seen:
            continue
        r = rs.get(n)
        group = [x for x in rows if r and x[0] in r[2]] if r else [(n, k, rr)]
        seen |= {x[0] for x in group}
        names = ", ".join(f"**{x[0]}** {x[2]}" for x in group)
        counts = sorted({x[1] for x in group}, reverse=True)
        out.append((names, " or ".join(f"{c} of {m}" for c in counts), r[0] if r else "No source says why.", who(r[1], cls) if r else "-",
                    r[2] if r else None))
    # in the order the reasons are kept (the defensive chain, the burst, the control ... : what a reader looks for first)
    order = list(dict.fromkeys(v[2] for v in rs.values()))
    out.sort(key=lambda t: order.index(t[4]) if t[4] in order else len(order))
    return [t[:4] for t in out]


def lab_row(cls, spec):
    return next((x for x in rows(cls) if x["tree"] == spec), None)


def community_lab(cls, spec, a):
    """The duel lab's note under a community page."""
    ev = PC.evals()
    x = lab_row(cls, spec)
    same = ev.get(f"lab:{cls}:{spec}")
    if x and same and same.get("link") == x["link"]:   # the lab build duelled with the community's: same code, fights and seeds
        x = {**x, "win": same["win"], "by": same["by"], "same_day": same["date"]}
    o = ["## The duel lab's note", "",
         "This project's duel lab (level-60 duels between its own AI, an open field; a model, not PvP) no longer picks the build. What it "
         "says about the community's:", ""]
    c = PC.load()["classes"][cls]
    if c.get("lab_caveat"):
        o += [c["lab_caveat"], ""]
    if ((c.get("specs") or {}).get(spec) or {}).get("lab_rotation"):
        o += [c["specs"][spec]["lab_rotation"], ""]
    if ((c.get("specs") or {}).get(spec) or {}).get("lab_skip"):   # the lab cannot play these builds as built: no number (own-rotation rule)
        return ["## The duel lab's note", "", c["specs"][spec]["lab_skip"], ""]
    builds = [s for s in a["counted"] + [s for s in PC.sources(cls, spec) if s.get("variant") and s.get("flat")]]
    measured = [(s, ev[s["link"]]) for s in builds if s["link"] in ev]
    if measured:
        o += ["| Build | Source | Duels won against the field | Easiest | Hardest |", "|---|---|---|---|---|"]
        for s, e in sorted(measured, key=lambda se: -se[1]["win"]):
            by = sorted(e["by"].items(), key=lambda kv: -kv[1][0])
            o.append(f"| [{s['split']}]({s['link']}) | {s['name']}{' (' + s['variant'] + ')' if s.get('variant') else ''} | "
                     f"{pct(e['win'])} | {by[0][0].capitalize()} {pct(by[0][1][0])} | {by[-1][0].capitalize()} {pct(by[-1][1][0])} |")
        o += ["", f"240 duels a matchup on each of two seeds against the field (each class's most-tagged PvP build on talentsforever.com). "
              "A few points between builds is within what the lab's AI can tell apart; battlegrounds are not simulated.", ""]
    else:
        o += ["- The community's builds have not been duelled in the lab yet.", ""]
    if x:
        n = PC.lab_note(cls, spec, x["duel"], RP.rows_of(x["blind"], ((records()[2].get("repay") or {}).get(f"{cls}:{spec}"))) if x["blind"] else [])
        o.append(f"- **The lab's own duel build:** {x['split']}, {pct(x['win'])} of duels"
                 + (f" (duelled on {x['same_day']} with the builds above, on the same fights and seeds) " if x.get("same_day") else " ")
                 + f"([open the talent tree]({x['link']}); every tree's search is on [the research page](../research/pvp/README.md)).")
        L = a.get("lead") or (a["counted"][0] if a["counted"] else None)
        le = ev.get(L["link"]) if L else None
        if le:
            gaps = sorted(((c, x["by"][c][0] - le["by"][c][0]) for c in x["by"] if c in le["by"]), key=lambda kv: -abs(kv[1]))
            big = [(c, d) for c, d in gaps if abs(d) >= 0.10][:4]
            if big:
                o.append(f"- **Where the two differ** (the lab's build first, then the {L['name']} build): " + ", ".join(
                    f"the {c} {pct(x['by'][c][0])} and {pct(le['by'][c][0])}" for c, d in big)
                         + ". Against the rest of the field they are within 10 points. The lab's AI plays every build the same way; whether "
                         "the gap holds in real play is open.")
                cause = ((PC.load()["classes"][cls].get("specs") or {}).get(spec) or {}).get("lab_cause")
                ahead = "the lab's build" if float(x["win"]) >= le["win"] else f"the {L['name']} build"   # the side that wins more duels overall
                o.append(f"- **What wins those duels for {ahead}:** {cause or 'cause not examined.'}")
        if n["agrees"]:
            o.append("- **It agrees on:** " + ", ".join(t for t, *_ in n["agrees"]) + ".")
        if n["leaves_out"]:
            o.append("- **It leaves out:** " + ", ".join(f"{t} ({k} of {n['m']} sources take {rr}; it takes {got})" for t, k, rr, got in n["leaves_out"])
                     + ". Where these are escapes, defensives or control (the lab's blind spots, which it values least), the community's choice "
                     "stands with no cost shown" + ("; the others carry their measured cost below." if n["measured"] else "."))
        if n["measured"]:
            o.append("- **Measured in duels, as options only:** " + "; ".join(f"{r['talent']} {r['held']} -> {r['rank']}: {RP.pts(r['dwin'])} points of wins"
                                                                         for r in n["measured"]) + ".")
        if n["extras"]:
            o.append("- **It takes what no source takes:** " + ", ".join(n["extras"]) + ".")
    return o + [""]


def community_page(cls, spec):
    a = PC.agreement(cls, spec)
    c = PC.load()["classes"][cls]
    sp = (c.get("specs") or {}).get(spec) or {}
    name = sp.get("title") or SM.spec_name(cls, spec)
    o = [f"# {name} {cls.capitalize()} — {CTITLE}", "", f"[{cls.capitalize()}](../README.md) > [{CTITLE}](README.md) > {name}", ""]
    if sp.get("intro"):
        o += [sp["intro"], ""]
    m = a["m"]
    if a["status"] == "agreed":
        L = a["lead"]
        top, ntop = a["shapes"].most_common(1)[0]
        o += [f"**The community's build: {L['name']}'s {L['split']}** — [open the talent tree]({L['link']})."
              + (f" Written before the {L['before']} changes." if L.get("before") else "")
              + (f" Dated {L['sameday']}, the day of the changes: not known whether written before or after." if L.get("sameday") else "")
              + (f" Page modified after the {L['modified_after']} changes: not known whether the build was revised." if L.get("modified_after") else ""), ""]
        if a["split_shape"]:
            o += [f"{m} counted Forever sources, no two with the same split: they agree on the core below, not on one build. With no "
                  f"shared split, the most PvP-focused source leads ({L['name']}, {kind_label(L['kind'])}, {L['date']})."
                  + (f" Against what most sources take, it has {', '.join(a['lead_misses'])}." if a["lead_misses"] else ""), ""]
        else:
            o += [f"{top} is the shape {ntop} of the {m} counted Forever sources take; within it the most PvP-focused source leads "
                  f"({L['name']}, {kind_label(L['kind'])}, {L['date']})."
                  + (f" Against what most sources take, it has {', '.join(a['lead_misses'])}." if a["lead_misses"] else ""), ""]
        nps = PC.near_pairs(a)
        if nps:   # an agreement that rests on near copies says so (the Delegator, 2026-12-07)
            o[-2] += (" Of the " + str(m) + " counted builds, " + "; ".join(f"{x}'s and {y}'s are near copies of each other ({k} point{'s' if k > 1 else ''} apart)"
                                                    for x, y, k in nps)
                      + f": the agreement rests on {m - len(nps)} distinct builds, not {m}.")
        after = [s for s in a["counted"] if L.get("before") and s.get("after")]   # only the author's text shows "written after"
        if after:
            o += [("The only counted build written after the " if len(after) == 1 else "The counted builds written after the ")
                  + f"{L['before']} changes: " + ", ".join(f"{s['name']}'s [{s['split']}]({s['link']})" for s in after) + ".", ""]
        if sp.get("see_also"):
            o += [sp["see_also"], ""]
        o += ["## What the sources agree on", "", "Why people take each talent, in our words, with who says so. A rank range means the "
              "sources differ on the rank.", "", f"**Core: all {m}.**", "", "| Talents | Why people take them | Who says so |", "|---|---|---|"]
        o += [f"| {t} | {w} | {s} |" for t, _, w, s in talent_rows(cls, spec, a["core"], m)] + [""]
        if a["near"]:
            o += [f"**Near-core: {m - 1} of {m}.**", ""]
            o += [f"- {t}: {w} ({s})" for t, _, w, s in talent_rows(cls, spec, a["near"], m)] + [""]
        if a["flex"]:
            o += ["**Flex, with the count:**", ""]
            o += [f"- {t} ({cnt}): {w} ({s})" for t, cnt, w, s in talent_rows(cls, spec, a["flex"], m, single=True)] + [""]
    else:
        o += [f"**Thin: {m} counted Forever source{'s' if m != 1 else ''}, no agreed build.** "
              + ("Both are shown; neither leads. " if m == 2 else "It is shown; one source does not make a lead. " if m == 1 else "They are shown; none leads. ") +
              "This page is checked again as guides appear.", ""]
        if a["core"] and m >= 2:
            o += ["**What they share:** " + ", ".join(f"{n} {rr}" for n, _, rr in a["core"]) + ".", ""]
        if sp.get("split_note"):
            o += [sp["split_note"], ""]
        if sp.get("shared_note"):
            o += [sp["shared_note"], ""]
        if sp.get("see_also"):
            o += [sp["see_also"], ""]
    o += ["## The builds", "", "| Source | Kind | Date | Build | What it is for | Counted |", "|---|---|---|---|---|---|"]
    for s in PC.sources(cls, spec) + [s for s in PC.sources(cls) if not s.get("spec")]:
        bld = f"[{s['split']}]({s['link']})" if s.get("flat") and not s.get("errors") else (s.get("split") or "-")
        what = s.get("variant") or s.get("for") or s.get("section") and f"its PvP section, \"{s['section']}\"" or s.get("note") or "-"
        if PC.copies(cls, s["id"]):
            what += f"; also posted by {', '.join(PC.copies(cls, s['id']))}"
            first = min((x for x in PC.sources(cls) if x.get("copy_of") == s["id"] and len(x.get("date") or "") == 10), key=lambda x: x["date"], default=None)
            if first and first["date"] < (s.get("date") or "9"):
                what += f" (the same build was first posted there on {first['date']}" + (", during the beta, before the 2026-11-04 launch)" if first["date"] < "2026-11-04" else ")")
        if a["near_copies"].get(s["id"]):
            what += "; near copy of " + ", ".join(f"{n}'s ({k} point{'s' if k > 1 else ''} moved)" for n, k in a["near_copies"][s["id"]])
        if s.get("before"):
            what += f"; written before the {s['before']} changes"
        if s.get("sameday"):
            what += f"; dated {s['sameday']}, the day of the changes: not known whether written before or after"
        if s.get("modified_after"):
            what += (f"; page modified after the {s['modified_after']} changes" + (f" ({s['after_change']})" if s.get("after_change") else "")
                     + ": not known whether the build was revised")
        if s.get("after"):
            what += f"; written after the {s['after']} changes ({s['after_text']})"
        cnt = ("yes" if s.get("counted") and not s.get("errors") else
               f"no: {'; '.join(s['errors'])}" if s.get("errors") else f"no: {s.get('why_not', 'shown only')}")
        o.append(f"| [{s['name']}]({s['url']}) | {kind_label(s['kind'])} | {s['date']} | {bld} | {what} | {cnt} |")
    o += [""]
    if sp.get("table_note"):
        o += [sp["table_note"], ""]
    if c.get("not_read"):
        o += ["Not read: " + " ".join(c["not_read"]), ""]
    if sp.get("modes"):
        o += ["## By mode", ""] + [f"- {x}" for x in sp["modes"]] + [""]
    o += ["## Since the sources were written", ""] + [f"- {h}" for h in c.get("hotfixes") or []]
    verdict = " ".join(x for x in (c.get("hotfix_verdict"), sp.get("hotfix_note")) if x)   # a spec's own note: what touches its builds
    o += ([f"", verdict] if verdict else []) + [""]
    o += community_lab(cls, spec, a)
    o += ["## Limits", "",
          f"- The sources were read on {c['checked']} and decoded against the live talent trees (client {c['client']}); each counted build "
          "is legal there. A community build is what players recommend, not a measurement; no simulator plays battlegrounds.",
          "- Talentsforever.com's popular list carries no mode, so it is no PvP source on its own.", "",
          "More: [the research page](../research/pvp/README.md) (the duel lab's searches and checks) and "
          "[every matchup of the field](../../_reference/pvp-matchups.md)."]
    if (ROOT / cls / "macros.md").exists():
        o += ["", "**Macro ideas:** [every spec's macros](../macros.md), with the keys each one frees."]
    return o + ["", "---", community_foot(cls), ""]


def community_foot(cls):
    return (f"*Generated by `_reference/data/duellab/render_pvp_pages.py` on {TODAY} from `_reference/data/pvp-community.json` (sources "
            f"read {PC.load()['classes'][cls]['checked']}) and the duel lab's records. Do not hand-edit.*")


def community_index(cls, prefix=""):
    """The class's specs, the agreed ones first; the duel lab's note is on each page, never a number here (the Delegator, 2026-12-07:
    a bare win rate on the index reads as a verdict from the method the user demoted)."""
    o = ["| Spec | The community's build | Sources | The duel lab |", "|---|---|---|---|"]
    sps = PC.load()["classes"][cls].get("specs") or {}
    ev = PC.evals()
    specs = sorted(PC.specs(cls), key=lambda sp: PC.agreement(cls, sp)["status"] != "agreed")
    for spec in specs:
        a = PC.agreement(cls, spec)
        slug = SM.spec_slug(cls, spec)
        if a["status"] == "agreed":
            L = a["lead"]
            e = ev.get(L["link"])
            o.append(f"| [{(sps.get(spec) or {}).get('title') or SM.spec_name(cls, spec)}]({prefix}{slug}.md) | [{L['name']}'s {L['split']}]({L['link']}) | "
                     + ("core agreed, no shared split" if a["split_shape"] else "agreed") + f", {a['m']} counted | "
                     + ("not played as built" if (sps.get(spec) or {}).get("lab_skip") else "note on the page" if e else "not duelled yet") + " |")
        else:
            o.append(f"| [{(sps.get(spec) or {}).get('title') or SM.spec_name(cls, spec)}]({prefix}{slug}.md) | thin: " + ", ".join(f"[{s['split']}]({s['link']})" for s in a["counted"])
                     + f" | {a['m']} counted | " + ("not played as built" if (sps.get(spec) or {}).get("lab_skip") else "note on the page") + " |")
    return o + [""]


def write_community(cls, d):
    out = []
    for spec in PC.specs(cls):
        p = d / f"{SM.spec_slug(cls, spec)}.md"
        p.write_text("\n".join(community_page(cls, spec)) + "\n", encoding="utf-8")
        out.append(p)
    c = PC.load()["classes"][cls]
    idx = [f"# {cls.capitalize()} — {CTITLE}", "", f"[{cls.capitalize()}](../README.md) > {CTITLE}", "",
           "The builds the community agrees on, and why people take them. A spec with fewer than three Forever sources is marked thin: "
           f"its builds are shown and none leads. Sources read {c['checked']}.", ""]
    idx += community_index(cls)
    if c.get("index_note"):
        idx += [c["index_note"], ""]
    idx += ["The duel lab's own builds and every tree's search are on [the research page](../research/pvp/README.md). No spec is "
            "marked recommended.", ""]
    if (ROOT / cls / "macros.md").exists():
        idx += ["**Macro ideas:** [every spec's macros](../macros.md), with the keys each one frees.", ""]
    idx += ["---", community_foot(cls), ""]
    (d / "README.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    return out + [d / "README.md"]


def main():
    args = sys.argv[1:]
    out = None
    if "--draft" in args:   # (2026-12-07: rendered drafts for the Delegator's read, outside the class folders)
        i = args.index("--draft")
        out, args = args[i + 1], args[:i] + args[i + 2:]
    only = args
    for cls in RP.CLASSES:
        if only and cls not in only:
            continue
        ps = write(cls, out)
        print(f"{cls}: {len(ps)} PvP pages")


if __name__ == "__main__":
    main()
