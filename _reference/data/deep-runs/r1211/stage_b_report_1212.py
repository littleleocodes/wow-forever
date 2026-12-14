"""Stage B's report (2026-12-12, stage-b-design-1212.md section 5, for the Delegator): the frozen raid sources; per True BiS main of the page
specs the pushed counterpart and the new main (keep-on-tie: kept, replaced, refused, the same set; with both seeds), the items in and out,
the confirm step's rows (slots, same-enchant groups, the joint check), the gains against the pushed set repaired (remake-gains-1212b.json);
the versions (carried or made in full); the healers' True BiS (the healer lab's capacity races); the tanks' (tank-report-1212b.json); the
named check of the pushed True BiS sets with a Horde-only item (bis-horde-1212.json). B moves no page pick and no consumables line: the
raid pages rank in True Pre-BiS, and the consumables were measured there. -> deep-runs/r1211/stage-b-report-1212.json and .md"""
import argparse
import collections
import json
import subprocess
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent
D = H.parents[1]
ROOT = D.parents[1]
ML = D / "raidsim" / "ml"
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT  # noqa: E402
import maker_fp as MF  # noqa: E402

GT.R.set_game("forever")
db, _z = GT.load_db(GT.R.repo_path(argparse.Namespace(repo=None)))
pct = lambda x: f"{x:+.2%}" if isinstance(x, (int, float)) else "-"  # noqa: E731


def ids_of(path):
    return collections.Counter(x.get("id") for x in GT.norm17(json.load(open(path, encoding="utf-8"))["items"]) if x.get("id"))


def item_diff(cur, pf):
    """Items in and out by id (2026-12-14: Arms read "refused" with nothing in or out; the pushed Greaves of Glory 273947, a crafted
    pattern, had become 280900, Tracker Stillwind's token turn-in of the same name). A name both in and out carries its ids."""
    a, b = ids_of(cur), ids_of(pf)
    nm = lambda i: (db.get(i) or {}).get("name") or str(i)  # noqa: E731
    i_in, i_out = sorted((a - b).elements()), sorted((b - a).elements())
    both = {nm(i) for i in i_in} & {nm(i) for i in i_out}
    lab = lambda i: f"{nm(i)} ({i})" if nm(i) in both else nm(i)  # noqa: E731
    return {"in": sorted(lab(i) for i in i_in), "out": sorted(lab(i) for i in i_out)}


ENCH = {}
try:
    for e in json.load(open(GT.R.repo_path(argparse.Namespace(repo=None)) / "assets" / "database" / "db.json", encoding="utf-8")).get("enchants", []):
        ENCH.setdefault(e.get("effectId"), e.get("name"))
except OSError:
    pass


def enchant_diff(cur, pf):
    a = GT.norm17(json.load(open(cur, encoding="utf-8"))["items"])
    b = GT.norm17(json.load(open(pf, encoding="utf-8"))["items"])
    out = []
    for s, (x, y) in enumerate(zip(a, b)):
        ex, ey = (x or {}).get("enchant"), (y or {}).get("enchant")
        if ex != ey:
            out.append(f"slot {s}: {ENCH.get(ey, ey) or 'none'} -> {ENCH.get(ex, ex) or 'none'}")
    return out


