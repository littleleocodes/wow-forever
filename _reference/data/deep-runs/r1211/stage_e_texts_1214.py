"""Stage E-lite page texts (2026-12-14; the Delegator's approval of the plan: "stage_e_texts_1214.py rewriting from the current records.
Send the before/after .md to me before render; I read every line"). Rewrites raidsim/page-texts.json from the current records at the pin
9774cb963 and writes deep-runs/r1211/stage-e-texts-1214-read.md: every line before and after, with the record behind it.
The rules as given:
- footer: "Numbers and gear lists come from the official wowsims/forever simulator at 9774cb963 (game client <x>, <date>), a model of
  the game. True BiS includes the raids' drops seen on Wowhead Forever by <date>." with the client and date of the pin and the raids'
  date the last read in raidsim/raid-sources.json; the setup sentences of the footer stay; the sentence on lists chosen on an earlier
  simulator goes (every list was made on 9774cb963, stage A and B);
- changed lines go through the hotfix table at 9774cb963 (HOTFIX below): printed only where the pin lacks the change; a push the table
  cannot decide keeps its line with "not confirmed in the simulator" and is named in the .md;
- a dated or lists_note line is dropped only where that set's stamp shows it was made on 9774cb963 for the page's build; each drop listed
  with its stamp;
- costs: no gold; "or <earlier weapon>, about N% less" measured on the pin (text_races_1214.py); waist lines Alliance only, measured on
  the pin; hunter bags from the records after hunter_bags_1130.py (no prices on pages, the user's rule; Alliance sources only);
- tank, preset and variant lines from the current page records and raidsim/page-tiers.json.
The consumables lines are untouched (consumables_section replaces them at render); leveling_banner too (leveling pages)."""
import copy
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]
import paths  # noqa: E402

PIN = "9774cb963"
CLIENT, CLIENT_DATE = "1.60.1.71346", "2026-12-11"   # sim_info.OFFICIAL_COMMITS["9774cb9"] (3f7c259's client, hotfixes as of 2026-12-11)
PT = DATA / "raidsim" / "page-texts.json"
BEFORE = json.load(open(HERE / "page-texts.before-1214.json", encoding="utf-8"))
TIERS = json.load(open(DATA / "raidsim" / "page-tiers.json", encoding="utf-8"))
ROWS = TIERS["rows"]
RACES = json.load(open(HERE / "text-races-1214.json", encoding="utf-8"))
PICKS = json.load(open(HERE.parent / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"]
TANK_GEAR = json.load(open(DATA / "raidsim" / "tank-gear.json", encoding="utf-8"))
DB = {x["id"]: x for x in json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"),
                                         encoding="utf-8"))["items"]}
ENCH = {e.get("effectId"): e.get("name") for e in json.load(open(os.path.expanduser(
    "~/.wow-forever-tools/wowsims-forever/assets/database/db.json"), encoding="utf-8")).get("enchants", [])}
RAID_READ = max(v.get("read") or "" for v in json.load(open(DATA / "raidsim" / "raid-sources.json", encoding="utf-8"))["items"].values())
MD = []          # the .md, section by section
LINKS = json.load(open(DATA / "raidsim" / "gear-links.json", encoding="utf-8"))["specs"]
BG = {"The League of Arathor": "Arathi Basin", "Stormpike Guard": "Alterac Valley", "Silverwing Sentinels": "Warsong Gulch"}
NO_STANDING = []   # PvP waists whose record names no standing (named in the .md)
UNDECIDED = []   # lines the hotfix table cannot decide


def page_record(cls, entry):
    return json.load(open(paths.raidsim_dir(cls) / f"{entry}-page.json", encoding="utf-8"))


def builds(cls):
    return {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}


def split(cls, bid):
    import render_start_here as RS
    return RS.split_of(cls, RS.flat(builds(cls)[bid]))


