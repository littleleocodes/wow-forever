"""The community's PvP builds (2026-12-07; the user: "lean more heavily on community agreed builds and what people like and then why
they like them"; method approved 2026-12-07 with the lead rule "PvP specialist's build": _reference/pvp-community-method-draft.md).

Reads the hand-kept pvp-community.json and works out what the pages show, per class and spec:
- every source's build decoded from its talentsforever.com version-12 link onto forever-talents/ and checked legal at 60 (strict: a
  build that does not fit the live trees is refused, never mapped by guess);
- the shape (the split most counted builds take), the core (talents every counted build takes), the near-core (all but one, from 4
  counted builds on) and the flex (the rest, with counts), each with its rank range;
- the lead: within the most common shape, the build from the most PvP-focused named source (kinds.lead: specialist, then guide, then
  fan; an aggregator is counted and never leads; ties: the newer source); a spec with fewer than 3 counted builds is "thin" and has no
  lead;
- the duel lab's note: the lab's duel build against the community's core (agrees, leaves out, takes what no source takes), the
  measured points of the blind-spot check for the talents it leaves out, and the community builds' own duels
  (duellab/community-eval.json, written by duellab/community_eval.py) when measured on the same links.
render_pvp_pages.py renders it.
"""
import collections
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "pvp-community.json"
EVAL = HERE / "duellab" / "community-eval.json"
THIN_BELOW = 3     # counted builds a spec needs to be "agreed"
NEAR_COPY = 2      # points moved (half the summed rank differences) up to which a counted build is a "near copy" of another
# The blind spots (method section 5, the Delegator's read of 2026-12-07): a talent whose PvP value the stats model's class audit files
# under one of these kinds (defense, escape, control, resistance, movement, stealth, dispel) is one the lab cannot value in a duel; the
# page shows no measured cost for it.
BLIND_KINDS = ("defensive", "escape", "kite", "stun", "stick", "resist", "avoid", "move", "stealth", "dispel", "antiheal")
NEAR_FROM = 4      # counted builds from which "all but one" is a near-core
VERSION = "12"     # talentsforever.com's code version our talent order follows (render_start_here.TF_CODE_VERSION)

_cache = {}


def load():
    if "src" not in _cache:
        _cache["src"] = json.load(open(SRC, encoding="utf-8")) if SRC.exists() else {"classes": {}, "kinds": {}}
    return _cache["src"]


def has(cls):
    return cls in load()["classes"]


def trees(cls):
    return json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8"))["trees"]


def decode(cls, link):
    """A talentsforever.com version-12 link -> {talent: ranks}. Raises ValueError when it does not fit the live trees."""
    body = link.rstrip("/").split("/")[-1]
    segs = body.split("-")
    trs = trees(cls)
    if segs[-1] != VERSION or len(segs) != len(trs) + 1:
        raise ValueError(f"{link}: not a version-{VERSION} code with {len(trs)} trees")
    out = {}
    for tr, digits in zip(trs, segs[:-1]):
        if len(digits) > len(tr["talents"]):
            raise ValueError(f"{link}: {len(digits)} digits for {tr['name']}, which has {len(tr['talents'])} talents")
        for t, d in zip(tr["talents"], digits):
            if not d.isdigit() or int(d) > t["maxRank"]:
                raise ValueError(f"{link}: {d} in {t['name']} (rank cap {t['maxRank']})")
            if int(d):
                out[t["name"]] = int(d)
    return out


def legal(cls, flat):
    """The validator's errors for a level-60 build (an empty list: legal)."""
    import validate_builds as VB
    tree_of = {t["name"]: tr["name"] for tr in trees(cls) for t in tr["talents"]}
    alloc = {}
    for n, k in flat.items():
        alloc.setdefault(tree_of[n], []).append([n, k])
    errs = VB.validate_build(VB.load_forever()[cls], {"allocation": alloc}, "community") or []
    if sum(flat.values()) != 51:
        errs = list(errs) + [f"{sum(flat.values())} points, not 51"]
    return errs


def split(cls, flat):
    tree_of = {t["name"]: tr["name"] for tr in trees(cls) for t in tr["talents"]}
    pts = collections.Counter()
    for n, k in flat.items():
        pts[tree_of[n]] += k
    return "/".join(str(pts.get(tr["name"], 0)) for tr in trees(cls))


def tree_order(cls):
    """{talent: (tree index, row, position)} for sorting talents as the calculator shows them."""
    return {t["name"]: (i, t.get("row", 0), j) for i, tr in enumerate(trees(cls)) for j, t in enumerate(tr["talents"])}


