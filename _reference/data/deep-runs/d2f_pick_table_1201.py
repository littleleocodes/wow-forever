"""(d2) f, the pick table (the audit session's ruling of 2026-12-01 ~04:2x): one table every tool downstream reads, computed from the page
records alone (each entry's <entry>-page.json, fresh), the stored signature verdicts and the play check.
Per damage spec (the ML records, the weapon variants left out) and per tank (the prot-tank and feral-bear-tank pages):
  pick = the best build of ours shown for that spec (player_page not false) that passes its stored signature verdict and its play check,
         with its entry, rotation file, set, consumables and number; the stability rule: the current pick (the ML record's best) stays
         unless another passing build is 0.5% ahead on both seeds;
  next = the next best passing build of ours;
  preset = the best simulator preset of that spec in any entry, with its number and gap;
  presets = every simulator preset row of that spec in any entry (including those page_setting raced in a sibling family's entry
         because the weapon-layout gate left them out of their own: gated_from), each with its seeds and gap against the pick (2026-12-03,
         search-improvements 3w);
  columns: the pick the page records named before (page_stat_weights --list), the ML record's best, the build the lists were made for
           (pick_tiers.build and the True Pre-BiS block's evaluated_on), the first build of the pick's entry in specs.json.
Healers: the healer lab's own records (heallab/deep/<class>-<spec>.json best), listed as they stand.
Every disagreement between the pick and any column is listed. Read-only: writes deep-runs/m1125/pick-table-1201.json and .md."""
import json
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
RS = HERE.parent / "raidsim"
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE.parent), str(RS)]
import paths  # noqa: E402
import render_modes as RM  # noqa: E402

CLASSES = ["druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior"]
BAR = 0.005