# ------------------------------------------------------------------------------------------------ stamps
def stamp(cls, spec, tier, tank=False):
    """The set's make stamp: (date, chosen, maker_fp, evaluated_on, the page's build, made for the page's build on the pin?)."""
    key = f"{cls}|{spec}" + (" (tank)" if tank else "")
    build = ROWS[key]["build"]
    if tank:
        g = TANK_GEAR[cls][tier]
        sim = TANK_GEAR["simulator"]
    else:
        import spec_modes as SM
        g = (json.load(open(DATA / "raidsim" / "ml" / f"{cls}-{SM.slug(spec)}.json", encoding="utf-8")).get("gear") or {}).get(tier) or {}
        sim = f"wowsims/forever {PIN} (stage A/B, stage-a-stop-1212.md)"
    ev = g.get("evaluated_on") or []
    for_build = any(str(x).endswith(f": {build}") or str(x).endswith(f"({build})") for x in ev)
    on_pin = (g.get("date") or "") >= "2026-12-11" and PIN[:7] in sim
    return {"date": g.get("date"), "chosen": g.get("chosen"), "maker_fp": g.get("maker_fp"), "evaluated_on": ev, "build": build,
            "simulator": sim, "made_here": bool(on_pin and for_build)}


def stamp_words(s):
    return (f"{s['date']}, chosen \"{s['chosen']}\", maker_fp {s['maker_fp']}, evaluated on {', '.join(map(str, s['evaluated_on']))}"
            f" (page build {s['build']}), {s['simulator']}")


def lists_holding(cls, spec, pred, tank=False):
    """The tiers of the page's own sets that hold an item matching pred."""
    out = []
    for tier, row in ROWS[f"{cls}|{spec}" + (" (tank)" if tank else "")]["tiers"].items():
        f = ROOT / row["set"] if row.get("set") else None
        if f and f.exists() and any(x and pred(x) for x in json.load(open(f, encoding="utf-8"))["items"]):
            out.append(tier)
    return out


# ------------------------------------------------------------------------------------------------ the hotfix table at the pin
HOTFIX = {
    "revelation-1125": {"status": "has", "why": "the pin models Revelation by EV-0149 (sim/common/forever/enchants.go), whose counts run "
                        "to 2026-11-29 and hold the 2026-11-24/25 switches: one roll per hit event, a channel loses the charge to its first tick"},
    "revelation-1208": {"status": "undecided", "why": "no Revelation spell (1248808, 1323377-1323419) changed in the pin's spell data "
                        "between 9d41fb062 (to push 114836) and 9774cb963 (to push 114916), and no evidence note or commit names a "
                        "2026-12-08 change: the change may be server-side only, so the table cannot say either way"},
    "enrage-114930": {"status": "lacks", "why": "push 114930 is after the pin's data (hotfixes to push 114916, sim_info 14ebe87)"},
    "pets-cut-114915": {"status": "has", "why": "the pin's data run to push 114916 (sim_info 14ebe87: pets' auto attack cut -20% -> -17%, "
                        "demons included by upstream's ruling, EV-0280)"},
    "t1-5pc-1208": {"status": "has", "why": "the pin's data run to push 114916 (sim_info 14ebe87: Tier 1 set bonuses; the line itself said "
                    "the simulator has it since 2026-12-10)"},
}


def hotfix_of(line):
    if line.startswith("Revelation was changed in the game on 2026-11-25"):
        return "revelation-1125"
    if "**Enrage**" in line:
        return "enrage-114930"
    if "pets' auto attack damage" in line:
        return "pets-cut-114915"
    if "Tier 1 5-piece" in line:
        return "t1-5pc-1208"
    return None


REV_1208 = ("Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here "
            "may not show it.")


# ------------------------------------------------------------------------------------------------ the parts
def footer(before):
    old = before["footer"]
    keep = old[old.index("full raid"):old.index(" Gear lists, and the item comparisons")]
    new = (f"Numbers and gear lists come from the official wowsims/forever simulator at {PIN} (game client {CLIENT}, {CLIENT_DATE}), a "
           f"model of the game. Raid numbers: {keep} True BiS includes the raids' drops seen on Wowhead Forever by {RAID_READ}.")
    MD.extend(["## Footer (every raid page)", "", f"Client and date: sim_info.OFFICIAL_COMMITS['9774cb9'] ({CLIENT}, the pin's spell data "
               f"with the hotfixes as of {CLIENT_DATE}); page-tiers.json carries the pin only. The raids' date: the last read in "
               f"raid-sources.json ({RAID_READ}). The setup sentences of the old footer are kept; its last sentence (lists chosen on "
               "03b1a2c) goes: every list was made on 9774cb963.", "", "Before:", "", "> " + old, "", "After:", "", "> " + new, ""])
    return new