def sources(cls, spec=None):
    """The class's sources (each with "flat", "split" and "errors" when it has a link), optionally one spec's."""
    c = load()["classes"][cls]
    out = []
    for s in c["sources"]:
        if spec and s.get("spec") != spec:
            continue
        s = dict(s)
        if s.get("link"):
            try:
                s["flat"] = decode(cls, s["link"])
                s["errors"] = legal(cls, s["flat"])
            except ValueError as e:
                s["flat"], s["errors"] = None, [str(e)]
            if s["flat"]:
                s["split"] = split(cls, s["flat"])
        # the class's last tuning: a source dated before it is "written before the <date> changes"; a spec its tuning left alone
        # sets its own "changed_on" (null: nothing to mark)
        ch = ((c.get("specs") or {}).get(s.get("spec")) or {}).get("changed_on", c.get("changed_on"))
        # by build first (the Delegator, 2026-12-07): with the class's "changed_talents" listed, a build is marked only when it holds
        # one of them; the spec's date is the fallback for a source with no build
        if c.get("changed_talents") and s.get("flat"):
            ch = c.get("changed_on") if any(s["flat"].get(t) for t in c["changed_talents"]) else None
        # three states (the Delegator, 2026-12-07): only the author's own text shows a build written after the change ("after_text");
        # text with the old numbers ("before_change") or an earlier date shows it written before; a page dated or modified after the
        # change ("after_change": its modified time) shows the page touched, not the build revised; the day itself is not known
        d = s.get("date") or ""
        if not ch:
            pass
        elif s.get("after_text"):
            s["after"] = ch
        elif s.get("before_change") or (len(d) == 10 and d < ch):
            s["before"] = ch
        elif s.get("flat") and (s.get("after_change") or (len(d) == 10 and d > ch)):   # a source with no build has nothing to revise
            s["modified_after"] = ch
        elif d == ch:
            s["sameday"] = ch
        if s.get("copy_of"):   # an identical build counts once, under its origin (the Delegator, 2026-12-07)
            s["counted"] = False
            s["why_not"] = f"the same build as {source_name(cls, s['copy_of'])}'s, counted there"
        out.append(s)
    return out


def source_name(cls, sid):
    return next((s["name"] for s in load()["classes"][cls]["sources"] if s["id"] == sid), sid)


def copies(cls, sid):
    """The names of the sources that post the same build as `sid` (its copies)."""
    return [s["name"] for s in load()["classes"][cls]["sources"] if s.get("copy_of") == sid]


def moved(a, b):
    return sum(abs(a.get(n, 0) - b.get(n, 0)) for n in set(a) | set(b)) // 2


def blind(row):
    """True when a blind-spot row (render_pvp_research.rows_of) is a talent the lab cannot value: its class audit kind is in BLIND_KINDS."""
    return any(s.startswith("stats model:") and any(k in s for k in BLIND_KINDS) for s in row.get("sources") or [])


def specs(cls):
    """The specs the class's sources cover, in the class's tree order, then the named hybrids ("Hybrid A/B", spec_modes.HYBRID_NAMES;
    the Delegator, 2026-12-07: a hybrid the community agrees on gets its own page when its builds leave out a tree's signature spell)."""
    have = {s.get("spec") for s in load()["classes"][cls]["sources"] if s.get("spec")}
    return [tr["name"] for tr in trees(cls) if tr["name"] in have] + sorted(h for h in have if h.startswith("Hybrid "))


def kind_rank(k):
    v = (load().get("kinds") or {}).get(k) or {}
    return v.get("lead")


def range_text(ranks):
    lo, hi = min(ranks), max(ranks)
    return f"{lo}" if lo == hi else f"{lo}-{hi}"


