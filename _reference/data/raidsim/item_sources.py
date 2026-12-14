"""(p) of the audit session's rulings of 2026-11-24: sources for the items the simulator's database leaves unsourced (outside_lists' finding:
307 items of phase 1, item level 55+, no source our pools accept, no preset vetting them).

Sources of record, in order (the audit session's ruling):
  1. the client's own tables: a spell whose SpellEffect creates the item (Effect 24), its profession from SkillLineAbility; the recipe's
     own source then decides the tier by the lists' rules, else "craft, recipe source not found" (no lower than True Pre-BiS);
  2. Wowhead's Forever item page, read in the user's browser by the audit session (dropped by, sold by, reward from, created by, contained
     in), the live game's data;
  3. Classic's dump, for a Classic id only, and only when (2) does not contradict it.
A guide's source column or a site's list is a pointer, never a source. An item whose page was not read is "not looked up", apart from
"no source found". Writes raidsim/item-sources.json (ids, kinds, places, dates: no page text); gear_opt's pool reads it (ADDED_SOURCES).
    python _reference/data/raidsim/item_sources.py --parse <the saved item pages file>   (and --report)"""
import argparse
import datetime
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "item-sources.json"
RAW = pathlib.Path.home() / ".wow-forever-tools" / "outside-lists" / "raw"
# (the audit session's ruling of 2026-11-24, from Wowhead's zone pages read in the user's browser: "Instance type: Dungeon, Number of
# players: 5, Added in patch 1.60.1.70790") Forever's own 5-player dungeons; they join gear_tiers.DUNGEONS when the pool reads this record
FOREVER_DUNGEONS = {"Blackmaw Hold", "The Shaper's Terrace", "Alcaz Prison"}
# creatures whose own Wowhead page gives no location, placed (the audit session's ruling 1, 2026-11-24): Onyxia and the Onyxian Warder
# are Onyxia's Lair's (Classic ids, "Added in patch 1.13.2 Classic"); a Wowhead guide's Source cell naming the zone places the others
CREATURE_PLACED = {10184: ("Onyxia's Lair", "Onyxia's Lair's creature (Classic id)"),
                   12129: ("Onyxia's Lair", "Onyxia's Lair's creature (Classic id)"),
                   247207: ("Blackmaw Hold", "placed by Wowhead's guide (editorial): the Combat page's Source cell, [npc=247207] ([zone=16554])"),
                   269151: ("Blackmaw Hold", "placed by Wowhead's guide (editorial): the Retribution page's Source cell, [npc=269151] (Blackmaw Hold)")}
# new quests whose objectives the audit session has not read yet (2026-11-24): in, flagged, until it reads their pages (quests-to-read.json)
# the audit session read the nine on 2026-11-24: eight are dungeon or ordinary quests (Easy as quests); Greater Friend of the Library is a
# donation or reputation turn-in whose requirement it could not read: True Pre-BiS, as a reputation reward whose standing no source gives
QUESTS_UNREAD = {84394: "requirement not read"}
CLASSIC_CREATURES = None   # {item id: [creature entries]} from Classic's dump (classic-creatures.json), loaded by admit()
NOT_A_QUEST = re.compile(r"<NYI>|<TXT>|<UNUSED>|\[DEPRECATED\]|\bDEPRECATED\b|\bzzOLD|\bUNUSED\b|<test>|\btest\b", re.I)
# Wowhead's Listview ids on an item page -> our source kind
LISTVIEW_KINDS = {"dropped-by": "drop", "sold-by": "vendor", "reward-from-q": "quest", "reward-from": "quest", "created-by": "crafted",
                  "created-by-spell": "crafted", "contained-in-object": "object", "contained-in-item": "container",
                  "pickpocketed-from": "pickpocket", "fished-in": "fishing", "currency-for": "currency"}


def listviews(html):
    """[(id, template, [rows])] of the page's Listview blocks; rows as Wowhead's JSON (a block whose data does not parse is skipped and
    named)."""
    out, bad = [], []
    for m in re.finditer(r"new Listview\(\{(.*?)\}\);", html, re.S):
        body = m.group(1)
        lid = re.search(r"\bid:\s*'([^']+)'", body)
        tpl = re.search(r"\btemplate:\s*'([^']+)'", body)
        dm = re.search(r"\bdata:\s*(\[.*\])\s*[,}]?\s*$", body, re.S) or re.search(r"\bdata:\s*(\[.*?\])\s*,\s*\w+\s*:", body, re.S)
        rows = None
        if dm:
            try:
                rows = json.loads(dm.group(1))
            except ValueError:
                rows = None
        if rows is None:
            bad.append(lid.group(1) if lid else "?")
            continue
        out.append((lid.group(1) if lid else None, tpl.group(1) if tpl else None, rows))
    return out, bad


