"""The checklist's two recipe tabs, Enchanting recipes and Tailoring recipes (2026-12-14; the Delegator, for the user's first-hand ask:
"combine both my list and your revised list and what is actually high priority and add it to its own tab on the checklist. And do the same
for tailoring"; the draft read and revised the same day). Built at every refresh (plan.py) from:
- recipe_facts.facts(name): the client tables, Classic's sources, the fresh armory's known recipes and skills, the gear guide's demand;
- recipes/recipe-drops.json: the Classic dump's drop chances for the recipe items;
- the Wowhead Forever reads of 2026-12-14 written out below (WH: the approved method, one tab, 28 reads, stopped at the first non-200, a 404
  for Pattern: Felcloth Bag);
- the armory's reputations (standings) and ForeverTape's currency export (Merchant's Favor, todo.exports).
No auction prices; a vendor's cost in its own currency only. Alliance only (the user's rule).

Each tab opens with two boxes (the Delegator, 2026-12-14): **Learn today** (not known, the recipe's rank met, the source open, nothing else
missing) and **Learn next** (one or two things missing, each named). Then the tables.

    python _reference/data/characters/recipe_tabs.py <name> [--md out.md]   (the Markdown of both tabs, for a read)"""
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(HERE), str(DATA / "raidsim"), str(DATA)]
import gear_lists as GL  # noqa: E402

ENABLED = {"arcea"}   # characters with the recipe tabs (2026-12-14: Arcea, Enchanting and Tailoring)
DROPS = json.load(open(HERE / "recipes" / "recipe-drops.json", encoding="utf-8"))["items"]
MAPS = {30: "Alterac Valley", 229: "Blackrock Spire", 429: "Dire Maul", 329: "Stratholme", 289: "Scholomance", 189: "Scarlet Monastery",
        230: "Blackrock Depths", 109: "Sunken Temple", 349: "Maraudon", 409: "Molten Core", 469: "Blackwing Lair",
        249: "Onyxia's Lair", 309: "Zul'Gurub", 509: "Ruins of Ahn'Qiraj", 531: "Temple of Ahn'Qiraj", 533: "Naxxramas"}
RAID_MAPS = {409, 469, 309, 509, 531, 533}   # Onyxia's Lair (249) is open since 2026-12-09
MF = "Merchant's Favor"
ACA = (2586, "Azeroth Commerce Authority")
ALY = "Alynsia <Enchanter>, Three Corners, Redridge Mountains"
MIV = "Mivin Shadowweave <Tailor>, Redridge Mountains"
ALYNSIA = {249476: 45, 249477: 45, 249478: 45, 249479: 45, 249480: 45, 249481: 45, 249496: 120, 249502: 120, 249503: 120,
           249504: 120, 249505: 120, 249510: 120, 249525: 240, 249526: 240, 249534: 240, 249535: 240, 249536: 240, 249538: 240,
           249539: 240, 274393: 240, 274394: 240, 274398: 240, 274399: 240, 274401: 240, 289560: 180}
MIVIN = {254036: 60, 254080: 60}
ACA_STANDING = {120: "Friendly", 240: "Honored"}   # guide sites, not checked: Alynsia's 120- and 240-Favor formulas
SEAL = ("Aisarra Nightmeadow <Keeper of Knowledge>, Mount Hyjal: 1 Seal of Armorcrafting, or {n} Malleable Essence of Nature. "
        "The Seal is the reward of Friendly Advice (level 60, not sharable; Wowhead lists it after Skill Issue and shows no "
        "reputation requirement). The Essence comes from disenchanting item-level-65 epics of The Barrow Deeps (Wowhead lists "
        "Snowrunners, from Chillhowl, and Rootsilk Cuffs)")
