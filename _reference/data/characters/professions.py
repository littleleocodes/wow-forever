"""Profession plans for a character: the cheapest way to raise a profession with the recipes it knows, at today's auction prices
(2026-11-09, user: "Profession plans ... Tailoring to 145, Enchanting to 200", with the ForeverTape add-on's prices).

Data:
- the recipes the character knows: the user's ForeverTape add-on records them from the open profession windows (F:/wow-addons, the
  duckdb table `recipes`, read only and never between :25 and :30, when its hourly task writes and imports the game's saved file); a copy is kept in
  `_characters/<name>/recipes.json` so a page refresh works while the database is busy. Enchants that make no item are not recorded.
- each recipe's skill-up range in Forever: the client's SkillLineAbility (raw/2026-11-09-wago-1.60.1.70862/): orange below
  TrivialSkillLineRankLow, yellow from it, green from halfway to TrivialSkillLineRankHigh, grey from there. Forever lists 1 as every
  recipe's minimum skill and lets a character learn recipes Classic's trainers held back (Arcea knew Spidersilk Boots, Classic 125, at 106).
- the chance of a skill point: 1 while orange, then (grey - skill) / (grey - yellow) (Classic's rule).
"""
import csv
import datetime
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
SLA = DATA / "raw" / "2026-11-09-wago-1.60.1.70862" / "SkillLineAbility.csv"
LINE = {"Tailoring": 197, "Enchanting": 333, "Cooking": 185, "Alchemy": 171, "First Aid": 129, "Blacksmithing": 164, "Mining": 186}


def thresholds():
    """{recipe spell: (skill line, yellow, grey)}."""
    out = {}
    for r in csv.DictReader(open(SLA, encoding="utf-8")):
        hi = int(r["TrivialSkillLineRankHigh"])
        if hi:
            out[int(r["Spell"])] = (int(r["SkillLine"]), int(r["TrivialSkillLineRankLow"]), hi)
    return out


_HOTFIX = {}


def hotfix_reagents():
    """{craft spell: [(item, count)]} from the live game's hotfix pushes (2026-12-09, stage D; the Delegator: Blizzard's profession hotfix
    of 2026-12-08, push 114720, cut 191 recipes' reagents). Blizzard's recipe API and the client's base table still list the old amounts;
    the game's own cache (hotfix_cache.py, DBCache.bin) holds the live rows. The newest valid row of each SpellReagents record wins.
    Empty when the cache cannot be read, or with WOW_FOREVER_NO_HOTFIX_REAGENTS=1 (the planner as before, for comparisons)."""
    import os
    if os.environ.get("WOW_FOREVER_NO_HOTFIX_REAGENTS") == "1":
        return {}
    if "rows" not in _HOTFIX:
        rows, newest = {}, {}
        try:
            import struct
            import sys
            if str(DATA) not in sys.path:
                sys.path.append(str(DATA))
            import hotfix_cache
            for push, table, rec, valid, size, data in hotfix_cache.read()["records"]:
                if table != "SpellReagents" or not valid or size < 52 or push < newest.get(rec, 0):
                    continue
                spell, = struct.unpack_from("<i", data, 0)
                items, counts = struct.unpack_from("<8i", data, 4), struct.unpack_from("<8h", data, 36)
                newest[rec] = push
                rows[spell] = [(i, n) for i, n in zip(items, counts) if i]
        except (OSError, ValueError, ImportError) as e:
            print(f"  recipes: the game's hotfix cache could not be read ({type(e).__name__}); reagents as Blizzard's API lists them")
        _HOTFIX["rows"] = rows
    return _HOTFIX["rows"]


PROFESSION_ID = {"Tailoring": 197, "Enchanting": 333, "Cooking": 185, "Alchemy": 171, "First Aid": 129, "Blacksmithing": 164,
                 "Leatherworking": 165, "Engineering": 202, "Mining": 186}