def parse_page(iid, html):
    """{kind: [place facts]} of one Wowhead item page: per Listview, the creature or object (id, name, the zones it is in as ids, the
    drop count over the kills Wowhead saw), the vendor, the quest (id, level), the crafting spell (id, skill)."""
    lvs, bad = listviews(html)
    found = {}
    for lid, tpl, rows in lvs:
        k = LISTVIEW_KINDS.get(lid)
        if not k:
            continue
        facts = []
        for r in rows[:40]:
            f = {"id": r.get("id"), "name": r.get("name") or r.get("name_enus")}
            for key in ("location", "react", "level", "minlevel", "maxlevel", "classification", "count", "outof", "skill", "reqlevel",
                        "side", "cost"):
                if key in r:
                    f[key] = r[key]
            facts.append(f)
        found.setdefault(k, []).extend(facts)
    return found, bad


def tab_rows(text):
    """The data rows of one saved Listview block (the audit session's file: the block's text from "new Listview({"), or None."""
    t = text if isinstance(text, str) else (text or {}).get("text") or ""
    m = re.search(r"\bdata:\s*(\[.*\])", t, re.S)
    if not m:
        return None
    s = m.group(1)
    for end in range(len(s), 0, -1):   # the block's text may run past the array (the script's end): the longest prefix that parses
        if s[end - 1] != "]":
            continue
        try:
            return json.loads(s[:end])
        except ValueError:
            continue
    return None


LIVE_MIN_KILLS = 300   # (2026-11-25) the live counts decide Easy from this many kills of the creature (gear_lists.LIVE_MIN_KILLS)
LIVE_EASY_MIN = 0.08   # ... at 8% a kill, "about one run in twelve" (gear_lists.LIVE_RUN_MIN)