WH = {  # item -> (source text, obtainable now)
    249524: ("drop: Thuzadin Acolyte, Stratholme (Wowhead Forever: 1,436 of 24,424 kills, 5.9%)", True),
    249523: ("drop: Spectral Tutor, Scholomance (Wowhead Forever: 293 of 7,701 kills, 3.8%)", True),
    254134: ("vendor: Dala Fairmaw <Quartermaster>, Mount Hyjal, 10 Deadwood Tribal Beads; needs Barkskin Burrow Honored", None),
    254124: ("vendor: Pexmit, Mount Hyjal, 9 gold", True),
    254140: ("drop: Venom Belcher, Stratholme (Wowhead Forever: 620 of 17,418 kills, 3.6%)", True),
    273124: ("drop: Baroness Anastari, Stratholme (Wowhead Forever: 742 of 10,961 kills, 6.8%)", True),
    228993: ("Wowhead Forever lists no source for this copy; the Classic pattern 14510 is the other teaching item", False),
    14513: ("drop: Firebrand Pyromancer, Blackrock Spire (Wowhead Forever: 407 of 2,168 kills, 18.8%)", True),
    16252: ("drop: Scarlet Spellbinder, Western Plaguelands (Wowhead Forever: 25 of 10,394 kills, 0.24%)", True),
    16253: ("rare world drop: Wowhead Forever counts 1-2 drops each from Blackrock Spire mobs (Rage Talon Dragonspawn 2 of "
            "28,267 kills)", True),
    16219: ("drop: Legashi Rogue, Azshara (Wowhead Forever: 81 of 12,101 kills, 0.67%), Legashi Blackguard (29 of 5,178)", True),
    16245: ("rare world drop: Wowhead Forever counts single drops from many mobs (Western Plaguelands, Hinterlands)", True),
    20548: ("Wowhead Forever: contained in an item (its name not read: the reads stopped at a 404)", None),
}
for _i in range(275580, 275586):
    WH[_i] = ("vendor: Mishta <General Trade Goods Vendor>, Cenarion Hold, Silithus, 7 gold 10 silver 52 copper", None)
T1_ITEMS = list(range(273972, 273976)) + list(range(274008, 274012)) + list(range(273988, 273996))
for _i in T1_ITEMS:
    WH[_i] = (SEAL.format(n=8 if _i in (273972, 274008, 273988, 273992) else 6), None)
ROUTE_T1 = "Malleable Essence route; Seal route to confirm for the Alliance"
VENDOR_FACTION = {"Shen'dralar Provisioner": (809, "Shen'dralar", "Friendly")}   # Classic: the Provisioner sells to Shen'dralar Friendly
FAV_SRC = ("Merchant's Favor is a currency (id 3402) from the Azeroth Commerce Authority's work: You're Hired! gives 25 and Special "
           "Deliveries 30 (Marcy Baker); other sources not read")
NEAR_SKILL = 25   # "Learn next": a skill gap this close counts as near (the Delegator, 2026-12-14)
RANK = ["Hated", "Hostile", "Unfriendly", "Neutral", "Friendly", "Honored", "Revered", "Exalted"]
ENCH_HIGH_DROP = ["Bracer: Healing Power"]   # the Delegator's revision: moved to Next
ENCH_HIGH_ADD = ["Chest: Greater Stats", "Boots: Greater Agility"]
ENCH_NEXT = ["Weapon: Agility", "Gloves: Superior Strength", "2H Weapon: Agility", "Chest: Major Intellect", "Bracer: Healing Power"]
TAIL_NOTES = {
    "Felcloth Bag": "Suggest: out of A until a source appears. The pattern is in neither the Forever client nor Wowhead "
                    "Forever (404); a Warlock-only bag",
    "Robe of the Archmage": "Mage only: yours to wear",
    "Gloves of Spell Mastery": "worn by Priest, Mage, Warlock",
    "Bottomless Bag": "two teaching items in one row: the Classic pattern (14510) and a Forever copy (228993) with no source",
    "Soul Pouch": "Warlock only: a sale item for you",
    "Robe of the Void": "Warlock only: a sale item for you", "Truefaith Vestments": "Priest only: a sale item for you",
    "Mooncloth Reagent Bag": "Barkskin Burrow is a Forever faction our reputation table does not list yet",
    "Runed Stygian Belt": "Classic: a Scourge Invasion reward; Wowhead Forever shows a container",
}


