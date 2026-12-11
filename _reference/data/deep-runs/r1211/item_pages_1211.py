"""item-pages-1211.json: Wowhead Forever's item pages of 2026-12-11 for the pre-raid items newly in the lists' pools (read in the user's
browser), in item_sources.admit()'s shape."""
import json, pathlib
Q = lambda i, name, cat, lvl, side: ("reward-from-q", {"id": i, "name": name, "category": cat, "level": lvl, "side": side})
D = lambda i, name, loc, n, of, c: ("dropped-by", {"id": i, "name": name, "location": loc, "count": n, "outof": of, "classification": c})
P = {12756: Q(5067, "Leggings of Arcana", 618, 60, 3), 12752: Q(5063, "Cap of the Scarlet Savant", 618, 60, 3), 12757: Q(5068, "Breastplate of Bloodthirst", 618, 60, 3),
     219345: Q(81919, "Brought to Heel", 4, 54, 3), 260169: Q(86813, "Potential Panacea", 16, 53, 3), 270089: Q(762, "An Ambassador of Evil", 3, 44, 1),
     270106: Q(7850, "Dark Vessels", 47, 50, 2), 270107: Q(7850, "Dark Vessels", 47, 50, 2), 270111: Q(7847, "Return to Primal Torntusk", 47, 51, 2),
     270113: Q(7701, "WANTED: Overseer Maltorius", 51, 50, 3), 270117: Q(3528, "The God Hakkar", 1477, 53, 3), 270119: Q(7201, "The Last Element", 1584, 54, 2),
     270225: Q(7862, "Job Opening: Guard Captain of Revantusk Village", 47, 51, 2), 270275: Q(2994, "Saving Sharpbeak", 47, 51, 1),
     270276: Q(2994, "Saving Sharpbeak", 47, 51, 1), 272186: Q(93404, "Rot and Regret", 2100, 49, 3), 275043: Q(95063, "Bloodmaster's Ring", 16591, 45, 2),
     275044: Q(95063, "Bloodmaster's Ring", 16591, 45, 2), 275738: Q(99670, "Return to Jereman", 616, 60, 3), 276902: Q(96812, "Thicker Than Water", 16560, 54, 1),
     277236: Q(79970, "Aeonas the Vindicated", -141, 40, 1), 281276: Q(97378, "Mirrorscale", 357, 50, 2), 281278: Q(97378, "Mirrorscale", 357, 50, 2),
     276732: D(255391, "Overseer Wrex", [16620], 1529, 4531, 1), 276740: D(257016, "Katerina the Cleaner", [16620], 1432, 4353, 1),
     276741: D(256236, "The Questioner", [16620], 1726, 5530, 1), 280045: D(262127, "Direhorn Matriarch", [16667], 859, 2639, 1),
     282704: D(2598, "Darbel Montrose", [45], 7, 20, 2), 284262: D(10197, "Mezzir the Howler", [618], 6, 52, 4), 284282: D(6118, "Varo'then's Ghost", [16], 2, 37, 4)}
CHOICE = {260169, 270089, 270106, 270107, 270111, 270113, 270117, 270119, 272186, 275043, 275044, 275738, 276902, 281276, 281278}
out = {}
for i, (tab, r) in P.items():
    if i in CHOICE:
        r = dict(r, itemchoices=[[i, 1]])
    out[str(i)] = {"tabs": {tab: "data: " + json.dumps([r])}, "title": None, "fetched": "2026-12-11"}
json.dump({"items": out}, open(pathlib.Path(__file__).with_name("item-pages-1211.json"), "w", encoding="utf-8"), indent=1)
