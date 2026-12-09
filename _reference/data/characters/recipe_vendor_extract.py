"""Who sells each recipe item in Classic (2026-12-09, the Delegator's ask for the profession rows: "Formula: Wizard Oil, sold by a vendor"
had no vendor). Reads the CMaNGOS Classic dump with cmangos_extract.load and writes recipe_vendors.csv into the dump's CSV folder:

    python -I _reference/data/characters/recipe_vendor_extract.py <ClassicDB.sql.gz> <out folder>

Columns: item, vendor (creature id), name, subname, zone (from the spawn's world position, uimap_bounds.json), x, y (map percent),
limited (1 when the vendor has a limited stock that restocks), price (the item's BuyPrice, copper). Classic data: the pages print a vendor
as "Classic's vendor (not checked in Forever)".
"""
import pathlib
import sys

import cmangos_extract as CE
import detours
import rxp_guide

CE.WANT = {"npc_vendor", "npc_vendor_template", "creature_template", "creature", "item_template"}


def main():
    src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    d = CE.load(src)
    recipe = {int(r["entry"]): int(r.get("BuyPrice") or 0) for r in d["item_template"] if r.get("class") == "9"}
    tmpl_of = {int(r["Entry"]): int(r.get("VendorTemplateId") or 0) for r in d["creature_template"]}
    ct = {int(r["Entry"]): r for r in d["creature_template"]}
    by_tmpl = {}
    for r in d["npc_vendor_template"]:
        by_tmpl.setdefault(int(r["entry"]), []).append(r)
    sells = []   # (creature, item, limited)
    for r in d["npc_vendor"]:
        sells.append((int(r["entry"]), int(r["item"]), int(r.get("maxcount") or 0) > 0))
    for c, t in tmpl_of.items():
        for r in by_tmpl.get(t, []) if t else []:
            sells.append((c, int(r["item"]), int(r.get("maxcount") or 0) > 0))
    pos = {}
    for r in d["creature"]:
        pos.setdefault(int(r["id"]), (int(r["map"]), float(r["position_x"]), float(r["position_y"])))
    maps = rxp_guide.bounds()
    rows = set()
    for c, it, lim in sells:
        if it not in recipe or c not in ct:
            continue
        p = pos.get(c)
        z = detours.zone_of(p, maps) if p else None
        rows.add((it, c, ct[c]["Name"], ct[c].get("SubName") or "", z[0] if z else "", z[1] if z else "", z[2] if z else "", int(lim),
                  recipe[it]))
    CE.write(out / "recipe_vendors.csv", ["item", "vendor", "name", "subname", "zone", "x", "y", "limited", "price"], sorted(rows))


if __name__ == "__main__":
    main()
