"""The Legacy trees as derived facts (2026-11-29, the audit session's approval of the planner fix after the user's "you suggested the flights
one but I don't think I can reach that one without multiple legacy points already"): from the client's trait tables on wago.tools (the
CSVs stay in ~/.wow-forever-tools/wago/, never the repository) -> legacy_trees.json: per tree (TraitTree 1187, 1188, 1189: the three trees
TraitTreeXTraitCurrency ties to currency 4225), every named node in the window's order (rows top to bottom, then left to right) with its
ranks, the nodes it needs at full rank (TraitEdge into it) and the points spent it needs (TraitCond type 0 through its node group:
SpentAmountRequired of currency 4225), and the build each table came from. Hidden nodes (TraitNode flag 2, no name) are left out.

    python _reference/data/characters/legacy_trees_build.py"""
import collections
import csv
import json
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
W = pathlib.Path(os.path.expanduser("~/.wow-forever-tools/wago"))
TREES = ("1188", "1187", "1189")   # the order the planner lists them: Thrill's tree first
CURRENCY = "4225"


def table(name):
    fs = sorted(f for f in os.listdir(W) if f.startswith(name + "-1.60") and f.endswith(".csv"))
    if not fs:
        raise SystemExit(f"legacy_trees_build: no {name} table in {W}")
    f = fs[-1]
    rows = list(csv.DictReader(open(W / f, encoding="utf-8")))
    if rows and "errors" in rows[0]:
        f = fs[-2]
        rows = list(csv.DictReader(open(W / f, encoding="utf-8")))
    return rows, f[len(name) + 1:-4]


def main():
    builds = {}
    T = {}
    for n in ("TraitNode", "TraitNodeEntry", "TraitDefinition", "TraitNodeXTraitNodeEntry", "TraitEdge", "TraitCond",
              "TraitNodeGroupXTraitCond", "TraitNodeGroupXTraitNode", "SpellName"):
        T[n], builds[n] = table(n)
    sname = {r["ID"]: r["Name_lang"] for r in T["SpellName"]}
    D = {r["ID"]: r for r in T["TraitDefinition"]}
    E = {r["ID"]: r for r in T["TraitNodeEntry"]}
    C = {r["ID"]: r for r in T["TraitCond"]}
    ent_of = collections.defaultdict(list)
    for r in T["TraitNodeXTraitNodeEntry"]:
        ent_of[r["TraitNodeID"]].append(r["TraitNodeEntryID"])
    grp_of = collections.defaultdict(list)
    for r in T["TraitNodeGroupXTraitNode"]:
        grp_of[r["TraitNodeID"]].append(r["TraitNodeGroupID"])
    conds = collections.defaultdict(list)
    for r in T["TraitNodeGroupXTraitCond"]:
        conds[r["TraitNodeGroupID"]].append(r["TraitCondID"])
    parents = collections.defaultdict(list)
    for r in T["TraitEdge"]:
        parents[r["RightTraitNodeID"]].append(r["LeftTraitNodeID"])

    def name_ranks(nid):
        es = [E[e] for e in ent_of.get(nid, []) if e in E]
        if not es:
            return None, 0
        d = D.get(es[0]["TraitDefinitionID"]) or {}
        nm = d.get("OverrideName_lang") or sname.get(d.get("SpellID")) or None
        return nm, sum(int(e["MaxRanks"]) for e in es)   # a tiered node (Type 1: Talented) is one entry a rank
    out = {"_readme": "Derived from the client's trait tables by legacy_trees_build.py (wago.tools, product wowf); the tables' builds in "
                      "`builds`. `needs`: nodes that must be at full rank first (TraitEdge); `spent`: points spent the node needs "
                      "(TraitCond SpentAmountRequired of currency 4225; whether the game counts the tree's points or all three trees' "
                      "is not in the tables: legacy.GATE_SCOPE).",
           "builds": builds, "currency": int(CURRENCY), "trees": []}
    for t in TREES:
        ns = sorted((r for r in T["TraitNode"] if r["TraitTreeID"] == t), key=lambda r: (int(r["PosY"]), int(r["PosX"])))
        nodes = []
        for r in ns:
            if int(r["Flags"]) & 2:
                continue   # hidden
            nm, rk = name_ranks(r["ID"])
            if not nm:
                continue
            spent = 0
            for g in grp_of.get(r["ID"], []):
                for cid in conds.get(g, []):
                    c = C.get(cid)
                    if c and c["CondType"] == "0" and c["TraitCurrencyID"] == CURRENCY:
                        spent = max(spent, int(c["SpentAmountRequired"]))
            needs = [name_ranks(p)[0] for p in parents.get(r["ID"], []) if name_ranks(p)[0]]
            nodes.append({"node": int(r["ID"]), "name": nm, "ranks": rk, "needs": needs, "spent": spent, "row": int(r["PosY"]), "col": int(r["PosX"])})
        out["trees"].append({"tree": int(t), "nodes": nodes})
    p = HERE / "legacy_trees.json"
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for tr in out["trees"]:
        print(f"tree {tr['tree']}: " + "; ".join(f"{n['name']} {n['ranks']}" + (f" (needs {', '.join(n['needs'])} full" if n["needs"] else "")
                                               + (f"{'; ' if n['needs'] else ' ('}{n['spent']} spent)" if n["spent"] else (")" if n["needs"] else ""))
                                               for n in tr["nodes"]))
    print(f"wrote {p}")


if __name__ == "__main__":
    main()