def gold(c):
    g, s, cp = c // 10000, c // 100 % 100, c % 100
    return " ".join(p for p in (f"{g} gold" if g else "", f"{s} silver" if s else "", f"{cp} copper" if cp else "") if p) or "0"


def reachable(c):
    """A Classic drop source open in Forever today: a dungeon, an open-world mob (not a world boss) or Onyxia's Lair; Molten Core and the
    later raids are not in Forever, world bosses have no live source; no spawn in the dump (a scripted or summoned boss): unknown."""
    w = c.get("where") or ""
    if not w:
        return None
    if w.startswith("instance map"):
        return int(w.split()[-1]) not in RAID_MAPS
    return c.get("rank") != 3


def classic_source(x):
    out, ok = [], None
    for v in x["classic_vendors"][:2]:
        where = f", {v['zone']}" if v["zone"] else ""
        out.append(f"vendor (Classic data): {v['name']}{where}" + (", limited stock" if v["limited"] else ""))
        ok = True
    d = DROPS.get(str(x["item"])) or {}
    cr = d.get("creatures") or []
    if cr:
        best = sorted(cr, key=lambda c: ({True: 0, None: 1, False: 2}[reachable(c)], -c["chance"]))[:2]
        parts = []
        for c in best:
            w = c.get("where") or ""
            if w.startswith("instance map"):
                w = MAPS.get(int(w.split()[-1]), w)
            parts.append(f"{c['name']}{', ' + w if w else ''} ({c['chance'] * 100:.2g}%)")
        more = f", and {d['creatures_total'] - len(best)} more" if d.get("creatures_total", 0) > len(best) else ""
        out.append("drop (Classic data): " + "; ".join(parts) + more)
        rs = [reachable(c) for c in cr]
        ok = True if (ok or True in rs) else (None if None in rs else False)
    for o in (d.get("objects") or [])[:1]:
        out.append(f"container (Classic data): {', '.join(o['names'][:1])} ({o['chance'] * 100:.2g}%)")
        ok = True   # a dungeon or world container (none of the recipes' containers is in a closed raid)
    if x["classic_world_drop_levels"] and not cr:
        out.append(f"world drop (Classic data, mob levels {x['classic_world_drop_levels'][0]}-{x['classic_world_drop_levels'][-1]})")
        ok = True
    for q in x["classic_quests"][:1]:
        out.append(f"quest (Classic data): {q.get('name', q) if isinstance(q, dict) else q}")
        ok = True
    return out, ok


def faction_cap(fid, standing):
    """Rule 8 (gear_lists.rep_capped, raidsim/rep-attainable.json): None when our table lets you reach the standing, else the mark."""
    return GL.rep_capped(fid, RANK.index(standing)) if fid and standing else None


def source(r):
    """(text, obtainable now: True, "likely" (Classic data, not checked), "rep" (not reachable yet by our table), False, or None for
    'to confirm')."""
    if not r["items"]:
        if r["acquire"] == 1:
            return "learned with the skill", True
        return "no teaching item in Forever's client tables", False
    texts, oks = [], []
    for x in r["items"]:
        it = x["item"]
        rep, cap = "", None
        if x["faction"]:
            cap = faction_cap(x["faction_id"], x["standing"])
            rep = f"; needs {x['faction']} {x['standing']}" + (" (not reachable yet: our reputation table)" if cap else "")
        if it in ALYNSIA:
            texts.append(f"vendor: {ALY}, {ALYNSIA[it]} {MF}")
            oks.append(True)
        elif it in MIVIN:
            texts.append(f"vendor: {MIV}, {MIVIN[it]} {MF}")
            oks.append(True)
        elif it in WH:
            t, ok = WH[it]
            if it == 254134:
                ok = "rep" if faction_cap(2747, "Honored") else True
            elif x["faction"]:
                ok = "rep" if cap else True
            texts.append(t + (rep if "needs" not in t else ""))
            oks.append(ok)
        else:
            c, ok = classic_source(x)
            vf = next((VENDOR_FACTION[v["name"]] for v in x["classic_vendors"] if v["name"] in VENDOR_FACTION), None)
            if vf:
                vcap = faction_cap(vf[0], vf[2])
                rep += f"; the vendor sells to {vf[1]} {vf[2]}" + (" (not reachable yet: our reputation table)" if vcap else "")
                cap = cap or vcap
            if c:
                texts.append("; ".join(c) + rep + " (not checked on Wowhead Forever)")
                oks.append("rep" if cap else ("likely" if ok else ok))
            else:
                texts.append(f"no source in the Classic dump; not read on Wowhead Forever (item {it}, "
                             f"{gold(x['buy_copper'])} in the client's price field)")
                oks.append(False)
    order = [True, "likely", None, "rep", False]
    ok = min(oks, key=order.index) if oks else False
    return " / ".join(dict.fromkeys(texts)), ok