src = json.load(open(D / "raidsim" / "raid-sources.json", encoding="utf-8"))
srcn = collections.Counter((v["raid"], "seen" if v["seen"] else "not seen") for v in src["items"].values())
gains = {(r["class"], r["spec"]): r for r in json.load(open(H / "remake-gains-1212b.json", encoding="utf-8"))}
mains, versions, bad = [], [], []
for fp in sorted(ML.glob("*.json")):
    rec = json.load(open(fp, encoding="utf-8"))
    if not rec.get("class"):
        continue
    gear = rec.get("gear") or {}
    g = gear.get("bis")
    if not isinstance(g, dict) or not g.get("gear"):
        continue
    if g.get("maker_fp") != MF.fingerprint():
        bad.append(f"{rec['class']} {rec['spec']} True BiS: not made by today's code ({g.get('maker_fp')})")
    kt = g.get("keep_on_tie") or {}
    cur = ROOT / g["gear"]
    pf = H / "before" / "tiers" / (kt.get("pushed") or "")
    diff = None
    if kt.get("pushed") and pf.exists() and cur.exists():
        diff = item_diff(cur, pf)
        diff["enchants"] = enchant_diff(cur, pf)
    cf = (g.get("enchants") or {}).get("confirm") or {}
    gr = gains.get((rec["class"], rec["spec"])) or {}
    mains.append({"class": rec["class"], "spec": rec["spec"], "result": kt.get("result") or "no keep-on-tie row", "pushed": kt.get("pushed"),
                  "gains": kt.get("gains"), "mean": kt.get("mean"), "refused": kt.get("refused"), "items": diff,
                  "confirm": {"slots": len(cf.get("slots") or {}), "groups": cf.get("groups"), "joint": cf.get("joint")},
                  "vs_repaired_pushed": {"gain": gr.get("gain"), "kind": gr.get("kind"), "repaired_slots": gr.get("repaired_slots")}})
    for k in ("bis-nopvp", "bis-rank"):
        v = gear.get(k)
        if isinstance(v, dict) and v.get("gear"):
            versions.append({"class": rec["class"], "spec": rec["spec"], "list": k, "how": "carried" if v.get("carried") else "made in full",
                             "maker_fp": v.get("maker_fp")})
            if v.get("maker_fp") != MF.fingerprint():
                bad.append(f"{rec['class']} {rec['spec']} {k}: not made or carried by today's code ({v.get('maker_fp')})")
heal = json.load(open(D / "heallab" / "heal-gear.json", encoding="utf-8"))
healers = []
for key, v in (heal.get("specs") or {}).items():
    b = (v.get("sets") or {}).get("bis") or {}
    healers.append({"spec": key, "date": v.get("date"), "names": [n for n in b.get("names") or [] if n], "refresh_race": b.get("refresh_race"),
                    "ladder": b.get("ladder"), "maker_fp": b.get("maker_fp")})
    if b.get("maker_fp") != MF.fingerprint():
        bad.append(f"{key} True BiS: not made by today's code ({b.get('maker_fp')})")
tanks = json.load(open(H / "tank-report-1212b.json", encoding="utf-8"))
horde = json.load(open(H / "bis-horde-1212.json", encoding="utf-8"))
counts = collections.Counter(m["result"] for m in mains)
out = {"code": MF.fingerprint(), "raid_sources": {"fingerprint": MF.raid_fingerprint(), "counts": {f"{a} {b}": n for (a, b), n in srcn.items()}},
       "counts": dict(counts), "mains": mains, "versions": versions, "healers": healers, "tanks": tanks, "horde": horde.get("end"), "failed": bad}
