"""(2026-12-08, the December re-pin, stage C: stage_e_texts_1204.py for the pin 9d41fb062 and the pick table of deep-runs/m1208 (the
Delegator's answers of 2026-12-08: Marksmanship's pick, the rogue hybrid's build, the demon rule, the pushes 114837-114867 the
simulator lacks: extra_1208()). The 12-04 docstring follows.)
(2026-12-04, the narrow re-pin: a copy of stage_e_texts_v2_1201.py for the pin 496baf7f1; the hotfix table re-read at the pin
(m1125/hotfix-table-1204.json: the Balance rework, pet and Hawk crit, Revelation and Windfury Totem's rules are in it), the footer the
Delegator gave (b) with the gear-lists sentence, no Balance rework banner; parts that still read records made on the earlier pin are
listed in the .md as such.)
Stage (e) a, the corrected sections (the audit session's rulings of 2026-12-01 ~07:4x and ~08:4x on stage-e-texts-1201.md), in the
form a player page prints, written to deep-runs/m1125/stage-e-texts-v2-1201.md: display names (never an id), prices as "about N g on one
realm's Alliance auction house, November 2026" (window counts stay in the research records), consumable lines per entry by job (main hand
and off hand named, the rule texts once a line, ties only as an "or" for the same job, no explosive, poisons without a price), the hotfix
lines from deep-runs/m1125/hotfix-table-1201.json (a row prints only where it is behind or not established and touches the page), the dated
slot notes (Felstriker, Hand of Edward the Odd, Spiritcaller Leggings, The Immovable Object, Grovekeeper Leggings, Revelation), the tank
lines, the hunter bag and ammo lines, the Easy waist lines as ruled, the weapon-variant lines, the auction cost lines and the preset lines.
Read-only apart from the .md. Each section names its records."""
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(DATA)]
import cons_final_report_1130 as F  # noqa: E402
import paths  # noqa: E402
import render_start_here as RS  # noqa: E402

OUT = HERE / "m1208" / "stage-e-texts-1208.md"
T = json.load(open(HERE / "m1208" / "pick-table-1201.json", encoding="utf-8"))["table"]
HF = {r["id"]: r for r in json.load(open(HERE / "m1125" / "hotfix-table-1204.json", encoding="utf-8"))["rows"]}
SPECS = json.load(open(DATA / "raidsim" / "specs.json", encoding="utf-8"))
DB = {x["id"]: x for x in json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"),
                                         encoding="utf-8"))["items"]}
TIERS = DATA / "raidsim" / "gear_sets" / "forever" / "tiers"
# (2026-12-04) the prices the audited 12-01 texts read: the auction cache as committed in e1c35f3b (windows to 2026-11-30). The working
# copy has grown since with the character refreshes (December windows), which would move prices the re-pin does not touch and make
# "November 2026" wrong
import subprocess  # noqa: E402
MARKET = json.loads(subprocess.run(["git", "-C", str(HERE), "show", "e1c35f3b:_reference/data/characters/cache/market-110.json"],
                                   capture_output=True, text=True, encoding="utf-8", check=True).stdout)["items"]
F.MARKET.clear()
F.MARKET.update(MARKET)
CONS = json.load(open(HERE / "cons-entry-1130.json", encoding="utf-8"))
MONTH = "on one realm's Alliance auction house, November 2026"
MELEE = {"warrior|Arms", "warrior|Fury", "rogue|Assassination", "rogue|Combat", "rogue|Subtlety", "rogue|Hybrid Assassination/Combat",
         "rogue|Hybrid Assassination/Subtlety", "shaman|Enhancement", "shaman|Hybrid Elemental/Enhancement", "druid|Feral Combat",
         "paladin|Retribution", "paladin|Hybrid Protection/Retribution", "paladin|Hybrid Holy/Retribution", "hunter|Survival",
         "hunter|Hybrid Beast Mastery/Survival"}
HAWK = {"hunter|Beast Mastery", "hunter|Hybrid Beast Mastery/Marksmanship", "hunter|Hybrid Beast Mastery/Survival", "hunter|Survival"}
PETS = {"hunter|Beast Mastery", "hunter|Hybrid Beast Mastery/Marksmanship", "hunter|Hybrid Beast Mastery/Survival", "hunter|Survival",
        "warlock|Demonology", "warlock|Destruction", "warlock|Hybrid Affliction/Destruction"}
BUILDS = {}


def builds(cls):
    if cls not in BUILDS:
        BUILDS[cls] = {b["id"]: b for b in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}
    return BUILDS[cls]


def dn(cls, bid):
    if bid.startswith("sim preset: "):
        return f"the simulator's own {bid[len('sim preset: '):]} build"
    b = builds(cls).get(bid)
    if not b:
        return bid
    import render_modes as RM   # the name the pages print (bname), with the talent split to tell near names apart
    n, sp = RM.bname(cls, b), RS.split_of(cls, RS.flat(b))
    return n if sp in n else f"{n} ({sp})"


def gold(copper):
    """Money in words (the audit session: "12 s" read as seconds)."""
    if copper >= 10000:
        return f"about {copper / 10000:.0f} gold"
    if copper >= 100:
        return f"about {copper / 100:.0f} silver"
    return f"about {copper:.0f} copper"


def price(i, long=False):
    m = MARKET.get(f"{i}:")
    return (f"{gold(m[1])} {MONTH}" if long else gold(m[1])) if m else None


