"""E-lite fatal check (2026-12-14, the Delegator's stage E item; r1211/e-lite-design-1214.md section 4): every item on any list of the
guide export (characters/addon/forever-gear-guide.json: every spec, every list and version, first choices and the 2nd, 3rd, fallback,
2nd without the auction house) is in its class's Levels file (characters/addon/forever-gear-leveling-<class>.json "items"). Also the
first choices alone by list kind (Addons' count of 2026-12-12: Easy 447/651, True Pre-BiS 357/635, True BiS 354/635).
    python _reference/data/deep-runs/r1211/levels_cover_1214.py [--guide FILE] [--levels-dir DIR] [--out FILE] [--fatal]
Prints the counts and the missing items by class with a sample; --out writes the full list (JSON); --fatal exits 1 when any is missing
in a kind the Levels file covers (v1). Named, not fatal (the Delegator's split of 2026-12-14, after Addons read GearCheck 0.11.0: with a
list picked every slot gets its row from the guide, only the leveling view reads Levels): PvP rewards (a PvP item, a battleground's
reputation or quest), raid rewards, world bosses and the Abyssal lords, "outside the Levels file's scope (v1)"; quest-chain rewards
(Tier 0.5 and others), "with the quest-chain steps (full E)"."""
import argparse
import collections
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ADDON = HERE.parents[1] / "characters" / "addon"
ALT = ("second", "third", "fallback", "second_no_auction")


OUT_V1 = "outside the Levels file's scope (v1)"
CHAINS = "with the quest-chain steps (full E)"
FULL_E = "in the full E (new fields)"
RELIC = "with item effects (full E)"
WORLD_PVP = "world PvP (outside v1 scope)"
RELIC_CLASSES = ("druid", "paladin", "shaman")   # their ranged slot holds an idol, libram or totem
FOREVER_ITEM = 200000   # Forever's own item ids start above Classic's
RAW = HERE.parents[1] / "raw" / "2026-11-09-cmangos-classic-db-c33f90b8e"
CLASSIC_CRAFTS = None


CLASSIC_REWARDS = None


def classic_rewards():
    """Every item a Classic quest gives (rewards and choices)."""
    global CLASSIC_REWARDS
    if CLASSIC_REWARDS is None:
        import csv, re
        CLASSIC_REWARDS = {int(x) for r in csv.DictReader(open(RAW / "quests.csv", encoding="utf-8"))
                           for x in re.findall(r"\d+", (r["rewards"] or "") + " " + (r["choices"] or ""))}
    return CLASSIC_REWARDS


CLASSIC_DROPS = None


def classic_drops():
    """Every item some creature drops in Classic's dump (dungeon bosses and the world's mobs): such an item's drop is a v1 kind."""
    global CLASSIC_DROPS
    if CLASSIC_DROPS is None:
        import csv
        CLASSIC_DROPS = {int(r["item"]) for r in csv.DictReader(open(RAW / "dungeon_loot.csv", encoding="utf-8")) if r["source"] == "creature"}
        CLASSIC_DROPS |= {int(r["item"]) for r in csv.DictReader(open(RAW / "mob_loot.csv", encoding="utf-8"))}
    return CLASSIC_DROPS


def classic_crafts():
    global CLASSIC_CRAFTS
    if CLASSIC_CRAFTS is None:
        import csv
        CLASSIC_CRAFTS = {int(r["creates"]) for r in csv.DictReader(open(RAW / "craft_spells.csv", encoding="utf-8")) if r["creates"]}
    return CLASSIC_CRAFTS
PVP_WORDS = ("battleground", "stormpike", "frostwolf", "league of arathor", "defilers", "silverwing", "warsong", "alterac valley",
             "arathi basin", "honor")
RAID_WORDS = ("molten core", "onyxia", "blackwing", "zul'gurub", "ahn'qiraj", "naxxramas", "a raid", "hyjal summit", "the barrow deeps")