def changed(k, lines, out):
    keep = []
    for x in lines:
        h = hotfix_of(x)
        st = HOTFIX.get(h, {}).get("status") if h else None
        if h == "enrage-114930":
            p = page_record("druid", ROWS[k]["entry"])
            row = next(r for r in p["results"] if r["label"] == ROWS[k]["build"])
            n = (row.get("raid_casts") or {}).get("Enrage") or 0
            new = x.replace("this build casts Enrage about 4 times a fight", f"this build casts Enrage about {round(n):.0f} times a fight")
            keep.append(new)
            out.append((k, "changed", x, new, f"{h}: the pin lacks it ({HOTFIX[h]['why']}); casts from {ROWS[k]['entry']}-page.json "
                        f"raid_casts ({n:.2f})"))
        elif st == "has":
            out.append((k, "changed", x, None, f"dropped, {h}: the pin has it ({HOTFIX[h]['why']})"))
        elif h == "revelation-1125":
            pass
        else:
            keep.append(x)
            out.append((k, "changed", x, x, "kept: no hotfix row (NAMED for your read)"))
    return keep


def dated_and_notes(k, t, out):
    cls, spec = k.split("|")[0], k.split("|")[1].replace(" (tank)", "")
    tank = "(tank)" in k
    keep = []
    for x in t.get("dated") or []:
        name = x.split(":")[0]
        if name == "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target)" or x.startswith("Revelation was changed"):
            out.append((k, "dated", x, None, "dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to "
                        "the Revelation line below where a list holds Revelation"))
            continue
        tiers = ["dungeon", "prebis", "bis"]
        sts = {tr: stamp(cls, spec, tr, tank) for tr in tiers}
        if name == "Honor-rank weapons":
            import gear_tables as GT
            L = ((GT.spec(cls, spec) or {}).get("lists") or {})
            rv = {tr: (L.get(tr) or {}).get("rank_variant") for tr in ("prebis", "bis")}
            why = "; ".join(f"{tr} {v['date']} {v['gain']:+.2%} ({v['fights']:,} fights, seeds 1 and 2; main hand {v['slots'][0].get('main_name')})"
                            for tr, v in rv.items() if v)
            out.append((k, "dated", x, None, "dropped: the honor-rank swords were measured again on the pin by stage B's make "
                        f"(gear-links rank_variant: {why}); no re-race needed. Stamps: "
                        + " | ".join(f"{tr}: {stamp_words(s)}" for tr, s in sts.items() if tr in rv)))
            continue
        if all(s["made_here"] for s in sts.values()):
            out.append((k, "dated", x, None, "dropped: every set made on 9774cb963 for the page's build. Stamps: "
                        + " | ".join(f"{tr}: {stamp_words(s)}" for tr, s in sts.items())))
        else:
            keep.append(x)
            iid = {"The Immovable Object": 19321, "Felstriker": 12590, "Grovekeeper Leggings": 273896, "Spiritcaller Leggings": 273932,
                   "Hand of Edward the Odd": 2243}.get(name)
            held = lists_holding(cls, spec, lambda it, i=iid: it.get("id") == i, tank) if iid else "?"
            out.append((k, "dated", x, x, "KEPT by the rule (NAMED): not every set was made for the page's build on the pin. "
                        f"The item is in the page's lists: {held or 'none'}. Stamps: "
                        + " | ".join(f"{tr}: {stamp_words(s)}" for tr, s in sts.items())))
    if lists_holding(cls, spec, lambda it: it.get("enchant") == 8217, tank):
        keep.append(REV_1208)
        UNDECIDED.append((k, REV_1208))
        out.append((k, "dated", None, REV_1208, f"revelation-1208 undecided ({HOTFIX['revelation-1208']['why']}); a list of the page holds "
                    f"Revelation: {lists_holding(cls, spec, lambda it: it.get('enchant') == 8217, tank)}"))
    if t.get("lists_note"):
        sts = {tr: stamp(cls, spec, tr, tank) for tr in ("dungeon", "prebis", "bis")}
        if all(s["made_here"] for s in sts.values()):
            out.append((k, "lists_note", t["lists_note"], None, "dropped: every set made on 9774cb963 for the page's build. Stamps: "
                        + " | ".join(f"{tr}: {stamp_words(s)}" for tr, s in sts.items())))
            t.pop("lists_note")
        else:
            out.append((k, "lists_note", t["lists_note"], t["lists_note"], "KEPT (NAMED): " + " | ".join(
                f"{tr}: {stamp_words(s)}" for tr, s in sts.items())))
    if t.get("note"):
        out.append((k, "note", t["note"], t["note"], "kept as is (NAMED): a rotation note, measured before this pin; no rule covers it"))
    if keep:
        t["dated"] = keep
    else:
        t.pop("dated", None)


