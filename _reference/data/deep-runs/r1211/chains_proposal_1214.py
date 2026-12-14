"""The quest-chain steps (full E): a proposal of the data GearCheck's chain block reads (the Delegator, 2026-12-14; the picture approved by
the user: F:/wow-addons/docs/mockups/gearcheck-layout-and-list-filter-v1.html section 4).

    python _reference/data/deep-runs/r1211/chains_proposal_1214.py [--out FILE]

Per chain, one per class and side, its ordered steps ending at the chain's last quest. A step is one quest, or several alternatives of
which one is done (Components of Importance: four quests of one exclusive group; the class's Just Compensation and Anthion's Parting Words
are one quest each per class and side, so the class's own is taken). Steps come from Classic's quest links (cmangos classic-db dump:
PrevQuestId, NextQuestInChain, ExclusiveGroup), walked backwards from the last quest through every prerequisite, not only the first: the
Levels files' `chain` field follows one link and stops at 25 (In Search of Anthion has no PrevQuestId; Just Compensation names it as its
NextQuestInChain). Forever keeps Classic's quest ids for this chain (8921, 8922, 8929 and 8997 are in Blizzard's Forever quest API,
characters/cache/quests-forever-us.json). Counting: a step's number is its place in the list, the reward quest included; "done" counts
steps one of whose quests the game reports finished; the sign reads done/total, the hover "Step total of total: you have done N"."""
import argparse
import collections
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
RAW = DATA / "raw" / "2026-11-09-cmangos-classic-db-c33f90b8e"
CLASSES = {1: "warrior", 2: "paladin", 4: "hunter", 8: "rogue", 16: "priest", 64: "shaman", 128: "mage", 256: "warlock", 1024: "druid"}
ALLIANCE, HORDE = 77, 178            # Classic's race masks for the two sides
SIDE_CLASSES = {"alliance": [c for c in CLASSES if c != 64], "horde": [c for c in CLASSES if c != 2]}   # Classic: no Alliance shaman, no Horde paladin
# (the Delegator, 2026-12-14; the user's rule of 12-11, "no Horde lists at all") the export carries the Alliance chains only; `side` stays
# in the shape. --horde writes both sides, for research.
EXPORT_SIDES = ("alliance",)
LAST = "Saving the Best for Last"


def load():
    Q = {int(r["quest"]): r for r in csv.DictReader(open(RAW / "quests.csv", encoding="utf-8"))}
    G = {int(r["quest"]): r for r in csv.DictReader(open(RAW / "quest_geo.csv", encoding="utf-8"))}
    N = {(r["kind"], r["id"]): r["name"] for r in csv.DictReader(open(RAW / "source_names.csv", encoding="utf-8"))}
    return Q, G, N


def fits(r, cls, side):
    c, races = int(r["required_classes"] or 0), int(r["required_races"] or 0)
    mask = ALLIANCE if side == "alliance" else HORDE
    return (c == 0 or c & cls) and (races == 0 or races & mask)


def chain(Q, G, last):
    """Every quest the last one needs, in an order where each comes after what it needs."""
    into = collections.defaultdict(list)
    for q, g in G.items():
        n = int(g["next_in_chain"] or 0)
        if n:
            into[n].append(q)
    order, seen = [], set()

    def back(q):
        if q in seen:
            return
        seen.add(q)
        p = abs(int(G[q]["prev"] or 0))
        for x in ([p] if p else []) + [x for x in into.get(q, []) if x != p]:
            back(x)
        order.append(q)
    back(last)
    return order


