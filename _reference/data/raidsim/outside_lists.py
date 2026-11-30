"""Outside BiS lists as a standing scan (2026-11-24, the user's request relayed by the audit session: "take maybe the top 5 or top 10 of
those sites, and we can add it to our scans"; the plan A-E and its rulings of the same day).

Facts only: the tracked record raidsim/outside-lists.json holds, per list, the site, the page's URL, when it was read and how, the page's
own date, the build the list is written for as the page states it (label, talents, weapons; "not stated" otherwise), and the slots as
item ids (and enchant ids where the page gives them). The fetched pages stay outside the repository
(~/.wow-forever-tools/outside-lists/raw/<date>/<site>/); no page text is copied into any tracked file.

Sites (the audit session's order of trust, 2026-11-24): Wowhead (read in the user's browser on 2026-11-24 by the audit session; a refresh
of this site goes to the audit session), wowtbc.gg (parsed on 2026-11-22: ~/.wow-forever-tools/gear-research-1122/wowtbc_sets.json),
MythicSim, Timesaver.gg, Icy Veins, WowVendor, wow.gg; Kami-Labs and ConquestCapped read but "derived from" (not a second vote);
RankedBoost and Method.gg enchant pages as leads only.

    python _reference/data/raidsim/outside_lists.py --parse            # the raw pages on disk -> outside-lists.json
    python _reference/data/raidsim/outside_lists.py --coverage         # per list: in the database, phase 1, in the list's pool
    python _reference/data/raidsim/outside_lists.py --differences      # per page of ours and tier: the slots an outside list differs in
No simulator runs here; the swap races are a later step."""
import argparse
import datetime
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RAW = pathlib.Path.home() / ".wow-forever-tools" / "outside-lists" / "raw"
GEAR_RESEARCH = pathlib.Path.home() / ".wow-forever-tools" / "gear-research-1122"
OUT = HERE / "outside-lists.json"
sys.path[:0] = [str(HERE), str(HERE.parent)]

# a Wowhead slot section's toc label -> our slot indices (gear_opt's 17 slots)
WOWHEAD_SLOTS = {"head": [0], "neck": [1], "shoulders": [2], "shoulder": [2], "back": [3], "cloak": [3], "chest": [4], "wrists": [5],
                 "wrist": [5], "bracers": [5], "hands": [6], "gloves": [6], "waist": [7], "belt": [7], "legs": [8], "feet": [9], "boots": [9],
                 "rings": [10, 11], "ring": [10, 11], "trinkets": [12, 13], "trinket": [12, 13],
                 "1h weapons": [14, 15], "one-hand weapons": [14, 15], "main hand": [14], "main-hand": [14], "mainhand": [14],
                 "2h weapons": [14], "two-hand weapons": [14], "two-handed weapons": [14], "offhands": [15], "off hand": [15],
                 "off-hand": [15], "offhand": [15], "shields": [15], "shield": [15], "weapons": [14, 15], "melee weapons": [14, 15],
                 "ranged": [16], "ranged weapons": [16], "ranged weapon": [16], "1h slow weapons": [14, 15], "1h dagger weapons": [14, 15], "wands": [16], "wand": [16], "idols": [16], "idol": [16], "librams": [16],
                 "libram": [16], "totems": [16], "totem": [16], "relics": [16], "relic": [16], "bows": [16], "guns": [16]}
# our page specs for a Wowhead page key (class-spec[-tail]); the playstyle the page states decides the page of ours it is compared with
WOWHEAD_SPECS = {"druid-balance": ("druid", "Balance"), "druid-feral-dps": ("druid", "Feral Combat"), "druid-feral-tank": ("druid", "Feral Combat|tank"),
                 "druid-feral": ("druid", "Feral Combat"), "druid-restoration": ("druid", "Restoration|heal"),
                 "hunter-beast-mastery": ("hunter", "Beast Mastery"), "hunter-marksmanship": ("hunter", "Marksmanship"),
                 "hunter-survival": ("hunter", "Survival"), "mage-arcane": ("mage", "Arcane"), "mage-fire": ("mage", "Fire"),
                 "mage-frost": ("mage", "Frost"), "paladin-holy": ("paladin", "Holy|heal"), "paladin-protection": ("paladin", "Protection|tank"),
                 "paladin-retribution": ("paladin", "Retribution"), "priest-discipline": ("priest", "Discipline|heal"),
                 "priest-holy": ("priest", "Holy|heal"), "priest-shadow": ("priest", "Shadow"), "rogue-assassination": ("rogue", "Assassination"),
                 "rogue-combat": ("rogue", "Combat"), "rogue-subtlety": ("rogue", "Subtlety"), "shaman-elemental": ("shaman", "Elemental"),
                 "shaman-enhancement": ("shaman", "Enhancement"), "shaman-restoration": ("shaman", "Restoration|heal"),
                 "warlock-affliction": ("warlock", "Affliction"), "warlock-demonology": ("warlock", "Demonology"),
                 "warlock-destruction": ("warlock", "Destruction"), "warrior-arms": ("warrior", "Arms"), "warrior-fury": ("warrior", "Fury"),
                 "warrior-protection": ("warrior", "Protection|tank")}


