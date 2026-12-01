"""The MythicSim and Zockify swaps raced (2026-12-01; the audit session's plan, step 4). READ-ONLY: no set file, record block or page is
written; the only output is m1125/outside-race-1201.json (resumable per list).

Input: m1125/outside-compare-1201.json "race" (every in-pool pick of theirs on a damage page that no record has raced, and every raced one
whose best recorded gap was within 0.2%). Per our list (page, list key): the list's set file as it stands (the ML record's block), each
swap's variants rebuilt on it (outside_swaps_1127.variants: a ring or trinket in either slot of the pair, a two-hander clearing the off
hand) and re-guarded by the list's own rules (slot_pass_versions_1201.own_bad); in the page setting (forced_slot_1201.PageBench:
page_setting.page_config, the pick's talents, the hunter's list bag), every row on the same fights: a 3,000-fight screen on seed 1, each
variant within 0.3% of the shown set or ahead raced at 12,000 fights on seeds 1 and 2. A LEAD: ahead by 0.2% (the lists' close-call line)
on both seeds; listed for the audit session, never adopted here. An item without a source record (item-sources.json) is raced and marked
"held: no source record" (the 11-28 rule: such a winner is held until read).
    python -u _reference/data/deep-runs/outside_race_1201.py [--only "class|Spec"] [--dry-run]"""
import argparse
import collections
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import slot_pass_versions_1201 as V  # noqa: E402
import forced_slot_1201 as F  # noqa: E402  (PageBench; the pick-table reader on make_lists.page_picks)
import outside_swaps_1127 as OS  # noqa: E402

M, GT, R = V.M, V.GT, F.R
OUT = HERE / "m1125" / "outside-race-1201.json"
SCREEN_ITERS, SCREEN_LINE, CONFIRM, LEAD = 3000, -0.003, 12000, 0.002


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", default=[])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    cmp_ = json.load(open(HERE / "m1125" / "outside-compare-1201.json", encoding="utf-8"))
    srcs = json.load(open(DATA / "raidsim" / "item-sources.json", encoding="utf-8"))["items"]
    rec = json.load(open(DATA / "raidsim" / "outside-lists.json", encoding="utf-8"))
    by_name = {f"{x['site']} {x['page']} {x.get('variant') or ''}".strip(): x["set"] for x in rec["lists"] if x["site"] in ("mythicsim", "zockify")}
    c = V.SP.Ctx()
    db, zones, repo = c.db, c.zones, c.repo
    specs = {f"{s['cls']}|{s['spec']}": s for s in M.specs([], [])}
    done = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
    groups = collections.defaultdict(list)
    for r in cmp_["race"]:
        groups[(r["page"], r["list_key"])].append(r)
    total = 0
    for (page, lk), rows in sorted(groups.items()):
        if a.only and page not in a.only:
            continue
        rk = f"{page}|{lk}"
        if rk in done and done[rk].get("done"):
            print(f"== {rk}: done", flush=True)
            continue
        s = specs[page]
        cls = s["cls"]
        rr = json.load(open(s["record"], encoding="utf-8"))
        g0 = rr["gear"][lk]
        p = ROOT / g0["gear"]
        shown = GT.norm17(json.load(open(p, encoding="utf-8"))["items"])
        w = g0.get("weights") or (rr["gear"].get("prebis") or {}).get("weights") or {}
        cand, meta, excl = {}, {}, []
        for r in rows:
            sw = {"item": r["item"], "slot": 10 if r["slot"] in (10, 11) else 12 if r["slot"] in (12, 13) else r["slot"], "lists": r["from"]}
            vs = OS.variants(shown, sw, by_name, db, zones, cls, w, "prebis")
            if not vs:
                excl.append({"item": r["item"], "name": r["name"], "why": "already in the set, or a one-hander with no off hand from its list"})
            for lab, v in vs:
                bad = V.own_bad(c, v, cls, lk)
                if bad:
                    excl.append({"item": r["item"], "name": r["name"], "variant": lab, "why": "; ".join(bad)[:200]})
                    continue
                cand[lab] = v
                meta[lab] = {"name": r["name"], "from": r["from"], "why": r["why"], **({"evidence": r["evidence"]} if r.get("evidence") else {}),
                             **({"held": "no source record"} if str(r["item"]) not in srcs else {})}
        total += len(cand)
        print(f"== {rk}: {len(rows)} swaps, {len(cand)} variants, {len(excl)} excluded", flush=True)
        if a.dry_run or not cand:
            if not a.dry_run:
                done[rk] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "variants": 0, "excluded": excl, "done": True}
                OUT.write_text(json.dumps(done, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            continue
        entry_name = s["entry"]
        bench = F.PageBench(repo, cls, entry_name, R.SPECS[cls][entry_name], s["spec"], lk, M.talents_of(s, repo))
        tag = f"outside-1201-{cls}-{GT.SM.slug(s['spec'])}-{lk}"
        sc = bench.run(shown, cand, SCREEN_ITERS, 1, tag + "-screen")
        screen = {x: round(sc[x] / sc["shown"] - 1, 5) for x in cand}
        races, leads = [], []
        for x in sorted((y for y in cand if screen[y] >= SCREEN_LINE), key=lambda y: -screen[y]):
            r = {sd: bench.run(shown, {x: cand[x]}, CONFIRM, sd, f"{tag}-{sd}") for sd in (1, 2)}
            gain = [round(r[sd][x] / r[sd]["shown"] - 1, 5) for sd in (1, 2)]
            row = {"swap": x, **meta[x], "dps": {str(sd): {"shown": round(r[sd]["shown"], 2), x: round(r[sd][x], 2)} for sd in (1, 2)},
                   "gain": gain, "lead": all(g_ >= LEAD for g_ in gain)}
            races.append(row)
            print(f"   {x} ({meta[x]['name']}; {', '.join(meta[x]['from'])[:80]}): {r[1][x]:.2f} / {r[2][x]:.2f} against "
                  f"{r[1]['shown']:.2f} / {r[2]['shown']:.2f} ({gain[0]:+.2%} / {gain[1]:+.2%})" + ("  LEAD" if row["lead"] else "")
                  + (f"  [held: {meta[x]['held']}]" if meta[x].get("held") else ""), flush=True)
            if row["lead"]:
                leads.append(x)
        done[rk] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "set": g0["gear"], "variants": len(cand),
                    "screen": {x: {"gap": screen[x], **meta[x]} for x in cand}, "shown_screen": round(sc["shown"], 2), "races": races,
                    "leads": leads, "excluded": excl, "done": True}
        OUT.write_text(json.dumps(done, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"=== {datetime.datetime.now():%Y-%m-%d_%H:%M} all done ({total} variants this run)", flush=True)


if __name__ == "__main__":
    main()