def steps_of(Q, G, N, cls, side):
    last = next(q for q, r in Q.items() if r["title"] == LAST and fits(r, cls, side) and int(r["required_classes"] or 0) == cls)
    qs = [q for q in chain(Q, G, last) if fits(Q[q], cls, side)]
    # alternatives: quests with one title whose prerequisite is the same quest (an exclusive group, or the four routes after it)
    groups, out = collections.OrderedDict(), []
    for q in qs:
        g = G[q]
        key = (Q[q]["title"], abs(int(g["prev"] or 0)) if Q[q]["title"] not in ALT_BY_TITLE else 0)
        groups.setdefault(key, []).append(q)
    for (title, _), ids in groups.items():
        g = G[ids[0]]
        kills = {str(q): [who(N, "c:" + c) for c in dict.fromkeys(x.split(":")[1] for x in (G[q]["objectives"] or "").split(";")
                                                               if x.startswith("c:"))] for q in ids}
        out.append({"quests": ids, "name": title, "level": int(Q[ids[0]]["quest_level"] or 0),
                    **({"kills": {q: [{"id": k["id"], "name": k["name"]} for k in v] for q, v in kills.items() if v}}
                       if any(kills.values()) else {}),
                    "giver": who(N, g["starts"]), "hand_in": who(N, g["ends"]),
                    # (Addons, 2026-12-14) no "both": QuestWay drops a quest whose side differs from the character's (Leveling.lua:519);
                    # a both-sides step carries no side, here and in `quests` (one rule everywhere)
                    **({"side": side} if int(Q[ids[0]]["required_races"] or 0) in (ALLIANCE, HORDE) else {})})
    return last, out


# Titles whose quests are alternatives (one of them is done): four routes, each its own quest after its own Components of Importance
ALT_BY_TITLE = {"Components of Importance", "The Left Piece of Lord Valthalak's Amulet", "More Components of Importance",
                "The Right Piece of Lord Valthalak's Amulet"}


_AL = {}


def levels_places():
    """The Levels builder's own places and names (characters/addon_levels.py), so a step's giver reads as a Levels file's quest does."""
    if not _AL:
        import sys
        sys.path[:0] = [str(DATA / "characters"), str(DATA)]
        import addon_levels as AL
        d = AL.dump()
        _AL.update(places=AL.Places(d), cname={int(r["Entry"]): r["Name"] for r in d["creature_template"]},
                   gname={int(r["entry"]): r["name"] for r in d["gameobject_template"]})
    return _AL


def who(N, code):
    """{type, id, name, zone, map, x, y} or {..., zone, dungeon} of a quest's giver or hand-in, by the Levels builder's rule."""
    if not code:
        return None
    k, i = code.split(":")[:2]
    t, i = {"c": "npc", "o": "object", "i": "item"}.get(k, k), int(i)
    L = levels_places()
    pl = L["places"]
    name = (L["cname"] if t == "npc" else L["gname"]).get(i) or N.get((k, str(i)))
    w = pl.where((pl.spawn if t == "npc" else pl.gspawn).get(i)) if t in ("npc", "object") else None
    if not w and i in IN_DUNGEON:
        w = {"zone": IN_DUNGEON[i][0], "dungeon": IN_DUNGEON[i][1], "basis": IN_DUNGEON[i][2]}
    return dict({"type": t, "id": i, "name": name}, **(w or {}))


# Classic's dump has no spawns inside dungeons: the two givers of the chain who stand in one, from the quest that sends you there
# (to be confirmed by each NPC's Wowhead Forever page before the file ships)
IN_DUNGEON = {16031: ("Stratholme", "stratholme", "Dead Man's Plea (8945, a dungeon quest) asks you to find her there"),
              16073: ("Blackrock Spire", "blackrock-spire", "Mea Culpa, Lord Valthalak (8995) summons him in Upper Blackrock Spire")}


def summon_after(chain):
    """{boss npc id: the chain's quest ids that summon or kill it}: a summon drop's source is {"kind": "drop", "npc": boss, "chain": id,
    "after": the first of them} (the Delegator with Addons, 2026-12-14: no `summon` field inside a chain; Kormok after 8969, Valthalak
    after 8995). `after` is the boss's quest in the route's first step that names it."""
    out = {}
    for st in chain["steps"]:
        for q, ks in (st.get("kills") or {}).items():
            for k in ks:
                out.setdefault(k["id"], int(q))
    return out