def forever_recipes(professions, region="us"):
    """{craft spell: {"recipe", "profession", "item", "reagents": [(item, count)], "yellow"}} for the professions given, from Blizzard's
    Forever API (profession -> skill tiers -> recipes, each with its crafted item and reagents; 2026-11-09: Forever's own recipes, Earthen
    Silk Slippers among them, are missing from the Classic data). A recipe id is a SkillLineAbility id: its spell and skill range come
    from the client table (SLA). Cached in cache/recipes-forever-<region>.json, asked again weekly."""
    path = HERE / "cache" / f"recipes-forever-{region}.json"
    cache = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    today = datetime.date.today()
    todo = [x for x in professions if x in PROFESSION_ID and (x not in cache or (today - datetime.date.fromisoformat(
        cache[x].get("fetched", "2000-01-01"))).days > 7 or cache[x].get("v", 1) < 2)]   # v2: reagent names kept
    if todo:
        import bnet
        tok = bnet.token(region)
        ns = f"static-forever-{region}"
        for prof in todo:
            st, js = bnet.get(region, tok, f"/data/wow/profession/{PROFESSION_ID[prof]}", ns)
            if st != 200:
                continue
            ids = []
            for tier in js.get("skill_tiers") or []:
                st, t = bnet.get(region, tok, f"/data/wow/profession/{PROFESSION_ID[prof]}/skill-tier/{tier['id']}", ns)
                for cat in (t.get("categories") or []) if st == 200 else []:
                    ids += [r["id"] for r in cat.get("recipes") or []]
            old = (cache.get(prof) or {}).get("recipes") or {}
            rec = {}

            def one(rid):
                return rid, bnet.get(region, tok, f"/data/wow/recipe/{rid}", ns)

            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(8) as pool:   # about 470 recipes for Tailoring: eight at a time
                for rid, (st, x) in pool.map(one, ids):
                    if st == 200:
                        rec[str(rid)] = {"name": x.get("name"), "item": (x.get("crafted_item") or {}).get("id"),
                                         "reagents": [[g["reagent"]["id"], g["quantity"], g["reagent"].get("name")] for g in x.get("reagents") or []]}
                    elif str(rid) in old:   # a failed read keeps last week's copy
                        rec[str(rid)] = old[str(rid)]
            cache[prof] = {"fetched": today.isoformat(), "recipes": rec, "v": 2}
            path.parent.mkdir(exist_ok=True)
            path.write_text(json.dumps(cache, separators=(",", ":")) + "\n", encoding="utf-8")   # saved after each profession
    sla = {int(r["ID"]): (int(r["Spell"]), int(r["TrivialSkillLineRankLow"])) for r in csv.DictReader(open(SLA, encoding="utf-8"))}
    hot = hotfix_reagents()
    out = {}
    for prof in professions:
        for rid, r in ((cache.get(prof) or {}).get("recipes") or {}).items():
            if int(rid) in sla:
                spell, yellow = sla[int(rid)]
                out[spell] = {"recipe": int(rid), "profession": prof, "name": r["name"], "item": r["item"],
                              "reagents": hot.get(spell) or [(g[0], g[1]) for g in r["reagents"]], "yellow": yellow,
                              "names": {g[0]: g[2] for g in r["reagents"] if len(g) > 2 and g[2]}}
    return out


CLASSIC = DATA / "raw" / "2026-11-09-cmangos-classic-db-c33f90b8e"


def armory_known(professions_doc):
    """{craft spell} the character knows by Blizzard's profession data (the armory's known_recipes: recipe ids are SkillLineAbility ids)
    (2026-12-09, the Delegator's finding: ForeverTape's list of the profession window also holds recipes not learned yet, with no flag;
    Arcea's Enchanting plan had used Wizard Oil and Lesser Mana Oil)."""
    sla = {int(r["ID"]): int(r["Spell"]) for r in csv.DictReader(open(SLA, encoding="utf-8"))}
    out = set()
    for p in (professions_doc or {}).get("primaries", []) + (professions_doc or {}).get("secondaries", []):
        for t in p.get("tiers", []):
            out |= {sla[r["id"]] for r in t.get("known_recipes", []) if r.get("id") in sla}
    return out


