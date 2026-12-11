"""The guide re-export of 2026-12-11 against the pushed one (4c0c71e6), for the Delegator: second choices that changed item, changed
number only, or went to "not raced", each with its cause (today's list rules: gear_tables.why_out on the old item; else the F1
ranking moved it); thirds added; and the check that no Pre-BiS second, third, fallback or no-auction pick has a raid, world-boss or
summoned-lord source as the source the reader shows first.

    python _reference/data/deep-runs/r1210/guide_diff_1211.py <old guide json>      writes deep-runs/r1210/guide-diff-1211.md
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
KEY = {"easy_prebis": "dungeon", "true_prebis": "prebis", "true_bis": "bis"}
RAIDISH = ("Abyssal lord", "Abyssal duke", "(a world boss)", "Onyxia", "Molten Core", "Hyjal Summit", "Barrow Deeps")


def records(g):
    """{(class, spec, list, block, slot): record} over every block of every list (base, sides, no-PvP)."""
    out = {}
    for cls, specs in g["lists"].items():
        for spec, lists in specs.items():
            for lk, lst in lists.items():
                if not isinstance(lst, dict):
                    continue
                for sl, r in (lst.get("slots") or {}).items():
                    out[(cls, spec, lk, "", sl)] = r
                for side, blk in (lst.get("sides") or {}).items():
                    for sl, r in blk.items():
                        out[(cls, spec, lk, side, sl)] = r
                for sl, r in (lst.get("nopvp") or {}).items() if isinstance(lst.get("nopvp"), dict) else []:
                    out[(cls, spec, lk, "nopvp", sl)] = r
    return out


def gkey(lk, block):
    return KEY[lk] + (f"-{block}" if block else "")


o_, n_ = records(OLD), records(NEW)
c = collections.Counter()
rows = []
for k, nr in n_.items():
    orr = o_.get(k)
    if orr is None:
        c["record new"] += 1
        continue
    os_, ns_ = orr.get("second"), nr.get("second")
    if os_ and ns_:
        if os_["items"] != ns_["items"]:
            w = G.why_out(gkey(k[2], k[3]), os_["items"][0]) if len(os_["items"]) == 1 else None
            cause = w or "the F1 ranking (best measurement) put another item first"
            c[f"second changed item: {cause.split(' (')[0] if cause.startswith('not in ') else cause}"] += 1
            rows.append(f"{'|'.join(x for x in k if x)}: {os_['items']} -> {ns_['items']} ({cause})")
        elif abs(os_["gap_pct"] - ns_["gap_pct"]) > 1e-9:
            c["second changed number only"] += 1
        else:
            c["second unchanged"] += 1
    elif os_ and not ns_:
        w = G.why_out(gkey(k[2], k[3]), os_["items"][0]) if len(os_["items"]) == 1 else None
        c[f"second gone to not raced: {(w or 'no eligible candidate left').split(' (')[0]}"] += 1
        rows.append(f"{'|'.join(x for x in k if x)}: {os_['items']} -> not raced ({w or 'no eligible candidate left'})")
    elif ns_ and not os_:
        c["second new (was not raced)"] += 1
    if nr.get("third"):
        c["third present"] += 1
    if orr.get("fallback") and not nr.get("fallback"):
        c["fallback gone"] += 1

bad = []
checked = collections.Counter()
for k, r in n_.items():
    if KEY[k[2]] == "bis":
        continue
    for field in ("second", "third", "second_no_auction", "fallback"):
        x = r.get(field)
        for i in (x or {}).get("items") or []:
            if not i:
                continue
            checked[field] += 1
            w = G.why_out(gkey(k[2], k[3]), i)
            it = NEW["items"].get(str(i)) or {}
            first = next((s for s in it.get("sources") or [] if s.get("side") in (None, k[3] if k[3] in ("alliance", "horde") else None)),
                         (it.get("sources") or [{}])[0]) if it.get("sources") else {}
            words = (first.get("page_text") or first.get("text") or "")
            if w or first.get("kind") == "world_boss" or any(t in words for t in RAIDISH):
                bad.append(f"{'|'.join(x for x in k if x)} {field} {it.get('name')} ({i}): {w or words[:120]}")

o = ["# The guide re-export of 2026-12-11 against 4c0c71e6's", "", "| change | records |", "|---|---|"]
o += [f"| {a} | {b} |" for a, b in sorted(c.items())]
o += ["", f"Pre-BiS picks checked (second, third, no-auction, fallback): {dict(checked)}; failing today's rules or showing a raid, "
      f"world-boss or summoned-lord source first: {len(bad)}", ""] + [f"- {x}" for x in bad]
o += ["", "## Seconds that changed item or went to \"not raced\"", ""] + [f"- {x}" for x in rows]
(HERE / "guide-diff-1211.md").write_text("\n".join(o) + "\n", encoding="utf-8")
print("\n".join(o[:40]))
