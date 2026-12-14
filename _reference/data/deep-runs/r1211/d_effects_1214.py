"""Stage D's item_effects (2026-12-14, the Delegator's approval of stage-d-design-1214.md, its decisions and the noise rule): what an item's
simulated effect (a proc, an on-use, a conditional equip bonus) is worth, in points of GearCheck's unit stat, at GearCheck's raid gear
points (damage: True Pre-BiS and Easy Pre-BiS; tanks: the same two, on tank value). Healers and leveling get none (the healer lab and the
fight lab play no item effects): GearCheck keeps "effect not counted" there.

Items, per spec point (only those whose effect the pinned simulator plays: itemEffects, and not in upstream's manual-implementation list,
effects_inventory.skipped_effects; the others are listed as not modelled):
  (a) the point's set's own items; (b) the first choices of every list block of the spec, Alliance; (c) every candidate stage D's pass
  ranked in the spec's blocks (d_slots_1214's record); (d) the effect candidates D pre-screened in the point's own block within 3% of the
  shown set, at most 40 by that gap.
A piece of an item set with another of its pieces worn at the point is skipped and said why (its set bonus would enter the number;
GearCheck counts set bonuses apart), and no reference is such a piece.
Method (the design's, with one change the report states: a whole weapon taken out breaks the stat weights' linear model, so the reference is
the slot's best item WITHOUT an effect, not an empty slot; empty only for a relic slot with no effect-free relic):
  1. the point's set with the item in its slot (A) and with the reference there (B), the slot's own enchant on both when it fits; the
     page setting, 12,000 fights on seeds 1 and 2, every row of a seed on the same fights; rings and trinkets take the slot whose shown
     item is worth less by the point's weights; a weapon only where the set's setup takes it;
  2. effect = (score A - score B) - (A's stats - B's stats) x the point's weights (raidsim/addon-weights.json for damage, the simulated
     part of characters/weights/<class>-tank[-easy].json for tanks: 0.5 x threat / threat + 0.25 x damage taken avoided / damage taken);
  3. points = effect / the unit stat's weight at that point (damage: GearCheck's unit of the spec, spell power, attack power or ranged
     attack power; tanks: Stamina's whole share, effective health included, as GearCheck's tank values);
  4. error: the two seeds' half difference and the weights' standard errors on the stat difference, combined; an effect within 2 errors of
     0 is stored with "noise": true (GearCheck counts it as 0 and says the effect is too small to measure).
Each point carries the set's sha and the pin; addon_values exports only points whose set is unchanged. Each effect carries what a reader
needs to follow its number (the Delegator, 2026-12-14): the reference item and why, the stat difference item - reference, its worth at
the point's weights (stat_part), A's and B's scores by seed and the effect by seed.

    python -u d_effects_1214.py [--only "class|spec" ...] [--tanks-only|--no-tanks]   # -> deep-runs/d1214/item-effects.json
"""
import argparse
import collections
import datetime
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DR = HERE.parent
DATA = DR.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(HERE), str(DATA / "raidsim"), str(DATA), str(DR)]
import d_slots_1214 as DS  # noqa: E402
import effects_inventory as EI  # noqa: E402

DB, SP, M, GT, G, R, PS = DS.DB, DS.SP, DS.M, DS.GT, DS.G, DS.R, DS.PS
OUT = DB.RECORD.parent / "item-effects.json"
POINTS = (("True Pre-BiS", "prebis"), ("Easy Pre-BiS", "dungeon"))
TANK_FILE = {"True Pre-BiS": "", "Easy Pre-BiS": "-easy"}
CONFIRM, WINDOW, CAP = (200 if DB.SMOKE else 12000), 0.03, 40
UNIT_PROTO = {"spell_power": "StatSpellDamage", "attack_power": "StatAttackPower", "ranged_attack_power": "StatRangedAttackPower"}
TANK_KEYS = {"StatStrength": "strength", "StatAgility": "agility", "StatStamina": "stamina", "StatIntellect": "intellect",
             "StatSpirit": "spirit", "StatSpellDamage": "spell_power", "StatHealingPower": "healing", "StatAttackPower": "attack_power",
             "StatHitRating": "hit", "StatCritRating": "crit", "StatHasteRating": "haste", "StatExpertiseRating": "expertise",
             "StatDefenseRating": "defense", "StatBlockRating": "block", "StatBlockValue": "block_value", "StatDodgeRating": "dodge",
             "StatParryRating": "parry", "StatArmor": "armor", "StatMP5": "mp5", "PseudoStatMainHandDps": "weapon_dps"}
