"""The normal one-slot pass on named VERSION blocks (2026-12-01; the audit session's question on Prot/Ret's and the Shockadin's no-PvP rings,
item (a) of the answer): slot_pass_1127.one_list itself (all slots, its candidate rules with the hit-under-cap extras, pre-screen, screen,
12,000 fights on both seeds, the 0.2% bar, the third seed on a split, the control), run on a version's own set file with candidates from
the version's OWN pool (forced_slot_1201.OwnPool: its no-PvP, side and rank switches), in the list-maker setting (slot_pass_1127.Bench) as
the 11-27 pass. Adoptions written through the adopter path (the set file, its feedback line, the record block by make_lists.redescribe;
no make-state marks); record deep-runs/m1125/slot-pass-versions-1201.json.
Usage: slot_pass_versions_1201.py "class|Spec|list key" ...   (default: the two no-PvP blocks of the question)"""
import argparse
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "raidsim"), str(HERE.parent), str(HERE)]
import slot_pass_1127 as SP  # noqa: E402
import forced_slot_1201 as F  # noqa: E402

M, GT, R = SP.M, SP.GT, SP.R
ROOT = HERE.parents[2]
SP.OUT = HERE / "m1125" / "slot-pass-versions-1201.json"
DEFAULT = ["paladin|Hybrid Protection/Retribution|prebis-nopvp", "paladin|Hybrid Holy/Retribution|prebis-nopvp"]
_variants = SP.variants
ONLY_SLOTS = {}   # {block: [slots]} under --swapped: the pass's variants limited to the slots the block swapped from its main set


def _atomic_update_record(s, fn):
    """make_lists.update_record, written through a temporary file and a rename: the chain beside this pass reads the same ML record files
    (their main blocks), and a torn read must be impossible, not merely loud (2026-12-01, the audit session's order question)."""
    import os
    rec = json.load(open(s["record"], encoding="utf-8"))
    fn(rec)
    tmp = pathlib.Path(str(s["record"]) + ".tmp")
    tmp.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    os.replace(tmp, s["record"])


M.update_record = _atomic_update_record


_ELIG = {}


def own_bad(c, items, cls, lk):
    """The block's own rules on a set: list_guard with its switches, wear_check, and every item eligible for this list key by the pool
    (deep-runs/m1125/elig-post-boss-1201.json, the snapshot of the current rules)."""
    if not _ELIG:
        _ELIG.update(json.load(open(HERE / "m1125" / "elig-post-boss-1201.json", encoding="utf-8"))["rows"])
    tier, rest = lk.split("-")[0], lk.split("-")[1:]
    side = next((r.capitalize() for r in rest if r in ("alliance", "horde")), None)
    items = GT.norm17(items)
    bad = GT.list_guard(items, tier, c.db, c.zones, c.repo, nopvp="nopvp" in rest, side=side, cls=cls, rank="rank" in rest)
    bad += GT.wear_check(cls, items, c.db)
    for i, x in enumerate(items):
        if x.get("id") and lk not in ((_ELIG.get(str(x["id"])) or {}).get("eligible") or []):
            bad.append(f"slot {i} {(c.db.get(x['id']) or {}).get('name')}: not eligible for {lk}")
    return bad


def own_guarded(c, res, cls, lk):
    """slot_pass_1127.variants' (variants, excluded) with every variant failing the block's own rules moved to the excluded count."""
    cand, excl = res
    out = {}
    for x, (v, meta) in cand.items():
        bad = own_bad(c, v, cls, lk)
        if bad:
            excl[f"own rules: {bad[0][:70]}"] += 1
            continue
        out[x] = (v, meta)
    return out, excl


def _block_files(blocks):
    """{block: (set file, ML record file)}."""
    specs = {f"{s['cls']}|{s['spec']}": s for s in M.specs([], [])}
    out = {}
    for bk in blocks:
        cls, spec, lk = bk.split("|")
        s = specs[f"{cls}|{spec}"]
        rec = json.load(open(s["record"], encoding="utf-8"))
        out[bk] = (ROOT / rec["gear"][lk]["gear"], pathlib.Path(s["record"]))
    return out


