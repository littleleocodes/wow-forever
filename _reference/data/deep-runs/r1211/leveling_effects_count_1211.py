"""Read only (the user's question of 2026-12-11 14:10, through the Delegator: item effects for leveling): the items a character levels in
(required level 10-59, uncommon to epic, phase 1, not a raid drop, wearable) with a proc or a use, split by what the effect does by the
client's spell data (ItemXItemEffect, ItemEffect, SpellEffect, SpellAuraOptions, SpellProcsPerMinute of ~/.wow-forever-tools/wago/), and
what the client gives for each. -> leveling-effects-1211.json"""
import collections, csv, json, pathlib, sys, argparse
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT
R = GT.R; R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)[:2]
W = pathlib.Path.home() / ".wow-forever-tools" / "wago"
rd = lambda t, b: list(csv.DictReader(open(W / f"{t}-1.60.1.{b}.csv", encoding="utf-8")))
x = collections.defaultdict(list)
for r in rd("ItemXItemEffect", 71309): x[int(r["ItemID"])].append(r["ItemEffectID"])
ie = {r["ID"]: r for r in rd("ItemEffect", 71309)}
se = collections.defaultdict(list)
for r in rd("SpellEffect", 71309): se[int(r["SpellID"])].append(r)
ao = {int(r["SpellID"]): r for r in rd("SpellAuraOptions", 71309)}
ppm = {r["ID"]: r for r in rd("SpellProcsPerMinute", 71037)}
dur = {int(r["SpellID"]): r for r in rd("SpellMisc", 71309)}
RAIDZ = {2717, 2677, 3428, 3429, 1977, 3456, 2159}   # MC, BWL, AQ40, AQ20, ZG, Naxx, Onyxia
STAT = {29, 99, 13, 52, 57, 189, 124, 85, 135, 138, 140, 65, 192, 22, 123, 34, 133, 137, 79, 30, 201}
def kind(sp, depth=0):
    ks = set()
    for e in se.get(sp, []):
        ef, au, tr = int(e["Effect"] or 0), int(e["EffectAura"] or 0), int(e["EffectTriggerSpell"] or 0)
        if ef in (2, 9) or (ef == 6 and au in (3, 89)): ks.add("damage")
        elif ef == 64 or (ef == 6 and au in (42, 231)) and tr and depth < 3: ks |= kind(tr, depth + 1) or {"other"}
        elif ef in (10, 30, 136, 137) or (ef == 6 and au in (8, 20, 24, 21, 64)): ks.add("heal or mana")
        elif ef == 6 and au in (69, 15, 22, 101, 142, 184, 87, 31, 32, 129, 70, 18, 39): ks.add("defensive or escape")
        elif ef in (28, 41, 42, 56, 112) : ks.add("summon")
        elif ef == 6 and au in (12, 27, 33, 5, 7, 26, 95, 6, 60, 11, 47): ks.add("control")
        elif ef == 6 and au in STAT: ks.add("stat or damage buff")
        elif ef in (19, 58, 121, 31, 17): ks.add("extra attack or weapon damage")
    return ks
rows, cnt, data = [], collections.Counter(), collections.Counter()
for it in db.values():
    if not (10 <= (it.get("reqLvl") or 0) <= 59 and (it.get("quality") or 0) in (2, 3, 4) and it.get("phase", 1) == 1 and it.get("type")):
        continue
    if any((s.get("drop") or {}).get("zoneId") in RAIDZ for s in it.get("sources") or []):
        continue
    for eid in x.get(it["id"], []):
        e = ie.get(eid); 
        if not e: continue
        trig, sp = int(e["TriggerType"]), int(e["SpellID"])
        if trig == 1:   # on equip: only a proc aura counts (a stat aura is in the item's stats)
            if not any(int(z["Effect"] or 0) == 6 and int(z["EffectAura"] or 0) in (42, 231) for z in se.get(sp, [])):
                continue
            how = "proc on equip"; a = ao.get(sp, {})
            mask = int(a.get("ProcTypeMask_0") or 0)
            if mask and not mask & 0x15554 and mask & 0x2aaa8: how = "on struck"
        elif trig == 2: how = "chance on hit"; a = ao.get(sp, {})
        elif trig == 0: how = "use"; a = {}
        else: continue
        ks = kind(sp) or {"other"}
        k = "damage" if "damage" in ks else "extra attack or weapon damage" if "extra attack or weapon damage" in ks else "stat or damage buff" if "stat or damage buff" in ks else sorted(ks)[0]
        if how == "on struck": k = "on struck: " + k
        g = {"proc_chance": bool(a.get("ProcChance") and int(a["ProcChance"]) not in (0, 101)) or trig == 2,
             "ppm": bool(a.get("SpellProcsPerMinuteID") and a["SpellProcsPerMinuteID"] != "0"),
             "icd": bool(a.get("ProcCategoryRecovery") and int(a["ProcCategoryRecovery"]) > 0),
             "use_cd": trig == 0 and int(e["CoolDownMSec"] or 0) > 0}
        for q, v in g.items(): data[(how, q)] += v
        cnt[k] += 1; rows.append({"id": it["id"], "name": it["name"], "level": it.get("reqLvl"), "how": how, "kind": k, **g})
        break
tot = sum(cnt.values()); acc = 0; cover = []
for k, n in cnt.most_common():
    if acc < 0.8 * tot: cover.append(k)
    acc += n
print("items", tot, dict(cnt.most_common())); print("80% by", cover)
print(collections.Counter(r["how"] for r in rows)); print(dict(data))
json.dump({"items": tot, "kinds": cnt, "cover80": cover, "rows": rows}, open(H / "leveling-effects-1211.json", "w"), indent=1)