SUPPLY = "Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde)"
# how a player gets it, where the records' own text is bookkeeping (the audit session's ruling 2 on the v2 file); each from
# consumable-sources.json or the Classic dump (quests.csv: 4802/4806 Winterspring, zone 618; 2581-2602 Blasted Lands, zone 4)
HOW = {
    13510: "made by alchemists (recipe from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix)",
    13512: "made by alchemists (recipe from Scholomance or Pix Xizzix)",
    13511: "made by alchemists (recipe from Stratholme or Pix Xizzix)",
    20452: "cooked; the recipe is a quest reward in Silithus (Kitchen Assistance)",
    250070: "cooked; the recipe drops in Winterspring",
    250937: f"made by alchemists; the recipe needs {SUPPLY}",
    250943: f"made by alchemists; the recipe needs {SUPPLY}",
    250343: f"made by alchemists; the recipe needs {SUPPLY}",
    250341: f"made by alchemists; the recipe needs {SUPPLY}",
    3825: "made by alchemists (trainer recipe)",
    12451: "turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)",
    12460: "turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)",
    8412: "a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)",
    8410: "a Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages)",
    8423: "a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)",
    12662: ("binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in "
            "Forever"),   # the audit session's reading of the Warcraft Wiki and Wowhead (2026-12-01): the dump's flattened group misleads
    21151: "fished; the auction house",
}
WARLOCK_STONES = {"Major Spellstone", "Major Firestone", "Greater Firestone", "Firestone", "Spellstone", "Greater Spellstone"}
_PROF = {}


def profession(i):
    """The Classic dump's profession for a crafted item: its craft spell (craft_spells.csv), the recipe teaching it (recipe_items.csv),
    the recipe's skill; trainer-taught when no recipe item teaches it."""
    import csv
    if not _PROF:
        raw = DATA / "raw" / "2026-11-09-cmangos-classic-db-c33f90b8e"
        crafts = {}
        for r in csv.DictReader(open(raw / "craft_spells.csv", encoding="utf-8")):
            if r.get("creates"):
                crafts.setdefault(int(r["creates"]), r["spell"])
        teach = {}
        for r in csv.DictReader(open(raw / "recipe_items.csv", encoding="utf-8")):
            if r.get("teaches"):
                teach[r["teaches"]] = r.get("required_skill")
        learns = {}
        for r in csv.DictReader(open(raw / "learn_spells.csv", encoding="utf-8")):
            learns.setdefault(r["learns"], r["spell"])
        trainer = {r["spell"]: r["reqskill"] for r in csv.DictReader(open(raw / "trainer_spells.csv", encoding="utf-8"))
                   if r.get("reqskill") not in (None, "", "0")}
        _PROF.update(crafts=crafts, teach=teach, learns=learns, trainer=trainer)
    sp = _PROF["crafts"].get(i)
    if not sp:
        return None
    ls = _PROF["learns"].get(sp)
    sk = _PROF["teach"].get(sp) or (_PROF["teach"].get(ls) if ls else None) or _PROF["trainer"].get(sp) or (_PROF["trainer"].get(ls) if ls else None)
    skill = {"171": "alchemists", "185": "cooks", "333": "enchanters", "202": "engineers", "164": "blacksmiths", "165": "leatherworkers",
             "197": "tailors", "755": "jewelcrafters", "129": "first aid"}.get(sk or "")
    return f"made by {skill}" if skill else None


def how(i):
    """A few words on how a player gets it: the hand table above, else consumable-sources.json's "why" in full (bookkeeping prefixes and
    bracketed counts dropped, cut at a word), else the Classic dump's profession."""
    import re
    i = F.CP.LEGACY_IMBUE.get(i, i)
    if i in HOW:
        return HOW[i]
    r = F.ADM.get(str(i))
    if r and r.get("can_be_had_now") and r.get("why"):
        s = r["why"]
        s = re.sub(r"^(assumed|re-admitted[^:]*|admitted[^:]*|read[^:]*)\s*:\s*", "", s)
        while re.search(r"\s*\([^()]*\)", s):
            s = re.sub(r"\s*\([^()]*\)", "", s)
        s = s.split(";")[0].strip(" ,.")
        if "live database" in s or re.search(r"\b\d{4,}\b", s):
            s = None
        if s:
            return s if len(s) <= 80 else s[:80].rsplit(" ", 1)[0].rstrip(",;:") + " ..."
    return profession(i)


def pages_line(L, title, src, rows):
    L += [f"## {title}", "", f"Source: {src}.", ""] + rows + [""]