ROW_SLOTS = [(r"^head", 0), (r"^neck", 1), (r"^shoulder", 2), (r"^(back|cloak)", 3), (r"^chest", 4), (r"^(wrist|bracer)", 5),
             (r"^(hand|glove)", 6), (r"^(waist|belt)", 7), (r"^leg", 8), (r"^(feet|boot)", 9), (r"^(finger|ring)", 10), (r"^trinket", 12),
             (r"^(main[ -]?hand|two[ -]?hand|2h|1h|one[ -]?hand|weapon|mainhand)", 14), (r"^(off[ -]?hand|shield|held in off)", 15),
             (r"^(ranged|wand|idol|relic|libram|totem|bow|gun|crossbow|thrown)", 16)]


def row_slot(label, taken):
    """Our slot index for a table row's slot label ("Finger" and "Trinket" twice fill the pair in order); None when it is not a slot."""
    lab = re.sub(r"\[/?[^\]]*\]", "", label or "").strip().lower()
    for pat, i in ROW_SLOTS:
        if re.match(pat, lab):
            if i in (10, 12) and i in taken:
                return i + 1
            if i == 14 and i in taken and 15 not in taken:   # a second weapon row: the off hand
                return 15
            return i
    return None


def tab_paths(body):
    """[(start, end, [tab names from the outside in])] for each [tab name=...] block (nested tabs kept)."""
    # a [tab] left open closes at the next [tab] of the same [tabs] group or at that group's [/tabs] (Retribution's page, 2026-11-24:
    # two set-bonus tabs never closed, and every later set read as nested under them)
    toks = [(m.start(), "open", m.group(1).strip('"').strip()) for m in re.finditer(r"\[tab name=(\"[^\"]*\"|[^\]\s]+)[^\]]*\]", body)]
    toks += [(m.start(), "close", None) for m in re.finditer(r"\[/tab\]", body)]
    toks += [(m.start(), "group", (m.group(1) or "").strip('"').strip() or None)
             for m in re.finditer(r"\[tabs(?: name=(\"[^\"]*\"|[^\]\s]+))?[^\]]*\]", body)]
    toks += [(m.start(), "endgroup", None) for m in re.finditer(r"\[/tabs\]", body)]
    stack, out = [], []   # entries: (start, name, group depth) for tabs; ("G",) markers for groups

    def pop_tab(pos):
        s, n, _ = stack.pop()
        out.append((s, pos, [x[1] for x in stack if x[0] != "G"] + [n], [x[1] for x in stack if x[0] == "G" and x[1]]))
    for pos, kind, name in sorted(toks):
        if kind == "group":
            stack.append(("G", name, None))
        elif kind == "endgroup":
            while stack and stack[-1][0] != "G":
                pop_tab(pos)
            if stack:
                stack.pop()
        elif kind == "open":
            if stack and stack[-1][0] != "G":   # the previous tab of this group was left open
                pop_tab(pos)
            stack.append((pos, name, None))
        elif stack and stack[-1][0] != "G":
            pop_tab(pos)
    while stack:
        if stack[-1][0] == "G":
            stack.pop()
        else:
            pop_tab(len(body))
    return out


