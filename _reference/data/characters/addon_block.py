"""GearCheck's record-made block (2026-12-01; the Addons session's answer, shapes B-H, deep-runs/m1125/addon-block-1201.md), added to
characters/addon/forever-gear-values.json by addon_values.py. Everything from records; no race:
  lists        B. {class: {entry: {"true_bis"|"true_prebis"|"easy_prebis": {slot: [[itemId, enchantId|null], ...]}, "sides":
                  {"alliance"|"horde": {list: {slot: [...]}}}, "nopvp": {list: {slot: [...]}}}}}: each page pick's list files (its spec's ML
                  record blocks); a slot's second and later pairs are its "or" ties (the blocks' enchant_ties within the 0.2% line, the
                  waist tie); sides and no-PvP carry only the slots that differ from the main list
  unobtainable C. {itemId: why}: consumables and items ruled out today, in plain words
  item_values  D. {class: {entry: {itemId: {"pct", "against", "list", "note"}}}}: the measured gain of a proc or on-use weapon or trinket
                  the passes raced, over the slot's runner-up in that list's set (not over the item's own plain stats: the bench cannot
                  build an item without its effect)
  sets         E. {setKey: {"set", "items", "bonuses_measured": {"<from>-><to>": gains}}} per entry, from the set-step passes only
  weapons      F. per entry {"mh_types", "oh_types", "ranged_types"}: the weapon types the pick's lists wear (and the weapon family a
                  variant names); weapon speed is not scored (an honest value needs the same weapon with only its speed changed, which
                  the bench cannot build)
  type_conditioned G. [{item, name, type}]: items in a list with a creature-type condition (test cases)
  ranged_haste_pct H. {itemId: pct}: the hunters' bags in the lists
"""
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parent.parent
RAID = DATA / "raidsim"
DEEP = DATA / "deep-runs"
TABLE = DEEP / "m1125" / "pick-table-1201.json"
LIST_KEYS = {"prebis": "true_prebis", "bis": "true_bis", "dungeon": "easy_prebis"}
WT = {1: "axe", 2: "dagger", 3: "fist", 4: "mace", 5: "offhand", 6: "polearm", 7: "shield", 8: "staff", 9: "sword"}
RT = {1: "bow", 2: "crossbow", 3: "gun", 4: "thrown", 5: "wand", 6: "idol", 7: "libram", 8: "totem"}


def _db():
    d = json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"), encoding="utf-8"))
    return {x["id"]: x for x in d["items"]}


def stat_index():
    """{proto Stat number: name}, from the pinned simulator's proto/common.proto."""
    txt = open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/proto/common.proto"), encoding="utf-8").read()
    m = re.search(r"enum Stat \{(.*?)\}", txt, re.S)
    return {int(b): a for a, b in re.findall(r"\s*(Stat\w+)\s*=\s*(\d+)", m.group(1))}


def _slots(items):
    return {str(i): [[x["id"], x.get("enchant")]] for i, x in enumerate(items) if x and x.get("id")}


def _set(path):
    p = ROOT / path
    return json.load(open(p, encoding="utf-8"))["items"] if p.exists() else None


def _diff(main, other):
    return {s: v for s, v in other.items() if main.get(s, [[None]])[0] != v[0]}


def picks():
    t = json.load(open(TABLE, encoding="utf-8"))["table"]
    out = []
    for k, r in sorted(t.items()):
        p = r.get("pick") or {}
        if p.get("build"):
            cls, spec = k.split("|")
            out.append((cls, spec.replace(" (tank)", ""), "(tank)" in spec, p["entry"], p["build"]))
    return out


def record_of(cls, spec, tank):
    import spec_modes as SM
    if tank:
        return None
    f = RAID / "ml" / f"{cls}-{SM.slug(spec)}.json"
    return json.load(open(f, encoding="utf-8")) if f.exists() else None