def hotfix_lines():
    L = []
    rows = []
    for k in sorted(T):
        cls, spec = k.split("|")[0], k.split("|")[1].replace(" (tank)", "")
        lines = []
        sh = pick_shares(k)
        pet = sum(v for n, v in sh.items() if n.startswith("Pet: "))
        wf = sh.get("Windfury Totem", 0)
        if k in PETS and pet > 0 and HF["pet-crit"]["status_at_pin"] == "behind":
            who = "the Succubus" if cls == "warlock" else "the pet"
            lines.append(f"This simulator build plays pets without melee crits, as the game did until Blizzard's fix of 2026-11-25, so "
                         f"{who}'s share ({pet:.0%} of this build's damage here) reads low.")
        if k in HAWK and HF["hawk-crit"]["status_at_pin"] == "behind":
            lines.append("Blizzard fixed Summoned Hawks' crit chance on 2026-11-25 (about 5% too low before): this build may read slightly "
                         "low here.")
        if wf > 0 and cls == "shaman" and HF["wf-icd"]["status_at_pin"] == "behind":
            lines.append("In the game Windfury Totem does not roll on your own Windfury Weapon's extra hits; the simulator learned that on "
                         f"2026-11-28, after this page's build, so this number may read up to about 4% high (the simulator's own Enhancement numbers fell "
                         f"by up to 4.4% with its fix; Windfury Totem is "
                         f"{wf:.0%} of this build's damage here).")
        if wf > 0 and k in ("warrior|Protection (tank)", "paladin|Protection (tank)") and HF["wf-icd"]["status_at_pin"] == "behind":
            lines.append("In the game Windfury Totem does not roll on shield strikes (Shield Slam, Shield Bash); the simulator learned that on "
                         f"2026-11-28, after this page's build, so this build's threat may read slightly high (Windfury Totem is {wf:.0%} "
                         "of its damage here).")
        # (2026-12-09, the Delegator's read H42: the poison trade change of 2026-11-25 predates the page data of 2026-12-08, so it is
        # not "changed since"; the consumables line already says it)
        if lines and (T[k].get("pick") or {}).get("build"):
            rows.append(f"- **{k}** ({dn(cls, T[k]['pick']['build'])}):")
            rows += [f"  - \"{x}\"" for x in lines]
            PAGE.setdefault(k, {})["changed"] = lines
    pages_line(L, "Changed in the game since this page's data (per page)",
               "deep-runs/m1125/hotfix-table-1204.json (statuses read at the pin 496baf7f1; the four rows behind there print no line, and 9d41fb062 is later: Balance, pet crit, hawk crit, the judgement "
               "refresh, Revelation, Windfury Totem's 100 ms cooldown with Windfury Weapon and shield strikes left out, and Stamina 15 hold there) "
               "and the audit session's texts of hotfix-notes-audit-1201.md; a row that holds or has no effect prints nothing. The 2026-12-01 notes, kept: the "
               "judgement refresh HOLDS (the pin refreshes a judgement on every landed white swing and Windfury Totem hit, whatever its "
               "time left: sim/paladin/judgement.go); Windfury Totem at the pin rolls on Windfury Weapon hits and shield strikes, which "
               "upstream stopped on 2026-11-28 (36c70c7a3; its own Enhancement numbers fell up to 4.4%): printed for the shamans and the "
               "shield tanks only, with the page's Windfury Totem share. Client-flag rows: Mutilate, Execute and Judgement match the Windfury "
               "Totem extra-attempt fix of 2026-11-16, whose cooldown the pin has (the client's 100 ms); Intensity on Incinerate touches no "
               "page pick; Two-Handed Weapon Specialization's Holy damage holds; Mind Vision is on no page", rows)
    return L


def pick_shares(k):
    pk = T[k].get("pick") or {}
    cls = k.split("|")[0]
    if not pk.get("entry"):
        return {}   # (2026-12-04) no pick on the new pin (Balance: every build fails the play check); the user decides at STOP B
    try:
        p = json.load(open(paths.raidsim_dir(cls) / f"{pk['entry']}-page.json", encoding="utf-8"))
    except FileNotFoundError:
        return {}
    return next((r.get("raid_shares") or {} for r in p["results"] if r["label"] == pk["build"]), {})


PAGE = {}   # the page texts by "class|spec" for the render (raidsim/page-texts.json)
CONS_BY_ENTRY = {}


def page_of_list(name):
    """The pick-table key of a list file stem (<class>-<spec slug>-<tier...>), else None."""
    import spec_modes as SM
    stems = {}
    for k in T:
        cls, spec = k.split("|")
        tank = "(tank)" in spec
        spec = spec.replace(" (tank)", "")
        stems[f"{cls}-{SM.slug(spec)}-" + ("tank-" if tank and cls == "druid" else "")] = k
    hits = [s for s in stems if name.startswith(s) or name + "-" == s]
    return stems[max(hits, key=len)] if hits else None


def footer():
    return ["## Footer (every raid page)", "", "> " + FOOTER, ""]


FOOTER = ("Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full "
            "raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names "
            "(a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell "
            "Piercing (on items: \"Decreases the magical resistances of your spell targets by N\") counts as Forever's piercing bonus, the "
            "simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage "
            "over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier "
            "simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current "
            "one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.")


def lists_holding(pred):
    out = []
    for f in sorted(TIERS.glob("*.gear.json")):
        items = json.load(open(f, encoding="utf-8")).get("items") or []
        if any(x and pred(x) for x in items):
            out.append(f.name.replace(".gear.json", ""))
    return out