def learn_sources():
    """{craft spell: {"kind": "trainer"|"formula", "skill": Classic's skill to learn it, "item", "name", "vendor", "drop"}} from the
    Classic dump (trainer_spells, recipe_items, learn_spells). Forever has let a character learn some trainer recipes below Classic's
    skill (Spidersilk Boots at 106 for Classic's 125); Classic's figure is the conservative one."""
    teach = {}
    for r in csv.DictReader(open(CLASSIC / "learn_spells.csv", encoding="utf-8")):
        teach[int(r["spell"])] = int(r["learns"])
    out = {}
    for r in csv.DictReader(open(CLASSIC / "trainer_spells.csv", encoding="utf-8")):
        sp = teach.get(int(r["spell"]), int(r["spell"]))
        if int(r["reqskill"] or 0):
            out.setdefault(sp, {"kind": "trainer", "skill": int(r["reqskillvalue"] or 0)})
    for r in csv.DictReader(open(CLASSIC / "recipe_items.csv", encoding="utf-8")):
        sp = teach.get(int(r["teaches"] or 0))
        if sp and int(r["required_skill"] or 0) and sp not in out:
            out[sp] = {"kind": "formula", "skill": int(r["required_rank"] or 0), "item": int(r["item"]), "name": r["name"],
                       "vendor": r["vendor"] == "1", "drop": r["drop"] == "1", "line": int(r["required_skill"] or 0)}
    vend = CLASSIC / "recipe_vendors.csv"   # (2026-12-09) who sells each recipe item in Classic (recipe_vendor_extract.py)
    if vend.exists():
        by_item = {}
        for r in csv.DictReader(open(vend, encoding="utf-8")):
            by_item.setdefault(int(r["item"]), []).append({"name": r["name"], "zone": r["zone"], "x": r["x"], "y": r["y"],
                                                           "limited": r["limited"] == "1", "price": int(r["price"] or 0)})
        for v in out.values():
            if v["kind"] == "formula":
                v["vendors"] = by_item.get(v["item"], [])
    return out


OTHER_SIDE = {"alliance": {"Orgrimmar", "Thunder Bluff", "Undercity", "Durotar", "Mulgore", "Tirisfal Glades"},
              "horde": {"Stormwind City", "Ironforge", "Darnassus", "Teldrassil", "Elwynn Forest", "Dun Morogh"}}


def vendors_for(src, faction):
    """The vendors of a recipe item a character of `faction` can use: those outside the other side's capitals and home zones (Classic's
    data; a neutral vendor elsewhere stays)."""
    bad = OTHER_SIDE.get((faction or "").lower(), set())
    return [v for v in src.get("vendors") or [] if v["zone"] not in bad]


def known_recipes(char, duckdb_path, cache):
    """[{profession, spell, name, out_item, reagents: [(item, count)]}] of the character's known recipes; from the add-on's database when
    it can be read now, else the last copy."""
    cache = pathlib.Path(cache)
    m = datetime.datetime.now().minute
    if duckdb_path and pathlib.Path(duckdb_path).exists() and not 25 <= m <= 30:
        try:
            import duckdb
            con = duckdb.connect(str(duckdb_path), read_only=True)
            try:
                rows = con.execute("select profession, recipe_key, name, out_item, reagents from recipes where char_key like ?",
                                   [f"{char}-%"]).fetchall()
            finally:
                con.close()
            out = []
            for prof, key, name, item, reag in rows:
                if not (key or "")[:1] in ("r", "e") or not key[1:].isdigit():   # "r<spell>" (modern window), "e<spell>" (classic window, enchants)
                    continue
                rg = [(int(a), int(b)) for a, b in (x.split(":") for x in (reag or "").split(",") if ":" in x)]
                out.append({"profession": prof, "spell": int(key[1:]), "name": name, "out_item": item, "reagents": rg})
            cache.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            return with_hotfix(out)
        except Exception as e:   # noqa: BLE001   (a lock held by the add-on's writer: the last copy)
            print(f"  recipes: the add-on database could not be read ({type(e).__name__}); using the last copy")
    return with_hotfix(json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else [])


