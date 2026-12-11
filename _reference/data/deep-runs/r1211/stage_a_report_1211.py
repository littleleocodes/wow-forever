"""Stage A's report for the stop after it (2026-12-11): per damage spec, Easy and True Pre-BiS, the slots that changed against the pushed set, what
the change rests on (the item is new to the list's rules, the old one left them, the old or new item is worth more against a creature type and
no longer counts for it, else the search's choice in today's simulator), and the set's gain in a full raid (remake_gains_1211.py: seeds 1 and 2).
    python stage_a_report_1211.py      -> stage-a-report-1211.md"""
import collections, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]; ROOT = D.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
import gear_lists as GL  # noqa: E402
R = GT.R; R.set_game("forever")
import argparse  # noqa: E402
db, zones = GT.load_db(R.repo_path(argparse.Namespace(repo=None)))[:2]; CTX = GT.rules_ctx(zones, R.repo_path(argparse.Namespace(repo=None)))
pc = {k: v[0] for k, v in json.load(open(H / "pool-change-1211.json")).items()}
# items with an effect the simulator plays since the pushed lists were made (pin 03b1a2c1e, late November; newly-simulated-1211.json)
NEWSIM = {i for i in json.load(open(H / "newly-simulated-1211.json")) if (db.get(i) or {}).get("itemEffects")}
gains = json.load(open(H / "remake-gains-1211.json", encoding="utf-8"))
SL = ["head", "neck", "shoulders", "back", "chest", "wrist", "hands", "waist", "legs", "feet", "ring", "ring", "trinket", "trinket", "main hand", "off hand", "ranged"]
PAIR = [(10, 11), (12, 13)]
nm = lambda i: (db.get(i) or {}).get("name") or ("nothing" if not i else f"item {i}")  # noqa: E731
o, tot = ["# Stage A: what changed against the pushed sets", ""], collections.Counter()
by = collections.defaultdict(list)
for r in gains:
    by[r["class"]].append(r)
for cls, rows in by.items():
    o += [f"## {cls}", ""]
    for r in rows:
        slug = next((p for p in (D / "raidsim/gear_sets/forever/tiers").glob(f"{cls}-*-{r['list']}.gear.json") if False), None)
        rec = next((json.load(open(p, encoding="utf-8")) for p in (D / "raidsim/ml").glob(f"{cls}-*.json") if json.load(open(p, encoding="utf-8")).get("spec") == r["spec"]), None)
        f = ((rec or {}).get("gear") or {}).get(r["list"], {}).get("gear")
        if not f:
            o.append(f"- {r['spec']} {r['list']}: {r.get('note') or 'no record'}"); continue
        new = GT.norm17(json.load(open(ROOT / f, encoding="utf-8"))["items"])
        bp = H / "before/tiers" / pathlib.Path(f).name
        old = GT.norm17(json.load(open(bp, encoding="utf-8"))["items"]) if bp.exists() else [{}] * 17
        a, b = [x.get("id") for x in old], [x.get("id") for x in new]
        for i, j in PAIR:   # two rings or trinkets: order-blind
            if {a[i], a[j]} & {b[i], b[j]} and (a[i] == b[j] or a[j] == b[i]):
                b[i], b[j] = b[j], b[i]
        ch = []
        for i in range(17):
            if a[i] == b[i]:
                continue
            why = []
            if pc.get(f"{b[i]}|{r['list']}", "").startswith("in"):
                why.append("new to the list")
            if a[i] and db.get(a[i]) and GL.ALLIANCE_ONLY and GL.faction_of(db[a[i]], CTX) == "Horde":
                why.append("the old one is the Horde's alone")
            elif a[i] and db.get(a[i]) and GL.long_use(db[a[i]]):
                why.append("the old one's use has a cooldown of 30 minutes or more")
            elif pc.get(f"{a[i]}|{r['list']}") in ("out", "gone") or i in (r.get("repaired_slots") or []):
                why.append("the old one is not in the list now")
            if b[i] in NEWSIM:
                why.append("its effect is simulated since the pushed lists were made")
            if a[i] in NEWSIM:
                why.append("the old one's effect is simulated since then")
            for x, w in ((a[i], "the old one's"), (b[i], "the new one's")):
                if x and db.get(x) and GL.type_conditioned(db[x]):
                    why.append(f"{w} creature-type bonus no longer counts")
            ch.append(f"{SL[i]}: {nm(a[i])} -> {nm(b[i])} ({'; '.join(why) or 'the search'})")
            for w in why or ["the search"]:
                tot[w] += 1
        en = sum(1 for i in range(17) if new[i].get("enchant") != old[i].get("enchant") and a[i] == b[i])
        g = r.get("gain")
        head = f"- **{r['spec']}**, {'Easy' if r['list'] == 'dungeon' else 'True Pre-BiS'}: " + (
            f"{g[0]:+.2%} / {g[1]:+.2%} ({r['kind']})" if g else r.get("kind") or r.get("note"))
        o.append(head + (f"; {len(ch)} slots" + (f", {en} enchants alone" if en else "") if ch or en else ""))
        o += [f"  - {x}" for x in ch]
    o.append("")
o[2:2] = ["Causes over all changed slots: " + ", ".join(f"{k} {v}" for k, v in tot.most_common()) + ".", ""]
(H / "stage-a-report-1211.md").write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n")
print(tot)