def dated():
    d = json.load(open(HERE / "dated-slot-notes-1201.json", encoding="utf-8"))
    rows = []
    for n in d["notes"]:
        rows.append(f"- {n['name']} ({len(n['lists'])} lists): \"{n['name']}: {n['note']}.\"")
        for lk in n["lists"]:
            cls, spec = lk.split("|")[:2]
            pk = f"{cls}|{spec}"
            if pk in T:
                PAGE.setdefault(pk, {}).setdefault("dated", {})[n["name"]] = f"{n['name']}: {n['note']}."
    for iid, name, text in ((273932, "Spiritcaller Leggings", "its stats changed in the simulator's data after this page's (no expertise "
                             "now, 11 spell power and 11 healing instead; Strength 16 to 18, Agility 14 to 12, Intellect 15 to 14): "
                             "re-chosen at the next update"),
                            (19321, "The Immovable Object", "its block value changed in the simulator's data after this page's (79 to "
                             "66): re-chosen at the next update"),
                            (273896, "Grovekeeper Leggings", "its stats changed in the simulator's data after this page's (15 expertise "
                             "became 15 Agility): re-chosen at the next update")):
        ls = lists_holding(lambda x, i=iid: x.get("id") == i)
        rows.append(f"- {name} ({len(ls)} lists: {', '.join(ls) or 'none'}): \"{name}: {text}.\"")
        for nm_ in ls:
            pk = page_of_list(nm_)
            if pk:
                PAGE.setdefault(pk, {}).setdefault("dated", {})[name] = f"{name}: {text}."
    rev = lists_holding(lambda x: x.get("enchant") == 8217)
    rtxt = ("Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per "
            "area spell, not once per target): its number here is from before that change; re-chosen at the next update.")
    for nm_ in rev + ["mage-frost-prebis"]:
        pk = page_of_list(nm_)
        if pk:
            PAGE.setdefault(pk, {}).setdefault("dated", {})["Revelation"] = rtxt
    rows.append(f"- Revelation (Enchant Weapon - Revelation) on {len(rev)} lists ({', '.join(rev) or 'none'}) and as the \"or\" on Frost's "
                "staff line: \"Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and "
                "rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next "
                "update.\" Arcane and Arcane-Frost keep \"Revelation or Mighty Intellect\" with it (Arcane Missiles is a channel).")
    L = []
    pages_line(L, "Dated slot notes", "deep-runs/dated-slot-notes-1201.json (Felstriker, Hand of Edward the Odd), the simulator's item "
               "database at the pin against upstream 87ce9ed8a (the three item changes), hotfix-notes-audit-1201.md (Revelation); the list "
               "files scanned today", rows)
    return L


def mage_pierce():
    """(2026-12-01, the audit session) the four mage picks that take Arcane Subtlety: the piercing footer's floor is met without gear."""
    L = []
    for spec in ("Arcane", "Fire", "Frost", "Hybrid Arcane/Frost"):
        PAGE.setdefault(f"mage|{spec}", {}).update(
            pierce="Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.")
    pages_line(L, "Arcane Subtlety's piercing", "raidsim/piercing-share.json (p_talent 15); the mage talent tooltips",
               ["- the four mage pages that take Arcane Subtlety (Arcane, Fire, Frost, Arcane/Frost): \"Spell Piercing: this build's Arcane "
                "Subtlety already gives 15, past the bonus's floor of about 5 without any gear.\""])
    return L


def balance_shadow():
    L = []
    sh = T["priest|Shadow"]["pick"]
    PAGE.setdefault("druid|Balance", {}).update(
        lists_note="These lists were made before Balance's rework of 2026-11-25, for the earlier Balance build; this page's build is measured "
                   "in them as shown.")
    PAGE.setdefault("priest|Shadow", {}).update(
        lists_note=(f"These lists were made for {dn('priest', 'opt-shadow-dps-raid-dps')}, a build close to this page's "
                    f"{dn('priest', sh['build'])}: their stat values are within about 1% of each other, so the lists stand."),
        note=("With about 50 haste rating or more (none of the lists below has any), the rotation without Mind Flay clipping is as good or "
              "better: +0.4% at 50, +0.5% at 100."))
    pages_line(L, "Balance and Shadow", "stage-d2-notes.txt; the pick table; shadow-lists-1201.json", [
        "- Balance banner: none (the pin has the rework)",
        "- Balance lists line: \"These lists were made before Balance's rework of 2026-11-25, for the earlier Balance build; this page's "
        "build is measured in them as shown.\"",
        "- Balance guide stand-in: as written into guides/druid.json (guide-changes-1201.md).",
        f"- Shadow lists line: \"These lists were made for {dn('priest', 'opt-shadow-dps-raid-dps')}, a build close to this page's "
        f"{dn('priest', sh['build'])}: their stat values are within about 1% of each other, so the lists stand.\"",
        "- Shadow note: \"With about 50 haste rating or more (none of the lists below has any), the rotation without Mind Flay clipping is "
        "as good or better: +0.4% at 50, +0.5% at 100.\""])
    return L


