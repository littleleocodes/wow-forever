"""The consumables queue (2026-12-11 night, the Delegator: every damage page's remove-one before the render, one job at a time, each class's
candidates from cons-extra-races-1211.md). For each damage page pick (page-picks-1211.json) in its True Pre-BiS main set as pushed:
writes r1211/cons-cand/<class>-<slug>.json and runs cons_measure_1211.py on it. A candidate that needs a weapon the page's set does not hold
(a stone or poison through the catalogue's weaponSubclassMask, a mage scroll: staves only) is not raced in the page's set; the mage scrolls
are raced with the official Fire preset's staff (Elemental Mage Staff, Spellblasting) in the page's set, for the fold line. Skips a page
whose record exists unless --redo. Log r1211/cons-queue-1211.log.
    python -u _reference/data/deep-runs/r1211/cons_queue_1211.py [--only "mage|Arcane" ...] [--redo]"""
import argparse
import datetime
import json
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
import spec_modes as SM  # noqa: E402
import page_setting as PS  # noqa: E402

DB = json.load(open(os.path.expanduser("~/.wow-forever-tools/wowsims-forever/assets/database/db.json"), encoding="utf-8"))
ITEMS = {x["id"]: x for x in DB["items"]}
CONS = {c["id"]: c for c in DB["consumables"]}
STAFF = "ui/specs/mage/dps/gear_sets/preraidFire.gear.json:14,15"
LOG = HERE / "cons-queue-1211.log"
SUB = {(1, False): 0, (1, True): 1, (4, False): 4, (4, True): 5, (9, False): 7, (9, True): 8, (8, True): 10, (8, False): 10,
       (6, True): 6, (6, False): 6, (3, False): 13, (2, False): 15}


def say(t):
    line = f"{datetime.datetime.now():%Y-%m-%d %H:%M} {t}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def fits(cid, item):
    """Whether consumable cid can go on the weapon item {"id": ...} (the catalogue's weaponSubclassMask on the item's WoW subclass;
    an inventory-type mask or none: any weapon)."""
    m = (CONS.get(cid) or {}).get("weaponSubclassMask")
    it = ITEMS.get((item or {}).get("id"))
    if not m or not it:
        return bool(it) or not m
    sub = SUB.get((it.get("weaponType"), it.get("handType") == 4))
    return sub is not None and bool(m >> sub & 1)


def origin(rel):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"origin/main:{rel}"], capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


def candidates(cls, spec, cons, items):
    mh, oh = items[14] if len(items) > 14 else {}, items[15] if len(items) > 15 else {}
    c, unfit = [], []
    caster = cons.get("flaskId") in (13512,) or cls in ("mage", "warlock", "priest")
    if cons.get("conjuredId") == 12662:
        c.append({"label": "Dark Rune for the Demonic Rune", "set": {"conjuredId": 20520}})
    if cls == "mage":
        c.append({"label": "Mana Ruby for the Demonic Rune", "set": {"conjuredId": 8008}})
        staff = fits(277500, mh)
        for sid, nm in ((277500, "Greater Flame"), (277501, "Greater Frost"), (277502, "Precision")):
            if staff:
                c.append({"label": f"Scroll of Imbue {nm} beside the oil", "set": {"mhWeaponImbueId": sid}})
            else:
                c.append({"label": f"staff + Scroll of Imbue {nm} + the oil", "items_from": STAFF, "set": {"mhWeaponImbueId": sid}})
        if not staff:
            c.append({"label": "staff + the oil, no scroll", "items_from": STAFF})
            unfit.append({"item": 277500, "why": "staves only"})
    if caster and 18284 not in (cons.get("extraIds") or []) and 21151 not in (cons.get("extraIds") or []):
        c.append({"label": "Kreeg's Stout Beatdown added", "add": {"extraIds": [18284]}})
    if cls == "druid" and spec == "Feral Combat":
        c.append({"label": "Kreeg's Stout Beatdown added", "add": {"extraIds": [18284]}})
    stones = {12404: "Dense Sharpening Stone", 12643: "Dense Weightstone"}
    for f, w in (("mhImbueId", mh), ("ohImbueId", oh)):
        cur = cons.get(f)
        if cur in stones or (cur == 3824 and f == "mhImbueId"):
            for sid, nm in stones.items():
                if sid == cur:
                    continue
                if fits(sid, w):
                    c.append({"label": f"{nm} for {CONS[cur]['name']} ({'main' if f == 'mhImbueId' else 'off'} hand)", "set": {f: sid}})
                else:
                    unfit.append({"item": sid, "field": f, "why": f"does not fit {ITEMS.get(w.get('id'), {}).get('name')}"})
    if cls == "shaman" and spec == "Enhancement":
        c.append({"label": "Elixir of the Sages added", "add": {"elixirIds": [13447]}})
    if (cls, spec) in (("paladin", "Retribution"), ("warrior", "Arms")):
        c.append({"label": "Gordok Green Grog added", "add": {"extraIds": [18269]}})
    for f in ("mhImbueId", "ohImbueId", "mhWeaponImbueId", "ohWeaponImbueId"):   # the page's own imbues against the weapon
        if cons.get(f) and not fits(cons[f], mh if f.startswith("mh") else oh):
            unfit.append({"item": cons[f], "field": f, "why": "the page's own item does not fit its weapon", "own": True})
    return c, unfit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--redo", action="store_true")
    a = ap.parse_args()
    picks = json.loads((HERE / "page-picks-1211.json").read_text(encoding="utf-8"))
    specs = json.loads(origin("_reference/data/raidsim/specs.json"))
    (HERE / "cons-cand").mkdir(exist_ok=True)
    order = ["mage", "warlock", "priest", "druid", "shaman", "paladin", "hunter", "rogue", "warrior"]
    for cls in order:
        for row in picks[cls]:
            spec, ename = row[0], (row[2] if isinstance(row[2], str) else row[2][0])
            key = f"{cls}|{spec}"
            if a.only and key not in a.only:
                continue
            slug = SM.slug(spec)
            rec = HERE / f"cons-measure-{cls}-{slug}-1211.json"
            if rec.exists() and not a.redo:
                say(f"{key}: record exists, skipped")
                continue
            entry = specs[cls][ename]
            set_rel = PS.set_file(cls, spec).resolve().relative_to(ROOT.resolve()).as_posix()
            items = json.loads(origin(set_rel))["items"]
            cands, unfit = candidates(cls, spec, entry.get("consumables") or {}, items)
            cf = HERE / "cons-cand" / f"{cls}-{slug}.json"
            cf.write_text(json.dumps(cands, indent=1) + "\n", encoding="utf-8")
            (HERE / "cons-cand" / f"{cls}-{slug}-unfit.json").write_text(json.dumps(unfit, indent=1) + "\n", encoding="utf-8")
            say(f"{key} ({ename}): {len(cands)} candidates; unfit {unfit}")
            p = subprocess.run([sys.executable, "-u", str(HERE / "cons_measure_1211.py"), cls, spec, "--cand", str(cf)], capture_output=True,
                               text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
            if p.returncode:
                say(f"{key}: FAILED {p.stderr[-800:]}")
                continue
            for ln in p.stdout.splitlines():
                say(f"{key}: {ln}")
    say("queue done")


if __name__ == "__main__":
    main()