def slot_tables(body):
    """[{"tabs": [...], "kind": "gear"|"enchants", "rows": {slot: id}}] for each table whose rows are labelled by slot (a page's
    headline set and its enchant table); the tab names it sits in (innermost last)."""
    tabs = tab_paths(body)
    out = []
    for m in re.finditer(r"\[table[^\]]*\](.*?)\[/table\]", body, re.S):
        taken, rows = set(), {}
        for r in re.findall(r"\[tr[^\]]*\](.*?)\[/tr\]", m.group(1), re.S):
            tds = re.findall(r"\[td[^\]]*\](.*?)\[/td\]", r, re.S)
            if len(tds) < 2:
                continue
            s = row_slot(tds[0], taken)
            tag = re.search(r"\[(item|spell)=(\d+)", tds[1])
            if s is None or not tag:
                continue
            taken.add(s)
            rows[s] = {"kind": tag.group(1), "id": int(tag.group(2))}
        if len(rows) >= 4:
            path = max((t for t in tabs if t[0] <= m.start() <= t[1]), key=lambda t: len(t[2]), default=(0, 0, []))[2]
            kind = "enchants" if any("enchant" in x.lower() for x in path) or all(v["kind"] == "spell" for v in rows.values()) else "gear"
            out.append({"tabs": path, "kind": kind, "rows": rows})
    return out


def _unescape(h):
    """The guide body as served: a JSON string inside the page (escaped quotes, slashes and newlines)."""
    return h.replace("\\/", "/").replace('\\"', '"').replace("\\r\\n", "\n").replace("\\n", "\n")


def parse_wowhead(path):
    """[list] from the audit session's saved Wowhead file: per page, the slot tables' rows (rank label as the page gives it, item id) in
    page order, the enchant rows ([spell=] or [item=] in a section whose heading names enchants), the playstyle sections the page names
    before its tables (a [h3][b]label[/b][/h3] followed by a gear-planner set), and the page's dateModified."""
    d = json.load(open(path, encoding="utf-8"))
    out = []
    for key, p in sorted(d["pages"].items()):
        body = _unescape(p["html"])
        dm = re.search(r'dateModified"?\s*:\s*"([0-9T:\-+.Z]+)', p["html"].replace('\\"', '"'))
        heads = [(m.start(), m.group(2), re.sub(r"\[/?[^\]]*\]", "", m.group(3)).strip())
                 for m in re.finditer(r"\[h([23])([^\]]*)\](.*?)\[/h\1\]", body, re.S)]
        styles = []
        for m in re.finditer(r"\[h3\]\s*\[b\]([^\[]+)\[/b\]\s*\[/h3\]\s*(?:\[/center\])?\s*(?:\[center\])?\s*\[gear-planner=([^\]]+)\]", body):
            styles.append({"label": m.group(1).strip(), "planner": m.group(2).split("/")[0] + "/" + m.group(2).split("/")[1]
                           if m.group(2).count("/") >= 2 else None})
        slots, enchants, unknown = {}, [], []
        for i, (pos, attrs, title) in enumerate(heads):
            toc = (re.search(r'toc="([^"]+)"', attrs) or [None, ""])[1].strip().lower()
            end = heads[i + 1][0] if i + 1 < len(heads) else len(body)
            sec = body[pos:end]
            rows = re.findall(r"\[tr\](.*?)\[/tr\]", sec, re.S)
            if "enchant" in toc or "enchant" in title.lower():
                for r in rows:
                    tds = re.findall(r"\[td[^\]]*\](.*?)\[/td\]", r, re.S)
                    tags = re.findall(r"\[(spell|item)=(\d+)", r)
                    if tags:
                        enchants.append({"slot_label": re.sub(r"\[/?[^\]]*\]", "", tds[0]).strip() if tds else None,
                                         "ids": [{"kind": k, "id": int(v)} for k, v in tags]})
                continue
            if toc not in WOWHEAD_SLOTS:
                if rows and any("[item=" in r for r in rows):
                    unknown.append(toc or title[:40])
                continue
            got = []
            for r in rows:
                tds = re.findall(r"\[td[^\]]*\](.*?)\[/td\]", r, re.S)
                if len(tds) < 2:
                    continue
                item = re.search(r"\[item=(\d+)", tds[1])   # the item cell only: a source cell can hold crafting reagents
                if item:
                    got.append({"rank": re.sub(r"\[/?[^\]]*\]", "", tds[0]).strip(), "item": int(item.group(1))})
            if got:
                slots.setdefault(toc, []).extend(got)
        page = key.replace("-bis-gear", "").replace("-bis", "")
        base = {"site": "wowhead", "page": key, "url": p["url"], "read": p.get("fetched") or d.get("read"),
                "read_how": "read in the user's browser, 2026-11-24 (the audit session); a refresh of this site goes to the audit session",
                "page_date": dm.group(1) if dm else None, "for": WOWHEAD_SPECS.get(page.replace("-gear-", "-"))}
        # the headline sets: slot-labelled tables, one list per tab path, each with the enchant table of the same outer tab
        tbl = slot_tables(body)
        gear_t = [t for t in tbl if t["kind"] == "gear"]
        for t in gear_t:
            outer = [x for x in t["tabs"] if x.lower() not in ("gear", "enchants")]
            ench = next((e for e in tbl if e["kind"] == "enchants" and [x for x in e["tabs"] if x.lower() not in ("gear", "enchants")] == outer),
                        None)
            st = [{"id": t["rows"][i]["id"]} if i in t["rows"] and t["rows"][i]["kind"] == "item" else {} for i in range(17)]
            for i, e in ((ench or {}).get("rows") or {}).items():
                if st[i].get("id"):
                    st[i][e["kind"] if e["kind"] == "spell" else "enchant_item"] = e["id"]
            out.append(dict(base, variant=" / ".join(outer) or "the page's set", source="a table by slot",
                            list_kind="pre-raid (the page: raids not released)",
                            playstyle=[{"label": s["label"]} for s in styles] or "not stated",   # a tab label is a list variant
                            set=st))
        # the ranked candidates per slot, always kept (the pages whose headline set is a gear-planner code have only these)
        out.append(dict(base, variant="ranked candidates per slot", source="the per-slot sections (rank as the page gives it)",
                        list_kind="pre-raid (the page: raids not released)",
                        playstyle=[{"label": s["label"]} for s in styles] or "not stated",
                        slots=slots, enchants=enchants, unparsed_sections=unknown,
                        **({"planner_sets": [s["label"] for s in styles] or "not read (a gear-planner code)"} if not gear_t else {})))
    return out


