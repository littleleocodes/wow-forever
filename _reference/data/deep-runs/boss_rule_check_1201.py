"""The boss rule's eligibility diff against the audit session's conditions (2026-12-01 ~14:xx): the carry may go on its own only if the 8
named items leave True Pre-BiS and Easy eligibility, the lords' 2 stay eligible for True BiS, the world bosses' 6 are eligible for nothing,
Nokhor's and the Colossi's facts are no source, and no other item changes eligibility or kind. Reads m1125/elig-pre-boss-1201.json and
elig-post-boss-1201.json; writes m1125/elig-boss-rule-1201.json and prints a ten-line summary; exit 1 when anything differs."""
import json
import pathlib
import sys

M = pathlib.Path(__file__).resolve().parent / "m1125"
pre = json.load(open(M / "elig-pre-boss-1201.json", encoding="utf-8"))["rows"]
post = json.load(open(M / "elig-post-boss-1201.json", encoding="utf-8"))["rows"]
LORDS = {"20682", "20685"}
WB6 = {"14975", "14982", "15442", "15680", "15687", "15989"}
WAR = {15818, 15740, 15741, 15742}
moves, kinds = {}, {}
for k in set(pre) | set(post):
    a, b = pre.get(k) or {}, post.get(k) or {}
    if sorted(a.get("eligible") or []) != sorted(b.get("eligible") or []):
        moves[k] = {"name": b.get("name") or a.get("name"), "before": sorted(a.get("eligible") or []), "after": sorted(b.get("eligible") or [])}
    if a.get("kinds") != b.get("kinds"):
        kinds[k] = {"name": b.get("name") or a.get("name"), "before": a.get("kinds"), "after": b.get("kinds")}
problems = []
for k in LORDS | WB6:
    el = sorted((post.get(k) or {}).get("eligible") or [])
    if any(e.startswith(("prebis", "dungeon")) for e in el):
        problems.append(f"{k} {post[k]['name']}: still eligible for {[e for e in el if e.startswith(('prebis', 'dungeon'))]}")
for k in LORDS:
    if not any(e.startswith("bis") for e in (post.get(k) or {}).get("eligible") or []):
        problems.append(f"{k}: not eligible for True BiS")
for k in WB6:
    if (post.get(k) or {}).get("eligible"):
        problems.append(f"{k}: eligible for {post[k]['eligible']}")
# Nokhor's and the Colossi's facts are no source: no post kind names them as a source kind
src = json.load(open(pathlib.Path(__file__).resolve().parents[1] / "raidsim" / "item-sources.json", encoding="utf-8"))["items"]
war_names = {f.get("name") for r in src.values() for f in r.get("facts") or [] if f.get("npc") in WAR}
for k, r in post.items():
    for kind, detail in r.get("kinds") or []:
        if kind not in ("event",) and any(str(detail).startswith(n) for n in war_names if n):
            problems.append(f"{k} {r['name']}: {kind} from {detail}")
others_moved = sorted(set(moves) - LORDS - WB6)
# a kind change is expected only on the named items and on items whose only change is a war boss's fact becoming "event"
def war_only(k):
    a = (pre.get(k) or {}).get("kinds") or []
    b = (post.get(k) or {}).get("kinds") or []
    if len(a) != len(b):
        return False
    return all(x == y or (y[0] == "event" and any(str(y[1]).startswith(n) for n in war_names if n)) for x, y in zip(a, b))
others_kinds = sorted(k for k in set(kinds) - LORDS - WB6 if not war_only(k))
if others_moved:
    problems.append(f"other items changed eligibility: {[(k, moves[k]['name']) for k in others_moved][:20]}")
if others_kinds:
    problems.append(f"other items changed kind: {[(k, kinds[k]['name']) for k in others_kinds][:20]}")
out = {"moves": moves, "kind_changes": kinds, "war_only_kind_changes": sorted(set(kinds) - LORDS - WB6 - set(others_kinds)),
       "problems": problems, "ok": not problems}
(M / "elig-boss-rule-1201.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
lines = [f"boss rule diff over {len(post)} items: {len(moves)} eligibility moves, {len(kinds)} kind changes",
         f"the lords' 2: " + "; ".join(f"{post[k]['name']} -> {sorted(post[k]['eligible'])}" for k in sorted(LORDS)),
         f"the world bosses' 6: " + ", ".join(f"{post[k]['name']} {len(post[k]['eligible'])}" for k in sorted(WB6)) + " lists",
         f"kind changes from the war bosses' facts only (event): {len(out['war_only_kind_changes'])} "
         + str([post[k]["name"] for k in out["war_only_kind_changes"]][:8]),
         f"other eligibility moves: {len(others_moved)}", f"other kind changes: {len(others_kinds)}",
         f"problems: {len(problems)}"] + [f"  {p}" for p in problems[:3]] + ["verdict: " + ("AS EXPECTED, the carry may go on" if not problems else "STOP for the audit session")]
print("\n".join(lines[:10]))
sys.exit(0 if not problems else 1)