(H / "stage-b-report-1212.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
md = [f"# Stage B: True BiS (2026-12-12; code {MF.fingerprint()}, raid sources {MF.raid_fingerprint()})", "",
      "Raid sources (frozen for the lane): " + "; ".join(f"{a} {b} {n}" for (a, b), n in sorted(srcn.items())), "",
      "Counts: " + "; ".join(f"{k} {n}" for k, n in counts.most_common()), "",
      "## The damage specs' mains", "", "| Class | Spec | Result | Seeds 1 / 2 | Items in | Items out | Enchants changed | Confirm slots | Groups | Joint |",
      "|---|---|---|---|---|---|---|---|---|---|"]
for m in mains:
    g2 = m["gains"] or [None, None]
    it = m["items"] or {}
    grp = m["confirm"]["groups"]
    md.append(f"| {m['class']} | {m['spec']} | {m['result']} | {pct(g2[0])} / {pct(g2[1])} | {', '.join(it.get('in') or []) or '-'} | "
              f"{', '.join(it.get('out') or []) or '-'} | {'; '.join(it.get('enchants') or []) or '-'} | {m['confirm']['slots']} | {len(grp) if isinstance(grp, (list, dict)) else '-'} | "
              f"{'yes' if m['confirm']['joint'] else '-'} |")
same = [(m, n) for m in mains for n in sorted({x.rsplit(" (", 1)[0] for x in (m["items"] or {}).get("in") or [] if x.endswith(")")})]
if same:
    md += ["", "Same name, another item (an item compared by id; names alone had shown nothing in or out):", ""]
    for m, n in same:
        src_ = lambda s: next((f"{i} ({v.get('boss')}, {'seen' if v.get('seen') else 'not seen'})" for i, v in src["items"].items()  # noqa: E731
                               if v.get("name") == n and str(i) in s), s)
        ins = [x for x in m["items"]["in"] if x.startswith(n + " (")]
        outs = [x for x in m["items"]["out"] if x.startswith(n + " (")]
        md.append(f"- {m['class']} {m['spec']}: {n}: the pushed " + ", ".join(src_(x) for x in outs) + " -> " + ", ".join(src_(x) for x in ins)
                  + (f"; refused: {'; '.join(m['refused'])}" if m.get("refused") else ""))
md += ["", "## Versions", "", "; ".join(f"{v['class']} {v['spec']} {v['list']}: {v['how']}" for v in versions), "",
       "## Healers", ""]
for h in healers:
    lad = h["ladder"] or {}
    md.append(f"- {h['spec']}: " + "; ".join(h["names"]) + (f" (the True Pre-BiS set races it: ratio {lad.get('ratio'):.4f})" if lad.get("ratio") else ""))
md += ["", "## Tanks", "", "See tank-report-1212b.md. Failed checks: " + ("; ".join(tanks.get("failed") or []) or "none"), "",
       "## The pushed True BiS sets with a Horde-only item", ""]
for r in (horde.get("end") or {}).get("rows") or []:
    md.append(f"- {r['file']}: {'; '.join(r['horde_pushed'])} -> now {', '.join(r['horde_now']) or 'none'}; "
              f"{r.get('keep_on_tie') or ('carried' if r.get('carried') else 'made in full' if r.get('made') else r.get('note'))}")
# (2026-12-12, the Delegator's read of B's start) the three Barrow Deeps trash drops the zone page now decides, and what the pushed pages
# show for the weapon variants (B makes no True BiS for them)
src_items = json.load(open(D / "raidsim" / "raid-sources.json", encoding="utf-8"))["items"]
md += ["", "## Sources: the zone page decides a trash drop's raid", "",
       "Three Barrow Deeps trash drops whose item pages now also list Hyjal droppers would have been labelled Hyjal Summit; the Barrow "
       "Deeps zone page decides (raid_sources_1212.py):", ""]
for i in ("278992", "279511", "279512"):
    x = src_items.get(i) or {}
    md.append(f"- {x.get('name', i)} ({i}): {x.get('raid')}, {x.get('boss')}, {x.get('count')}")
md += ["", "## The weapon variants (no True BiS made in B)", ""]
for page in ("rogue/raid/combat.md", "warrior/raid/fury.md", "warrior/raid/arms.md"):
    t = subprocess.run(["git", "-C", str(D.parents[1]), "show", f"origin/main:{page}"], capture_output=True, text=True, encoding="utf-8").stdout
    var = [x.lstrip("> -").strip() for x in t.splitlines() if " in its own " in x and " lists" in x]
    heads = [x[5:].strip() for x in t.splitlines() if x.startswith("#### ")]
    md.append(f"- {page} (pushed): list tables {', '.join(heads) or 'none'} (the main spec's only); variant notes: "
              + ("; ".join(var) if var else "none"))
md += ["", "No page pick moves (the raid pages rank in True Pre-BiS) and no consumables line (measured in True Pre-BiS).", "",
       "Failed checks: " + ("; ".join(bad) if bad else "none")]
(H / "stage-b-report-1212.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
print("\n".join(md), flush=True)
sys.exit(1 if bad else 0)