def planner_codes(path):
    """[{page, label, tag, url}] of every Wowhead gear-planner set in the saved file: the tag as the page gives it, its link, and the tab
    path or heading it sits under (for the audit session, who reads each set on the planner page in the user's browser; nothing here
    decodes a code)."""
    d = json.load(open(path, encoding="utf-8"))
    out = []
    for key, p in sorted(d["pages"].items()):
        body = _unescape(p["html"])
        tabs = tab_paths(body)
        heads = [(m.start(), re.sub(r"\[/?[^\]]*\]", "", m.group(2)).strip()) for m in re.finditer(r"\[h([2345])[^\]]*\](.*?)\[/h\1\]", body, re.S)]
        for m in re.finditer(r"\[gear-planner=([^\]]+)\]", body):
            inner = max((t for t in tabs if t[0] <= m.start() <= t[1]), key=lambda t: len(t[2]), default=(0, 0, [], []))
            path_, groups = inner[2], inner[3]
            head = next((h for pos, h in reversed(heads) if pos < m.start()), None)
            out.append({"page": key, "label": path_[-1] if path_ else head, "tab_path": path_, "tab_groups": groups, "heading": head, "tag": m.group(1),
                        "url": "https://www.wowhead.com/forever/gear-planner/" + m.group(1)})
    return out


# planner tags the saved guides file does not hold, placed by the audit session on the live page (2026-11-24): the Assassination page,
# edited after the 08:07 read, under its h2 "Best In Slot Gear for Assassination Rogue ..."
PLANNER_PLACED = {
    "rogue/human/FQCgcO1J537hP66H64H8tCDBCv2KAFFCACAAACTBB1HVzgKAC1JmAD46LJAEyogBF1HZ0oZAG46PrBH1HXzgKBI0QqzIiBJ1HU8Aok3BK07-0oMAL0ddAM06lA"
    "N46QVAO0c5BP06jzIaBQ0dc0oiBR0a-1jYAS1MrAT1W3": {"page": "rogue-assassination-bis-gear",
                                                    "label": "Best In Slot Gear for Assassination Rogue", "tab_groups": [],
                                                    "placed": "by the audit session on the live page, 2026-11-24"}}
EQUIP_SLOT = {1: 0, 2: 1, 3: 2, 15: 3, 5: 4, 9: 5, 10: 6, 6: 7, 7: 8, 8: 9, 11: 10, 12: 11, 13: 12, 14: 13, 16: 14, 17: 15, 18: 16}