def tanks():
    rows = []
    for k, cls, ent in (("warrior|Protection (tank)", "warrior", "prot-tank"), ("paladin|Protection (tank)", "paladin", "prot-tank"),
                        ("druid|Feral Combat (tank)", "druid", "feral-bear-tank")):
        p = json.load(open(paths.raidsim_dir(cls) / f"{ent}-page.json", encoding="utf-8"))
        ref = (p.get("reference") or {}).get("new") or {}
        pk = T[k]["pick"]
        row = next(r for r in p["results"] if r["label"] == pk["build"])
        s1 = (row.get("value") or {}).get("seed1") or {}
        refname = {"warrior": "the hand-written Protection build", "druid": "the hand-written bear build"}.get(cls, dn(cls, ref["build"]))
        refname += f" ({RS.split_of(cls, RS.flat(builds(cls)[ref['build']]))})"
        if pk["build"] == ref["build"]:
            txt = (f"Tank value 1.00: this build is the class's reference, in its True Pre-BiS gear (threat {s1.get('threat', 0):.0f} a second, "
                   f"damage taken {s1.get('dtps', 0):.0f} a second). A class's tank value compares builds of that class only.")
        else:
            txt = (f"Tank value {pk['number']:.2f}: this build's threat and damage taken against {refname} (= 1.00) in the same True Pre-BiS "
                   f"gear; this build: threat {s1.get('threat', 0):.0f} a second, damage taken {s1.get('dtps', 0):.0f} a second. A class's tank "
                   "value compares builds of that class only.")
        if cls == "druid":
            txt += f" The reference is a weak bear build, so the {pk['number']:.2f} says this build is about twice as good as it, not as other classes' tanks."
        rows.append(f"- {cls} ({dn(cls, pk['build'])}): \"{txt}\"")
        PAGE.setdefault(k, {})["tank"] = txt
    L = []
    pages_line(L, "Tank lines", "each tank entry's page record (page_setting.py)", rows)
    return L


def bags():
    rows = []
    for f in sorted((DATA / "raidsim" / "ml").glob("hunter-*.json")):
        rec = json.load(open(f, encoding="utf-8"))
        if not rec.get("class") or rec.get("variant"):
            continue
        for tier in ("prebis", "bis", "dungeon"):
            g = (rec.get("gear") or {}).get(tier) or {}
            b = g.get("bag")
            if not b:
                continue
            gear = json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"]
            rw = DB.get((gear[16] or {}).get("id")) or {}
            gun = rw.get("rangedWeaponType") == 3
            ammo = ("Thorium Shells (made by engineers; the auction house, about 29 copper each)" if gun else
                    "Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded "
                    "for them in Ironforge and Orgrimmar: not checked in Forever)")
            txt = f"Quiver or ammo pouch: {b['name']}, {b['haste']}% ranged attack speed ({b['source']}). Ammo: {ammo}."
            rows.append(f"- {rec['spec']} {tier} ({rw.get('name')}): \"{txt}\"")
            PAGE.setdefault(f"hunter|{rec['spec']}", {}).setdefault("bags", {})[tier] = txt
    L = []
    pages_line(L, "Hunter bag and ammo lines", "each hunter list block's bag; the list's ranged weapon; market-110.json; the Classic "
               "dump's quests 7341 and 7342 (A Fair Trade, Orgrimmar; Arrows Are For Sissies, Ironforge) for the arrow exchange", rows)
    return L


def waists():
    wo = json.load(open(HERE / "waist-or-1201.json", encoding="utf-8"))
    ew = json.load(open(HERE / "easy-waist-1130.json", encoding="utf-8"))
    rows = []
    for k in ("mage|Arcane", "paladin|Hybrid Holy/Retribution", "shaman|Elemental"):
        o = wo[k]["or"]
        t = f"Waist: {o['name']}, or Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), the same within 0.2%."
        rows.append(f"- {k} Easy: \"{t}\"")
        PAGE.setdefault(k, {})["waist"] = t
    for k, alt in (("mage|Hybrid Fire/Frost", wo["mage|Hybrid Fire/Frost"]["or"]), ("mage|Fire", wo["mage|Fire"]["or"])):
        less = abs(sum(alt["vs_shown"]) / 2)
        t = f"Waist: Highlander's Cloth Girdle (PvP), or {alt['name']} without PvP, about {less:.1%} less."
        rows.append(f"- {k} Easy: \"{t}\"")
        PAGE.setdefault(k, {})["waist"] = t
    for k in ("mage|Frost", "warlock|Demonology", "warlock|Destruction"):
        v = ew[k]
        no = v["nopvp_or"]
        r = next(x for x in v["raced"] if x["item"] == v["new_waist"]["item"])
        less = abs((no["seed1"] / r["seed1"] - 1 + no["seed2"] / r["seed2"] - 1) / 2)
        t = f"Waist: Highlander's Cloth Girdle (PvP), or {no['name']} without PvP, about {less:.1%} less."
        rows.append(f"- {k} Easy: \"{t}\"")
        PAGE.setdefault(k, {})["waist"] = t
    t = ("Waist (Horde): Defiler's Lamellar Girdle (PvP: Arathi Basin, Honored), or Omokk's Girth Restrainer without PvP, about 0.6% "
         "less.")
    rows.append(f"- paladin|Hybrid Protection/Retribution Easy (Horde): \"{t}\"")
    PAGE.setdefault("paladin|Hybrid Protection/Retribution", {})["waist"] = t
    L = []
    pages_line(L, "Easy waist lines", "waist-or-1201.json, easy-waist-1130.json, hyb-waist-1201.json; the audit session's ruling 5", rows)
    return L


KIND = {1: "Potion", 2: "Flask", 3: "Food", 6: "Stone or oil", 7: "Buff", 11: "Elixir", 12: "Conjured", 13: "Weapon imbue"}


