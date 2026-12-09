"""Upstream parity report at the December re-pin, stage C (2026-12-08, pin 9d41fb062; the Delegator's design, read-only). Reads the parity records the
lane wrote in its own worktree (upstream_race.py: mage and druid; siml_upstream_race.py: the hunter and the paladin; warlock_upstream_race.py
--shards 32; tank_upstream_race.py: the three tanks) and writes deep-runs/parity-1208.md and .json. Nothing in the main tree is written.

What parity compares: for each raid entry, our raid rotation and the official simulator's own rotations of that tree, each crossed with
our builds and the simulator's preset builds (and, where upstream ships them, its option sets), in a full raid in the entry's gear, on the
same fights, 10,000 fights on seeds 1 and 2. An arm is rotation|build (or rotation|options|build). A break: an arm with any upstream part
more than 0.5% above our best all-ours arm on both seeds (tanks: tank value against the record's reference).

    python _reference/data/deep-runs/parity_report_1208.py <worktree raidsim dir>"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
LINE = 0.005


def ours(arm):
    return all(p == "ours" for p in arm.split("|")[:-1])


def val(x):
    return x if isinstance(x, (int, float)) else None


def entry_rows(name, e, tank=False):
    rows = e.get("rows") if tank else e.get("dps")
    if not rows:
        return None
    if tank:
        ref = e.get("reference")
        def tv(arm, s):
            d, r = rows[arm][s], rows[ref][s]
            # the record's own value when it has one per arm
            v = (e.get("value") or {}).get(arm)
            if isinstance(v, dict) and val(v.get(s)) is not None:
                return v[s]
            return None
        seeds = sorted(next(iter(rows.values())))
        nums = {a: [tv(a, s) for s in seeds] for a in rows}
        if any(x is None for v in nums.values() for x in v):
            return {"name": name, "error": "no per-seed tank value in the record", "our_best": e.get("our_best"), "best": e.get("best"),
                    "gain": e.get("gain")}
    else:
        seeds = sorted(next(iter(rows.values())))
        nums = {a: [rows[a][s] for s in seeds] for a in rows}
    mine = {a: v for a, v in nums.items() if ours(a)}
    if not mine:
        return {"name": name, "error": "no all-ours arm"}
    ob = max(mine, key=lambda a: sum(mine[a]))
    up = {a: v for a, v in nums.items() if not ours(a)}
    breaks = []
    for a, v in up.items():
        gaps = [x / y - 1 for x, y in zip(v, mine[ob])]
        if all(g > LINE for g in gaps):
            breaks.append({"arm": a, "seeds": v, "gaps": gaps})
    bu = max(up, key=lambda a: sum(up[a])) if up else None
    return {"name": name, "our_best": ob, "our_seeds": mine[ob], "best_upstream": bu, "upstream_seeds": up.get(bu),
            "gaps": [x / y - 1 for x, y in zip(up[bu], mine[ob])] if bu else None, "breaks": sorted(breaks, key=lambda b: -min(b["gaps"])),
            "record_gain": e.get("gain"), "record_best": e.get("best"), "commit": e.get("commit") or (e.get("sim") or {}).get("commit")}


def main():
    d = pathlib.Path(sys.argv[1])
    out = []
    up = json.load(open(d / "upstream-race.json", encoding="utf-8"))
    for cls, es in sorted(up.items()):
        for en, e in sorted(es.items()):
            out.append({"source": "upstream_race", "class": cls, **entry_rows(en, e)})
    si = json.load(open(d / "siml-upstream-race.json", encoding="utf-8"))
    for en, e in sorted(si.items()):
        if en.startswith("_") or not isinstance(e, dict):
            continue
        out.append({"source": "siml_upstream_race", "class": e.get("class"), **entry_rows(en, e)})
    wf = d / "warlock-upstream-race-shards.json"
    for en, e in sorted(json.load(open(wf, encoding="utf-8")).items()):
        out.append({"source": "warlock_upstream_race --shards 32", "class": "warlock", **entry_rows(en, e)})
    tk = json.load(open(d / "tank-upstream-race.json", encoding="utf-8"))
    for cls, e in sorted(tk.items()):
        r = entry_rows(e.get("entry") or cls, e, tank=True)
        out.append({"source": "tank_upstream_race", "class": cls, **r})
    table = json.load(open(HERE / "m1125" / "pick-table-1201.json", encoding="utf-8"))["table"]
    picks = {}
    for k, v in table.items():
        p = v.get("pick") or {}
        if p.get("entry"):
            picks.setdefault((k.split("|")[0], p["entry"]), []).append(f"{k.split('|', 1)[1]}: {p.get('build')}")
    for r in out:
        r["page_picks"] = picks.get((r.get("class"), r["name"]), [])
        if not r.get("error") and not r.get("best_upstream"):
            r["no_upstream"] = ("no upstream arm: the simulator ships no rotation or build file of this entry's tree (its warlock build "
                                "files are filed Affliction, Demonology or Destruction, none Hybrid Affliction/Destruction), so only our "
                                "rotation and our builds raced; this pick has never had an upstream arm")
    js = {"line": LINE, "fights": 10000, "seeds": [1, 2], "rows": out, "siml_note": si.get("_open")}
    (HERE / "parity-1208.json").write_text(json.dumps(js, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    nb = sum(len(r.get("breaks") or []) for r in out)
    md = ["# Upstream parity at the December re-pin (2026-12-08, pin 9d41fb062)", "",
          "What it compares: for each raid entry, our raid rotation against the official simulator's own rotations of that tree, each",
          "crossed with our builds and the simulator's preset builds (and its option sets where it ships them), full raid, the entry's gear,",
          "the same fights, 10,000 fights on seeds 1 and 2, on the pin 9d41fb062. An arm is rotation|build or rotation|options|build. A",
          "break is an arm with any upstream part more than 0.5% above our best all-ours arm on both seeds (tanks: tank value). Read-only:",
          "the races ran in a separate worktree; nothing in the main tree was written.", "",
          f"Result: {len(out)} entries, {nb} breaks"
          + (f"; all {nb} are in entries that hold no page pick (research entries), so none is a fault in a pushed page."
             if nb and not any(r.get("breaks") and r.get("page_picks") for r in out) else "."), "",
          "Not raced here, level with upstream by construction: Destruction (destro-raid) and Affliction (affliction-wrack-raid) run",
          "the simulator's own build files (rotation, talents, options), and Balance (balance-dps) runs the simulator's Moonkin preset",
          "under the simulator's own rotation (apls/druid/upstream/balance-default.apl.json); the preset gate shows the pick and the preset",
          "at the same numbers on both seeds (872.8 / 873.5). No parity config: the priest, rogue, shaman and warrior damage entries",
          "(the parity tools hold no config for them; upstream ships no rotation for the priest and the shaman), as after the 2026-11-24 push.", "",
          "A break matters for the pushed pages only in an entry that holds a page's pick (the last column); the other entries are",
          "research entries (alternatives, older families).", "",
          "| Class | Entry | Our best arm | Seeds | Best upstream arm | Seeds | Gaps | Page picks here |", "|---|---|---|---|---|---|---|---|"]
    f2 = lambda xs: " / ".join(f"{x:.4f}" if x < 10 else f"{x:.1f}" for x in xs) if xs else ""
    for r in out:
        if r.get("error"):
            md.append(f"| {r['class']} | {r['name']} | {r['error']} | | | | | {'; '.join(r['page_picks']) or '-'} |")
            continue
        md.append(f"| {r['class']} | {r['name']} | {r['our_best']} | {f2(r['our_seeds'])} | {r['best_upstream'] or r.get('no_upstream', '-')} | "
                  f"{f2(r['upstream_seeds'])} | {' / '.join(f'{g:+.2%}' for g in r['gaps']) if r['gaps'] else ''} | {'; '.join(r['page_picks']) or '-'} |")
    md += ["", "## Breaks", ""]
    for r in out:
        for b in r.get("breaks") or []:
            md.append(f"- {r['class']} {r['name']}: {b['arm']} {f2(b['seeds'])} against {r['our_best']} {f2(r['our_seeds'])} "
                      f"({' / '.join(f'{g:+.2%}' for g in b['gaps'])})"
                      + (f"; page picks here: {'; '.join(r['page_picks'])}" if r["page_picks"] else "; no page pick in this entry"))
    if md[-1] == "":
        md.append("none")
    if si.get("_open"):
        md += ["", "Known, from the siml record: " + str(si["_open"])]
    (HERE / "parity-1208.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