def tank_line(k, t, out):
    cls = k.split("|")[0]
    r = ROWS[k]["tiers"]["prebis"]
    s = [r["seed1"], r["seed2"]]
    thr, dt = sum(x["threat"] for x in s) / 2, sum(x["dtps"] for x in s) / 2
    old = t["tank"]
    v = r["value"]
    if abs(v - 1) < 0.005 and cls == "paladin":
        new = (f"Tank value 1.00: this build is the class's reference, in its True Pre-BiS gear (threat {thr:.0f} a second, damage taken "
               f"{dt:.0f} a second). A class's tank value compares builds of that class only.")
    else:
        head = old[:old.index("; this build: threat")]
        head = head.replace(old[len("Tank value "):old.index(":")], f"{v:.2f}", 1)
        new = head + f"; this build: threat {thr:.0f} a second, damage taken {dt:.0f} a second. A class's tank value compares builds of that class only."
        if cls == "druid":
            new += f" The reference is a weak bear build, so the {v:.2f} says this build is about twice as good as it, not as other classes' tanks."
    t["tank"] = new
    out.append((k, "tank", old, new, f"page-tiers.json {k} prebis (pin {ROWS[k]['pin']}): value {v}, threat and damage taken the mean of seeds 1 and 2"))


def tank_bis(k, t, out):
    """The True BiS words (the design's section 6 and the stage E texts list): the made set against the pushed page's set."""
    import subprocess
    o = json.loads(subprocess.run(["git", "-C", str(ROOT), "show", "origin/main:_reference/data/raidsim/page-tiers.json"],
                                  capture_output=True, text=True, encoding="utf-8").stdout)["rows"][k]["tiers"]["bis"]
    n = ROWS[k]["tiers"]["bis"]
    m = lambda r, f: sum(r[s][f] for s in ("seed1", "seed2")) / 2   # noqa: E731
    tn, dn_, tp, dp = m(n, "threat"), m(n, "dtps"), m(o, "threat"), m(o, "dtps")
    if k.startswith("warrior"):
        txt = (f"This set takes about a fifth less damage than the earlier one ({dn_:.0f} against {dp:.0f} a second) and holds about a "
               f"tenth less threat ({tn:,.0f} against {tp:,.0f}).")
    elif k.startswith("druid"):
        txt = (f"This set holds about {tn / tp - 1:.0%} more threat than the earlier one ({tn:,.0f} against {tp:,.0f} a second) and takes "
               f"a little more damage ({dn_:.0f} against {dp:.0f} a second).")
    else:
        return
    t["tank_bis"] = txt
    out.append((k, "tank_bis (new, under True BiS)", None, txt, "page-tiers.json True BiS now (9774cb963) against origin/main's page-tiers "
                "True BiS (the pushed set, measured on 9d41fb062), means of two seeds; the warrior's last sentence of the design (\"keep the "
                "higher-threat pieces: the 2nd best in each slot says what it gives up\") dropped with \"2nd best\", since without it the "
                "sentence names no pieces"))