RELIC_CLASSES = ("druid", "paladin", "shaman")


def load(p):
    return json.load(open(p, encoding="utf-8"))


def stat_diff(a, b, slot):
    """{proto stat: A's - B's} of two items in `slot` (weapon dps as its pseudo stat), the way gear_opt.value reads an item."""
    d = collections.Counter()
    for it, sgn in ((a, 1), (b, -1)):
        if not it:
            continue
        so = it.get("scalingOptions", {}).get("0", {})
        for k, x in so.get("stats", {}).items():
            n = G.STAT.get(int(k))
            if n:
                d[n] += sgn * x
        if it.get("type") in (13, 14) and so.get("weaponDamageMax") and it.get("weaponSpeed"):
            key = {14: "PseudoStatMainHandDps", 15: "PseudoStatOffHandDps", 16: "PseudoStatRangedDps"}.get(slot)
            if key:
                d[key] += sgn * (so.get("weaponDamageMin", 0) + so["weaponDamageMax"]) / 2 / it["weaponSpeed"]
    return {k: v for k, v in d.items() if v}


def modelled(it, skipped):
    return bool(it and it.get("itemEffects")) and it["id"] not in skipped


class Point:
    """One spec's gear point: its set, the weights and errors in score units, the unit's weight, and the score of a bench row."""

    def __init__(self, cls, spec, label, lk, tank, block, aw, unit, root=ROOT):
        self.cls, self.spec, self.label, self.lk, self.tank, self.block = cls, spec, label, lk, tank, block
        if tank:
            f = DATA / "characters" / "weights" / f"{cls}-tank{TANK_FILE[label]}.json"
            t = load(f)
            self.sha_measured = t.get("content_sha")
            tps0, dtps0 = t["tps"], t["dtps"]
            self.w, self.se = {}, {}
            for proto, k in TANK_KEYS.items():
                rw = (t.get("raw_weights") or {}).get(k) or {}
                self.w[proto] = 0.5 * (rw.get("tps") or 0) / tps0 + 0.25 * -(rw.get("dtps") or 0) / dtps0
                s1, s2 = (t.get("se") or {}).get(proto) or 0.0, (t.get("dtps_se") or {}).get(proto) or 0.0
                self.se[proto] = math.hypot(0.5 * s1 / tps0, 0.25 * s2 / dtps0)
            self.unit, self.unit_w = "stamina", (t.get("share_per_point") or {}).get("stamina")
            self.ref = {"threat": tps0, "dtps": dtps0}
            self.score = lambda r: (0.5 * (r.get("threat") or 0) / tps0 + 0.25 * dtps0 / r["dtps"]) if r.get("dtps") else 0.0
            self.pin = (t.get("pin") or "")[:9]
        else:
            p = ((aw.get("rows") or {}).get(f"{cls}|{spec}") or {}).get("points", {}).get(label) or {}
            self.sha_measured = p.get("content_sha")
            self.w, self.se = p.get("weights") or {}, p.get("weights_se") or {}
            self.unit = unit
            self.unit_w = self.w.get(UNIT_PROTO[unit])
            self.score = lambda r: r.get("dps") or 0.0
            self.pin = (p.get("pin") or "")[:9]