def cons_lines():
    rows = []
    for cls in sorted(c for c in SPECS if isinstance(SPECS[c], dict)):
        for ename, e in sorted(SPECS[cls].items()):
            if not isinstance(e, dict) or not e.get("consumables"):
                continue
            c = e["consumables"]
            parts, rules = [], []
            mana_users = cls not in ("rogue", "warrior") and ename != "feral-bear-tank" and ename != "feral-cat-dps"

            def item(i, label=None):
                cat = F.CAT.get(i) or {}
                if cat.get("type") == 5:
                    return None   # no explosive on a page
                bits = [x for x in (how(i), price(i)) if x]
                if cls == "rogue" and cat.get("type") == 13:
                    bits = []
                return f"{label + ': ' if label else ''}{F.nm(i)}" + (f" ({'; '.join(bits)})" if bits else "")
            for k, lab in (("flaskId", "Flask"), ("foodId", "Food"), ("potId", "Potion"), ("conjuredId", "Conjured")):
                if isinstance(c.get(k), int):
                    x = item(c[k], lab)
                    if x:
                        parts.append(x)
                    if c[k] in (250937, 250943) and mana_users:
                        rules.append("the potion in a raid with mana support; solo or short of mana keep a mana potion")
                    if c[k] in (20452, 250070):
                        rules.append("Bear Bruscitti or Smoked Desert Dumplings (the same food)")
            el = [item(i) for i in c.get("elixirIds") or []]
            if el:
                parts.append("Elixirs: " + ", ".join(x for x in el if x))
            if 13452 in (c.get("elixirIds") or []):
                rules.append("Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts)")
            ex = [item(i) for i in c.get("extraIds") or [] if i != 12217]
            if [x for x in ex if x]:
                parts.append("Also: " + ", ".join(x for x in ex if x))
            if 12217 in (c.get("extraIds") or []):
                parts.append("Dragonbreath Chili")
                rules.append("eat Dragonbreath Chili last, after your food")
            for hand, keys in (("Main hand", ("mhWeaponImbueId", "mhImbueId")), ("Off hand", ("ohWeaponImbueId", "ohImbueId"))):
                hs = []
                for kk in keys:
                    if not isinstance(c.get(kk), int):
                        continue
                    if cls == "warlock" and F.nm(c[kk]) in WARLOCK_STONES:
                        hs.append(f"{F.nm(c[kk])} (you make it)")
                        continue
                    x = item(c[kk])
                    if x:
                        hs.append(x)
                if hand == "Main hand" and cls == "shaman" and ename == "enhancement-dps" and hs:
                    parts.append(f"{hand}: Windfury Weapon (your imbue) with " + " and ".join(hs) + " on top")
                elif hs:
                    parts.append(f"{hand}: " + (" with ".join(hs) if cls == "warlock" else " and ".join(hs)))
            k = f"{cls}|{ename}"
            if k == "rogue|combat-swords-raid":
                rules.append("off hand stone: Dense Sharpening Stone or Shadow Oil (the same)")
            if cls == "rogue":
                rules.append("make your poisons with your own Poisons skill: they cannot be traded for now (Blizzard, 2026-11-25)")
            rec = CONS.get(k) or {}
            nif = [r["name"] for r in rec.get("removed") or [] if "not now" in (r.get("why") or "")]
            era = F.CHECKS.get(f"raid_era {k}") or {}
            nif += [f"{x} ({' / '.join(f'{v:+.1%}' for v in g)})" for x, g in (era.get("gains") or {}).items()]
            line = f"- {k}: " + "; ".join(parts) + f". (Prices: {MONTH}.)"
            if rules:
                line += " " + "; ".join(r[0].upper() + r[1:] for r in dict.fromkeys(rules)) + "."
            if nif:
                line += " Not in Forever today: " + ", ".join(nif) + "."
            pairs = {}
            for r2 in (F.SECOND.get(k) or {}, F.THIRD.get(k) or {}, F.FOURTH.get(k) or {}, rec):
                for h in r2.get("pairs") or []:
                    pairs[h["id"]] = h
            if pairs:
                line += (" For more threat at less survival: " + "; ".join(
                    f"{h['name']} ({' / '.join(f'{v:+.1%}' for v in (h.get('gains') or []))} tank value)" for h in pairs.values()) + ".")
            rows.append(line)
            CONS_BY_ENTRY[k] = line[len(f"- {k}: "):]
    L = []
    pages_line(L, "Consumable lines (player form)", "specs.json's consumables as written; consumable-sources.json for how to get each "
               "(\"by the source rule\" items print no how); market-110.json for the prices; the removal records for \"not in Forever "
               "today\"", rows)
    return L


def variants():
    pf = json.load(open(paths.raidsim_dir("warrior") / "arms-2h-raid-page.json", encoding="utf-8"))
    pc = json.load(open(paths.raidsim_dir("rogue") / "combat-daggers-raid-page.json", encoding="utf-8"))
    f2 = next(r for r in pf["results"] if r["label"] == "fury-open-raid")["dps"]["page"]
    cd = next(r for r in pc["results"] if r["label"] == "combat-ml-raid")["dps"]["page"]
    fury, comb = T["warrior|Fury"]["pick"], T["rogue|Combat"]["pick"]
    fsplit = RS.split_of("warrior", RS.flat(builds("warrior")["fury-open-raid"]))
    csplit = RS.split_of("rogue", RS.flat(builds("rogue")["combat-ml-raid"]))
    tf = (f"With a two-handed weapon: Fury — two-hander ({fsplit}) in its own two-hander lists, {f2:.0f} "
          f"({f2 / fury['number'] - 1:+.1%} against dual-wield's {fury['number']:.0f}).")
    tc = (f"With daggers: Combat — daggers ({csplit}, Backstab from behind) in its own dagger lists, {cd:.0f} "
          f"({cd / comb['number'] - 1:+.1%} against Combat — Venom, swords, {comb['number']:.0f}).")
    PAGE.setdefault("warrior|Fury", {})["variant"] = tf
    PAGE.setdefault("rogue|Combat", {})["variant"] = tc
    L = []
    pages_line(L, "Weapon-variant lines", "the page records of arms-2h-raid and combat-daggers-raid; the names the audit session ruled "
               "(two builds on one page never share a display name)", [f"- Fury: \"{tf}\"", f"- Combat: \"{tc}\""])
    return L


