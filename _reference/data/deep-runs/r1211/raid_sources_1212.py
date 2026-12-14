"""raidsim/raid-sources.json from the Wowhead Forever reads of 2026-12-12 (raid_sources_1211.py on the re-read before stage B, the same pages and rule) (the raids' bosses, each item's drop count over the boss's kills), by
the Delegator's rule: True BiS only with a counted drop that cannot be Classic's.
  wh-npc-1212.txt   "<npc> <name> <item>:<count>/<kills> ..." (Wowhead's boss pages)
  wh-item-1212.txt  "<item> <npc> <name> <count>/<kills>"     (the item pages, for bosses with no page read)
  wh-quest-1211.txt "<quest> <token> <piece> <piece> ..."     (the tokens' quests and what they give)"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
READ = "2026-12-12"
ONY_KILLS = 161   # Onyxia's Forever kills on Wowhead Forever, 2026-12-12 (130 on 2026-12-11, 23 on 2026-12-10); her page counts Classic's drops over 37,824
RS = HERE.parents[1] / "raidsim"
db = {x["id"]: x for x in json.load(open(pathlib.Path.home() / ".wow-forever-tools/wowsims-forever/assets/database/db.json", encoding="utf-8"))["items"]}
zones = json.load(open(HERE / "raid-zones-1212.json", encoding="utf-8"))
HY, BD, ONY = "Hyjal Summit", "The Barrow Deeps", "Onyxia's Lair"
BARROW = {271413, 260152, 259866, 259867, 259902, 259904, 259907}
TEST = {HY: "a Forever-only raid: a looted kill and a drop counted", BD: "a Forever-only raid: a looted kill and a drop counted",
        ONY: "Onyxia is Classic's too: only a drop counted over her Forever kills passes (23 on 2026-12-10, 130 on 2026-12-11, 161 on 2026-12-12, after the raid opened on 2026-12-09); her page counts Classic's drops over 37,824 apart"}
items, shared = {}, []


def drop(iid, npc, boss, count, kills):
    it = db.get(iid)   # 17xxx-18xxx: Classic raid items, named by hand in the reads
    raid = ONY if npc == 10184 else BD if npc in BARROW or iid in zones["barrow_deeps_16871"] else HY   # (2026-12-12) the zone page decides a trash drop
    if not it:
        return
    if raid == ONY and kills != ONY_KILLS:   # (2026-12-12) a count over Classic's kills, not Forever's
        return
    old = items.get(str(iid))
    seen = count >= 1 and kills >= 1
    if old and (old["seen"] or not seen):
        return
    items[str(iid)] = {"name": it["name"], "raid": raid, "boss": boss, "npc": npc, "count": f"{max(count, 0)} of {kills} kills", "kind": "onyxia" if raid == ONY else "new_raid",
                       "seen": seen, "test": TEST[raid] if seen else "no drop counted", "read": READ}


for line in (HERE / "wh-npc-1212.txt").read_text(encoding="utf-8").splitlines():
    w = line.split()
    at = next((i for i, x in enumerate(w) if ":" in x and "/" in x), len(w))
    for x in w[at:]:
        i, r = x.split(":")
        c, k = r.split("/")
        drop(int(i), int(w[0]), " ".join(w[1:at]).replace(" (2)", ""), int(c), int(k))
f = HERE / "wh-item-1212.txt"
for line in f.read_text(encoding="utf-8").splitlines() if f.exists() else []:
    w = line.split()
    c, k = w[-1].split("/")
    drop(int(w[0]), int(w[1]), " ".join(w[2:-1]), int(c), int(k))
tokens = {}
f = HERE / "wh-quest-1211.txt"
for line in f.read_text(encoding="utf-8").splitlines() if f.exists() else []:
    w = line.split()
    for p in w[2:]:
        if int(p) in db:
            tokens.setdefault(int(p), []).append((int(w[1]), int(w[0])))
TOK = {}
for line in (HERE / "wh-npc-1212.txt").read_text(encoding="utf-8").splitlines():
    w = line.split()
    for x in w:
        if ":" in x and "/" in x:
            i, r = x.split(":")
            c, k = r.split("/")
            TOK[int(i)] = (w[0], " ".join(y for y in w[1:] if ":" not in y), int(c), int(k))
for p, ts in tokens.items():
    t, q = max(ts, key=lambda x: (TOK.get(x[0]) or (0, 0, -1, 0))[2])
    npc, boss, c, k = TOK[t]
    raid = ONY if npc == "10184" else HY
    items[str(p)] = {"name": db[p]["name"], "raid": raid, "boss": boss, "npc": int(npc), "count": f"its token (item {t}) {max(c, 0)} of {k} kills", "kind": "onyxia" if raid == ONY else "new_raid",
                     "seen": c >= 1, "test": f"its token passes: {TEST[raid]}; Wowhead Forever's quest {q} gives the piece for the token", "read": READ}
# Tier 1 (2026-12-11, the Delegator's yes): the helms, shoulders and boots of the 18 sets. A token's counted drop, Wowhead's Forever tier guide
# (34806: a token becomes a Tier 1 piece through Loren Ravenlock's quest near the Hyjal summit; the class groups; Blizzard's quest API has the same groups on the quests of all six slots, with no faction asked, r1211/tier1-quests-1211.json) and one group read on a
# token's own page (279034: hunter, mage, druid). Assumed: each token gives its class's set piece of that slot; a class with several sets
# picks one. Gloves, legs and chests stay out (no counted token).
GROUP = {**dict.fromkeys((3, 8, 11), 0), **dict.fromkeys((2, 4, 5), 1), **dict.fromkeys((1, 7, 9), 2)}   # Warden, Sentinel, Harbinger
T1 = {1: ([279031, 279032, 279033], "Corrupted Helm", "the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire)"),
      3: ([279028, 279029, 279030], "Corrupted Pauldrons", "the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme)"),
      10: ([279040, 279041, 279042], "Corrupted Boots", "an Everfrost Sample and Gandling's Signet Ring (Scholomance)")}
GN = ("the Warden", "the Sentinel", "the Harbinger")
n1 = 0
for i, it in db.items():
    if 280450 <= i <= 281003 and it.get("setId") and it.get("type") in T1 and str(i) not in items:
        ids, word, extra = T1[it["type"]]
        g = GROUP[it["classAllowlist"][0]]
        npc, boss, c, k = TOK[ids[g]]
        raid = ONY if npc == "10184" else HY
        items[str(i)] = {"name": it["name"], "raid": raid, "boss": boss, "npc": int(npc), "count": f"its token {c} of {k} kills", "kind": "onyxia" if raid == ONY else "new_raid",
                         "seen": c >= 1, "token": ids[g], "test": f"its token passes: {TEST[raid]}; the piece by Wowhead's tier guide (34806); the exact piece per token not confirmed on an item or quest page",
                         "words": f"{word} of {GN[g]} from {boss} ({raid}; {f"{100 * c / k:.0f}%" if k >= 50 else f"seen in {c} of {k} kills"}), turned in to Loren Ravenlock, Hyjal, with {extra}", "read": READ}
        n1 += 1
print("Tier 1 pieces by their tokens:", n1)
# the rest the database or the zone pages name for these raids, with no count: not seen yet
znames = {z["id"]: z["name"] for z in json.load(open(pathlib.Path.home() / ".wow-forever-tools/wowsims-forever/assets/database/db.json", encoding="utf-8")).get("zones", [])}
RAIDZ = {"Hyjal Summit": HY, "The Barrow Deeps": BD, "Barrow Deeps": BD, "Onyxia's Lair": ONY}
listed = {i: HY for i in zones["hyjal_summit_16597"]} | {i: BD for i in zones["barrow_deeps_16871"]}
for i, it in db.items():
    for s in it.get("sources") or []:
        z = znames.get((s.get("drop") or {}).get("zoneId"))
        if z in RAIDZ:
            listed.setdefault(i, RAIDZ[z])
    if 280450 <= i <= 281003 and str(i) not in items:
        listed.setdefault(i, HY)
for i, raid in listed.items():
    if i in db and str(i) not in items and i > 200000:   # (a Classic random green on a zone page is no raid item)
        items[str(i)] = {"name": db[i]["name"], "raid": raid, "boss": "boss not named", "npc": None, "count": "none", "kind": "onyxia" if raid == ONY else "new_raid",
                         "seen": False, "test": "no drop counted", "read": READ}
# an item another source gives too (Valiant's Waistguard: Pix Xizzix; the shaman's Tempest's Weapons quest) is that source's: no "not seen" row
other = json.load(open(RS / "item-sources.json", encoding="utf-8"))["items"]
for i in [i for i, v in items.items() if not v["seen"]]:
    src = [s for s in db[int(i)].get("sources") or [] if znames.get((s.get("drop") or {}).get("zoneId")) not in RAIDZ]
    if src or set((other.get(i) or {}).get("kinds") or []) - {"onyxia", "new_raid"}:
        print("another source, left out:", i, items[i]["name"])
        del items[i]
# the crafted Tier 1 gloves, shoulders and boots (2026-12-11, the Delegator): their patterns need more than Friendly with Guardians of Hyjal and a
# specialization in the slot, and none has been listed in the user's auction history: not seen, until one is (re-checked before stage B and
# each morning, essence_crafts_1211.py). The legs (Friendly, "Friendly Advice") are in: 8 of the 18 were listed.
ess = json.load(open(HERE / "essence-crafts-1212.json", encoding="utf-8"))
listed_ah = {c["item"] for c in ess["crafts"] if c["craft_seen"] or c["pattern_seen"]}
n2 = 0
for i, it in db.items():
    if it.get("limitCategory") == 708 and it.get("type") != 9 and i not in listed_ah:
        items[str(i)] = {"name": it["name"], "raid": HY, "boss": "Aisarra Nightmeadow's pattern", "npc": None, "count": "none", "kind": "new_raid", "seen": False,
                         "test": "the pattern needs an unread standing with Guardians of Hyjal and a specialization; none listed in the auction history", "read": READ}
        n2 += 1
print("crafted Tier 1 pieces not seen:", n2)
json.dump({"note": "The live raids' items (Hyjal Summit, The Barrow Deeps, Onyxia's Lair) as Wowhead Forever showed them on 2026-12-12 (re-read before stage B); seen = a drop counted by the "
                   "test named (the Delegator's rule of 2026-12-11). Onyxia: her Wowhead page counts each drop over Forever's kills (161 on 2026-12-12; 130 on 2026-12-11, 23 on 2026-12-10) or over Classic's 37,824; only the first pass. gear_lists.raid_sources reads it; made by deep-runs/r1211/raid_sources_1211.py.",
           "items": dict(sorted(items.items(), key=lambda x: int(x[0])))}, open(RS / "raid-sources.json", "w", encoding="utf-8", newline="\n"), indent=1)
import collections
print(collections.Counter((v["raid"], v["seen"]) for v in items.values()))
multi = [(i, v["name"], db[int(i)].get("sources")) for i, v in items.items() if v["seen"] and any((s.get("drop") or {}).get("zoneId") and znames.get(s["drop"]["zoneId"]) not in RAIDZ for s in db[int(i)].get("sources") or [])]
print("seen here and elsewhere:", multi)
print("not gear-typed:", [v["name"] for i, v in items.items() if not db[int(i)].get("type")])