def candidates(c, pt, shown, spec_blocks, drec, skipped, greedy):
    """{item id: where it came from} of the effect items to measure at this point."""
    out = {}
    for i, x in enumerate(shown):
        it = c.db.get((x or {}).get("id"))
        if modelled(it, skipped):
            out.setdefault(it["id"], "the set's own")
    for b in spec_blocks:
        for x in DB.set_items(b):
            it = c.db.get((x or {}).get("id"))
            if modelled(it, skipped):
                out.setdefault(it["id"], f"a first choice ({b['lk']})")
        r = (drec.get("blocks") or {}).get(b["key"]) or {}
        for sl in (r.get("slots") or {}).values():
            for x in sl.get("ranked") or []:
                it = c.db.get(x.get("item"))
                if modelled(it, skipped):
                    out.setdefault(it["id"], f"a ranked candidate ({b['lk']})")
    own = (drec.get("blocks") or {}).get(pt.block["key"]) or {}
    pre = []
    for sl in (own.get("slots") or {}).values():
        for lab, g in (sl.get("pre") or {}).items():
            iid = int(lab.split("@")[0]) if lab.split("@")[0].isdigit() else None
            it = c.db.get(iid)
            if iid and modelled(it, skipped) and g >= -WINDOW and iid not in out:
                pre.append((g, iid))
    for g, iid in sorted(pre, reverse=True)[:CAP]:
        out.setdefault(iid, f"pre-screened within {WINDOW:.0%} ({g:+.2%})")
    return out


def place(c, cls, shown, it, w, greedy):
    """The slot `it` goes in at this point (None when the set's setup has no place for it)."""
    for i, x in enumerate(shown):
        if (x or {}).get("id") == it["id"]:
            return i
    fits = [s for s in range(17) if G.SLOT_TYPE[s] == it.get("type") and greedy.fits(it, s, c.db.get(shown[s].get("id")) or it)]
    if not fits:
        return None
    if 14 in fits or 15 in fits:
        cur = c.db.get(shown[14].get("id"))
        if not cur:
            return None
        two = cur.get("handType") == 4
        if (it.get("handType") == 4) != two:
            return None
        fits = [s for s in fits if s == 14 or (s == 15 and shown[15].get("id"))]
    return min(fits, key=lambda s: G.value(c.db.get(shown[s].get("id")) or {}, w, s)) if fits else None


def sibling_sets(c, shown, s):
    """The item sets with a piece worn outside slot `s`: an item of one of them in slot `s` would move that set's bonus, which GearCheck
    counts apart (its "sets" block), so it is neither measured nor used as a reference here (2026-12-14: Darkmantle Cap read +58 attack
    power, its Tier 0 set's bonus, for a stealth aura)."""
    return {(c.db.get(x.get("id")) or {}).get("setId") for i, x in enumerate(shown) if i != s and x.get("id")} - {None, 0}


def reference(c, cls, shown, s, w, greedy, skipped, pool):
    """(item or None for an empty slot, why) the effect-free item the slot's effect is measured against: never a piece of a set with
    another piece worn."""
    cur = c.db.get(shown[s].get("id"))
    sib = sibling_sets(c, shown, s)
    if cur and not cur.get("itemEffects") and cur.get("setId") not in sib:
        return cur, "the set's own item"
    worn = {x.get("id") for i, x in enumerate(shown) if x.get("id") and i != s}
    uk = set()
    for i, x in enumerate(shown):
        if i != s and x.get("id") in c.db:
            uk |= G.unique_keys(c.db[x["id"]])
    shape = cur or {}
    fits = [it for it in c.by_type.get(G.SLOT_TYPE[s], []) if pool(it) and not it.get("itemEffects") and it["id"] not in worn
            and it.get("setId") not in sib
            and greedy.fits(it, s, shape) and not (G.unique_keys(it) & uk)
            and (s not in (14, 15) or (it.get("handType") == 4) == (shape.get("handType") == 4))]
    if fits:
        return max(fits, key=lambda it: G.value(it, w, s)), "the best effect-free item by the point's weights"
    if s == 16 and cls in RELIC_CLASSES:
        return None, "an empty relic slot (no effect-free relic in the pool)"
    return False, "no effect-free item fits this slot"