def lists(db):
    out = {}
    tg = json.load(open(RAID / "tank-gear.json", encoding="utf-8"))
    for cls, spec, tank, entry, build in picks():
        e = out.setdefault(cls, {}).setdefault(spec + (" (tank)" if tank else ""), {"entry": entry, "build": build})
        if tank:
            for tier, key in LIST_KEYS.items():
                g = ((tg.get(cls) or {}).get(tier) or {}).get("gear")
                its = _set(g) if g else None
                if its:
                    e[key] = _slots(its)
            continue
        rec = record_of(cls, spec, tank) or {}
        gear = rec.get("gear") or {}
        for tier, key in LIST_KEYS.items():
            g = gear.get(tier) or {}
            its = _set(g["gear"]) if g.get("gear") else None
            if not its:
                continue
            sl = _slots(its)
            for s, ties in (g.get("enchant_ties") or {}).items():
                for t in ties:
                    if min(t.get("gains") or [0]) < -0.002:   # an "or" only within the 0.2% line on both seeds
                        continue
                    parts = s.split("+")
                    ens = t.get("enchant") if isinstance(t.get("enchant"), list) else [t.get("enchant")] * len(parts)
                    for one, en in zip(parts, ens):   # "0+8": the head and legs enchant tested as one pair
                        if one in sl and en != sl[one][0][1] and [sl[one][0][0], en] not in sl[one]:
                            sl[one].append([sl[one][0][0], en])
            wt = g.get("waist_tie")
            if wt and "7" in sl:
                sl["7"].append([wt["or"]["item"], None])
            e[key] = sl
            for side in ("alliance", "horde"):
                gs = gear.get(f"{tier}-{side}") or {}
                if gs.get("gear") and _set(gs["gear"]):
                    d = _diff(sl, _slots(_set(gs["gear"])))
                    if d:
                        e.setdefault("sides", {}).setdefault(side, {})[key] = d
            gn = gear.get(f"{tier}-nopvp") or {}
            if gn.get("gear") and _set(gn["gear"]):
                d = _diff(sl, _slots(_set(gn["gear"])))
                if d:
                    e.setdefault("nopvp", {})[key] = d
    hg = json.load(open(DATA / "heallab" / "heal-gear.json", encoding="utf-8"))["specs"]
    for k, r in hg.items():
        e = out.setdefault(r["class"], {}).setdefault(r["spec"] + " (heal)", {"build": r.get("build")})
        for tier, key in LIST_KEYS.items():
            g = ((r.get("sets") or {}).get(tier) or {}).get("gear")
            its = _set(g) if g else None
            if its:
                e[key] = _slots(its)
    return out


def unobtainable():
    out = {}
    adm = json.load(open(RAID / "consumable-sources.json", encoding="utf-8"))["items"]
    for i, r in adm.items():
        if r.get("can_be_had_now") is False:
            w = re.sub(r"^(not now: )+(read: )?(not now: )?", "", r.get("why") or "not obtainable today")
            out[i] = w[0].upper() + w[1:] if w else "Not obtainable today"
    plain = {18262: "Its plans drop only in Molten Core, which is not in Forever", 20844: "Taught by a class book, which Forever does not have",
             17708: "No source in Forever (a Winter Veil item in Classic)", 20749: "Needs the Zandalar Tribe, and Zul'Gurub is not in Forever",
             20748: "Needs the Zandalar Tribe, and Zul'Gurub is not in Forever", 20007: "Needs the Zandalar Tribe, and Zul'Gurub is not in Forever"}
    out.update({str(k): v for k, v in plain.items()})
    return out