def kinds_from_wowhead(iid, tabs, zones, GT, raid_ok, raid_no, dungeons, easy_min=0.10, name=None):
    """[(kind, fact)] for one item from its Wowhead tabs, by the lists' own rules (gear_lists.ITEM_KINDS):
    - reward-from-q: "quest" (a quest of the game now, every list), a raid's quest by its zone (Molten Core, Onyxia, a later raid);
      a reward of Onyxia's head quests (the item's name in gear_opt.RAID_QUEST: Onyxia Blood Talisman, Dragonslayer's Signet, Onyxia
      Tooth Pendant) is "onyxia" whatever the quest's own zone, a capital (2026-12-14, the Delegator: the quest item drops from Onyxia;
      the rule gear_lists applies, fact "via"); `name` is the item's name (the caller's database or the page's title);
    - dropped-by, per creature by its zone: a raid's (molten_core / onyxia / later_raid); a dungeon's: dungeon_drop_easy when a boss or
      elite (classification 1 or 3) drops it at 10% or more of the kills Wowhead saw, else dungeon_drop; the open world: world_drop;
    - sold-by: vendor; created-by-spell: "craft, recipe source not found" (True Pre-BiS and up: the client's own recipe source decides
      when it is known); contained-in-item: container (to the audit session's ruling; True lists meanwhile).
    A block truncated above 40,000 characters (a drop from many creatures) reads as world_drop from the rows that parse."""
    out = []
    for lid, text in (tabs or {}).items():
        rows = tab_rows(text)
        trunc = isinstance(text, dict) and text.get("truncated")
        if lid in ("reward-from-q", "reward-from"):
            for q in rows or []:
                if NOT_A_QUEST.search(q.get("name") or ""):   # (the audit session's ruling) a placeholder or retired quest is no source
                    continue
                z = zones.get(q.get("category"))
                head = name in GT.G.RAID_QUEST
                k = ("onyxia" if z == "Onyxia's Lair" or head else "molten_core" if z == "Molten Core" else "later_raid" if z in raid_no else
                     "rep_above_honored" if q.get("id") in QUESTS_UNREAD else "quest")
                out.append((k, {"quest": q.get("id"), "name": q.get("name"), "zone": z, "level": q.get("level"),
                                **({"via": "the quest item drops from Onyxia (gear_opt.RAID_QUEST)"} if head and z != "Onyxia's Lair" else {}),
                                "choice": any(c[0] == iid for c in q.get("itemchoices") or []), "side": q.get("side"),
                                **({"objectives": QUESTS_UNREAD[q.get("id")]} if q.get("id") in QUESTS_UNREAD else {})}))
        elif lid == "dropped-by":
            for c in rows or []:
                locs = [zones.get(z) for z in c.get("location") or []]
                ch = (c.get("count") or 0) / c["outof"] if c.get("outof") else None
                env = (c.get("envChange") or {}).get("status")
                f = {"npc": c.get("id"), "name": c.get("name"), "zones": locs, "chance": round(ch, 4) if ch is not None else None,
                     "count": c.get("count"), "outof": c.get("outof"), "classification": c.get("classification"), "env": env}
                if not [z for z in locs if z]:
                    pl = CREATURE_PLACED.get(c.get("id"))
                    if not pl:   # (the audit session's ruling 1) a creature with no zone is not placed and gives no kind
                        out.append(("not_placed", f))
                        continue
                    locs = [pl[0]]
                    f.update(zones=locs, placed=pl[1])
                if any(z == "Onyxia's Lair" for z in locs):
                    out.append(("onyxia", f))
                elif any(z == "Molten Core" for z in locs):
                    out.append(("molten_core", f))
                elif any(z in raid_no for z in locs):
                    out.append(("later_raid", f))
                elif any(z in dungeons for z in locs):
                    # a boss or elite only (a rare spawn never: its spawn chance is not known), 20 kills seen at least; a Classic item on
                    # a creature Wowhead marks "unchanged" counts Classic's kills too, so its rate counts only where Classic's dump also
                    # gives that creature the drop (the audit session's ruling 1)
                    # (2026-11-25, the audit session's ruling 2) 300 kills or more: the live rate decides at 8% a kill
                    # (LIVE_EASY_MIN); fewer: 10% (easy_min) on 20 kills or more, as before
                    n_ = c.get("outof") or 0
                    easy = c.get("classification") in (1, 3) and ch is not None and (
                        ch >= LIVE_EASY_MIN if n_ >= LIVE_MIN_KILLS else (ch >= easy_min and n_ >= 20))
                    if iid < 100000 and env == "unchanged":   # where the rate comes from: Classic's dump agrees, or the drops are Forever's
                        f["counts"] = ("Classic's dump gives this creature the item: the kills include Classic's, the drop agrees"
                                       if c.get("id") in (CLASSIC_CREATURES or {}).get(str(iid), ()) else
                                       "Classic's dump does not give this creature the item: the drops are Forever's own")
                    out.append(("dungeon_drop_easy" if easy else "dungeon_drop", f))
                else:
                    out.append(("world_drop", dict(f, truncated=bool(trunc))))
        elif lid == "sold-by":
            for v in rows or []:
                out.append(("vendor", {"npc": v.get("id"), "name": v.get("name"), "zones": [zones.get(z) for z in v.get("location") or []],
                                       "cost": v.get("cost")}))
        elif lid in ("created-by-spell", "created-by"):
            for s in rows or []:
                out.append(("craft_recipe_not_found", {"spell": s.get("id"), "name": s.get("name"), "skill": s.get("skill")}))
        elif lid == "contained-in-item":
            for s in rows or []:
                out.append(("container", {"item": s.get("id"), "name": s.get("name")}))
    return out


LISTS_OF_KIND = {"quest": {"dungeon", "prebis", "bis"}, "rep_above_honored": {"prebis", "bis"}, "dungeon_drop_easy": {"dungeon", "prebis", "bis"}, "dungeon_drop": {"prebis", "bis"},
                 "world_drop": {"prebis", "bis"}, "vendor": {"prebis", "bis"}, "craft_recipe_not_found": {"prebis", "bis"},
                 "container": {"prebis", "bis"}, "onyxia": {"bis"}, "molten_core": set(), "later_raid": set()}


