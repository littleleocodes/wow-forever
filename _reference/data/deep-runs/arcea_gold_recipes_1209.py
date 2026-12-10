"""Arcea's gold recipes re-priced (2026-12-09, stage D; the Delegator: "Re-price the gold-recipes list: GO, as a new dated file beside the
old one"). The 2026-12-07 script (arcea_gold_recipes_1207.py, its rules and prices unchanged) with the reagents of Blizzard's profession
hotfix of 2026-12-08: every recipe whose spell has a SpellReagents row in the game's hotfix cache (push 114720: 191 recipes) takes that
row over Blizzard's recipe API, which still lists the old amounts. Prices: the add-on's exports as they stand when it runs. Recipes the
hotfix changed whose source the 1207 list gave only as "Forever-new (source: web)" read "source not established" (the Delegator: no
reputation or writ marks now).

Writes deep-runs/arcea-gold-recipes-1209.json and arcea-gold-recipes-1209.md (what changed against 1207 first). A file only: not on the
To-do tab or the checklist (the user, 2026-12-09: "don't add the list to Arcea, just keep them saved somewhere").
"""
import importlib.util
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "characters"), str(HERE.parent)]
spec = importlib.util.spec_from_file_location("gold1207", HERE / "arcea_gold_recipes_1207.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
import professions as PF  # noqa: E402

HOT = PF.hotfix_reagents()
OLD = json.load(open(HERE / "arcea-gold-recipes-1207.json", encoding="utf-8"))

# each API recipe's spell, found on its original reagents (the enchant match is by reagent signature), then the hotfixed reagents
SPELL = {}
CHANGED = set()
for prof in ("Tailoring", "Enchanting"):
    for key, r in G.RECIPES[prof]["recipes"].items():
        sp = G.spell_of(prof, r)
        SPELL[id(r)] = sp
        if sp in HOT:
            names = {i: nm for i, _, nm in r["reagents"]}
            new = [[i, n, names.get(i) or G.ITEMS.get(i, {}).get("name") or str(i)] for i, n in HOT[sp]]
            if [(i, n) for i, n, _ in r["reagents"]] != [(i, n) for i, n, _ in new]:
                CHANGED.add(sp)
            r["reagents"] = new
_spell_of = G.spell_of
G.spell_of = lambda prof, rec: SPELL[id(rec)] if id(rec) in SPELL else _spell_of(prof, rec)
_source = G.source


def source(spell):
    out = _source(spell)
    if spell in CHANGED:
        for s in out:
            if s.get("kind") == "Forever-new (source: web)":
                s["kind"] = "source not established"
    return out


G.source = source


def g(c):
    return "-" if c is None else f"{c / 10000:+.1f}g" if c < 0 or c > 0 else "0"


def stamp(t):
    import datetime
    return datetime.datetime.fromtimestamp(float(t)).strftime("%Y-%m-%d %H:%M")


def money(c):
    return "-" if c is None else f"{c / 10000:.1f}g"


def main():
    out = {"ahcopy_time": G.P.t, "insights": G.CFG["insights"], "reagents": "hotfix cache over Blizzard's recipe API",
           "hotfixed": sorted(CHANGED), "Tailoring": G.rows("Tailoring"), "Enchanting": G.rows("Enchanting")}
    for r in out["Tailoring"] + out["Enchanting"]:
        r["hotfixed"] = r["spell"] in CHANGED
        if r.get("item"):
            r["de"] = G.de_value(r["item"])
    (HERE / "arcea-gold-recipes-1209.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=list) + "\n", encoding="utf-8")

    old = {(p, r["spell"]): r for p in ("Tailoring", "Enchanting") for r in OLD[p]}
    flips, moved, small = [], [], []
    for p in ("Tailoring", "Enchanting"):
        for r in out[p]:
            o = old.get((p, r["spell"]))
            m, om = r.get("margin"), (o or {}).get("margin")
            if m is not None and om is not None and (m > 0) != (om > 0):
                (flips if max(abs(m), abs(om)) >= 5000 else small).append((p, r, om))
            if r["hotfixed"]:
                moved.append((p, r, o))
    top = sorted([(p, r) for p in ("Tailoring", "Enchanting") for r in out[p] if r.get("margin") is not None and r["margin"] > 0],
                 key=lambda x: -x[1]["margin"])
    md = ["# Arcea: gold recipes re-priced after the profession hotfix (2026-12-09)", "",
          "Replaces nothing: the 2026-12-07 draft (`arcea-gold-recipes-1207.md`) stays as it was; this file re-prices its list. A file only, "
          "not on the To-do tab or the checklist (the user, 2026-12-09).", "",
          "**What is new**",
          f"- Reagents: the game's hotfix cache, push 114720 (Blizzard's profession hotfix of 2026-12-08): {len(CHANGED)} Tailoring and "
          "Enchanting recipes read with fewer reagents than Blizzard's recipe API lists. Every other recipe is as in 1207 [client].",
          f"- Prices: AHCopy scan {stamp(G.P.t)}, Insights export of {stamp(pathlib.Path(G.CFG['insights']).stat().st_mtime)} (as they stood "
          "when this ran) [AH]. The 1207 list used the "
          "scan of 2026-12-07 13:04, so every margin moved with the market too, not only the hotfixed ones.",
          "- The hotfixed recipes whose 1207 source was \"Forever-new (source: web)\" read **source not established**: reputation and writ "
          "marks were not looked up (the Delegator, 2026-12-09).",
          "- Rules, arithmetic and tags as in 1207 (margin = usual sale x 0.95 minus materials at the cheapest of the auction house now, a "
          "vendor the add-on saw, or bolts from cloth) [model]. Insights' daily counts run high: plan on about a tenth.", "",
          "## Recipes whose margin changed sign against 1207", "",
          "| Recipe | Profession | 1207 margin | Now | Hotfixed | Sold a day | Listed |", "|---|---|---|---|---|---|---|"]
    for p, r, om in sorted(flips, key=lambda x: -(x[1]["margin"] or 0)):
        md.append(f"| {r['name']} | {p} | {g(om)} | **{g(r['margin'])}** | {'yes' if r['hotfixed'] else 'no (prices)'} | "
                  f"{r.get('sold_day') if r.get('sold_day') is not None else '-'} | {r.get('listed', '-')} |")
    if not flips:
        md.append("| none | | | | | | |")
    md += ["", f"{len(small)} more crossed zero by under 0.5g either way (price noise; in the JSON)."]
    md += ["", "## The top of the list now: gold a craft", "",
           "Every recipe with a positive margin, best first (top 30). Sold a day beside each, so a thin market shows.", "",
           "| Recipe | Profession | Yellow | Materials | Sells (after the cut) | Margin | Sold a day | Listed | Known | Hotfixed |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for p, r in top[:30]:
        md.append(f"| {r['name']} | {p} | {r.get('yellow') or '-'} | {money(r['mats'])} | {money(r.get('net'))} | **{g(r['margin'])}** | "
                  f"{r.get('sold_day') if r.get('sold_day') is not None else '-'} | {r.get('listed', '-')} | "
                  f"{'yes' if r['known'] else 'no'} | {'yes' if r['hotfixed'] else ''} |")
    md += ["", "## The hotfixed recipes on the list: materials before and after", "",
           "Materials at today's prices both ways would need the 1207 script on today's scan; this column compares with the 1207 file "
           "(its prices). Margins are blank where the product has no sale history or a material has no price.", "",
           "| Recipe | Profession | Materials 1207 | Now | Margin 1207 | Now | Sold a day | Known | Source |", "|---|---|---|---|---|---|---|---|---|"]
    for p, r, o in sorted(moved, key=lambda x: (x[0], x[1]["name"])):
        src = "; ".join(sorted({s["kind"] for s in r["source"]}))
        md.append(f"| {r['name']} | {p} | {money((o or {}).get('mats'))} | {money(r['mats'])} | {g((o or {}).get('margin'))} | "
                  f"{g(r.get('margin'))} | {r.get('sold_day') if r.get('sold_day') is not None else '-'} | {'yes' if r['known'] else 'no'} | {src} |")
    md += ["", "Script: `deep-runs/arcea_gold_recipes_1209.py` (the 1207 script's rules, reagents from `characters/professions.hotfix_reagents`). "
           "Full table: `arcea-gold-recipes-1209.json`.", ""]
    (HERE / "arcea-gold-recipes-1209.md").write_text("\n".join(md), encoding="utf-8")
    print(f"hotfixed {len(CHANGED)}, flips {len(flips)}, positive {len(top)}; ah {G.P.t}")


if __name__ == "__main__":
    main()