def agreement(cls, spec):
    """The spec's agreement: {"counted", "status", "shapes", "core", "near", "flex", "lead", "lead_misses", "refused"}. Each talent row:
    (talent, takers, rank range)."""
    ss = sources(cls, spec)
    refused = [s for s in ss if s.get("counted") and s.get("errors")]
    counted = [s for s in ss if s.get("counted") and s.get("flat") and not s.get("errors")]
    m = len(counted)
    shapes = collections.Counter(s["split"] for s in counted)
    takers = collections.defaultdict(list)
    for s in counted:
        for n, k in s["flat"].items():
            takers[n].append(k)
    order = tree_order(cls)
    rows = sorted(((n, len(v), range_text(v)) for n, v in takers.items()), key=lambda r: (-r[1], order.get(r[0], (9, 9, 9))))
    core = [r for r in rows if r[1] == m]
    near = [r for r in rows if m >= NEAR_FROM and r[1] == m - 1]
    flex = [r for r in rows if r[1] < (m - 1 if m >= NEAR_FROM else m)]
    status = "agreed" if m >= THIN_BELOW else "thin"
    split_shape = status == "agreed" and max(shapes.values()) == 1   # an agreed core, but no two builds with the same split
    lead, misses = None, []
    if status == "agreed":
        # the most common shape; shapes tied on the count are one pool (no shape is "most common" then), so the rule's second step,
        # the most PvP-focused source, decides among all of them
        for cnt in sorted(set(shapes.values()), reverse=True):
            tied = {sh for sh, c in shapes.items() if c == cnt}
            elig = [s for s in counted if s["split"] in tied and kind_rank(s["kind"]) is not None]
            if elig:
                lead = sorted(elig, key=lambda s: (kind_rank(s["kind"]), [-int(x) for x in s["date"].split("-")]))[0]
                break
        if lead:
            for n, k, rr in core + near:
                c = collections.Counter(takers[n])
                usual = max(c, key=lambda r: (c[r], r))   # the rank most takers take (a tie: the higher)
                got = lead["flat"].get(n, 0)
                if got == 0:
                    misses.append(f"no {n}")
                elif got < usual:
                    misses.append(f"{n} at {got} (most take {usual})")
    if status == "agreed" and lead is None:   # (no counted source of a kind that may lead: shown as thin, no lead)
        status = "thin"
    near_copies = {}
    for s in counted:
        for o in counted:
            if o is not s and 0 < moved(s["flat"], o["flat"]) <= NEAR_COPY:
                near_copies.setdefault(s["id"], []).append((o["name"], moved(s["flat"], o["flat"])))
    return {"counted": counted, "m": m, "status": status, "shapes": shapes, "core": core, "near": near, "flex": flex,
            "takers": dict(takers), "lead": lead, "lead_misses": misses, "refused": refused, "near_copies": near_copies,
            "split_shape": split_shape}


def reasons(cls, spec):
    """{talent: (why, [sources])} from the hand-kept reasons (a cluster's reason serves each of its talents)."""
    c = load()["classes"][cls]
    sp = (c.get("specs") or {}).get(spec) or {}
    out = {}
    # the class's common reasons first (ours, from the tooltips, for talents no source explains); the spec's own win
    for r in (c.get("common_reasons") or []) + (sp.get("reasons") or []):
        for t in r["talents"]:
            out[t] = (r["why"] + (f" *Changed since:* {r['changed']}" if r.get("changed") else ""), r.get("sources") or [],
                      tuple(r["talents"]))
    return out


def own_reasons(cls, spec):
    """{talent: (why, [sources])} from the reasons that name one talent alone (the spec's first, then the class's common ones): a flex
    line gives its talent's own reason, not its cluster's (the Delegator, 2026-12-07)."""
    c = load()["classes"][cls]
    sp = (c.get("specs") or {}).get(spec) or {}
    out = {}
    for r in (sp.get("reasons") or []) + (c.get("common_reasons") or []):
        if len(r["talents"]) == 1 and r["talents"][0] not in out:
            out[r["talents"][0]] = (r["why"] + (f" *Changed since:* {r['changed']}" if r.get("changed") else ""), r.get("sources") or [])
    return out


def near_pairs(a):
    """The counted builds that are near copies of each other: [(name, name, points moved)], each pair once."""
    ids = {s["id"]: s["name"] for s in a["counted"]}
    out, seen = [], set()
    for sid, lst in a["near_copies"].items():
        for n, k in lst:
            key = frozenset((ids[sid], n))
            if key not in seen:
                seen.add(key)
                out.append((ids[sid], n, k))
    return out


def evals():
    """duellab/community-eval.json: {link: {"win", "J", "by", "seeds", ...}} (community_eval.py)."""
    if "eval" not in _cache:
        _cache["eval"] = (json.load(open(EVAL, encoding="utf-8")) if EVAL.exists() else {}).get("builds", {})
    return _cache["eval"]


def lab_note(cls, spec, lab_flat, blind_rows=None):
    """The duel lab's duel build against the community's agreement: {"agrees", "leaves_out", "extras", "measured"}. blind_rows: the
    blind-spot check's rows for the tree ([{"talent", "held", "rank", "dwin", ...}])."""
    a = agreement(cls, spec)
    m = a["m"]
    agrees, leaves = [], []
    for n, k, rr in a["core"] + a["near"]:
        got = lab_flat.get(n, 0)
        lo = min(a["takers"][n])
        (agrees if got >= lo else leaves).append((n, k, rr, got))
    extras = sorted((n for n in lab_flat if n not in a["takers"]), key=lambda n: tree_order(cls).get(n, (9, 9, 9)))
    measured = []
    for r in blind_rows or []:
        if any(r["talent"] == n for n, *_ in leaves) and not blind(r):
            measured.append(r)
    return {"m": m, "agrees": agrees, "leaves_out": leaves, "extras": extras, "measured": measured}