def costs():
    a = json.load(open(HERE / "auction-race-1201.json", encoding="utf-8"))
    ench = {e.get("effectId"): e.get("name") for e in F.DB.get("enchants", [])}
    rows = []
    for k, v in sorted(a.items()):
        if not (isinstance(v, dict) and v.get("adopted")):
            continue
        r, race = v["row"], v["race"]
        en = next((ench.get((x or {}).get("enchant")) for sl, x in v.get("placed") or [] if sl == 14 and x), None) or "no enchant"
        en = en.replace("Enchant 2H Weapon - ", "").replace("Enchant Weapon - ", "")
        alt = " + ".join(x for x in (r.get("against") or []) if x)
        less = abs(sum(race[f"seed{s}"]["gain"] for s in (1, 2)) / 2)
        line = f"- {r['list']}: \"{r['name']} ({price(r['item'], long=True)}) with {en}, or {alt}, about {less:.1%} less.\""
        if "Blackblade" in alt:
            line += (" + \"Blackblade of Shahram's haste reaches only the wielder since 2026-11-25; you keep it either way, so this gap does "
                     "not move.\"")
        PAGE.setdefault("|".join(r["list"].split("|")[:2]), {}).setdefault("costs", {})[r["list"].split("|")[2]] = line[line.find('"') + 1:].replace('" + "', ' ').rstrip('"')
        if r["item"] == 944:
            line += " + the Revelation note on the staff's \"or\" enchant."
        rows.append(line)
    L = []
    pages_line(L, "Auction cost lines", "auction-race-1201.json; market-110.json (today's cache, as ruled)", rows)
    return L


def presets():
    rows = []
    for k, r in sorted(T.items()):
        p, pr = r.get("pick") or {}, r.get("preset") or {}
        if pr.get("gap") and pr["gap"] > 0:
            cls = k.split("|")[0]
            t = (f"{dn(cls, pr['label'])[0].upper() + dn(cls, pr['label'])[1:]}: {pr['number']:.0f} ({pr['gap']:+.2%} against this "
                 f"page's {p['number']:.0f}), level within the 0.5% the pages use.")
            rows.append(f"- {k}: \"{t}\"")
            PAGE.setdefault(k, {})["preset"] = t
    L = []
    pages_line(L, "Preset lines (ruling 2)", "the pick table", rows)
    return L