def snapshot(blocks):
    """(2026-12-01, the audit session's standing step 5) before the pass may write: every set file and ML record it may touch copied to a
    dated folder (deep-runs/m1125/snap-<time>/); snapshot_diff prints what changed against it at the end."""
    import shutil
    d = HERE / "m1125" / f"snap-{datetime.datetime.now():%Y%m%d-%H%M%S}"
    d.mkdir(parents=True, exist_ok=True)
    files = {}
    for bk, (setf, recf) in _block_files(blocks).items():
        for f in (setf, recf):
            if f.exists() and str(f) not in files:
                dst = d / f.name
                shutil.copy2(f, dst)
                files[str(f)] = dst
    print(f"snapshot: {len(files)} files in {d.relative_to(ROOT).as_posix()}", flush=True)
    return files


def snapshot_diff(files):
    changed = []
    for src, dst in files.items():
        if pathlib.Path(src).read_bytes() != pathlib.Path(dst).read_bytes():
            changed.append(pathlib.Path(src).name)
    print(f"snapshot diff: {len(changed)} of {len(files)} files changed: {changed}", flush=True)


def diff_slots(blocks):
    """{block: [slots]} of named version blocks: the slots that differ from the block's main set."""
    out = {}
    for bk, (setf, _) in _block_files(blocks).items():
        cls, spec, lk = bk.split("|")
        rec = json.load(open(_block_files([bk])[bk][1], encoding="utf-8"))
        main = rec["gear"].get(lk.split("-")[0]) or {}
        a = json.load(open(setf, encoding="utf-8"))["items"][:17]
        b = json.load(open(ROOT / main["gear"], encoding="utf-8"))["items"][:17]
        out[bk] = [i for i in range(17) if ((a[i] if i < len(a) else None) or {}).get("id") != ((b[i] if i < len(b) else None) or {}).get("id")]
    return out


