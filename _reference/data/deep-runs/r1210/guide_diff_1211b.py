"""The guide export of 2026-12-11 (second) against the pushed one: the changed second, third, no-auction and fallback choices by rule,
and the checks the Addons session makes on it.

    python _reference/data/deep-runs/r1210/guide_diff_1211b.py <old guide json>      writes deep-runs/r1210/guide-diff-1211b.md
"""
import collections
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
sys.path.insert(0, str(DATA))
import gear_tables as G  # noqa: E402

OLD = json.load(open(sys.argv[1], encoding="utf-8"))
NEW = json.load(open(DATA / "characters" / "addon" / "forever-gear-guide.json", encoding="utf-8"))
F = ("second", "third", "second_no_auction", "fallback")
FN = {"second": "2nd", "third": "3rd", "second_no_auction": "no-auction", "fallback": "stand-in"}


def records(g):
    out = {}
    for cls, specs in g["lists"].items():
        for spec, lists in specs.items():
            for lk, lst in lists.items():
                if not isinstance(lst, dict):
                    continue
                for blk, rs in [("", lst.get("slots") or {})] + list((lst.get("sides") or {}).items()) + [
                        ("nopvp", lst["nopvp"] if isinstance(lst.get("nopvp"), dict) else {}),
                        ("nopvp_slots", lst.get("nopvp_slots") or {})]:
                    for sl, r in rs.items():
                        out[(cls, spec, lk, blk, sl)] = r
    return out


o_, n_ = records(OLD), records(NEW)
bad = []   # what the Delegator's and the Addons session's checks would find
for k in ("vectors", "enchants"):
    if OLD[k] != NEW[k]:
        bad.append(f"{k} differ")
first = [k for k in n_ if k not in o_ and {x: y for x, y in n_[k].items() if x.startswith(('items', 'ench'))} != {x: y for x, y in o_[(k[0], k[1], k[2], '', k[4])].items() if x.startswith(('items', 'ench'))}] + [k for k in o_ if k not in n_ or o_[k]["items"] != n_[k]["items"] or o_[k].get("enchants") != n_[k].get("enchants")]
new_blocks = [k for k in n_ if k not in o_]
moved = [k for k in new_blocks if k[3] not in ("alliance", "horde") or n_[k]["items"] != n_[(k[0], k[1], k[2], "", k[4])]["items"]]
it = NEW["items"]
un = {int(i) for i, r in it.items() if r.get("unavailable")}
aa = [(k, f) for k, r in n_.items() for f in F for i in (r.get(f) or {}).get("items") or [] if i in un]
bb = [k for k, r in n_.items() if r["items"] and r["items"][0] in un and not any(r.get(f) for f in ("second", "fallback"))]
fp = [k for k, r in n_.items() if r["items"] and r["items"][0] in un]
miss = [(k, i) for k, r in n_.items() for x in [r["items"]] + [(r.get(f) or {}).get("items") or [] for f in F] for i in x if str(i) not in it]
side = lambda i: ((it.get(str(i)) or {}).get("needs") or {}).get("side")   # noqa: E731
oit = OLD["items"]


def wrong(g, rec, itm):
    """Choices the viewing faction can't get, by faction, resolved as the reader does (base, the side's record, the no-PvP block)."""
    c = collections.Counter()
    for (cls, spec, lk, blk, sl), r in rec.items():
        if blk != "":
            continue
        for s in ("alliance", "horde"):
            for np in (False, True):
                rr = rec.get((cls, spec, lk, s, sl), r)
                if np:
                    if (cls, spec, lk, "nopvp", sl) not in rec:
                        continue
                    rr = rec[(cls, spec, lk, "nopvp", sl)]
                for f in F:
                    for i in (rr.get(f) or {}).get("items") or []:
                        sd = ((itm.get(str(i)) or {}).get("needs") or {}).get("side")
                        if sd and sd != s:
                            c[(s, "no-PvP" if np else "list", FN[f])] += 1
    return c


