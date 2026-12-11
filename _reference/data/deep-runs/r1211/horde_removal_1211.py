"""What an Alliance-only pool rule would take out of the lists (the Delegator, 2026-12-11, for its read before the rule runs; S69: an item
wrongly read as the Horde's would vanish). Every item gear_lists.faction_of gives the Horde that any list takes, with the evidence: the
pinned database's restriction and sources, the client's race mask, item-sources.json's facts, Blizzard's quest API for its quests; its
Alliance stat twin in the same list (same slot, same stats) when there is one; where it is worn (today's mains, the pushed Horde sets, the
tanks' and healers' sets). Read only. -> horde-removal-1211.json, horde-removal-1211.md     python horde_removal_1211.py"""
import argparse, collections, json, os, sys, pathlib
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data", "F:/wow-forever/_reference/data/characters"]
import gear_tiers as GT, gear_lists as GL
import bnet
R = GT.R
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
ctx = GT.rules_ctx(zones, repo)
H = pathlib.Path(__file__).resolve().parent
D = pathlib.Path("F:/wow-forever/_reference/data")
facts = json.load(open(D / "raidsim/item-sources.json", encoding="utf-8")); facts = facts.get("items", facts)
LISTS = ("dungeon", "prebis", "bis", "prebis-rank", "bis-rank")
in_l = {i: [t for t in LISTS if GL.in_list(it, t, ctx)] for i, it in db.items()}
horde = {i for i, it in db.items() if in_l[i] and GL.faction_of(it, ctx) == "Horde"}
ally = {i for i, it in db.items() if in_l[i] and GL.faction_of(it, ctx) == "Alliance"}
stats = lambda it: json.dumps((((it.get("scalingOptions") or {}).get("0") or {}).get("stats") or {}), sort_keys=True) + str(  # noqa: E731
    ((it.get("scalingOptions") or {}).get("0") or {}).get("weaponDamageMin")) + str(it.get("weaponSpeed")) + str(it.get("armorType"))
kindkey = lambda it: (it.get("type"), it.get("armorType"), it.get("weaponType"), it.get("handType"), stats(it),  # noqa: E731
                      json.dumps(it.get("classAllowlist")), json.dumps([e.get("buffId") for e in it.get("itemEffects") or []]))
by = collections.defaultdict(list)
for i in set(db) - horde:
    if in_l[i]:
        by[kindkey(db[i])].append(i)
T = D / "raidsim/gear_sets/forever/tiers"
worn = collections.defaultdict(lambda: collections.defaultdict(list))
for p in sorted(T.glob("*.gear.json")):
    n = p.name.replace(".gear.json", "")
    if n.endswith("alliance"):
        continue
    for x in json.load(open(p, encoding="utf-8"))["items"]:
        if x and x.get("id") in horde:
            worn[x["id"]]["Horde sets" if n.endswith("horde") else "rank sets" if n.endswith("rank") else "no-PvP sets" if n.endswith("nopvp") else "mains"].append(n)
tok, cache = bnet.token("us"), {}
qf = H / "horde-quests-1211.json"
cache = json.load(open(qf, encoding="utf-8")) if qf.exists() else {}
rows = []
for i in sorted(horde, key=lambda i: (-sum(len(v) for v in worn[i].values()), i)):
    it = db[i]
    quests, ev = {}, []
    if it.get("factionRestriction"):
        ev.append(f"the pinned database restricts it to the {'Alliance' if it['factionRestriction'] == 1 else 'Horde'}")
    rm = (ctx["bind"].get(i) or {}).get("races")
    if GL.BT.race_faction(rm):
        ev.append(f"the client's race mask: the {GL.BT.race_faction(rm)}'s")
    for s in it.get("sources") or []:
        k = next(iter(s))
        v = s[k] or {}
        side = {1: "Alliance", 2: "Horde"}.get(v.get("faction", v.get("factionId")), "no side")
        if k == "quest":
            quests[v.get("id")] = v.get("name")
        ev.append({"quest": f"quest {v.get('id')} {v.get('name')} ({side})", "soldBy": f"sold by {v.get('npcName')} ({side})",
                   "rep": f"reputation {v.get('repFactionId')} at {GL.RANKS.get(v.get('repLevel'), v.get('repLevel'))} ({side})", "pvp": "PvP listing"}.get(k, f"{k} ({side})"))
    for f in (facts.get(str(i)) or {}).get("facts") or []:
        nm = f.get("name")
        sd = {1: "Alliance", 2: "Horde", 3: "both"}.get(f.get("side"), "no side given")
        if f.get("kind") == "quest":
            qid = f.get("quest") or f.get("id")
            if qid:
                quests.setdefault(qid, nm)
            ev.append(f"Wowhead: quest {qid or ''} {nm} ({sd})")
        else:
            ev.append(f"Wowhead: {f.get('kind')} {nm or ''} ({sd})")
    api = []
    for q in quests:
        if str(q) not in cache:
            st, js = bnet.get("us", tok, f"/data/wow/quest/{q}", "static-forever-us")
            rq = (js.get("requirements") or {}) if st == 200 else {}
            cache[str(q)] = {"status": st, "title": js.get("title"), "faction": (rq.get("faction") or {}).get("type") if isinstance(rq.get("faction"), dict) else rq.get("faction"),
                             "races": [r.get("name") for r in rq.get("races") or []], "items": [x.get("item", {}).get("id") for x in ((js.get("rewards") or {}).get("items") or {}).get("choice_of") or []] +
                             [x.get("item", {}).get("id") for x in ((js.get("rewards") or {}).get("items") or {}).get("items") or []]}
        c = cache[str(q)]
        api.append(f"Blizzard's quest API, {q} {c['title'] or quests[q]}: " + (f"faction {c['faction']}" if c["faction"] else f"races {', '.join(c['races'])}" if c["races"] else f"no faction asked" if c["status"] == 200 else f"not there (HTTP {c['status']})"))
    tw = [j for j in by[kindkey(it)] if set(in_l[i]) <= set(in_l[j]) or set(in_l[i]) & set(in_l[j])]
    twa = [j for j in tw if j in ally]
    rows.append({"id": i, "name": it["name"], "slot": it.get("type"), "lists": in_l[i], "evidence": ev + api, "api": [cache[str(q)] for q in quests],
                 "twin": [{"id": j, "name": db[j]["name"], "side": GL.faction_of(db[j], ctx)} for j in (twa or tw)][:3],
                 "worn": {k: v for k, v in worn[i].items()}})
qf.write_text(json.dumps(cache, indent=1) + "\n", encoding="utf-8")
(H / "horde-removal-1211.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
W = [r for r in rows if r["worn"]]
print(len(rows), "Horde items in the lists;", len(W), "worn;", sum(1 for r in W if r["twin"]), "of those with a twin")
for r in W:
    print(f"- {r['name']} ({r['id']}) twin {[(t['name'], t['side']) for t in r['twin']]} | " + "; ".join(r["evidence"]) + " | " + "; ".join(f"{k}: {len(v)}" for k, v in r["worn"].items()))