def with_hotfix(recipes):
    """The known recipes with the live game's hotfixed reagents (hotfix_reagents); the copy on disk stays as read."""
    hot = hotfix_reagents()
    return [{**r, "reagents": hot[r["spell"]]} if r.get("spell") in hot else r for r in recipes]


def chance(yellow, grey, skill):
    if skill >= grey:
        return 0.0
    if skill < yellow:
        return 1.0
    return (grey - skill) / max(1, grey - yellow)


def color(yellow, grey, skill):
    if skill >= grey:
        return "grey"
    if skill < yellow:
        return "orange"
    return "yellow" if skill < (yellow + grey) / 2 else "green"


def cooldowns():
    """{craft spell: hours} of the recipes with a cooldown of an hour or more (craft_cooldowns.json, from the client tables)."""
    path = HERE / "craft_cooldowns.json"
    if not path.exists():
        return {}
    return {int(k): v["hours"] for k, v in json.loads(path.read_text(encoding="utf-8"))["spells"].items()}


LONG_COOLDOWN = 20   # hours: a recipe on a cooldown this long is no skill-up path (one craft every few days)


def skill_plan(prof, skill, target, known, tri, price, sell=None, min_skill=None):
    """Cheapest expected path from `skill` to `target` with the known recipes: per skill point the recipe with the lowest expected
    material cost per point (cost / chance). [(from, to, recipe, crafts, cost)] grouped by recipe, the skill where it stops (no known
    recipe gives points), and the material count {item: n} of the whole path. A recipe on a cooldown of LONG_COOLDOWN hours or more
    (craft_cooldowns.json) is left out: one craft every few days is no path. With `sell` (item -> what one sells for after the auction
    cut, None when unknown) the cost is net of selling what the craft makes: the path then favors recipes whose product sells."""
    line = LINE.get(prof)
    cd = cooldowns()   # 2026-12-06: Mooncloth's 95-hour cooldown had made "Craft Mooncloth x8" the Tailoring path to 300
    rec = [r for r in known if tri.get(r["spell"], (None,))[0] == line and cd.get(r["spell"], 0) < LONG_COOLDOWN]
    cost, back = {}, {}
    for r in rec:
        c = 0.0
        for item, n in r["reagents"]:
            p = price(item)
            if p is None:
                c = None
                break
            c += p * n
        cost[r["spell"]] = c
        # what selling the product brings back, for the first `limit` made only: a market takes a few, not 60 pairs of boots
        b = sell(r["out_item"]) if sell and r.get("out_item") else None
        back[r["spell"]] = b if b and b[0] else (0.0, 0)
    made = {r["spell"]: 0.0 for r in rec}
    steps, s = [], skill
    while s < target:
        best = None
        for r in rec:
            if min_skill and s < min_skill.get(r["spell"], 0):   # (2026-12-09) a recipe to learn, from the skill its source asks
                continue
            y, g = tri[r["spell"]][1], tri[r["spell"]][2]
            p = chance(y, g, s)
            if p <= 0 or cost[r["spell"]] is None:
                continue
            n = 1 / p
            value, limit = back[r["spell"]]
            sold = max(0.0, min(n, limit - made[r["spell"]]))
            e = cost[r["spell"]] * n - value * sold   # below zero when selling what it makes pays more than its materials (2026-11-09:
                                                      # Spidersilk Boots made money and read "0c")
            if best is None or e < best[0]:
                best = (e, r, n)
        if best is None:
            break
        steps.append((s, best[1], best[2], best[0]))
        made[best[1]["spell"]] += best[2]
        s += 1
    groups, mats = [], {}
    for s0, r, crafts, c in steps:
        if groups and groups[-1][2]["spell"] == r["spell"]:
            g = groups[-1]
            groups[-1] = (g[0], s0 + 1, r, g[3] + crafts, g[4] + c)
        else:
            groups.append((s0, s0 + 1, r, crafts, c))
        for item, n in r["reagents"]:
            mats[item] = mats.get(item, 0) + n * crafts
    return groups, s, mats