def word(ok, r):
    if r["known"]:
        return "known"
    return {True: "yes", "likely": "likely (Classic data, not checked)", "rep": "not reachable yet (our table)",
            False: "not obtainable yet", None: "to confirm"}[ok]


def recipe_rank(r):
    """The Forever recipe item's own RequiredSkillRank (the rank the game checks to learn), the lowest of its teaching items; None
    without one."""
    asks = [x["item_skill"] for x in r["items"] if x.get("item_skill")]
    return min(asks) if asks else None


def merge_same(rs):
    """One row per recipe name: a pattern taught by two items (Bottomless Bag: the Classic drop and a Forever copy) is one row with both
    teaching items in its source cell."""
    by = {}
    for r in rs:
        if r["name"] in by:
            m = by[r["name"]]
            m["items"] = m["items"] + r["items"]
            m["known"] = m["known"] or r["known"]
            m["skill"] = min(m["skill"], r["skill"])
            m["lower"] = m["lower"] + [x for x in r["lower"] if x not in m["lower"]]
        else:
            by[r["name"]] = dict(r)
    return list(by.values())


class Ctx:
    """The character's state the boxes judge against: skills, standings by faction id, the Favor held."""

    def __init__(self, name, F):
        self.F = F
        self.skill = F["skills"]
        arm = ROOT / "_characters" / name / "armory"
        reps = json.load(open(arm / "reputations.json", encoding="utf-8"))
        self.rep = {x["faction"].get("id"): x["standing"] for x in reps.get("reputations", [])}
        self.fetched = (arm / "fetched.txt").read_text(encoding="utf-8").strip()
        import todo
        cfg = json.load(open(ROOT / "_characters" / name / "character.json", encoding="utf-8"))
        char = json.load(open(arm / "profile.json", encoding="utf-8"))["name"]
        r = todo.currency({"exp": todo.exports(cfg, char)}, 3402, MF)
        self.favor = int(float(r["quantity"])) if r and todo.num(r.get("quantity")) is not None else None
        self.favor_read = todo.read_at(r["read_at"]) if self.favor is not None and r.get("read_at") else None

    def standing(self, fid):
        s = self.rep.get(fid)
        return (RANK.index(s["name"]) if s and s.get("name") in RANK else None), s

    def lacks(self, fid, fname, need, note=""):
        """A missing standing as (text, near: one reputation step away), or None when it is met. A faction not met yet counts as
        Neutral."""
        idx, s = self.standing(fid)
        if idx is not None and idx >= RANK.index(need):
            return None
        have = f"you are {s['name']}" if s else "not met yet"
        return f"{fname} {need} ({note + '; ' if note else ''}{have})", RANK.index(need) - (3 if idx is None else idx) <= 1