wo, wn = wrong(OLD, o_, oit), wrong(NEW, n_, it)
# the causes
cause = collections.Counter()
lines = []
KEY = {"easy_prebis": "dungeon", "true_prebis": "prebis", "true_bis": "bis"}
for k, r in sorted(n_.items()):
    cls, spec, lk, blk, sl = k
    ofac = k not in o_
    b = o_.get(k) or o_.get((cls, spec, lk, "", sl))
    if b is None:
        continue
    dead = {}
    key = KEY[lk] + (f"-{blk}" if blk in ("nopvp", "alliance", "horde") else "")
    nb = b["items"]
    for f in F:
        x, y = (b.get(f) or {}).get("items") or [], (r.get(f) or {}).get("items") or []
        if x == y:
            continue
        why = []
        for i in [j for g in F for j in (b.get(g) or {}).get("items") or []]:
            if G.unavailable(i):
                why.append("a lord's item out")
            elif blk in ("alliance", "horde") and side(i) not in (None, blk):
                why.append("the faction's own choice")
            elif G.why_out(key, i):
                why.append(G.why_out(key, i))
        row_prof = ((it.get(str(nb[0])) or {}).get("needs") or {}).get("profession")
        if not why and row_prof and any(G.bop_craft(i) == row_prof for i in x):
            why.append("the same profession's craft out")
        if not why and any(side(i) is None and ((oit.get(str(i)) or {}).get("needs") or {}).get("side") for i in y):
            why.append("both sides' item (S69)")
        if not why and r["items"] and r["items"][0] in un:
            why.append("a lord row's stored auction reason no longer narrows its choices")
        w = why[0] if why else "moved up: an item ahead of it went out"
        cause[(FN[f], w)] += 1
        nm = lambda l: " + ".join((it.get(str(i)) or oit.get(str(i)) or {}).get("name", str(i)) for i in l) or "-"   # noqa: E731
        lines.append(f"- {cls}|{spec}|{lk}|{blk or 'base'}|{sl} {FN[f]}: {nm(x)} -> {nm(y)} ({w})")
prof = collections.Counter()
for k, r in n_.items():
    for f in F:
        for i in (r.get(f) or {}).get("items") or []:
            if ((it[str(i)].get("needs") or {}).get("profession")):
                prof[(FN[f], it[str(i)]["needs"]["profession"])] += 1
ng = [i for i in it if ((it[i].get("needs") or {}).get("profession")) and not ((oit.get(i) or {}).get("needs") or {}).get("profession") and i in oit]
fps = {i for r in n_.values() for i in r["items"]}
chg = [i for i in it if i in oit and it[i] != oit[i]]
o = ["# The guide export of 2026-12-11 (second) against the pushed one", "",
     f"- items {len(oit)} -> {len(it)}: in {sorted(it[i]['name'] for i in it if i not in oit)}; out {sorted(oit[i]['name'] for i in oit if i not in it)}",
     f"- vectors and enchants: {'identical' if not bad else bad}; first picks or enchants that differ: {len(first)}; records added: {len(new_blocks)} (a faction's own choices), with another first pick: {len(moved)}",
     f"- `unavailable` on {[(i, it[str(i)]['name']) for i in sorted(un)]}; first picks: {len(fp)} records",
     f"- check (a) an unavailable item as 2nd, 3rd, no-auction pick or stand-in: {len(aa)}; check (b) an unavailable first pick with neither 2nd nor stand-in: {len(bb)} {bb}",
     f"- referenced items missing from the items: {len(miss)}",
     f"- `needs.profession` newly on {len(ng)} items: {sorted(it[i]['name'] for i in ng)}; choices that carry it: {dict((' '.join(k), v) for k, v in sorted(prof.items()))}",
     f"- items whose record changed: {len(chg)}; first picks among them: {[(it[i]['name'], [f for f in set(it[i]) | set(oit[i]) if it[i].get(f) != oit[i].get(f)]) for i in chg if int(i) in fps]}", "",
     "## Choices the viewing faction can't get (as the reader resolves them)", "", "| faction | block | choice | before | now |", "|---|---|---|---|---|"]
o += [f"| {' | '.join(k)} | {wo.get(k, 0)} | {wn.get(k, 0)} |" for k in sorted(set(wo) | set(wn))]
o += ["", "## Changed choices by cause", "", "| choice | cause | count |", "|---|---|---|"] + [f"| {a} | {b} | {n} |" for (a, b), n in sorted(cause.items())]
o += ["", "Every one:", ""] + lines
(HERE / "guide-diff-1211b.md").write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n")
print("\n".join(x for x in o if not x.startswith("- ") or "|" not in x[:60])[:6000])