def check(doc):
    """The six points Addons' converter checks (2026-12-14), on a Levels-shaped document {chains, quests, npcs, items}: problems, [] when
    clean."""
    probs = []
    chains, quests, npcs = doc.get("chains") or {}, doc.get("quests") or {}, doc.get("npcs") or {}
    for cid, c in chains.items():
        st = c.get("steps") or []
        if c.get("total") != len(st):
            probs.append(f"{cid}: total {c.get('total')} != {len(st)} steps")
        for i, s in enumerate(st, 1):
            for q in s.get("quests") or []:
                if str(q) not in quests:
                    probs.append(f"{cid} step {i}: quest {q} is not in quests")
                elif (quests[str(q)].get("side") or s.get("side")) == "both" or s.get("side") == "both":
                    probs.append(f"{cid} step {i}: quest {q} carries side both")
            for q, ks in (s.get("kills") or {}).items():
                for k in ks:
                    n = npcs.get(str(k["id"]))
                    if not n:
                        probs.append(f"{cid} step {i}: kill {k['id']} is not in npcs")
                    elif not n.get("dungeon"):
                        probs.append(f"{cid} step {i}: kill {k['id']} has no dungeon in npcs")
        if not st or c.get("last") not in (st[-1].get("quests") or []):
            probs.append(f"{cid}: last {c.get('last')} is not in the final step")
    for iid, it in (doc.get("items") or {}).items():
        for src in it.get("sources") or []:
            cid = src.get("chain")
            if cid is None:
                continue
            if cid not in chains:
                probs.append(f"item {iid}: chain {cid} is not in chains")
            elif src.get("after") is not None and src["after"] not in {q for s in chains[cid]["steps"] for q in s["quests"]}:
                probs.append(f"item {iid}: after {src['after']} is not a quest of {cid}")
    return probs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HERE / "chains-proposal-1214.json"))
    ap.add_argument("--horde", action="store_true")
    a = ap.parse_args()
    Q, G, N = load()
    chains = {}
    for side, cl in SIDE_CLASSES.items():
        if side not in EXPORT_SIDES and not a.horde:
            continue
        for cls in cl:
            last, st = steps_of(Q, G, N, cls, side)
            chains[f"tier-0.5|{CLASSES[cls]}|{side}"] = {"name": "Tier 0.5", "class": CLASSES[cls], "side": side, "last": last,
                                                         "total": len(st), "steps": st}
    for c in chains.values():
        c["summon_after"] = {str(k): v for k, v in summon_after(c).items()}   # for the export's drop sources; not shipped as a field
    # the check on the block alone (quests and npcs come with the Levels file in the full E): total, last, no side "both"
    own = check({"chains": chains, "quests": {str(q): {} for c in chains.values() for s in c["steps"] for q in s["quests"]},
                 "npcs": {str(k["id"]): {"dungeon": "?"} for c in chains.values() for s in c["steps"]
                          for ks in (s.get("kills") or {}).values() for k in ks}})
    print("check:", own or "clean")
    json.dump({"made": "2026-12-14", "source": "cmangos classic-db dump c33f90b8e (quest links); Forever keeps the quest ids",
               "counting": "total = the steps, the last quest included; done = steps with one of their quests completed",
               "chains": chains}, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for k, c in chains.items():
        print(k, c["total"], "steps")
    k0 = next(iter(chains))
    for i, s in enumerate(chains[k0]["steps"], 1):
        gv = s["giver"] or {}
        print(f"  {i:2d}. {s['name']} ({'/'.join(map(str, s['quests']))}) · {gv.get('name')}, {gv.get('zone')} [{s.get('side', '-')}]")


if __name__ == "__main__":
    main()