def missing(r, line, ok, okw, cx):
    """What stands between the character and learning the recipe: None when it is not a box row (known, the source closed or
    unsettled), else the list of missing things as (text, near) (empty: learn today)."""
    if r["known"] or okw == ROUTE_T1 or ok not in (True, "likely"):
        return None
    m = []
    have = cx.skill[line]
    rr = recipe_rank(r) or r["skill"]
    if rr > have:
        m.append((f"{line} {rr} ({rr - have} above your {have})", rr - have <= NEAR_SKILL))
    needs = [(x["faction_id"], x["faction"], x["standing"]) for x in r["items"] if x.get("faction")]
    if needs and len(needs) == len(r["items"]):   # every teaching item asks a standing: the lowest
        fid, fn, st = min(needs, key=lambda n: RANK.index(n[2]))
        t = cx.lacks(fid, fn, st)
        if t:
            m.append(t)
    costs = [ALYNSIA.get(x["item"]) or MIVIN.get(x["item"]) for x in r["items"]]
    costs = [c for c in costs if c]
    if costs:
        cost = min(costs)
        if cx.favor is None:
            m.append((f"{cost} Favor (your balance not read)", True))
        elif cx.favor < cost:
            m.append((f"{cost} Favor (you hold {cx.favor})", True))
        need = ACA_STANDING.get(cost) if any(x["item"] in ALYNSIA for x in r["items"]) else None
        if need:
            t = cx.lacks(ACA[0], ACA[1], need, "guide sites, to confirm")
            if t:
                m.append(t)
    return m


def miss_texts(m):
    return None if m is None else [t for t, _ in m]


def miss_near(m):
    return m is not None and all(n for _, n in m)


def build_rows(name, F=None):
    """Both tabs' rows: {"ench": [(tier, title, note, rows)], "tail": rows, ...}; a row is a dict of the table's cells and its box state."""
    import recipe_facts
    F = F or recipe_facts.facts(name)
    cx = Ctx(name, F)

    def row(r, line, tier):
        dem = F["demand"].get(r["name"]) or {}
        src, ok = source(r)
        okw = ("known" if r["known"] else ROUTE_T1) if r["items"] and all(x["item"] in T1_ITEMS for x in r["items"]) else word(ok, r)
        have = cx.skill[line]
        rr = recipe_rank(r)
        basis = r["skill_basis"].replace("Classic learn rank", "Classic's learn rank").replace("client yellow rank", "the client's yellow rank")
        if rr is not None:
            sk = (f"Learn at {rr} (the recipe)" + (" - you have it" if rr <= have else f" - {rr - have} above yours")
                  + (f"; craft difficulty {r['skill']} ({basis})" if r["skill"] and r["skill"] != rr else ""))
        elif r["skill"]:
            sk = (f"{r['skill']} ({basis}; no recipe item rank)"
                  + (" - you have it" if r["skill"] <= have else f" - {r['skill'] - have} above yours"))
        else:
            sk = "-"
        low = ", ".join(f"{x['name']}{' (known)' if x['known'] else ''}" for x in r["lower"]) or "-"
        prod = r.get("product") or {}
        lock = f"; usable by {', '.join(prod['classes'])} only" if prod.get("classes") else ""
        return {"tier": tier, "demand": f"{dem['uses']} / {dem['specs']}" if dem else "-", "known": r["known"], "skill": sk,
                "source": src + lock, "obtain": okw, "replaces": low, "likely": ok == "likely", "missing": miss_texts(missing(r, line, ok, okw, cx)), "near": miss_near(missing(r, line, ok, okw, cx)),
                "uses": dem.get("uses", 0), "specs": dem.get("specs", 0), "learn_now": ok is True and (rr or r["skill"]) <= have}

    ench = {e["label"]: e for e in F["enchanting"]}
    high = [x for x in ench if ench[x]["user_high"] and x not in ENCH_HIGH_DROP] + ENCH_HIGH_ADD
    miss = [x for x in high + ENCH_NEXT if x not in ench]
    if miss:
        raise SystemExit(f"recipe_tabs: labels not in the facts: {miss}")
    rest = [x for x in ench if x not in high and x not in ENCH_NEXT]

    def group(labels, tier):
        out = []
        for lbl in labels:
            rs = ench[lbl]["recipes"] or [{"name": lbl, "items": [], "acquire": 0, "known": False, "skill": 0, "skill_basis": "-",
                                           "lower": [], "product": None, "spell": None}]
            for r in rs:
                out.append(dict(row(r, "Enchanting", tier), label=lbl))
        return sorted(out, key=lambda x: (-x["uses"], -x["specs"], 0 if x["learn_now"] else 1, x["label"]))

    ench_groups = [
        ("High", "Your 15 with the Delegator's revision: Chest Greater Stats and Boots Greater Agility added, Bracer Healing Power moved to "
                 "Next. Revelation stays: your Hybrid Arcane/Frost True Pre-BiS and True BiS lists put it on the main hand. Boots Speed "
                 "stays for market demand (no list picks it: lists are for damage). Order: list demand, then whether you can learn it now.",
         group(high, "High")),
        ("Next", "Weapon Agility, Gloves Superior Strength, 2H Agility, Chest Major Intellect, Bracer Healing Power.", group(ENCH_NEXT, "Next")),
        ("Rest", "Everything else on the enchanting list.", group(rest, "Rest")),
    ]
    tail = []
    for t in F["tailoring"]:
        rs = merge_same(t["recipes"]) if t["recipes"] else []
        if not rs:
            tail.append({"tier": t["tier"], "label": t["label"], "demand": "-", "known": False, "skill": "-",
                         "source": "not in Forever's client tables", "obtain": "not obtainable yet", "replaces": "-", "likely": False,
                         "missing": None, "note": TAIL_NOTES.get(t["label"], "")})
            continue
        for r in rs:
            x = dict(row(r, "Tailoring", t["tier"]), label=t["label"])
            n = TAIL_NOTES.get(t["label"], "")
            if x["replaces"] != "-":
                n = (n + "; " if n else "") + f"replaces {x['replaces']}"
            x["note"] = n
            tail.append(x)
    return {"F": F, "cx": cx, "ench": ench_groups, "tail": tail, "tail_tiers": list(dict.fromkeys(t["tier"] for t in F["tailoring"]))}