def item_values(db):
    out = {}
    pk = {(c, s): (s, b) for c, s, t, e, b in picks() if not t}
    sp = json.load(open(DEEP / "slot-pass-1127.json", encoding="utf-8"))
    for key, v in sp.items():
        if not isinstance(v, dict) or "|" not in key:
            continue
        parts = key.split("|")
        cls, spec, tier = parts[-3], parts[-2], parts[-1]
        for a in v.get("adopted") or []:
            if a.get("slot") not in (12, 13, 14, 15, 16):
                continue
            it = db.get(int(a["swap"].split("@")[0])) or {}
            if (cls, spec) not in pk:
                continue
            ent = pk[(cls, spec)][0]
            out.setdefault(cls, {}).setdefault(ent, {})[str(it.get("id"))] = {
                "pct": round(100 * sum(a["gains"]) / len(a["gains"]), 3), "against": "the slot's previous item in that list",
                "list": LIST_KEYS.get(tier.split("-")[0], tier), "note": f"{a.get('name')}: one-slot pass, both seeds {a['gains']}"}
    ar = json.load(open(DEEP / "auction-race-1201.json", encoding="utf-8"))
    for key, v in ar.items():
        if not (isinstance(v, dict) and v.get("adopted")):
            continue
        r = v["row"]
        cls, spec, tier = r["list"].split("|")
        if (cls, spec) not in pk:
            continue
        g = [v["race"][f"seed{s}"]["gain"] for s in (1, 2)]
        out.setdefault(cls, {}).setdefault(pk[(cls, spec)][0], {})[str(r["item"])] = {
            "pct": round(100 * sum(g) / 2, 3), "against": " + ".join(x for x in (r.get("against") or []) if x),
            "list": LIST_KEYS.get(tier, tier), "note": f"{r['name']}: the auction items' pass, 12,000 fights on both seeds"}
    dated = json.load(open(DEEP / "dated-slot-notes-1201.json", encoding="utf-8"))["notes"]
    for n in dated:
        for c, ents in out.items():
            for ent, items in ents.items():
                if str(n["item"]) in items:
                    items[str(n["item"])]["note"] += f"; {n['name']}: {n['note']}"
    return out


def sets():
    out = {}
    pk = {(c, s): s for c, s, t, e, b in picks() if not t}
    ss = json.load(open(DEEP / "set-step-1128.json", encoding="utf-8"))
    for key, v in ss.items():
        if not isinstance(v, dict):
            continue
        parts = key.split("|")
        if len(parts) < 4:
            continue
        cls, spec, tier = parts[1], parts[2], parts[3]
        for a in v.get("adopted") or []:
            ent = pk.get((cls, spec))
            if not ent:
                continue
            k = f"{cls}|{ent}|{a['set_id']}"
            out.setdefault(k, {"set": a["set"], "items": [p["item"] for p in a["pieces"]], "bonuses_measured": {}})
            out[k]["bonuses_measured"][f"{a['from']}->{a['to']}"] = {"gains": a["gains"], "list": LIST_KEYS.get(tier, tier)}
    return out


def weapons(db):
    out = {}
    lst = lists(db)
    for cls, ents in lst.items():
        for ent, e in ents.items():
            hands = {"mh": ("14", set(), []), "oh": ("15", set(), []), "ranged": ("16", set(), [])}
            for key in ("true_prebis", "true_bis", "easy_prebis"):
                sl = e.get(key) if isinstance(e.get(key), dict) else {}
                for h, (s, types, speeds) in hands.items():
                    for iid, _ in sl.get(s, [])[:1]:   # the list's own item, not its "or" ties
                        it = db.get(iid) or {}
                        if h == "ranged":
                            types.add(RT.get(it.get("rangedWeaponType"), "ranged"))
                        else:
                            types.add(("two-hand " if it.get("handType") == 4 else "") + WT.get(it.get("weaponType"), "item"))
                        if it.get("weaponSpeed"):
                            speeds.append(it["weaponSpeed"])
            row = {}
            for h, (s, types, speeds) in hands.items():
                if types:
                    row[f"{h}_lists"] = {"types": sorted(types), **({"speed_min": min(speeds), "speed_max": max(speeds)} if speeds else {})}
            row["note"] = ("what the three lists wear (types, swing speeds in seconds), read from the list sets, no races; weapon speed is "
                           "not scored: compare a weapon against the lists' speeds")
            row.update(flags(cls, ent, e))
            out.setdefault(cls, {})[ent] = row
    return out


DAGGER_CASTS = ("Backstab", "Mutilate", "Ambush")


def _specs():
    """raidsim/specs.json read directly (the add-on's path puts the fight lab's run.py first, so the simulator's run module is not
    importable here)."""
    d = json.load(open(RAID / "specs.json", encoding="utf-8"))
    return d.get("forever", d)


