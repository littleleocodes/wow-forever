"""The audit of every list block written today since 12:00 by the forced passes, (a), (b) and the restore (2026-12-01, the audit session's
item 3): each block's set checked with gear_tiers.list_guard under its OWN switches (no-PvP, side, rank) and wear_check, and every item by
the pool's eligibility for its own list kind (elig-post-boss-1201.json's "eligible" holds the list keys an item may enter). One line per
block; the healers' five neck sets by list_guard on True Pre-BiS. Also the restored six: their content hash re-read from the written files
against the pre-(b) hashes. Read-only; writes deep-runs/m1125/audit-written-1201.json; exit 1 when any block fails."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA), str(HERE)]
import forced_slot_1201 as F  # noqa: E402
import page_setting as PS  # noqa: E402

M, GT = F.M, F.GT
c = F.SP.Ctx()
elig = json.load(open(HERE / "m1125" / "elig-post-boss-1201.json", encoding="utf-8"))["rows"]
specs = {f"{s['cls']}|{s['spec']}": s for s in M.specs([], [])}
blocks = []
for k in json.load(open(HERE / "m1125" / "forced-slot-1201.json", encoding="utf-8")):
    cls, spec, lk, _ = k.split("|")
    blocks.append((f"{cls}|{spec}", lk, "forced"))
for f, how in (("slot-pass-versions-1201.json", "versions pass"), ("slot-pass-main7-1201.json", "main-7 pass")):
    d = json.load(open(HERE / "m1125" / f, encoding="utf-8"))
    for k, v in d.items():
        if "|" in k and isinstance(v, dict) and v.get("adopted"):
            p = k.split("|")
            blocks.append((f"{p[0]}|{p[1]}", p[2], how))
for k in ("mage|Fire", "priest|Shadow", "rogue|Assassination", "rogue|Combat", "shaman|Enhancement", "warlock|Destruction"):
    blocks.append((k, "bis-nopvp", "restored"))
seen, lines, fails = set(), [], []
for sk, lk, how in blocks:
    if (sk, lk) in seen:
        continue
    seen.add((sk, lk))
    s = specs[sk]
    rec = json.load(open(s["record"], encoding="utf-8"))
    g = rec["gear"][lk]
    items = GT.norm17(json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"])
    tier, rest = lk.split("-")[0], lk.split("-")[1:]
    side = next((r.capitalize() for r in rest if r in ("alliance", "horde")), None)
    bad = GT.list_guard(items, tier, c.db, c.zones, c.repo, nopvp="nopvp" in rest, side=side, cls=s["cls"], rank="rank" in rest)
    bad += GT.wear_check(s["cls"], items, c.db)
    for i, x in enumerate(items):
        if x.get("id") and lk not in ((elig.get(str(x["id"])) or {}).get("eligible") or []):
            bad.append(f"slot {i} {(c.db.get(x['id']) or {}).get('name')}: not eligible for {lk}")
    line = f"{sk} {lk} ({how}): " + ("ok" if not bad else "FAIL " + "; ".join(bad[:4]))
    lines.append(line)
    if bad:
        fails.append(line)
# the healers' five neck sets
hg = json.load(open(DATA / "heallab" / "heal-gear.json", encoding="utf-8"))["specs"]
for sk in ("priest|Holy", "priest|Discipline", "paladin|Holy", "druid|Restoration", "shaman|Restoration"):
    st = hg[sk]["sets"]["prebis"]
    items = GT.norm17(json.load(open(ROOT / st["gear"], encoding="utf-8"))["items"])
    bad = GT.list_guard(items, "prebis", c.db, c.zones, c.repo, cls=hg[sk]["class"]) + GT.wear_check(hg[sk]["class"], items, c.db)
    for i, x in enumerate(items):
        if x.get("id") and "prebis" not in ((elig.get(str(x["id"])) or {}).get("eligible") or []):
            bad.append(f"slot {i} {(c.db.get(x['id']) or {}).get('name')}: not eligible for prebis")
    line = f"{sk} prebis (healer forced): " + ("ok" if not bad else "FAIL " + "; ".join(bad[:4]))
    lines.append(line)
    if bad:
        fails.append(line)
# the restored six: hashes re-read from the written files
alt = json.load(open(HERE / "m1125" / "alt-race-1201.json", encoding="utf-8"))
for k in ("priest|Shadow", "rogue|Combat", "warlock|Destruction"):
    ref = next(v["set_sha"] for kk, v in alt.items() if kk.startswith(f"{k}|bis-nopvp|"))
    rec = json.load(open(specs[k]["record"], encoding="utf-8"))
    got = PS.content_sha(ROOT / rec["gear"]["bis-nopvp"]["gear"], None)
    line = f"{k} bis-nopvp restored hash {got} {'=' if got == ref else '!='} {ref}"
    lines.append(line)
    if got != ref:
        fails.append(line)
(HERE / "m1125" / "audit-written-1201.json").write_text(json.dumps({"lines": lines, "fails": fails}, indent=1) + "\n", encoding="utf-8")
print("\n".join(lines))
print(f"{len(lines)} lines, {len(fails)} failures")
sys.exit(1 if fails else 0)