def boxes(rows, tiers):
    """(learn today, learn next): rows in tier order; next (one or two things missing, every one near: a skill gap of NEAR_SKILL or
    less, Favor, or one reputation step; the Delegator, 2026-12-14) by tier, then the number of things missing."""
    today = [x for x in rows if x["missing"] == []]
    nxt = [x for x in rows if x["missing"] and len(x["missing"]) <= 2 and x.get("near")]
    today.sort(key=lambda x: tiers.index(x["tier"]))
    nxt.sort(key=lambda x: (tiers.index(x["tier"]), len(x["missing"])))
    return today, nxt


def favor_line(cx):
    held = (f" You hold {cx.favor} (ForeverTape's currency export, read {cx.favor_read})." if cx.favor is not None
            else " ForeverTape's currency export has no Favor row for you yet.")
    _, s = cx.standing(ACA[0])
    st = (f" You are {s['name']} {s['value']:,}/{s['max']:,} with the {ACA[1]} (armory, {cx.fetched})." if s
          else f" The armory ({cx.fetched}) shows no {ACA[1]} standing yet.")
    return (FAV_SRC + "." + held + st + " Guide sites (not checked) put Alynsia's 120-Favor formulas at Friendly and her 240-Favor ones at "
            "Honored; the standing her 45- and 180-Favor formulas and Mivin's 60-Favor patterns ask is not read.")


HOW = [("Skill to learn", "\"Learn at N (the recipe)\" is the Forever recipe item's own RequiredSkillRank, the rank the game checks to learn "
                          "it; \"above yours\" counts from it. The craft difficulty after it is Classic's learn rank, or the Forever "
                          "client's first rank where the recipe turns yellow where Classic has none."),
       ("Where it comes from", "Wowhead Forever where read on 2026-12-14 (one tab, stopped at the first non-200: Pattern: Felcloth Bag is "
                               "a 404 there); otherwise the Classic dump, marked \"Classic data\". Drop chances from Wowhead are its own "
                               "counts (drops of kills). Costs are in the vendor's own currency, no auction prices."),
       ("Obtainable now", "By our rules: a Forever vendor, a reputation our table lets you reach, a dungeon or open-world drop, or one of "
                          "the open raids (Hyjal Summit, The Barrow Deeps, Onyxia's Lair). \"likely\": a source from Classic data not "
                          "checked on Wowhead Forever. \"To confirm\": a drop whose boss has no spawn in the Classic dump, or a route "
                          "not settled."),
       ("Lists using it", "The gear guide's first-choice enchants over every class, spec and list: uses / specs.")]