def scope(r):
    """None when the Levels file must hold the item (a v1 kind), else the reason it is named instead."""
    ss = r.get("sources") or []
    ks = {s.get("kind") for s in ss}
    t = " ".join((s.get("page_text") or "") + " " + (s.get("text") or "") + " " + (s.get("group") or "") for s in ss).lower()
    if r.get("pvp") or any(w in t for w in PVP_WORDS):
        return OUT_V1 + ": PvP"
    if "world_boss" in ks or "abyssal lord" in t:
        return OUT_V1 + ": a world boss or lord"
    if any(w in t for w in RAID_WORDS):
        return OUT_V1 + ": raid"
    if "chain" in ks:
        return CHAINS
    if "arena grandmaster" in t or "gurubashi arena" in t:   # (the Delegator, 2026-12-14)
        return WORLD_PVP
    # (the Delegator, 2026-12-14: (a) and (b) wait for the full E, whose fields Addons sized: "objects", basis "forever_live", new
    # dungeon entries, a vendor's currency cost)
    if any(w in t for w in ("tribute", "chest of the seven", "dark coffer")):
        return FULL_E + ": a dungeon chest"
    drops = [x for x in ss if x.get("kind") == "drop"]
    if drops and ks <= {"drop", "auction"} and int(r.get("_id") or 0) not in classic_drops():
        return FULL_E + ": a Forever drop (Wowhead Forever's counts; no Classic row)"
    if "undermine reals" in t:
        return FULL_E + ": a vendor's currency"
    if int(r.get("_id") or 0) >= FOREVER_ITEM and ks & {"craft", "quest", "vendor"}:
        return FULL_E + ": a Forever item's craft, quest or vendor"
    # (2026-12-14, E-lite's Horde removal; named for the Delegator at the stop) Classic gives it by a Horde quest only and Forever's
    # own Alliance quest (an id from 90000) gives it too: Skyfury Helm, quest 97169 "The Darkreaver Menace". The guide row holds that
    # quest; the Levels file holds Classic's quests only, so the Horde removal left it no way there until the full E's Forever quests
    qs = [x for x in ss if x.get("kind") == "quest"]
    if qs and ks <= {"quest", "auction"} and all(x.get("side") == "horde" for x in qs if int(x.get("quest_id") or 0) < 90000) \
            and any(x.get("side") in ("alliance", None) and int(x.get("quest_id") or 0) >= 90000 for x in qs):
        return FULL_E + ": a Forever quest for the Alliance (Classic's quest is Horde's)"
    if ks <= {"quest", "auction"} and "quest" in ks and int(r.get("_id") or 0) not in classic_rewards():
        return FULL_E + ": a quest reward Forever changed"   # (Helm of Latent Power: Classic's Darkreaver quest gives Skyfury Helm)
    if ks == {"craft"} and int(r.get("_id") or 0) not in classic_crafts():   # Forever made it a craft (Thunderstrike)
        return FULL_E + ": a craft Forever added"
    return None


def kind(lname):
    return "easy" if lname.startswith("easy") else "true_bis" if lname.startswith("true_bis") or lname.startswith("bis") else \
        "true_prebis" if "prebis" in lname else lname


def walk(lists):
    """(class, spec, list, slot, role, item) for every item the export names."""
    for cls, specs in lists.items():
        for spec, blk in specs.items():
            for lname, L in blk.items():
                if not isinstance(L, dict) or "slots" not in L:
                    continue
                for sl, rec in L["slots"].items():
                    for i in rec.get("items") or []:
                        yield cls, spec, lname, sl, "first", i
                    for a in ALT:
                        for i in (rec.get(a) or {}).get("items") or []:
                            yield cls, spec, lname, sl, a, i


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--guide", default=str(ADDON / "forever-gear-guide.json"))
    ap.add_argument("--levels-dir", default=str(ADDON))
    ap.add_argument("--out")
    ap.add_argument("--fatal", action="store_true")
    a = ap.parse_args()
    g = json.load(open(a.guide, encoding="utf-8"))
    lev = {}
    for cls in g["lists"]:
        f = pathlib.Path(a.levels_dir) / f"forever-gear-leveling-{cls}.json"
        lev[cls] = set(json.load(open(f, encoding="utf-8"))["items"]) if f.exists() else set()
    names = {str(k): v.get("name") for k, v in (g.get("items") or {}).items()}
    miss = collections.defaultdict(dict)
    named = collections.defaultdict(dict)
    first = collections.Counter()
    first_in = collections.Counter()
    seen_first = set()
    for cls, spec, lname, sl, role, i in walk(g["lists"]):
        ok = str(i) in lev[cls]
        if not ok:
            why = scope(dict((g.get("items") or {}).get(str(i)) or {}, _id=i))
            if not why and sl == "ranged" and cls in RELIC_CLASSES:   # (2026-12-04, the Addons session) v1 leaves out a relic whose
                why = RELIC   # whole value is an effect: it scores nothing there; the full E adds them with D's item_effects (the Delegator)
            (named[cls].setdefault(str(i), {"why": why, "where": []})["where"] if why else miss[cls].setdefault(str(i), [])).append(
                f"{spec}|{lname}|{sl}|{role}")
        if role == "first" and (cls, spec, lname, sl, i) not in seen_first:
            seen_first.add((cls, spec, lname, sl, i))
            first[kind(lname)] += 1
            first_in[kind(lname)] += ok
    total = sum(len(v) for v in miss.values())
    nw = collections.Counter(x["why"] for c in named.values() for x in c.values())
    print("named, not fatal:", dict(nw))
    print("first choices in the Levels files, by list kind:", {k: f"{first_in[k]}/{first[k]}" for k in sorted(first)})
    print(f"items of a v1 kind missing from their class's Levels file: {total} (item x class)")
    for cls in sorted(miss):
        s = sorted(miss[cls], key=lambda x: -len(miss[cls][x]))
        print(f"  {cls}: {len(s)}; e.g. " + ", ".join(f"{names.get(x, x)} ({x})" for x in s[:6]))
    if a.out:
        pathlib.Path(a.out).write_text(json.dumps({"first": {k: [first_in[k], first[k]] for k in first}, "missing": miss, "named": named,
                                                   "names": {x: names.get(x) for c in miss for x in miss[c]}},
                                                  indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if a.fatal and total:
        sys.exit(1)


if __name__ == "__main__":
    main()