def swapped_blocks():
    """{block: [slots]} of every version block made "slot by slot" (gear_lists.alternatives / pvp_alternatives by the main set's weights)
    whose set differs from its main set: the slots that differ (2026-12-01, item (b): 46 blocks, 98 slots)."""
    out = {}
    for s in M.specs([], []):
        rec = json.load(open(s["record"], encoding="utf-8"))
        gear = rec.get("gear") or {}
        for lk, g in sorted(gear.items()):
            if "-" not in lk or not (isinstance(g, dict) and g.get("rules") and g.get("gear")):
                continue
            src = str(g.get("chosen_source") or g.get("chosen") or "")
            main = gear.get(lk.split("-")[0]) or {}
            if "slot by slot" not in src or not main.get("gear"):
                continue
            a = json.load(open(ROOT / g["gear"], encoding="utf-8"))["items"][:17]
            b = json.load(open(ROOT / main["gear"], encoding="utf-8"))["items"][:17]
            diff = [i for i in range(17) if ((a[i] if i < len(a) else None) or {}).get("id") != ((b[i] if i < len(b) else None) or {}).get("id")]
            if diff:
                out[f"{s['cls']}|{s['spec']}|{lk}"] = diff
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("blocks", nargs="*")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--swapped", action="store_true", help="item (b): every slot-by-slot version block, its swapped slots only")
    a = ap.parse_args()
    if a.swapped and a.blocks:   # named blocks: their slots that differ from the main set, whatever their making text says
        ONLY_SLOTS.update({b: s_ for b, s_ in diff_slots(a.blocks).items() if s_})
        a.blocks = list(ONLY_SLOTS)
    elif a.swapped:
        ONLY_SLOTS.update(swapped_blocks())
        a.blocks = list(ONLY_SLOTS)
    if a.swapped:
        print(f"{len(ONLY_SLOTS)} blocks, {sum(len(v) for v in ONLY_SLOTS.values())} slots", flush=True)
    snap = snapshot(a.blocks or DEFAULT)
    c = SP.Ctx()
    out = json.load(open(SP.OUT, encoding="utf-8")) if SP.OUT.exists() else {}
    ctl = out.get("control") or {"left": SP.CONTROLS, "lists": []}
    specs = {f"{s['cls']}|{s['spec']}": s for s in M.specs([], [])}
    for bk in a.blocks or DEFAULT:
        cls, spec, lk = bk.split("|")
        rk = bk
        if rk in out and out[rk].get("done"):
            continue
        s = specs[f"{cls}|{spec}"]
        rec = json.load(open(s["record"], encoding="utf-8"))
        g0 = rec["gear"][lk]
        p = ROOT / g0["gear"]
        w = g0.get("weights") or (rec["gear"].get(lk.split("-")[0]) or {}).get("weights") or {}
        SP.Cands = lambda c_, cls_, tier_, w_, hit_, lk=lk: F.OwnPool(c_, cls_, lk, w_, hit_)
        # (2026-12-01, the fix after the six no-PvP blocks, the audit session's item 2) every variant re-guarded under the block's OWN rules
        # (list_guard with its no-PvP, side and rank switches, and the pool's eligibility of each item for this list key): slot_pass_1127's
        # variants() guards with the main list's rules and its candidates are not pool-filtered (Cands.items_for: shape and class only)
        sl_ = ONLY_SLOTS.get(bk)
        SP.variants = (lambda c_, cn_, cls_, tier_, shown_, w_, slots=None, sl=sl_, lk=lk, cls=cls:
                       own_guarded(c_, _variants(c_, cn_, cls_, tier_, shown_, w_, slots=sl if sl is not None else slots), cls, lk))
        entry = R.SPECS[cls][s["entry"]]
        bench = SP.Bench(c.repo, entry, M.talents_of(s, c.repo), lambda r: r.get("dps") or 0.0)

        def on_adopt(new, how, ad, s=s, lk=lk, p=p, cls=cls):
            # the result checked before anything is written: the adopted set under the block's own rules, else the pass stops here
            bad = own_bad(c, new, cls, lk)
            if bad:
                raise SystemExit(f"STOP: {s['cls']}|{s['spec']}|{lk}: the adopted set fails its own rules, nothing written: {bad[:4]}")
            d = json.load(open(p, encoding="utf-8"))
            d["items"], d["feedback"] = new, how
            p.write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
            rr = json.load(open(s["record"], encoding="utf-8"))
            old = rr["gear"][lk]
            ne = M.redescribe(s, old, new, lk, c.db, c.zones, c.repo, how, {"fights": SP.CONFIRM, "gains": ad["gains"]})
            for k_ in ("maker_fp", "rules", "forced"):
                if old.get(k_) is not None:
                    ne[k_] = old[k_]
            ne["slot_pass"] = (old.get("slot_pass") if isinstance(old.get("slot_pass"), list) else []) + [dict(ad, date=datetime.date.today().isoformat())]
            M.update_record(s, lambda q, ne=ne, lk=lk: q["gear"].__setitem__(lk, ne))
        # no whole-set candidate on a version block: one_list offers "the True Pre-BiS set" to a True BiS list through GT.set_path(...,
        # "prebis"), the MAIN set (PvP and one-faction items and all); here that path reads as absent, so the candidate never forms
        real_set_path = GT.set_path
        GT.set_path = lambda cls_, spec_, tier_, real=real_set_path: (pathlib.Path("__no_whole_set_candidate_on_a_version_block__")
                                                                      if tier_ == "prebis" else real(cls_, spec_, tier_))
        try:
            SP.one_list(c, out, a, rk, cls, lk.split("-")[0], p, w, g0, bench, SP.RACE_LINE, SP.BAR, False, ctl, on_adopt)
        finally:
            GT.set_path = real_set_path
    snapshot_diff(snap)
    print(f"=== {datetime.datetime.now():%Y-%m-%d_%H:%M} all done", flush=True)


if __name__ == "__main__":
    main()