# ---- Markdown (for a read) ----

def _md_box(today, nxt):
    o = ["### Learn today", "", "Not known, the recipe's rank met, the source open, nothing else missing.", ""]
    o += [f"- **{x['label']}** ({x['tier']}): {x['source']}" + (" (likely: Classic data, not checked)" if x["likely"] else "")
          for x in today] or ["- none"]
    o += ["", "### Learn next", "", "One or two things missing, each near (a skill gap of 25 or less, Favor, or one reputation step), each named.", ""]
    o += [f"- **{x['label']}** ({x['tier']}): needs {' and '.join(x['missing'])}. {x['source']}"
          + (" (likely: Classic data, not checked)" if x["likely"] else "") for x in nxt] or ["- none"]
    return o + [""]


def markdown(B):
    F, cx = B["F"], B["cx"]
    L = ["# Recipe tabs", "", f"Enchanting {cx.skill['Enchanting']}, Tailoring {cx.skill['Tailoring']}; known recipes and standings from "
         f"the armory read of {cx.fetched}. Client tables: " + ", ".join(f"{k} {v}" for k, v in F["client_tables"].items()) + ".", "",
         "How to read a row:"] + [f"- **{k}**: {v}" for k, v in HOW] + ["", "## Enchanting recipes", "", favor_line(cx), ""]
    allr = [x for _, _, rows in B["ench"] for x in rows]
    L += _md_box(*boxes(allr, ["High", "Next", "Rest"]))
    for title, note, rows in B["ench"]:
        L += [f"### {title}", "", note, "",
              "| Recipe | Lists using it (uses / specs) | Known | Skill to learn | Where it comes from | Obtainable now | Replaces |",
              "|---|---|---|---|---|---|---|"]
        L += [f"| {x['label']} | {x['demand']} | {'yes' if x['known'] else 'no'} | {x['skill']} | {x['source']} | {x['obtain']} | "
              f"{x['replaces']} |" for x in rows] + [""]
    L += ["## Tailoring recipes", "", "Your tiers as given (" + ", ".join(B["tail_tiers"]) + "); a note where the data suggests a move.", ""]
    L += _md_box(*boxes(B["tail"], B["tail_tiers"]))
    L += ["### All patterns", "", "| Tier | Pattern | Known | Skill to learn | Where it comes from | Obtainable now | Note |",
          "|---|---|---|---|---|---|---|"]
    L += [f"| {x['tier']} | {x['label']} | {'yes' if x['known'] else 'no'} | {x['skill']} | {x['source']} | {x['obtain']} | {x['note']} |"
          for x in B["tail"]]
    L += ["", "Open: the Alliance start of Skill Issue / Friendly Advice (Tier 1's Seal route); the Runed Stygian container's name; the "
          "rows marked \"likely\" are Classic data not read on Wowhead Forever; \"to confirm\" rows are drops whose boss has no spawn in "
          "the Classic dump.", ""]
    return "\n".join(L)


# ---- HTML (the checklist's panels) ----

def esc(t):
    return html.escape(str(t), quote=True)


def _h_box(today, nxt):
    def li(x, nx):
        need = f'<span class="sub"><strong>Needs</strong> {esc(" and ".join(x["missing"]))}</span>' if nx else ""
        lk = ' <span class="muted">(likely: Classic data, not checked)</span>' if x["likely"] else ""
        return (f'<li><strong>{esc(x["label"])}</strong> <span class="slot">{esc(x["tier"])}</span>{need}'
                f'<span class="sub">{esc(x["source"])}{lk}</span></li>')
    a = "".join(li(x, False) for x in today) or '<li class="muted">None today.</li>'
    b = "".join(li(x, True) for x in nxt) or '<li class="muted">None.</li>'
    return ('<div class="board">'
            f'<section class="card"><h3><span class="where">{len(today)} recipes</span>Learn today</h3>'
            f'<p class="small muted">Not known, the recipe\'s rank met, the source open, nothing else missing.</p><ul class="rec">{a}</ul></section>'
            f'<section class="card"><h3><span class="where">{len(nxt)} recipes</span>Learn next</h3>'
            f'<p class="small muted">One or two things missing, each near (a skill gap of 25 or less, Favor, or one reputation step), each named.</p><ul class="rec">{b}</ul></section></div>')