def parse_planner(sets_path, codes_path):
    """[list] from the audit session's read of the Wowhead gear-planner sets (planner-sets.json: per tag, the planner's slots as the
    game's equipment slot ids with the item and the enchant links), labelled from planner-codes.json (the guide's tab or heading); a tag
    the guides file does not hold is labelled "unknown" and kept out of the known candidates (the audit session's read, 2026-11-24)."""
    ps = json.load(open(sets_path, encoding="utf-8"))
    codes = {c["tag"]: c for c in json.load(open(codes_path, encoding="utf-8"))} if pathlib.Path(codes_path).exists() else {}
    out = []
    for tag, v in sorted((ps.get("sets") or {}).items()):
        c = codes.get(tag) or PLANNER_PLACED.get(tag)
        if not c:   # the Arms page's tag was edited after the guides file was saved: the same class/race and the longest shared head
            cand = [x for x in codes.values() if x["tag"].split("/")[:2] == tag.split("/")[:2]]
            best = max(cand, key=lambda x: len(os.path.commonprefix([x["tag"], tag])), default=None)
            c = dict(best, edited=True) if best and len(os.path.commonprefix([best["tag"], tag])) >= 40 else None
        st = [{} for _ in range(17)]
        for s in v.get("slots") or []:
            i = EQUIP_SLOT.get(s.get("slot"))
            if i is None or not s.get("item"):
                continue
            st[i] = {"id": s["item"]}
            for x in s.get("extra") or []:
                k, _, n = x.partition("=")
                if k == "spell" and n.isdigit():
                    st[i]["spell"] = int(n)
                elif k == "item" and n.isdigit():
                    st[i]["enchant_item"] = int(n)
        page = (c or {}).get("page")
        out.append({"site": "wowhead", "page": page or f"planner {tag.split('/')[0]}", "variant": f"planner: {(c or {}).get('label') or 'unknown'}",
                    "url": "https://www.wowhead.com/forever/gear-planner/" + tag, "read": "2026-11-24",
                    "read_how": "the gear-planner page read in the user's browser, 2026-11-24 (the audit session); a refresh goes to the audit session",
                    "page_date": None, "for": WOWHEAD_SPECS.get((page or "").replace("-bis-gear", "").replace("-gear-", "-")) if page else None,
                    "list_kind": "pre-raid (the page: raids not released)",
                    "playstyle": ([{"label": c["label"]}] if c and c["label"] in ("Weaving", "Full Melee") else
                                  [{"label": g.split(" - ", 1)[1], "from": f"the page's tab group ({g})"}
                                   for g in (c or {}).get("tab_groups") or [] if " - " in g] or "not stated"),
                    "known_candidate": bool(c), **({"tag_edited": True} if (c or {}).get("edited") else {}), "set": st})
    return out


def parse_wowtbc():
    """[list] from the audit session's 2026-11-22 parse of wowtbc.gg (item and enchant ids, 17 slots per list variant)."""
    p = GEAR_RESEARCH / "wowtbc_sets.json"
    if not p.exists():
        return []
    d = json.load(open(p, encoding="utf-8"))
    out = []
    for key, variants in sorted(d.items()):
        for var, v in sorted(variants.items()):
            if not isinstance(v, dict) or not v.get("items"):
                continue
            out.append({"site": "wowtbc", "page": f"{key} {var}", "url": v.get("url"), "read": "2026-11-22",
                        "read_how": "parsed by the audit session on 2026-11-22 (gear-research)", "page_date": None, "for": None,
                        "list_kind": f"pre-raid ({var})", "playstyle": "not stated",
                        "set": [{"id": x.get("id"), **({"enchant": x["enchant"]} if x.get("enchant") else {})} if x else {}
                                for x in v["items"]]})
    return out


def as_set(x):
    """A list as 17 slots of {"id", "spell"/"enchant"?}: its set, or from its ranked candidates the first row ranked BiS per slot (both
    rows of a pair slot), else the slot's first row."""
    if x.get("set"):
        return [dict(y) for y in x["set"]] + [{}] * (17 - len(x["set"]))
    st = [{} for _ in range(17)]
    for toc, rows in (x.get("slots") or {}).items():
        idx = WOWHEAD_SLOTS.get(toc) or []
        best = [r for r in rows if "bis" in (r.get("rank") or "").lower()] or rows
        seen = []
        for r in best:
            if r["item"] not in seen:
                seen.append(r["item"])
        for i, iid in zip(idx, seen):
            if not st[i]:
                st[i] = {"id": iid}
    return st


