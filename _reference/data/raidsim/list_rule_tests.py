"""The gear lists' rules on known items (2026-12-11, the Delegator: a fixed rule leak carries a test), on the simulator in use. Each case: item
id, its name, the lists it must be in, the lists it must not be in, why. A case whose item the database lacks is said and skipped. Exit 1 on
a failure; the gear lanes run it before their first make.
    python _reference/data/raidsim/list_rule_tests.py [--sets]     (--sets: also every list set file: no case item in a list it must not be in)"""
import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import gear_lists as GL  # noqa: E402
import gear_tiers as GT  # noqa: E402

TURNIN = "its quest asks for crafted bars or a skinned hide (Easy: no crafted, gathered or rare turn-in; 2026-12-11)"
STANDING = "the live page asks more than Honored with Friends of the Library, the database shows a plain quest (2026-12-11)"
LIVE = "a Forever dungeon's drop: the live page's chance counts where the database gives none (2026-12-11)"
RAID = "a raid's item (True BiS only)"
CASES = [
    (12757, "Breastplate of Bloodthirst", ["prebis", "bis"], ["dungeon"], TURNIN),
    (12756, "Leggings of Arcana", ["prebis", "bis"], ["dungeon"], TURNIN),
    (12752, "Cap of the Scarlet Savant", ["prebis", "bis"], ["dungeon"], TURNIN),
    (281636, "Museum Keeper's Chain", [], ["dungeon"], STANDING),
    (277202, "Artifact Seeker's Pendant", [], ["dungeon"], STANDING),
    (281637, "Antique Bulwark", [], ["dungeon"], STANDING),
    (280057, "Robes of Dark Summons", ["dungeon", "prebis", "bis"], [], LIVE),
    (276744, "Zarla's Snack Pouch", ["dungeon", "prebis", "bis"], [], LIVE),
    (280028, "Heartflame Gauntlets", ["dungeon", "prebis", "bis"], [], LIVE),
    (276404, "Masterwork Crimson Hammer", ["dungeon", "prebis", "bis"], [], LIVE),
    (280045, "Regal Direhorn Drape", ["dungeon", "prebis", "bis"], [], "a Forever dungeon's drop read on 2026-12-11: 859 of 2,639 kills"),
    (284262, "Howling Hide", ["prebis", "bis"], ["dungeon"], "a rare open-world creature's drop"),
    (12543, "Songstone of Ironforge", ["dungeon", "prebis", "bis"], [], "an Alliance quest reward (the user, 2026-12-11: Alliance only)"),
    (12545, "Eye of Orgrimmar", [], ["dungeon", "prebis", "bis"], "the Horde's copy (the user, 2026-12-11: Alliance only)"),
    (22673, "Outrider's Chain Leggings", [], ["dungeon", "prebis", "bis"], "the Horde's copy (the user, 2026-12-11: Alliance only)"),
    (16022, "Arcanite Dragonling", [], ["dungeon", "prebis", "bis"], "worn for a use with a 60-minute cooldown (the Delegator, 2026-12-11)"),
    (278419, "Old Gloomlurker Eye", ["bis"], ["dungeon", "prebis"], RAID),
    (17068, "Deathbringer", ["bis"], ["dungeon", "prebis"], RAID),
    (20682, "Elemental Focus Band", [], ["dungeon", "prebis", "bis"], "an Abyssal lord's drop: no kill seen (2026-12-11)"),
    (20721, "Band of the Cultist", [], ["dungeon", "prebis", "bis"], "an Abyssal lord's quest: no kill seen (2026-12-11)"),
    (272403, "Valiant's Waistguard", ["prebis", "bis"], ["dungeon"], "Pix Xizzix sells it; a raid boss's page lists it uncounted"),
    (280604, "Rage of the Storm", ["prebis", "bis"], [], "a shaman's class quest, no raid item"),
    (17063, "Band of Accuria", [], ["dungeon", "prebis", "bis"], "Molten Core: in no list"),
]

# (2026-12-15, the Delegator's Q1) enchants whose materials are Forever's own trainer crafts (Cerulean and Magenta Dye, Sulfuric Acid)
ENCHANT_CASES = [
    (8218, "Enchant Necklace - Spell Power", ["dungeon", "prebis", "bis"]),
    (856, "Enchant Necklace - Strength", ["dungeon", "prebis", "bis"]),
    (904, "Enchant Necklace - Agility", ["dungeon", "prebis", "bis"]),
    (925, "Enchant Necklace - Deflection", ["dungeon", "prebis", "bis"]),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sets", action="store_true")
    a = ap.parse_args()
    GT.R.set_game("forever")
    repo = GT.R.repo_path(argparse.Namespace(repo=None))
    db, zones = GT.load_db(repo)
    ctx = GT.rules_ctx(zones, repo)
    bad = 0
    raid = [(i, r["name"], ["bis"] if r["seen"] else [], ["dungeon", "prebis"] + ([] if r["seen"] else ["bis"]), RAID) for i, r in GL.raid_sources().items()
            if not GL.long_use(db.get(i) or {})]   # (2026-12-11) Gift of Cenarius: used every 30 minutes and not worn at all
    for iid, name, yes, no, why in CASES + raid:
        it = db.get(iid)
        if not it:
            print(f"  not in the database: {iid} {name}")
            continue
        wrong = [f"not in {x}" for x in yes if not GL.in_list(it, x, ctx)] + [f"in {x}" for x in no if GL.in_list(it, x, ctx)]
        if wrong or it.get("name") != name:
            bad += 1
            print(f"  FAIL {iid} {it.get('name')} ({name}): {', '.join(wrong) or 'another name'}; {why}; kinds {GL.item_kinds(it, ctx)}")
    # (2026-12-15, the Delegator's check after Q1) no reagent of an enchant reads "no ordinary source" for want of a craft the client lists
    for iid, name, spells in GL.craft_gaps(ctx):
        bad += 1
        print(f"  FAIL reagent {iid} {name}: no ordinary source, and the client's crafts {spells} are not in the rule's craft table")
    for eff, name, yes in ENCHANT_CASES:
        e = next((x for x in GT._ENCH["entries"] if x["effectId"] == eff and x.get("name") == name), None)
        if not e:
            print(f"  enchant not in the database: {eff} {name}")
            continue
        got = GL.enchant_lists(e, ctx)
        if any(x not in got for x in yes):
            bad += 1
            print(f"  FAIL enchant {eff} {name}: in {sorted(got)}, must be in {yes}; {GL.easy_enchant(e, ctx)[1]}")
    if a.sets:
        no = {(iid, x) for iid, _, _, ns, _ in CASES + raid for x in ns}
        for p in sorted((HERE / "gear_sets" / "forever" / "tiers").glob("*.gear.json")):
            m = re.search(r"-(dungeon|prebis|bis)(-|\.gear)", p.name)
            for x in json.load(open(p, encoding="utf-8")).get("items") or []:
                if m and x and (x.get("id"), m.group(1)) in no:
                    bad += 1
                    print(f"  FAIL {p.name}: {x['id']} {(db.get(x['id']) or {}).get('name')}")
    print(f"list_rule_tests: {len(CASES) + len(raid)} cases, {len(ENCHANT_CASES)} enchant cases and the craft-gap check, {bad} failures")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
