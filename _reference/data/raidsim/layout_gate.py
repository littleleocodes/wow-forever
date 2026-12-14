"""The weapon-layout gate of every page run (the audit session's ruling of 2026-11-30; the scan was deep-runs/layout_scan_1130.py): a build's
set must match its entry's weapon layout, and where the entry names a weapon family (2h, dw, swords, daggers in its id) that family. Entries
whose rotation uses no weapon (casters, the druid's forms) pass. A "swords" entry checks the main hand only (the off hand is the maker's
choice; the variant design of 2026-11-30), and so does a "daggers" entry since 2026-12-14. A build of ours that fails stops the page run for its entry; a simulator
preset raced in another weapon family's entry is skipped with a note (page_setting.page_entry)."""
import json
import os
import pathlib

DB = None
WT = {1: "axe", 2: "dagger", 3: "fist", 4: "mace", 5: "held", 6: "polearm", 7: "shield", 8: "staff", 9: "sword"}
RT = {1: "bow", 2: "crossbow", 3: "gun", 4: "thrown", 5: "wand", 6: "idol", 7: "libram", 8: "totem"}
FAMILY = {"2h": lambda lay: lay["main"].startswith("two-hander"), "dw": lambda lay: kind(lay) == "dual-wield",
          "swords": lambda lay: lay["main"] == "one-hander sword",   # (2026-11-30, the audit session) the main hand only
          # (2026-12-14, the Delegator's ruling) the main hand only, as the variant allows any off-hand weapon
          # (weapon-variants.json rogue:daggers, off_types null): Backstab and Ambush need a dagger in the main hand alone
          "daggers": lambda lay: lay["main"] == "one-hander dagger"}
WEAPON_FREE_CLASSES = {"mage", "priest", "warlock"}
WEAPON_FREE_ENTRIES = {("druid", "balance-dps"), ("druid", "feral-cat-dps"), ("druid", "feral-bear-tank"), ("shaman", "elemental-dps"),
                       ("shaman", "stormcaller-dps")}


def _items():
    global DB
    if DB is None:
        import setup
        DB = {i["id"]: i for i in json.load(open(pathlib.Path(setup.checkout()) / "assets/database/db.json", encoding="utf-8"))["items"]}
    return DB


def layout(items):
    db = _items()
    items = (list(items or []) + [{}] * 17)[:17]
    mh, oh, rg = (db.get((items[i] or {}).get("id")) or {} for i in (14, 15, 16))
    m = "none" if not mh else ("two-hander" if mh.get("handType") == 4 else "one-hander") + f" {WT.get(mh.get('weaponType'), '?')}"
    o = "none" if not oh else ("shield" if oh.get("weaponType") == 7 else "held item" if oh.get("weaponType") == 5 else f"weapon {WT.get(oh.get('weaponType'), '?')}")
    r = "none" if not rg else RT.get(rg.get("rangedWeaponType"), "ranged")
    return {"main": m, "off": o, "ranged": r}


def kind(lay):
    if lay["main"].startswith("two-hander"):
        return "two-hander"
    return {"shield": "one-hander + shield", "held item": "one-hander + held item", "none": "one-hander alone"}.get(lay["off"], "dual-wield")


def named_family(ename):
    return next((f for f in FAMILY if f"-{f}-" in f"-{ename}-"), None)


def gate(cls, ename, standard_items, items):
    """None when the set may run in the entry, else why not."""
    if cls in WEAPON_FREE_CLASSES or (cls, ename) in WEAPON_FREE_ENTRIES:
        return None
    lay, std = layout(items), layout(standard_items)
    fam = named_family(ename)
    if fam and not FAMILY[fam](lay):
        return f"the entry names {fam}; the set holds {lay['main']} and off hand {lay['off']}"
    if kind(lay) != kind(std):
        return f"the set is {kind(lay)}; the entry's standard set is {kind(std)}"
    return None


def standard_items(entry, repo):
    import run as R
    p = pathlib.Path(R.sim_path(entry["gear"]))
    p = p if p.exists() else pathlib.Path(repo) / entry["gear"]
    d = json.load(open(p, encoding="utf-8"))
    return d.get("items") or (d.get("gear") or {}).get("items") or []