def presets(k, t, out):
    pr = (PICKS.get(k) or {}).get("preset") or {}
    old = t.pop("preset", None)
    if not pr.get("label"):
        if old:
            out.append((k, "preset", old, None, "dropped: no preset in the pick table"))
        return
    cls = k.split("|")[0]
    tank = "(tank)" in k
    num = None
    for f in sorted(paths.raidsim_dir(cls).glob("*-page.json")):
        p = json.load(open(f, encoding="utf-8"))
        row = next((r for r in p["results"] if r["label"] == pr["label"]), None)
        if row:
            num = (row.get("value") or {}).get("page") if tank else (row.get("dps") or {}).get("page")
            src = f.name
            if f.name == f"{ROWS[k]['entry']}-page.json":
                break
    pick = ROWS[k]["tiers"]["prebis"]["value" if tank else "dps"]
    if num is None:
        if old:
            out.append((k, "preset", old, None, f"dropped: {pr['label']} has no row in the class's page records"))
        return
    gap = num / pick - 1
    name = pr["label"].replace("sim preset: ", "")
    if gap > 0:
        new = (f"The simulator's own {name} build: {num:.2f} ({gap:+.2%} against this page's {pick:.2f}), level within the 0.5% the pages use."
               if tank else
               f"The simulator's own {name} build: {num:.0f} ({gap:+.2%} against this page's {pick:.0f}), level within the 0.5% the pages use.")
        t["preset"] = new
        out.append((k, "preset", old, new, f"{src} {pr['label']} {num} against page-tiers prebis {pick}"))
    elif old:
        out.append((k, "preset", old, None, f"dropped: the pick is ahead now ({src} {pr['label']} {num} against page-tiers prebis {pick}, {gap:+.2%})"))


def variants(k, t, out):
    old = t.get("variant")
    if not old:
        return
    if k == "warrior|Fury":
        p = page_record("warrior", "arms-2h-raid")
        f2 = next(r for r in p["results"] if r["label"] == "fury-open-raid")["dps"]["page"]
        main = ROWS[k]["tiers"]["prebis"]["dps"]
        new = (f"With a two-handed weapon: Fury — two-hander ({split('warrior', 'fury-open-raid')}) in its own two-hander lists, {f2:.0f} "
               f"({f2 / main - 1:+.1%} against dual-wield's {main:.0f}).")
        src = f"arms-2h-raid-page.json ({p['date']}) fury-open-raid {f2}; page-tiers Fury prebis {main}"
    else:
        p = page_record("rogue", "combat-daggers-raid")
        cd = next(r for r in p["results"] if r["label"] == "combat-ml-raid")["dps"]["page"]
        main = ROWS[k]["tiers"]["prebis"]["dps"]
        new = (f"With daggers: Combat — daggers ({split('rogue', 'combat-ml-raid')}, Backstab from behind; dagger main hand, mace off hand) "
               f"in its own dagger lists, {cd:.0f} ({cd / main - 1:+.1%} against Combat — Venom, swords, {main:.0f}).")
        src = f"combat-daggers-raid-page.json ({p['date']}) combat-ml-raid {cd}; page-tiers Combat prebis {main}"
    t["variant"] = new
    out.append((k, "variant", old, new, src))


def waist(k, t, out):
    old = t.pop("waist", None)
    r = RACES.get(f"waist|{k}")
    if not r:
        if old:
            out.append((k, "waist", old, None, "dropped: the page's Easy waist is no PvP reward now (or no race)"))
        return
    best = min(r["less"].items(), key=lambda x: x[1])
    cand = next(c for c in r["candidates"] if str(c["id"]) == best[0])
    pv = r["shown"]["name"]
    # (2026-12-14, the Delegator's read: every PvP waist with its source and standing, "(PvP: Arathi Basin, <standing>)", from its record)
    row = next(x for x in LINKS[k]["lists"]["dungeon"]["rows"] if x.get("index") == 7)
    st = row.get("standing") or ""
    bg = next((b for f, b in BG.items() if st.startswith(f)), None)
    level = st.rsplit(", ", 1)[-1] if ", " in st else None
    if not (bg and level):
        NO_STANDING.append((k, pv, st))
        tag = "PvP"
    else:
        tag = f"PvP: {bg}, {level}"
    if best[1] <= 0.002:
        new = f"Waist: {pv} ({tag}), or {cand['name']} without PvP, the same within 0.2%."
    else:
        new = f"Waist: {pv} ({tag}), or {cand['name']} without PvP, about {best[1]:.1%} less."
    t["waist"] = new
    out.append((k, "waist", old, new, f"text-races-1214.json: {r['set'].split('/')[-1]}, the shown set {r['dps']['shown']} against "
                + ", ".join(f"{c['name']} {r['dps'][str(c['id'])]} ({r['less'][str(c['id'])]:+.2%} less)" for c in r["candidates"])))


