"""Barrage Girdle's live-source record (the audit session's ruling of 2026-12-01 ~10:5x, option a: "I read Barrage Girdle (18721) on
Wowhead's Forever page myself ... ADMITTED"): item level 61, binds when picked up, waist, mail, requires level 56; dropped by Cannon Master
Willey (Stratholme), 17.30% (the page's own "Dropped by" and "Drop Chance" lines); Side: None; added in patch 1.60.1. Kind
dungeon_drop_easy (a named boss of a 5-player dungeon at 5% or more). Evidence: ~/.wow-forever-tools/outside-lists/raw/2026-12-01/wowhead/
item-pages-add10.json. The script checks the raw read (the tooltip's Dropped by, Drop Chance, level and item level) and that 18721 has no
record before writing; --write writes raidsim/item-sources.json in its own format."""
import argparse
import json
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / "raidsim" / "item-sources.json"
RAW = pathlib.Path(os.path.expanduser("~/.wow-forever-tools/outside-lists/raw/2026-12-01/wowhead/item-pages-add10.json"))
IID = 18721

ap = argparse.ArgumentParser()
ap.add_argument("--write", action="store_true")
a = ap.parse_args()
raw = json.load(open(RAW, encoding="utf-8"))["items"][str(IID)]
tip = raw.get("tooltip") or ""
for need in ("Dropped by: Cannon Master Willey", "Drop Chance: 17.30%", "Requires Level 56", "Item Level 61", "Binds when picked up"):
    if need not in tip:
        raise SystemExit(f"STOP: the raw read of {IID} lacks {need!r}")
src = json.load(open(SRC, encoding="utf-8"))
items = src["items"]
if str(IID) in items:
    raise SystemExit(f"STOP: {IID} already has a record")
db = {i["id"]: i for i in json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"),
                                         encoding="utf-8"))["items"]}
it = db[IID]
rec = {"id": IID, "name": it["name"], "quality": it.get("quality"), "ilvl": it["scalingOptions"]["0"].get("ilvl") or 61, "type": it.get("type"),
       "status": "sourced", "kinds": ["dungeon_drop_easy"],
       "facts": [{"kind": "dungeon_drop_easy", "npc": 10997, "name": "Cannon Master Willey", "zones": ["Stratholme"], "chance": 0.173,
                  "classification": 1, "env": "unchanged",
                  "counts": "the tooltip's own Dropped by and Drop Chance lines (Wowhead Forever, read by the audit session 2026-12-01; the "
                            "listview's counts were not parsed)",
                  "source_line": "Stratholme: Cannon Master Willey, 17.30%"}],
       "lists": ["bis", "dungeon", "prebis"], "client": [], "classic": [], "side": "None", "added": "patch 1.60.1",
       "fetched": raw.get("fetched"), "read_by": "the audit session (2026-12-01)"}
print(json.dumps(rec, indent=1, ensure_ascii=False))
if a.write:
    items[str(IID)] = rec
    t = SRC.read_bytes().decode("utf-8")   # bytes: a text-mode read hides the file's CRLF line ends
    ea = json.dumps(json.loads(t), indent=1, ensure_ascii=False) + "\n" != t.replace("\r\n", "\n")
    SRC.write_text(json.dumps(src, indent=1, ensure_ascii=ea) + "\n", encoding="utf-8", newline="\r\n" if "\r\n" in t else "\n")
    print("written", SRC)