def _h_table(head, rows):
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tablewrap"><table class="rect"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def _how():
    return ('<details class="how"><summary>How to read a row</summary><ul>'
            + "".join(f"<li><strong>{esc(k)}</strong>: {esc(v)}</li>" for k, v in HOW) + "</ul></details>")


CSS = """
.rec { list-style: none; margin: 0; padding: 0; }
.rec li { padding: 6px 2px; border-top: 1px solid var(--line, #ddd); }
.rec li:first-child { border-top: 0; }
.rec .sub { display: block; font-size: .85em; opacity: .85; }
table.rect td, table.rect th { font-size: .85em; vertical-align: top; }
details.how { margin: 8px 0 14px; font-size: .9em; }
"""


def panels(B):
    """[(id, tab label, panel html)] for checklist.render."""
    cx = B["cx"]
    allr = [x for _, _, rows in B["ench"] for x in rows]
    e = [f'<h2>Enchanting recipes</h2><p class="small muted">Enchanting {cx.skill["Enchanting"]}; known recipes and standings from the '
         f'armory read of {esc(cx.fetched)}.</p><p class="small">{esc(favor_line(cx))}</p>', _h_box(*boxes(allr, ["High", "Next", "Rest"])),
         _how()]
    for title, note, rows in B["ench"]:
        e += [f'<h3>{esc(title)}</h3><p class="small muted">{esc(note)}</p>',
              _h_table(["Recipe", "Lists using it", "Known", "Skill to learn", "Where it comes from", "Obtainable now", "Replaces"],
                       [[x["label"], x["demand"], "yes" if x["known"] else "no", x["skill"], x["source"], x["obtain"], x["replaces"]]
                        for x in rows])]
    t = [f'<h2>Tailoring recipes</h2><p class="small muted">Tailoring {cx.skill["Tailoring"]}; your tiers as given ('
         f'{esc(", ".join(B["tail_tiers"]))}); a note where the data suggests a move. Known recipes from the armory read of '
         f'{esc(cx.fetched)}.</p>', _h_box(*boxes(B["tail"], B["tail_tiers"])), _how(), "<h3>All patterns</h3>",
         _h_table(["Tier", "Pattern", "Known", "Skill to learn", "Where it comes from", "Obtainable now", "Note"],
                  [[x["tier"], x["label"], "yes" if x["known"] else "no", x["skill"], x["source"], x["obtain"], x["note"]]
                   for x in B["tail"]]),
         '<p class="small muted">Open: the Alliance start of Skill Issue / Friendly Advice (Tier 1\'s Seal route); the Runed Stygian '
         'container\'s name.</p>']
    return [("recipes-ench", "Enchanting recipes", "".join(e)), ("recipes-tail", "Tailoring recipes", "".join(t))]


def counts(B):
    allr = [x for _, _, rows in B["ench"] for x in rows]
    et, en = boxes(allr, ["High", "Next", "Rest"])
    tt, tn = boxes(B["tail"], B["tail_tiers"])
    return {"enchanting": {"today": len(et), "next": len(en)}, "tailoring": {"today": len(tt), "next": len(tn)}}


def build(name, ctx=None):
    """The recipe tabs for checklist.render, or None for a character without them."""
    if name not in ENABLED:
        return None
    B = build_rows(name)
    return {"tabs": panels(B), "css": CSS, "counts": counts(B), "markdown": markdown(B)}


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--md")
    a = ap.parse_args()
    B = build_rows(a.name)
    if a.md:
        pathlib.Path(a.md).write_text(markdown(B), encoding="utf-8", newline="\n")
    print(json.dumps(counts(B)))


if __name__ == "__main__":
    main()