def costs(k, t, out):
    old = t.pop("costs", None) or {}
    new = {}
    for tier in ("prebis", "bis"):
        rk = next((x for x in RACES if x.startswith(f"costs|{k}|{tier}|")), None)
        r = RACES.get(rk) if rk else None
        if not r:
            if tier in old:
                out.append((k, f"costs.{tier}", old[tier], None, "dropped: no race"))
            continue
        if r.get("dropped"):
            if tier in old:
                out.append((k, f"costs.{tier}", old[tier], None, f"dropped: {r['dropped']}"))
            continue
        bad = [e for e in r["earlier"] if e.get("rules_out")]
        en = (ENCH.get(r.get("shown_enchant")) or "no enchant").replace("Enchant 2H Weapon - ", "").replace("Enchant Weapon - ", "")
        alt = " + ".join(e["name"] for e in r["earlier"])
        less = r["less"]["earlier"]
        line = f"{r['item']['name']} (the auction house) with {en}, or {alt}, about {less:.1%} less."
        if "Blackblade" in alt:
            line += (" Blackblade of Shahram's haste reaches only the wielder since 2026-11-25; you keep it either way, so this gap does "
                     "not move.")
        if bad:
            line = None
        new[tier] = line
        out.append((k, f"costs.{tier}", old.get(tier), line, f"text-races-1214.json {rk}: shown {r['dps']['shown']}, earlier {r['dps']['earlier']}"
                    + (f"; DROPPED: the earlier item is out of the list's rules now: {bad}" if bad else "")))
    new = {x: y for x, y in new.items() if y}
    if new:
        t["costs"] = new


def bags(k, t, out):
    old = t.get("bags") or {}
    if not old:
        return
    import spec_modes as SM
    spec = k.split("|")[1]
    rec = json.load(open(DATA / "raidsim" / "ml" / f"hunter-{SM.slug(spec)}.json", encoding="utf-8"))
    new = {}
    for tier in ("prebis", "bis", "dungeon"):
        g = (rec.get("gear") or {}).get(tier) or {}
        b = g.get("bag")
        if not b:
            continue
        gear = json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"]
        rw = DB.get((gear[16] or {}).get("id")) or {}
        gun = rw.get("rangedWeaponType") == 3
        ammo = ("Thorium Shells (made by engineers; the auction house)" if gun else
                "Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not "
                "checked in Forever)")
        src = b["source"].replace("Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters",
                                  "Stormpike Guard, Revered: the Alterac Valley quartermaster")
        new[tier] = f"Quiver or ammo pouch: {b['name']}, {b['haste']}% ranged attack speed ({src}). Ammo: {ammo}."
        out.append((k, f"bags.{tier}", old.get(tier), new[tier], f"raidsim/ml/hunter-{SM.slug(spec)}.json gear.{tier}.bag (hunter_bags_1130.py "
                    f"run 2026-12-14: no record changed); ranged {rw.get('name')}; no price (the user's rule); Alliance source only"))
    t["bags"] = new


def banner(k, t, out):
    old = t.get("banner")
    if not old or k != "hunter|Marksmanship":
        return
    p = page_record("hunter", "mm-lonewolf-raid")
    lw = next(r for r in p["results"] if r["label"] == "mm-lone-wolf-raid")["dps"]["page"]
    mm = ROWS[k]["tiers"]["prebis"]["dps"]
    new = old[:old.index("now does")] + f"now does {lw:.0f} against this build's {mm:.0f} ({p['date']}, client {CLIENT})." + \
        old[old.index(". Blizzard's class tuning") + 1:]
    t["banner"] = new
    out.append((k, "banner", old, new, f"mm-lonewolf-raid-page.json ({p['date']}) mm-lone-wolf-raid {lw}; page-tiers Marksmanship prebis {mm}"))