def flags(cls, spec, e):
    """(order item 5) what the pick needs beyond what its lists wear: a main-hand type its casts or talents require, and its pet."""
    sys.path[:0] = [str(DATA)]
    import paths
    specs = _specs()
    out = {}
    ent, bid = e.get("entry"), e.get("build")
    if not ent or not bid:
        return out
    opts = json.dumps(((specs.get(cls) or {}).get(ent) or {}).get("spec") or {})
    m = re.search(r'"(?:petType|summon)": "(\w+)"', opts)
    if m:
        out["pet"] = None if m.group(1) in ("PetNone", "NoSummon") else m.group(1)
    pc = json.load(open(RAID / "play-check.json", encoding="utf-8"))
    casts = ((((pc.get(cls) or {}).get(ent) or {}).get("builds") or {}).get(bid) or {}).get("casts") or {}
    b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}.get(bid) or {}
    alloc = {n: k for tree in (b.get("allocation") or {}).values() for n, k in (tree.items() if isinstance(tree, dict) else tree)}
    need = [c for c in DAGGER_CASTS if casts.get(c)]
    if need:
        out["mh_required"] = "dagger"
        out["mh_required_why"] = f"the pick casts {', '.join(need)}, which {'needs' if len(need) == 1 else 'need'} a dagger in the main hand"
    return out


def type_conditioned():
    t = json.load(open(DEEP / "type-scan-mobtypes-1129.json", encoding="utf-8"))
    out = []
    for k in t:
        m = re.match(r"\((\d+), [\"'](.+)[\"'], '([^']+)'\)", k)
        if m:
            out.append({"item": int(m.group(1)), "name": m.group(2), "type": m.group(3)})
    return out


def ranged_haste():
    out = {}
    for f in sorted((RAID / "ml").glob("hunter-*.json")):
        rec = json.load(open(f, encoding="utf-8"))
        for g in (rec.get("gear") or {}).values():
            b = isinstance(g, dict) and g.get("bag")
            if b:
                out[str(b["item"])] = b["haste"]
    return out


def block():
    sys.path[:0] = [str(DATA)]
    db = _db()
    return {"lists": lists(db), "unobtainable": unobtainable(), "item_values": item_values(db), "sets": sets(), "weapons": weapons(db),
            "type_conditioned": type_conditioned(), "ranged_haste_pct": ranged_haste(),
            "block_note": ("lists, item_values, weapons: keyed by class, then spec as the raid entries name it ('<spec> (tank)', '<spec> (heal)' for those roles); "
                           "lists: each page pick's three lists by slot (0-16), [itemId, enchantId]; a second pair in a slot is an 'or' "
                           "(the same within 0.2%); sides and nopvp hold only the slots that differ. item_values: a raced weapon's or "
                           "trinket's measured gain in percent over the slot's runner-up in that list's set, NOT a stat equivalent and not "
                           "the item over its own plain stats (the simulator cannot build an item without its effect). Weapon speed is not "
                           "scored: weapons gives what the lists wear (types and swing-speed ranges per hand), so compare a weapon "
                           "against the lists' speeds; mh_required only where a cast needs the type (daggers). unobtainable: items and consumables a player cannot get in Forever today, with why. sets: only the "
                           "set bonuses a pass measured (one so far: Shadowcraft Armor 3 to 5 for the Feral cat); every other set bonus is not valued here, "
                           "and list membership carries it for now. type_conditioned: items whose bonus counts only against one creature type (none "
                           "of it is in these values). ranged_haste_pct: a hunter bag's ranged attack speed. A raid entry's 'piercing' block scores "
                           "Spell Piercing (items: 'Decreases the magical resistances of your spell targets by N') from the player's own "
                           "total, since its bonus starts at about 5 points and bends: its note gives the formula, piercing_vectors the "
                           "checks, and its linear value stays the fallback.")}


if __name__ == "__main__":
    b = block()
    print({k: (len(v) if isinstance(v, (dict, list)) else v) for k, v in b.items() if k != "block_note"})