def admit(pages_file):
    """The admitted list (the audit session's ruling of 2026-11-24): per item the kinds Wowhead's page gives, the lists they admit
    (gear_lists' ITEM_LISTS for the same kinds), Classic's dump beside it for Classic ids (offline-sources.json), the client's crafts first."""
    import argparse as ap_
    sys.path[:0] = [str(HERE), str(HERE.parent)]
    import gear_tiers as GT
    import run as R
    R.set_game("forever")
    repo = R.repo_path(ap_.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    d = json.load(open(pages_file, encoding="utf-8"))
    global CLASSIC_CREATURES
    cc = RAW / "2026-11-24" / "classic-creatures.json"
    CLASSIC_CREATURES = json.load(open(cc, encoding="utf-8")) if cc.exists() else {}
    off = {x["id"]: x for x in json.load(open(RAW / "2026-11-24" / "offline-sources.json", encoding="utf-8"))}
    rows = []
    for iid, p in sorted(d["items"].items(), key=lambda x: int(x[0])):
        if p.get("container"):   # a container read for its own source (Sack of Spoils, Chest of Spoils): not gear
            continue
        iid = int(iid)
        nm = (db.get(iid) or {}).get("name") or (p.get("title") or "").split(" - Item - ")[0] or None
        ks = kinds_from_wowhead(iid, p.get("tabs"), zones, GT, GT.G.RAID_OK, GT.G.RAID_NO, GT.DUNGEONS | FOREVER_DUNGEONS, name=nm)
        # a container: its own source decides (the audit session's ruling); a container that cannot be placed stays "container"
        ks2 = []
        for k, f in ks:
            if k == "container" and str(f.get("item")) in d["items"]:
                ck = [(k2, dict(f2, via=f"in {f.get('name')} ({f.get('item')})"))
                      for k2, f2 in kinds_from_wowhead(int(f["item"]), d["items"][str(f["item"])].get("tabs"), zones, GT,
                                                       GT.G.RAID_OK, GT.G.RAID_NO, GT.DUNGEONS | FOREVER_DUNGEONS) if k2 != "container"]
                ks2 += ck or [(k, f)]
            else:
                ks2.append((k, f))
        ks = ks2
        client = [s for s in (off.get(iid) or {}).get("offline") or [] if "client" in s["kind"]]
        classic = [s for s in (off.get(iid) or {}).get("offline") or [] if "Classic" in s["kind"]]
        lists = set()
        for k, _ in ks:
            lists |= LISTS_OF_KIND.get(k, set())
        it = db.get(iid) or {}
        rows.append({"id": iid, "name": it.get("name") or p.get("title"), "quality": it.get("quality"),
                     "ilvl": ((it.get("scalingOptions") or {}).get("0") or {}).get("ilvl"), "type": it.get("type"),
                     "status": "sourced" if ks else ("client craft" if client else "no source found"),
                     "kinds": sorted({k for k, _ in ks}), "facts": [{"kind": k, **f} for k, f in ks][:8],
                     "lists": sorted(lists), "client": client, "classic": classic[:4], "fetched": p.get("fetched")})
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--parse", help="the audit session's saved item pages (json: {pages: {id: {url, fetched, html}}, not_read: [...]})")
    ap.add_argument("--admit", help="the audit session's saved item pages (item-pages-part*.json): the admitted list by tier")
    a = ap.parse_args()
    if a.admit:
        rows = admit(a.admit)
        rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {"items": {}}
        for r in rows:
            old = rec["items"].get(str(r["id"])) or {}
            for f in r.get("facts") or []:   # (2026-12-14) a spell-made item's inputs (the Delegator's reagent rule, gear_lists.spell_made)
                for of in old.get("facts") or []:   # are hand-recorded from the client's tables: they survive a re-admit of the page
                    if of.get("inputs") and of.get("kind") == f.get("kind") and of.get("spell") == f.get("spell"):
                        f["inputs"], f["inputs_rule"] = of["inputs"], of.get("inputs_rule")
            rec["items"][str(r["id"])] = r
        rec["date"] = datetime.date.today().isoformat()
        rec["note"] = __doc__.split("\n\n")[1]
        OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        import collections
        tier = collections.Counter(("Easy+" if "dungeon" in r["lists"] else "True Pre-BiS+" if "prebis" in r["lists"] else
                                    "True BiS only" if "bis" in r["lists"] else "no list") + f" ({r['status']})" for r in rows)
        print(f"{len(rows)} pages: {dict(tier)}")
        return
    if a.parse:
        d = json.load(open(a.parse, encoding="utf-8"))
        pages = d.get("pages") or {}
        rec = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {"items": {}}
        for iid, p in pages.items():
            found, bad = parse_page(int(iid), p.get("html") or "")
            rec["items"][str(iid)] = {"wowhead": {"url": p.get("url"), "fetched": p.get("fetched"), "kinds": found,
                                                  **({"unparsed_listviews": bad} if bad else {})},
                                      "status": "sourced" if found else "no source found"}
        for iid in d.get("not_read") or []:
            rec["items"].setdefault(str(iid), {"status": "not looked up"})
        rec["date"] = datetime.date.today().isoformat()
        OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        n = {}
        for v in rec["items"].values():
            n[v["status"]] = n.get(v["status"], 0) + 1
        print(f"wrote {OUT.name}: {n}")


if __name__ == "__main__":
    main()