def extra_1208():
    """(2026-12-08, the Delegator's answers on stage C) the lines the re-pin adds: Marksmanship's pick change and its lists, the rogue
    hybrid's build change, the demon rule on every warlock page, the pushes 114837-114867 (cache of 2026-12-08 18:49) that no simulator
    has, on the pages they touch, and Revelation's second change."""
    rows = []

    def put(k, key, text):
        if k not in T:
            return
        if key in ("changed",):
            PAGE.setdefault(k, {}).setdefault(key, []).append(text)
        elif key == "dated":
            d = PAGE.setdefault(k, {}).setdefault("dated", {})
            d[text[0]] = text[1]
        else:
            PAGE.setdefault(k, {})[key] = text
        rows.append(f"- {k} [{key}]: \"{text if isinstance(text, str) else text[1]}\"")
    mm = T.get("hunter|Marksmanship", {}).get("pick") or {}
    lw = None
    try:
        p = json.load(open(paths.raidsim_dir("hunter") / "mm-lonewolf-raid-page.json", encoding="utf-8"))
        lw = next(r["dps"] for r in p["results"] if r["label"] == "mm-lone-wolf-raid")
    except (OSError, StopIteration):
        pass
    if mm.get("build") == "marksmanship-ml-raid" and lw:
        put("hunter|Marksmanship", "banner",
            f"This page's build changed on 2026-12-08: the Lone Wolf build, the pick before, now does {lw['page']:.0f} against this "
            f"build's {mm['number']:.0f}. Blizzard's class tuning of 2026-12-04 lowered Lone Wolf (20% to 15%), Arcane Shot (30% less), "
            "Hunter's Mark (143 to 90) and Trueshot Aura (100 to 90), and the build with a pet lost less. The Lone Wolf build is under "
            "Other setups, just below.")
        put("hunter|Marksmanship", "lists_note",
            "These lists were made for the Lone Wolf build, the pick until 2026-12-08; this build is measured in them as shown. A re-make "
            "for this build is pending; what it would gain is not measured (the Beast Mastery lists' set, made for a build with a pet, "
            "does 0.5% less for this build).")
    put("rogue|Hybrid Assassination/Subtlety", "lists_note",
        "These lists were made for this build's earlier version (Vile Poisons in place of Improved Gouge, changed on 2026-12-08); this "
        "build is measured in them as shown.")
    for k, r in sorted(T.items()):
        cls = k.split("|")[0]
        if cls != "warlock" or not (r.get("pick") or {}).get("build"):
            continue
        sh = pick_shares(k)
        pet = sum(v for n, v in sh.items() if n.startswith("Pet: "))
        base = ("Blizzard's hotfix of 2026-12-08 cut pets' auto attack damage by 20%. In the game demons do not take the cut yet (the "
                "official simulator's own combat log: a Sayaad's normal swing 154 after the hotfix, 153 expected without the cut, 122 "
                "with it), and neither do this page's numbers; the official simulator gives demons the cut. ")
        cut = None   # the pick's own number with upstream's cut (the worktree's records, WOW_FOREVER_DEMON_SWING_CUT=1, 2026-12-08)
        try:
            e_ = r["pick"]["entry"]
            on = json.load(open(pathlib.Path("F:/wow-forever-gate") / cls / "research" / "raid" / "raidsim" / f"{e_}-page.json",
                                encoding="utf-8"))
            off = json.load(open(paths.raidsim_dir(cls) / f"{e_}-page.json", encoding="utf-8"))
            g = lambda d_: next(x["dps"]["page"] for x in d_["results"] if x["label"] == r["pick"]["build"])
            cut = 1 - g(on) / g(off)
        except (OSError, StopIteration, KeyError):
            pass
        if pet > 0 and cut is None:
            raise SystemExit(f"{k}: no record with the cut")
        put(k, "changed", base + (f"With it this build would read about {cut:.1%} lower (its demon is {pet:.0%} of its damage here). "
                                  if pet > 0 else "This build keeps no demon out, so the cut would not move its number. ")
            + "Checked again at every new hotfix.")
    put("druid|Balance", "changed",
        "Blizzard's hotfixes of 2026-12-08 changed the Tier 1 5-piece bonus (Insect Swarm). No simulator has the change yet; Tier 1 drops "
        "in the raids that opened on 2026-12-09, after this page's lists.")
    for k in sorted(T):
        if k.startswith("hunter|") and (T[k].get("pick") or {}).get("build"):
            put(k, "changed",
                "Blizzard's hotfixes of 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot and Multi-Shot). No simulator has the "
                "change yet; Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists.")
    # (2026-12-09, the Delegator's second read, item 8) the Subtlety rank swords against Hemorrhage's dagger damage on 71309
    put("rogue|Subtlety", "dated", ("Honor-rank weapons", "Honor-rank weapons: the swords the \"If you have the honor rank\" lines name were measured on 2026-11-27, before client 1.60.1.71309, on which **Hemorrhage** deals 210% weapon damage with a dagger and 145% with any other weapon; the gain is not measured again, and with this page's dagger (Felstriker) it may not hold. Measured again with the next list re-make."))
    for k, d in list(PAGE.items()):
        if isinstance(d.get("dated"), dict) and "Revelation" in d["dated"]:
            d["dated"]["Revelation"] += " It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."
            rows.append(f"- {k} [dated]: Revelation's line extended")
    L = []
    pages_line(L, "Added at the December re-pin (2026-12-08)", "the Delegator's answers of 2026-12-08; the page records at 9d41fb062; "
               "the hotfix cache of 2026-12-08 18:49 (pushes 114837-114867)", rows)
    return L


def main_md():
    L = ["# Stage (e) a, corrected sections (2026-12-01; player-page form; not rendered)", "",
         "The texts as a player page prints them. Records in each section's Source line.", ""]
    for part in (footer, hotfix_lines, dated, balance_shadow, mage_pierce, tanks, bags, waists, cons_lines, variants, costs, presets, extra_1208):
        L += part()
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("written", OUT, len(L), "lines")


def main():
    main_md()
    for k, r in T.items():   # the consumable line of the page's pick's entry
        e = (r.get("pick") or {}).get("entry")
        if e and f"{k.split('|')[0]}|{e}" in CONS_BY_ENTRY:
            PAGE.setdefault(k, {})["consumables"] = CONS_BY_ENTRY[f"{k.split('|')[0]}|{e}"]
    for k in PAGE:
        if isinstance(PAGE[k].get("dated"), dict):
            PAGE[k]["dated"] = list(PAGE[k]["dated"].values())
    # (2026-12-09, the Delegator's R35) the Hunter's Mark note (r1209/mark_note_1209.py) came off in stage D: the patch is retired
    # (a1918cb1) and the hunter numbers are rank 4's (+90). class_notes stays as the place for a bias a whole class's numbers carry.
    class_notes = {}
    # (2026-12-09, stage D, the Delegator) push 114915: Pet Scaling's auto attack cut 20% -> 17%, in upstream 9aa8ca99, not at the pin
    pet_line = ("Blizzard's hotfix of 2026-12-09 raised pets' auto attack damage (the cut went from 20% to 17%); these numbers do not include it "
                "yet, and builds with a pet gain a little from it.")
    for k in [k for k in PAGE if k.startswith("hunter|")]:
        PAGE[k].setdefault("changed", []).append(pet_line)
    out = {"made": "2026-12-08", "source": "deep-runs/stage_e_texts_1208.py (stage_e_texts_1204.py at the pin 9d41fb062, with extra_1208)",
           "footer": FOOTER, "pages": PAGE, "class_notes": class_notes}
    (DATA / "raidsim" / "page-texts.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + chr(10), encoding="utf-8")
    print("written raidsim/page-texts.json:", len(PAGE), "pages")


if __name__ == "__main__":
    main()