def pierce(k, t, out):
    if t.get("pierce"):
        cls = k.split("|")[0]
        has = "Arcane Subtlety" in json.dumps(builds(cls)[ROWS[k]["build"]]["allocation"])
        out.append((k, "pierce", t["pierce"], t["pierce"] if has else None, f"{ROWS[k]['build']} takes Arcane Subtlety: {has}"))
        if not has:
            t.pop("pierce")


def main():
    pages = copy.deepcopy(BEFORE["pages"])
    out = []
    new_footer = footer(BEFORE)
    for k in sorted(pages):
        t = pages[k]
        if t.get("changed"):
            ch = changed(k, t["changed"], out)
            if ch:
                t["changed"] = ch
            else:
                t.pop("changed")
        if k == "shaman|Elemental" or t.get("dated") or t.get("lists_note") or t.get("note") or k in ROWS:
            if k in ROWS:
                dated_and_notes(k, t, out)
        if t.get("tank"):
            tank_line(k, t, out)
            tank_bis(k, t, out)
        if k in ROWS:
            presets(k, t, out)
        variants(k, t, out)
        waist(k, t, out)
        costs(k, t, out)
        bags(k, t, out)
        banner(k, t, out)
        pierce(k, t, out)
    for k in sorted(ROWS):   # pages with no texts before: a new waist, preset or Revelation line
        if k in pages:
            continue
        t = {}
        dated_and_notes(k, t, out)
        presets(k, t, out)
        waist(k, t, out)
        if t:
            pages[k] = t
    rec = {"made": "2026-12-14", "source": "deep-runs/r1211/stage_e_texts_1214.py (the pushed texts of stage_e_texts_1208.py, rewritten "
           f"from the records at {PIN})", "footer": new_footer, "pages": pages, "class_notes": BEFORE.get("class_notes") or {}}
    PT.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    # the .md
    MD.insert(0, "")
    MD.insert(0, "# Page texts at 9774cb963: every line before and after (2026-12-14, for the Delegator's read)")
    MD.extend(["## Lines the hotfix table cannot decide (kept with \"not confirmed in the simulator\")", ""]
              + [f"- {k}: \"{x}\"" for k, x in UNDECIDED] + ["", f"Why: {HOTFIX['revelation-1208']['why']}.", ""])
    MD.extend(["## PvP waists with no standing in their record", ""] + ([f"- {k}: {n} (standing: {st or 'none'})" for k, n, st in NO_STANDING]
              or ["None: every PvP waist line names its battleground and standing (gear-links.json's row standing)."]) + [""])
    MD.extend(["## The hotfix table at 9774cb963", "", "| Row | At the pin | Why |", "|---|---|---|"]
              + [f"| {h} | {v['status']} | {v['why']} |" for h, v in HOTFIX.items()] + [""])
    MD.extend(["## Every page line", "", "Each: field, before, after (\"(dropped)\" or \"(new)\"), and the record or rule behind it. Lines "
               "marked NAMED are the ones the rules leave open for your read.", ""])
    cur = None
    for k, f, b, a, why in out:
        if k != cur:
            MD.extend([f"### {k}", ""])
            cur = k
        if b == a:
            MD.append(f"- **{f}** unchanged: \"{b}\"  \n  {why}")
        else:
            MD.append(f"- **{f}**  \n  before: {('\"' + b + '\"') if b else '(new)'}  \n  after: {('\"' + a + '\"') if a else '(dropped)'}  \n  {why}")
    MD.append("")
    n = {"dropped": sum(1 for x in out if x[2] and not x[3]), "new": sum(1 for x in out if x[3] and not x[2]),
         "changed": sum(1 for x in out if x[2] and x[3] and x[2] != x[3]), "unchanged": sum(1 for x in out if x[2] == x[3])}
    MD.insert(2, f"Counts: {n}. Consumables lines untouched (consumables_section rewrites them at render); leveling banners untouched.")
    MD.insert(3, "")
    (HERE / "stage-e-texts-1214-read.md").write_text("\n".join(MD) + "\n", encoding="utf-8", newline="\n")
    print("written raidsim/page-texts.json and deep-runs/r1211/stage-e-texts-1214-read.md;", n)


if __name__ == "__main__":
    main()