def measure(c, pt, items, skipped, greedy, pool, bench, tag):
    shown = GT.norm17(DB.set_items(pt.block))
    tier = pt.lk.split("-")[0]
    rows, meta, skip = {}, {}, {}
    for iid, why in items.items():
        it = c.db[iid]
        s = place(c, pt.cls, shown, it, pt.w, greedy)
        if s is None:
            skip[iid] = "the set's setup has no slot for it"
            continue
        if it.get("setId") and it["setId"] in sibling_sets(c, shown, s):
            skip[iid] = f"a piece of {it.get('setName') or 'a set'} with another piece worn: its set bonus would enter the number"
            continue
        ref, rwhy = reference(c, pt.cls, shown, s, pt.w, greedy, skipped, pool)
        if ref is False:
            skip[iid] = rwhy
            continue
        e = shown[s].get("enchant")
        ench = {"enchant": e} if e and GT.enchant_allowed(e, G.SLOT_TYPE[s], tier, c.zones) else {}
        va = [dict(x) for x in shown]
        va[s] = {"id": iid, **ench}
        vb = [dict(x) for x in shown]
        vb[s] = {"id": ref["id"], **ench} if ref else {}
        if GT.wear_check(pt.cls, va, c.db):
            skip[iid] = "not wearable in this set"
            continue
        ka, kb = f"A{iid}@{s}", f"B{ref['id'] if ref else 0}@{s}"
        rows[ka], rows[kb] = va, vb
        meta[iid] = {"slot": s, "a": ka, "b": kb, "reference": ref["id"] if ref else None,
                     "reference_name": ref.get("name") if ref else None, "reference_why": rwhy, "why": why,
                     "kind": {"proc": "proc", "use": "use"}.get(EI.effect_kind(it), "equip"), "diff": stat_diff(it, ref, s)}
    res = {}
    for seed in (1, 2):
        res[seed] = bench.run(shown, rows, CONFIRM, seed, f"{tag}-s{seed}") if rows else {}
    out = {}
    for iid, m in meta.items():
        eff = []
        for seed in (1, 2):
            sa, sb = res[seed].get(m["a"]), res[seed].get(m["b"])
            stat = sum(pt.w.get(k, 0.0) * v for k, v in m["diff"].items())
            eff.append((sa - sb) - stat if sa is not None and sb is not None else None)
        if None in eff or not pt.unit_w:
            skip[iid] = "no score"
            continue
        mean = sum(eff) / 2
        se_seed = abs(eff[0] - eff[1]) / 2
        se_w = math.sqrt(sum((pt.se.get(k, 0.0) * v) ** 2 for k, v in m["diff"].items()))
        se = math.hypot(se_seed, se_w)
        pts, pse = mean / pt.unit_w, se / pt.unit_w
        out[str(iid)] = {"name": c.db[iid].get("name"), "points": round(pts, 2), "se": round(pse, 2), "noise": abs(pts) < 2 * pse,
                         "kind": m["kind"], "unit": pt.unit, "slot": m["slot"], "reference": m["reference"],
                         "reference_name": m["reference_name"], "reference_why": m["reference_why"], "why": m["why"],
                         "effect_by_seed": [round(x, 5) for x in eff],
                         "score_by_seed": {f"seed{k}": [round(res[k][m["a"]], 5), round(res[k][m["b"]], 5)] for k in (1, 2)},
                         "stat_diff": {k: round(v, 4) for k, v in sorted(m["diff"].items())},
                         "stat_part": round(sum(pt.w.get(k, 0.0) * v for k, v in m["diff"].items()), 5)}
    return out, skip, {f"seed{k}": v.get("shown") for k, v in res.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="*", default=[])
    ap.add_argument("--no-tanks", action="store_true")
    ap.add_argument("--tanks-only", action="store_true")
    ap.add_argument("--dry-list", action="store_true", help="list each point's items and placements, race nothing")
    a = ap.parse_args()
    c = SP.Ctx()
    pin = R.git_commit(c.repo)[:9]
    skipped = set(EI.skipped_effects(c.repo))
    keys, _ = DS.spec_keys()
    bl = DB.blocks(keys)
    drec = DB.load()
    aw = load(DATA / "raidsim" / "addon-weights.json")
    gv = load(DATA / "characters" / "addon" / "forever-gear-values.json")
    units = {(cls, e["spec"]): e.get("unit") for cls, v in gv["classes"].items() for e in v.get("raid") or []}
    pk = DS.picks()
    rec = load(OUT) if OUT.exists() else {}
    rec.setdefault("points", {})
    rec["about"] = ("stage D's item_effects (deep-runs/r1211/d_effects_1214.py): each simulated item effect's worth in points of GearCheck's "
                    "unit stat at its raid gear points")
    specs = sorted({(b["cls"], b["spec"], b["role"]) for b in bl if b["role"] in (None, "tank")}, key=lambda x: (x[2] is not None, x))
    for cls, spec, role in specs:
        tank = role == "tank"
        if (tank and a.no_tanks) or (not tank and a.tanks_only):
            continue
        sk = f"{cls}|{spec}" + ("|tank" if tank else "")
        if a.only and sk not in a.only:
            continue
        build, ename = pk[(cls, spec, tank)]
        entry = R.SPECS[cls][ename]
        tal = M.talents_of({"cls": cls, "build": build}, c.repo)
        spec_blocks = [b for b in bl if b["cls"] == cls and b["spec"] == spec and b["role"] == role]
        for label, lk in POINTS:
            k = f"{sk}|{label}"
            if (rec["points"].get(k) or {}).get("done") and not a.dry_list:
                continue
            block = next(b for b in spec_blocks if b["lk"] == lk)
            pt = Point(cls, spec, label, lk, tank, block, aw, units.get((cls, spec)) or "attack_power")
            sha = DB.block_sha(block)
            if pt.sha_measured != sha:
                raise SystemExit(f"d_effects: {k}: the point's weights were measured on another set ({pt.sha_measured} against {sha}): "
                                 "re-measure the weights first")
            pool = GT.pool_of("bis", c.zones, c.repo, side=DS.SIDE)
            _, _, greedy = G.class_picker(c.repo, cls, c.db, pool)
            shown = GT.norm17(DB.set_items(block))
            items = candidates(c, pt, shown, spec_blocks, drec, skipped, greedy)
            not_mod = sorted({(x or {}).get("id") for b in spec_blocks for x in DB.set_items(b)
                              if (x or {}).get("id") in skipped})
            if a.dry_list:
                pl = {i: place(c, cls, shown, c.db[i], pt.w, greedy) for i in items}
                print(f"{k}: {len(items)} effect items ({sum(1 for v in pl.values() if v is not None)} placed); not modelled {not_mod}; "
                      f"unit {pt.unit} weight {pt.unit_w}", flush=True)
                continue
            bench = DS.Bench(c.repo, cls, ename, entry, tal, block["bag"], pt.score)
            DS.log(f"== {k}: {len(items)} effect items")
            got, skip, shown_score = measure(c, pt, items, skipped, greedy, pool, bench, f"dfx-{sk}-{lk}".replace("|", "-").replace(" ", "")
                                             .replace("/", ""))
            rec["points"][k] = {"class": cls, "spec": spec, "tank": tank, "label": label, "list": lk, "set": block["set"], "set_sha": sha,
                                "pin": pin, "build": build, "entry": ename, "unit": pt.unit, "unit_weight": pt.unit_w,
                                "rotation": PS.rotation_stamp(entry, c.repo), "fights": CONFIRM, "shown_score": shown_score,
                                "items": got, "skipped": {str(i): w for i, w in skip.items()}, "not_modelled": not_mod,
                                "at": datetime.datetime.now().isoformat(timespec="seconds"), "done": True}
            tmp = OUT.with_suffix(".tmp")
            OUT.parent.mkdir(parents=True, exist_ok=True)
            tmp.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            os.replace(tmp, OUT)
            nz = sum(1 for v in got.values() if not v["noise"])
            DS.log(f"   {len(got)} measured ({nz} above the noise), {len(skip)} skipped")


if __name__ == "__main__":
    main()