def our_page(x):
    """(class, spec) of the damage page of ours a list is compared with, or None (tank and healer pages: a later step)."""
    import gear_tiers as GT
    import spec_modes as SM
    if x["site"] == "wowhead":
        f = x.get("for")
        return tuple(f) if f and "|" not in f[1] else None
    key = x["page"].split(" ")[0]
    for (c, s), keys in GT.KNOWN_ALIASES.items():
        if key in keys:
            return (c, s) if "Bear" not in s else None
    m = re.match(r"(.+)-([a-z]+)$", key)
    if not m:
        return None
    cls = m.group(2)
    damage = damage_pages()
    for s in SM.trees(cls) if hasattr(SM, "trees") else []:
        if SM.slug(s) == m.group(1) and (cls, s) in damage:
            return (cls, s)
    return None


_DMG = {}


def damage_pages():
    """{(class, spec)} of the damage pages with lists (gear-links.json: a key with one "|"; tank and healer pages carry a role)."""
    if "s" not in _DMG:
        d = json.load(open(HERE / "gear-links.json", encoding="utf-8"))["specs"]
        _DMG["s"] = {(v["class"], v["spec"]) for k, v in d.items() if k.count("|") == 1 and v.get("lists")}
    return _DMG["s"]


def context():
    import argparse as ap_
    import gear_tiers as GT
    import run as R
    R.set_game("forever")
    repo = R.repo_path(ap_.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    ctx = GT.rules_ctx(zones, repo)
    spell_effect = {}
    for e in json.load(open(pathlib.Path(repo) / "assets" / "database" / "db.json", encoding="utf-8"))["enchants"]:
        if e.get("spellId"):
            spell_effect.setdefault(e["spellId"], e.get("effectId"))
    return GT, repo, db, zones, ctx, spell_effect


def coverage(lists, GT, repo, db, zones, ctx):
    """Per list: slots filled, the share the simulator's database has, the share of phase 1 (or Molten Core and Onyxia), the share in
    True Pre-BiS's pool (and Easy Pre-BiS's for a "realistic" list); "Classic copy" when over 20% of the slots hold items the database
    lacks or dates after phase 2's Molten Core and Onyxia (Tier 0.5 counts: the user's ruling of 2026-11-22)."""
    G = GT.G
    rows = []
    for x in lists:
        st = [y for y in as_set(x) if y.get("id")]
        if not st:
            rows.append({"site": x["site"], "page": x["page"], "variant": x.get("variant"), "slots": 0})
            continue
        its = [db.get(y["id"]) for y in st]
        indb = [i for i in its if i]
        late = [i for i in indb if G.later_phase(i, zones)]
        bad = (len(st) - len(indb)) + len(late)
        pre = GT.pool_of("prebis", zones, repo)
        easy = GT.pool_of("dungeon", zones, repo)
        r = {"site": x["site"], "page": x["page"], "variant": x.get("variant"), "for": our_page(x), "slots": len(st),
             "in_database": round(len(indb) / len(st), 3), "phase1_or_mc_ony": round((len(indb) - len(late)) / len(st), 3),
             "in_true_prebis": round(sum(1 for i in indb if pre(i)) / len(st), 3),
             "in_easy": round(sum(1 for i in indb if easy(i)) / len(st), 3),
             "classic_copy": bad > 0.2 * len(st), "derived_from": x.get("derived_from")}
        rows.append(r)
    return rows


def rule_text(it, ctx, GL):
    """Why our lists keep an item out of True Pre-BiS, in the lists' own terms: the quality and suspect-item gate, else each source kind
    gear_lists.item_kinds finds for it with the lists that kind admits (ITEM_KINDS), else no source our rules know."""
    q = it.get("quality", 0)
    if q < 2:
        return "quality below green: no list takes it"
    if q >= 5:
        return "legendary: no list takes it"
    if it["id"] in ctx["G"].SUSPECT_ITEMS:
        return "on gear_opt.SUSPECT_ITEMS: no list takes it"
    kinds = GL.item_kinds(it, ctx)
    if not kinds:
        return "no source our list rules recognize (no dated drop, recipe, reputation, quest or vendor source, and no preset vets it)"
    desc = {k: d for k, _, d, *_ in GL.ITEM_KINDS}
    names = {"bis": "True BiS", "prebis": "True Pre-BiS", "dungeon": "Easy Pre-BiS", "bis-rank": "True BiS with the rank",
             "prebis-rank": "True Pre-BiS with the rank"}
    return "; ".join(f"{k} ({', '.join(names.get(x, x) for x in sorted(GL.ITEM_LISTS[k])) or 'no list'}): {desc.get(k, '')[:110]}"
                     + (f" [{det}]" if det else "") for k, det in kinds)


def differences(lists, GT, repo, db, zones, ctx, spell_effect):
    """Per list matched to a damage page of ours: each slot where the list's item differs from our True Pre-BiS main set (rings and
    trinkets order-blind), with the item's way into our lists: in True Pre-BiS's pool (a swap race can test it) or the rule that keeps it
    out (its kinds by gear_lists.item_kinds and the lists that take it); the same for enchants where the list names one."""
    import gear_lists as GL
    pairs = {10: (10, 11), 11: (10, 11), 12: (12, 13), 13: (12, 13)}
    out = []
    pre = GT.pool_of("prebis", zones, repo)
    for x in lists:
        pg = our_page(x)
        if not pg:
            continue
        p = GT.set_path(pg[0], pg[1], "prebis")
        if not p.exists():
            out.append({"list": f"{x['site']} {x['page']} {x.get('variant') or ''}".strip(), "for": pg, "why": "no True Pre-BiS set of ours"})
            continue
        ours = GT.norm17(json.load(open(p, encoding="utf-8"))["items"])
        theirs = as_set(x)
        rows = []
        for i in range(17):
            t = theirs[i]
            if not t.get("id"):
                continue
            have = {ours[j].get("id") for j in pairs.get(i, (i,))}
            it = db.get(t["id"])
            if t["id"] not in have:
                if it is None:
                    rows.append({"slot": i, "item": t["id"], "ours": ours[i].get("id"), "how": "not in the simulator's database"})
                elif pre(it):
                    rows.append({"slot": i, "item": t["id"], "name": it.get("name"), "ours": ours[i].get("id"), "how": "in True Pre-BiS's pool"})
                else:
                    kinds = sorted({k for k, _ in GL.item_kinds(it, ctx)})
                    rows.append({"slot": i, "item": t["id"], "name": it.get("name"), "ours": ours[i].get("id"),
                                 "how": "kept out of True Pre-BiS", "kinds": kinds, "lists": sorted(GL.lists_of(it, ctx)),
                                 "rule": rule_text(it, ctx, GL)})
            e = t.get("enchant") or (spell_effect.get(t["spell"]) if t.get("spell") else None)
            if e and t["id"] in have:
                j = next(j for j in pairs.get(i, (i,)) if ours[j].get("id") == t["id"])
                if ours[j].get("enchant") != e:
                    rows.append({"slot": j, "enchant": e, "ours_enchant": ours[j].get("enchant"),
                                 "how": "enchant in True Pre-BiS's pool" if GT.enchant_allowed(e, GT.G.SLOT_TYPE[j], "prebis", zones)
                                 else "enchant kept out of True Pre-BiS"})
        out.append({"list": f"{x['site']} {x['page']} {x.get('variant') or ''}".strip(), "for": pg,
                    "playstyle": x.get("playstyle"), "differences": rows})
    return out


def swap_table(diffs, lists):
    """The unique swaps of the difference list: per (page, slot group, item or enchant), the sites that list it (Wowhead's table and
    ranked rows are one site; a site marked derived_from is not counted), whether it is in our pool (raceable) and the rule otherwise."""
    site_of = {f"{x['site']} {x['page']} {x.get('variant') or ''}".strip(): x for x in lists}
    out = {}
    for d in diffs:
        x = site_of.get(d["list"]) or {}
        for r in d.get("differences") or []:
            grp = 10 if r["slot"] in (10, 11) else 12 if r["slot"] in (12, 13) else r["slot"]
            what = ("item", r["item"]) if "item" in r else ("enchant", r["enchant"])
            k = (d["for"][0], d["for"][1], grp, what[0], what[1])
            row = out.setdefault(k, {"class": k[0], "spec": k[1], "slot": grp, what[0]: what[1], "name": r.get("name"), "how": r["how"],
                                     "rule": r.get("rule"), "sites": set(), "derived_only": set(), "lists": []})
            (row["derived_only"] if x.get("derived_from") else row["sites"]).add(x.get("site"))
            row["lists"].append(d["list"])
    rows = []
    for v in out.values():
        v["sites"], v["derived_only"] = sorted(v["sites"]), sorted(v["derived_only"] - set(v["sites"]))
        v["independent_sites"] = len(v["sites"])
        rows.append(v)
    return sorted(rows, key=lambda v: (v["class"], v["spec"], v["slot"], -v["independent_sites"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--parse", action="store_true")
    ap.add_argument("--coverage", action="store_true")
    ap.add_argument("--differences", action="store_true")
    ap.add_argument("--planner-codes", action="store_true", help="write raw/<date>/wowhead/planner-codes.json (outside the repository)")
    a = ap.parse_args()
    if a.parse:
        lists = []
        for f in sorted(RAW.glob("*/wowhead/wowhead-*.json")):
            lists += parse_wowhead(f)
        for f in sorted(RAW.glob("*/wowhead/planner-sets.json")):
            lists += parse_planner(f, f.parent / "planner-codes.json")
        lists += parse_wowtbc()
        rec = {"date": datetime.date.today().isoformat(), "note": __doc__.split("\n\n")[1], "lists": lists}
        OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        for x in lists:
            n = sum(len(v) for v in (x.get("slots") or {}).values()) if x.get("slots") else sum(1 for y in x.get("set") or [] if y.get("id"))
            print(f"{x['site']:8s} {x['page']:34s} {(x.get('variant') or '')[:30]:30s} {n:3d} items  playstyle {x['playstyle'] if isinstance(x['playstyle'], str) else [s['label'] for s in x['playstyle']]}"
                  + (f"  unparsed {x['unparsed_sections']}" if x.get("unparsed_sections") else "")
                  + (f"  enchant rows {len(x['enchants'])}" if x.get("enchants") else ""))
        print(f"wrote {OUT.relative_to(ROOT)} ({len(lists)} lists)")
    if a.planner_codes:
        for f in sorted(RAW.glob("*/wowhead/wowhead-*.json")):
            codes = planner_codes(f)
            o = f.parent / "planner-codes.json"
            o.write_text(json.dumps(codes, indent=1) + "\n", encoding="utf-8")
            print(f"wrote {o} ({len(codes)} codes over {len({c['page'] for c in codes})} pages)")
    if a.coverage or a.differences:
        rec = json.load(open(OUT, encoding="utf-8"))
        GT, repo, db, zones, ctx, se = context()
        if a.coverage:
            rows = coverage(rec["lists"], GT, repo, db, zones, ctx)
            rec["coverage"] = rows
            for r in rows:
                if not r.get("slots"):
                    print(f"{r['site']:8s} {r['page']:34s} {(r.get('variant') or '')[:26]:26s} no slots")
                    continue
                print(f"{r['site']:8s} {r['page']:34s} {(r.get('variant') or '')[:26]:26s} {r['slots']:2d} slots  db {r['in_database']:.0%}  "
                      f"phase {r['phase1_or_mc_ony']:.0%}  True Pre-BiS {r['in_true_prebis']:.0%}  Easy {r['in_easy']:.0%}"
                      + ("  CLASSIC COPY" if r["classic_copy"] else "") + (f"  -> {r['for'][0]} {r['for'][1]}" if r.get("for") else "  (no page of ours)"))
        if a.differences:
            rec["differences"] = differences(rec["lists"], GT, repo, db, zones, ctx, se)
            for d in rec["differences"]:
                ds = d.get("differences") or []
                n_in = sum(1 for r in ds if r["how"] in ("in True Pre-BiS's pool", "enchant in True Pre-BiS's pool"))
                print(f"{d['list'][:60]:60s} -> {d['for'][0]} {d['for'][1]}: {len(ds)} differences, {n_in} in our pool (raceable)"
                      + (f"  [{d['why']}]" if d.get("why") else ""))
            rec["swaps"] = swap_table(rec["differences"], rec["lists"])
            sw = rec["swaps"]
            print(f"== unique swaps {len(sw)}: in our pool {sum(1 for v in sw if 'pool' in v['how'] and 'kept' not in v['how'])}, "
                  f"kept out {sum(1 for v in sw if 'kept out' in v['how'])}, not in the database "
                  f"{sum(1 for v in sw if 'database' in v['how'])}; listed by two independent sites "
                  f"{sum(1 for v in sw if v['independent_sites'] >= 2)}")
        OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