def listed_picks():
    """render's own ranking per spec (render_rank_1201.py, its own process): {"cls|spec": {"build", "entry", "rank": the spec's row}}."""
    out = {}
    for cls in CLASSES:
        r = subprocess.run([sys.executable, str(HERE / "render_rank_1201.py"), cls], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        js = [ln for ln in r.stdout.splitlines() if ln.startswith("{")]
        if r.returncode or not js:
            out[f"{cls}|*"] = {"error": (r.stderr or r.stdout).strip()[-300:]}
            continue
        for spec, row in json.loads(js[-1])[cls].items():
            top = row["top"]
            out[f"{cls}|{spec}"] = {"build": top, "entry": (row["nums"].get(top) or {}).get("entry") if top else None, "rank": row}
    return out


def why_render(rank, pick, rpick, mine):
    """Which rule in rank_builds made render name rpick over the table's pick."""
    if not rank:
        return "render could not rank this spec"
    f, n = rank["flags"], rank["nums"]
    fp, fr = f.get(pick) or {}, f.get(rpick) or {}
    if pick not in rank["in_grid"]:
        return "the pick is not in render's grid for this spec (spec_modes.grid / own-rotation filter)"
    if fp.get("missing_talents"):
        return f"render drops the pick for missing talents {fp['missing_talents']}"
    if fp.get("alternative"):
        return "render marks the pick an alternative (rule 5: a split no named hybrid takes)"
    if not (n.get(pick) or {}).get("group"):
        return "render has no full-raid number for the pick (a stale or left-out row: patch stamp, split mismatch, own-rotation entry)"
    if fp.get("sig_fail") and not fr.get("sig_fail"):
        return "render's live signature check fails the pick (the stored verdict passes it)"
    gp, gr = n[pick]["group"], (n.get(rpick) or {}).get("group")
    tp = next((r["number"] for r in mine if r["label"] == pick), None)
    if gr and gp and (n[pick].get("entry") != next((r["entry"] for r in mine if r["label"] == pick), None) or abs(gp - (tp or gp)) > 0.01):
        return f"render reads another row for the pick ({n[pick].get('entry')}: {gp}) than the page record ({tp})"
    if fp.get("derived") and gr and gp < gr * 1.005:
        return f"the derived bar: the pick is derived and under 0.5% ahead of {rpick} in render's numbers ({gp} against {gr})"
    if fr.get("preset") and gr and gp < gr * 1.005:
        return f"simulator build first: {rpick} is a credited preset within 0.5% ({gr} against {gp})"
    if gr and gr > gp:
        return f"render's numbers put {rpick} ahead ({gr} against {gp})"
    return "unexplained"


def main():
    specs_json = json.load(open(RS / "specs.json", encoding="utf-8"))
    play = json.load(open(RS / "play-check.json", encoding="utf-8"))
    named = listed_picks()
    table, issues = {}, []
    for cls in CLASSES:
        bj = {b["id"]: b for b in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}
        rows = []
        for f in sorted(paths.raidsim_dir(cls).glob("*-page.json")):
            ent = f.name[: -len("-page.json")]
            for r in json.load(open(f, encoding="utf-8")).get("results") or []:
                tank = "value" in r
                num = ((r.get("value") if tank else r.get("dps")) or {})
                rows.append(dict(r, entry=ent, number=num.get("page"), s1=num.get("seed1"), s2=num.get("seed2"), tank=tank))
        recs = {}
        for rf in sorted((RS / "ml").glob(f"{cls}-*.json")):
            rec = json.load(open(rf, encoding="utf-8"))
            if rec.get("class") == cls and rec.get("spec") and not rec.get("variant") and "variant" not in rf.stem.split("-")[-1]:
                recs[rec["spec"]] = rec
        # (a tank spec and a damage spec can share a tree's name: the druid's Feral Combat cat and bear) one row per (spec, role)
        specs = sorted({(s, False) for s in recs} | {(r["spec"], True) for r in rows if r.get("tank") and r.get("ours")})
        for spec, tank in specs:
            key = f"{cls}|{spec}" + (" (tank)" if tank else "")
            allr = [r for r in rows if r.get("spec") == spec and bool(r.get("tank")) == tank]
            mine = [r for r in allr if r.get("ours") and r["number"] is not None
                    and (bj.get(r["label"]) or {}).get("player_page") is not False]
            for r in mine:
                b = bj.get(r["label"])
                chk = RM.raid_sig_check(cls, spec, b, r["entry"]) if b else None
                r["signature"] = "no rule" if chk is None else ("PASS" if chk.get("ok") else "FAIL: " + str(chk.get("why")))
                pc = (((play.get(cls) or {}).get(r["entry"]) or {}).get("builds") or {}).get(r["label"])
                r["play"] = "not checked" if pc is None else ("pass" if not pc.get("fail") else "FAIL: " + "; ".join(pc["fail"])[:160])
                r["passes"] = not r["signature"].startswith("FAIL") and not r["play"].startswith("FAIL")
            ok = sorted([r for r in mine if r["passes"]], key=lambda r: -(r["number"] or 0))
            rec = (recs.get(spec) or {}) if not tank else {}
            cur = next((r for r in ok if r["label"] == rec.get("best")), None)
            best = ok[0] if ok else None
            pick = cur
            if best and (cur is None or (best is not cur and best["s1"] and cur["s1"] and best["s1"] / cur["s1"] - 1 >= BAR
                                          and best["s2"] / cur["s2"] - 1 >= BAR)):
                pick = best
            nxt = next((r for r in ok if pick and r is not pick), None)
            pres = sorted([r for r in allr if not r.get("ours") and r["number"]], key=lambda r: -r["number"])
            pr = pres[0] if pres else None
            pe = (specs_json.get(cls) or {}).get(pick["entry"]) if pick else None
            row = {"pick": None if not pick else {"build": pick["label"], "entry": pick["entry"], "number": pick["number"],
                                                   "seeds": [pick["s1"], pick["s2"]], "signature": pick["signature"], "play": pick["play"],
                                                   "rotation": (pe or {}).get("apl_opt_raid") or (pe or {}).get("apl"),
                                                   "set": (pick.get("gear") or {}).get("file"), "consumables": (pe or {}).get("consumables")},
                   "next": None if not nxt else {"build": nxt["label"], "entry": nxt["entry"], "number": nxt["number"]},
                   "preset": None if not pr else {"label": pr["label"], "entry": pr["entry"], "number": pr["number"],
                                                  "gap": round(pr["number"] / pick["number"] - 1, 5) if pick and pick["number"] else None},
                   "presets": [{"label": x["label"], "entry": x["entry"], "number": x["number"], "seeds": [x["s1"], x["s2"]],
                                "gated_from": x.get("gated_from"),
                                "gap": round(x["number"] / pick["number"] - 1, 5) if pick and pick["number"] else None,
                                "ahead_both_seeds": bool(pick and all(isinstance(v, (int, float)) and v for v in (pick["s1"], pick["s2"], x["s1"], x["s2"]))
                                                         and x["s1"] / pick["s1"] - 1 >= BAR and x["s2"] / pick["s2"] - 1 >= BAR)}
                               for x in pres],
                   "named_before": named.get(key) if not tank else (named.get(f"{cls}|{spec}") if (named.get(f"{cls}|{spec}") or {}).get("build") in {r["label"] for r in allr} else None),
                   "record_best": rec.get("best"),
                   "lists_for": {"pick_tiers": (rec.get("pick_tiers") or {}).get("build"),
                                 "evaluated_on": ((rec.get("gear") or {}).get("prebis") or {}).get("evaluated_on")},
                   "first_in_entry": ((pe or {}).get("builds") or [None])[0],
                   "candidates": [{"build": r["label"], "entry": r["entry"], "number": r["number"], "signature": r["signature"], "play": r["play"]}
                                  for r in sorted(mine, key=lambda r: -(r["number"] or 0))][:6]}
            table[key] = row
            p = (row["pick"] or {}).get("build")
            for col, val in (("named before", (row["named_before"] or {}).get("build")), ("record best", row["record_best"]),
                             ("lists made for", row["lists_for"]["pick_tiers"])):   # "first in entry" stays in the json only (ruling)
                if p and val and val != p:
                    v = next((r for r in mine if r["label"] == val), None) or max(
                        (r for r in allr if r["label"] == val and r["number"]), key=lambda r: r["number"], default=None)
                    gap = round(v["number"] / row["pick"]["number"] - 1, 5) if v and v["number"] else None
                    it = {"spec": key, "column": col, "pick": p, "other": val, "gap": gap,
                          "other_seeds": [v["s1"], v["s2"]] if v else None, "pick_seeds": row["pick"]["seeds"]}
                    if col == "named before":
                        it["why"] = why_render((row["named_before"] or {}).get("rank"), p, val, mine)
                        it["pick_ahead_both"] = bool(v and v["s1"] and v["s2"] and row["pick"]["seeds"][0] / v["s1"] - 1 >= BAR
                                                     and row["pick"]["seeds"][1] / v["s2"] - 1 >= BAR)
                        it["wrong_live"] = it["pick_ahead_both"] and row["pick"]["signature"] != "" and not row["pick"]["signature"].startswith("FAIL")
                    issues.append(it)
            ev = row["lists_for"]["evaluated_on"] or []
            if p and ev and not any(str(x).endswith(": " + p) for x in ev):
                eb = str(ev[0]).split(": ", 1)[-1]
                v = max((r for r in allr if r["label"] == eb and r["number"]), key=lambda r: r["number"], default=None)
                issues.append({"spec": key, "column": "True Pre-BiS evaluated on", "pick": p, "other": "; ".join(map(str, ev)),
                               "gap": round(v["number"] / row["pick"]["number"] - 1, 5) if v else None,
                               "other_seeds": [v["s1"], v["s2"]] if v else None, "pick_seeds": row["pick"]["seeds"]})
    heal = {}
    for f in sorted((HERE.parent / "heallab" / "deep").glob("*.json")):
        if "winner" in f.stem or f.stem.endswith(".prev"):
            continue
        d = json.load(open(f, encoding="utf-8"))
        cls_ = d.get("class") or f.stem.split("-")[0]
        rn = named.get(f"{cls_}|{d.get('spec')}") or {}
        heal[f.stem] = {"render_pick": rn.get("build"), "deep_written": (d.get("build") or {}).get("written"), "date": d.get("date"),
                        "capacity": {k: (v or {}).get("capacity") for k, v in (d.get("final") or {}).items()}}
    out = {"made": "2026-12-01", "note": __doc__, "table": table, "healers": heal, "disagreements": issues}
    out_dir = pathlib.Path(os.environ.get("WOW_FOREVER_PICK_TABLE_OUT") or (HERE / "m1125"))   # a test run writes elsewhere
    (out_dir / "pick-table-1201.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    md = ["# The pick table (2026-12-01, (d2) f)", "", "| spec | pick | entry | number | next | best preset (gap) | named before | record best | lists made for |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k, r in sorted(table.items()):
        p, n, pr = r["pick"] or {}, r["next"] or {}, r["preset"] or {}
        md.append(f"| {k} | {p.get('build')} | {p.get('entry')} | {p.get('number')} | {n.get('build')} {n.get('number') or ''} | "
                  f"{(pr.get('label') + ' ' + str(pr.get('number')) + ' (' + format((pr.get('gap') or 0) * 100, '+.2f') + '%)') if pr else 'none'} | {(r['named_before'] or {}).get('build')} | "
                  f"{r['record_best']} | {r['lists_for']['pick_tiers']} |")
    md += ["", "## Disagreements", ""] + [f"- {i['spec']}: {i['column']} is {i['other']} against the pick {i['pick']}"
                                          + (f" ({i['gap'] * 100:+.2f}% for it; seeds {i['other_seeds']} against {i['pick_seeds']})" if i["gap"] is not None else "")
                                          + (f"; why: {i['why']}" if i.get("why") else "")
                                          + ("; THE LIVE PAGE SHOWS THE WRONG BUILD" if i.get("wrong_live") else "") for i in issues]
    wl = [i for i in issues if i.get("wrong_live")]
    md += ["", "## Live pages showing the wrong build (render's pick, the table's pick 0.5% ahead on both seeds and passing)", ""] +           [f"- {i['spec']}: render shows {i['other']} ({(i['gap'] or 0) * 100:+.2f}% against the pick {i['pick']}); {i['why']}" for i in wl]
    md += ["", "## Every preset row against the pick (3w; 0.5% ahead on both seeds marked AHEAD)", ""]
    for k, r in sorted(table.items()):
        for x in r.get("presets") or []:
            md.append(f"- {k}: {x['label']} in {x['entry']}" + (f" (left out of {x['gated_from']} by the gate)" if x.get("gated_from") else "")
                      + f": {x['number']}" + (f" ({x['gap'] * 100:+.2f}%)" if x["gap"] is not None else "")
                      + ("; AHEAD" if x["ahead_both_seeds"] else ""))
    md += ["", "## Healers (the healer lab's records; render's pick by its capacity reports)", ""] + [
        f"- {k}: render shows {v['render_pick']}; the deep search wrote {v['deep_written']} ({v['date']}); capacities "
        + ", ".join(f"{a} {c}" for a, c in v["capacity"].items()) for k, v in sorted(heal.items())]
    (out_dir / "pick-table-1201.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"specs {len(table)}; disagreements {len(issues)}; healers {len(heal)}")
    for i in issues:
        print("  ", i)


if __name__ == "__main__":
    main()
