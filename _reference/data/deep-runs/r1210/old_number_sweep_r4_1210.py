"""R4 (2026-12-10) step 2's sweep, made from the run's own records (the method of old_number_sweep_1210.py, for the numbers R4 moves):
the leveling numbers (seconds per kill, level-weighted 20-60, and by level) of every hunter, warlock and paladin build whose number moved
between HEAD and the working tree (render_modes.leveling_numbers on both sides is not callable at HEAD, so the sources are read: the open
records' race rows, own-rotation.json, the guides' measured records), and the PvP win shares of every build of duellab/community-eval.json
whose share moved. Each old form (seconds with two decimals and one; win shares with one decimal and a percent sign) is searched in the
pages and the hand-kept texts; a form some current record also prints is marked "also current" and read by hand. Read-only.
    python _reference/data/deep-runs/r1210/old_number_sweep_r4_1210.py"""
import glob
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path("F:/wow-forever")
D = ROOT / "_reference/data"


def head(rel):
    r = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def cur(rel):
    p = ROOT / rel
    return json.load(open(p, encoding="utf-8")) if p.exists() else None


old, new = {}, set()   # old form -> [what]; every form a current record prints
# leveling: open records (race rows, all levels and the weighted number)
for rel in sorted({str(pathlib.Path(f).relative_to(ROOT)).replace("\\", "/") for c in ("hunter", "warlock", "paladin")
                   for f in glob.glob(str(D / f"fightlab/open/{c}.json")) + glob.glob(str(D / f"fightlab/open/pure/{c}-*.json"))}):
    a, b = head(rel), cur(rel)
    if not a or not b:
        continue
    for rot, rb in (b.get("rotations") or {}).items():
        ra = (a.get("rotations") or {}).get(rot) or {}
        for bid, row in (rb.get("race") or {}).items():
            rowa = (ra.get("race") or {}).get(bid) or {}
            for k in ("weighted",):
                if isinstance(row, dict) and row.get(k) is not None:
                    new.add(f"{row[k]:.2f}")
                    if rowa.get(k) is not None and round(rowa[k], 2) != round(row[k], 2):
                        old.setdefault(f"{rowa[k]:.2f}", []).append(f"{rel.split('/')[-1]} {rot} {bid} weighted {rowa[k]:.2f} -> {row[k]:.2f}")
# own-rotation rows
a, b = head("_reference/data/fightlab/own-rotation.json"), cur("_reference/data/fightlab/own-rotation.json")
for c in ("hunter", "warlock"):
    for bid, r in ((b or {}).get(c) or {}).items():
        new.add(f"{r['weighted']:.2f}")
        ra = ((a or {}).get(c) or {}).get(bid)
        if ra and round(ra["weighted"], 2) != round(r["weighted"], 2):
            old.setdefault(f"{ra['weighted']:.2f}", []).append(f"own-rotation {c} {bid} {ra['weighted']:.2f} -> {r['weighted']:.2f}")
# PvP win shares
a, b = head("_reference/data/duellab/community-eval.json"), cur("_reference/data/duellab/community-eval.json")
for lk, r in (b["builds"]).items():
    new.add(f"{r['win'] * 100:.1f}%")
    ra = a["builds"].get(lk)
    if ra and round(ra["win"], 3) != round(r["win"], 3):
        old.setdefault(f"{ra['win'] * 100:.1f}%", []).append(f"pvp {r['class']} {r.get('source')} {r.get('split')} {ra['win']:.1%} -> {r['win']:.1%}")

def scope(kind):
    if kind == "pvp":   # the PvP pages, the index, the class pages, the community texts
        fs = [p for c in ("druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior")
              for p in list((ROOT / c / "pvp").glob("*.md")) + [ROOT / c / "README.md", ROOT / c / "research/pvp/README.md"]]
        return fs + [ROOT / "README.md", D / "pvp-community.json"]
    fs = [p for c in ("hunter", "warlock", "paladin") for p in list((ROOT / c / "leveling").glob("*.md"))
          + list((ROOT / c / "research/leveling").glob("*.md")) + [ROOT / c / "README.md"]]
    fs += [D / "guides" / f"{c}.json" for c in ("hunter", "warlock", "paladin")] + [D / "level-guides" / f"{c}.json" for c in ("hunter", "warlock", "paladin")]
    return fs + [ROOT / "README.md", D / "raidsim/page-texts.json"]


hits = 0
for form, what in sorted(old.items()):
    kind = "pvp" if form.endswith("%") else "lev"
    pat = re.compile(r"(?<![\d.])" + re.escape(form) + (r"(?![\d])" if kind == "lev" else ""))
    for p in scope(kind):
        if not p.exists():
            continue
        for i, ln in enumerate(open(p, encoding="utf-8", errors="replace"), 1):
            if pat.search(ln):
                hits += 1
                also = " [also current]" if form in new else ""
                print(f"{p.relative_to(ROOT).as_posix()}:{i}: {form}{also} ({'; '.join(what[:2])}): {ln.strip()[:200]}")
print(f"== {len(old)} old forms, {hits} hits")
