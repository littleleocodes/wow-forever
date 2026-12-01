"""The carry of the boss rule (the user's word of 2026-12-01 through the audit session; its GO of ~14:xx): raidsim/gear_lists.py (a
maker_fp file) gained boss_kind (a boss-class creature outside any instance is raid-class: True BiS while live, else no list; the war
bosses no source). The whole-database diff (deep-runs/m1125/elig-pre-boss-1201.json against elig-post-boss-1201.json,
deep-runs/m1125/elig-boss-diff-1201.json; the check m1125/elig-boss-rule-1201.json) may move exactly the 12 eligibility items and the 23
kind items the audit session accepted (--allow); anything else stops the carry. Then stamp8's carry: every list block and every tank and healer file under the fingerprint before the turn takes the current one,
with the make_lists step state; anything under another fingerprint is refused and listed. Evidence: deep-runs/m1125/stamp14-<fingerprint>.json.
--stamp writes."""
import argparse
import collections
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
RS = HERE.parent / "raidsim"
ROOT = HERE.parents[2]
sys.path[:0] = [str(RS)]
import maker_fp as MF  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--stamp", action="store_true")
ap.add_argument("--allow", default="", help="comma-separated item ids the audit session ruled may move besides ALLOWED")
a = ap.parse_args()
ALLOWED = set()
ALLOWED |= {int(x) for x in a.allow.split(",") if x.strip()}
NEW = MF.fingerprint()
diff = json.load(open(HERE / "m1125" / "elig-boss-diff-1201.json", encoding="utf-8"))
# (the night of 2026-11-30) a live-source record may move an item's source kinds without moving its eligibility: the ids changed in either
# part of the diff must be exactly the allowed ones
MOVED = {int(m[0]) for m in diff["eligibility_moves"]} | {int(m[0]) for m in diff["kinds_moves"]}
if MOVED != ALLOWED:
    sys.exit(f"STOP: the moves are not exactly the allowed ids: moved and not allowed {sorted(MOVED - ALLOWED)}, allowed and not moved "
             f"{sorted(ALLOWED - MOVED)}: nothing is carried")


def dump_like(path, obj):
    """The file's own format: indent 1, its own escaping (ensure_ascii as the file was written) and line ends."""
    raw = open(path, "rb").read()
    t = raw.decode("utf-8")
    crlf = "\r\n" in t
    for ea in (False, True):
        if json.dumps(json.loads(t), indent=1, ensure_ascii=ea) + "\n" == t.replace("\r\n", "\n"):
            break
    out = json.dumps(obj, indent=1, ensure_ascii=ea) + "\n"
    path.write_text(out, encoding="utf-8", newline="\r\n" if crlf else "\n")


# the fingerprint before the pause: the one every block carried
fps = collections.Counter()
for f in sorted((RS / "ml").glob("*.json")):
    rec = json.load(open(f, encoding="utf-8"))
    for g in (rec.get("gear") or {}).values():
        if isinstance(g, dict) and g.get("rules") and g.get("gear"):
            fps[g.get("maker_fp")] += 1
OLD = fps.most_common(1)[0][0]
carried, refused = [], []
for f in sorted((RS / "ml").glob("*.json")):
    rec = json.load(open(f, encoding="utf-8"))
    if not rec.get("class"):
        continue
    changed = False
    for k, g in (rec.get("gear") or {}).items():
        if not isinstance(g, dict) or not g.get("rules") or not g.get("gear"):
            continue
        label = f"{f.stem} {k}"
        if g.get("maker_fp") == NEW:
            continue
        if g.get("maker_fp") != OLD:
            refused.append({"block": label, "why": f"maker_fp {g.get('maker_fp')}"})
            continue
        carried.append(label)
        if a.stamp:
            g["maker_fp"] = NEW
            changed = True
    if changed:
        dump_like(f, rec)
files = set()
for r in (RS / "tank-gear.json", HERE.parent / "heallab" / "heal-gear.json"):
    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("gear"), str) and x["gear"].endswith(".gear.json"):
                files.add(x["gear"])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(json.load(open(r, encoding="utf-8")))
for rel in sorted(files):
    p = ROOT / rel
    if not p.exists():
        continue
    d = json.load(open(p, encoding="utf-8"))
    if not d.get("rules"):
        continue
    if d.get("maker_fp") == NEW:
        continue
    if d.get("maker_fp") != OLD:
        refused.append({"block": p.name, "why": f"maker_fp {d.get('maker_fp')}"})
        continue
    carried.append(p.name)
    if a.stamp:
        d["maker_fp"] = NEW
        dump_like(p, d)
st_path = HERE / "make-lists-state.json"
st = json.load(open(st_path, encoding="utf-8"))
moved = [k for k, v in st.items() if isinstance(v, dict) and v.get("fp") == OLD]
if a.stamp:
    for k in moved:
        st[k]["fp"] = NEW
    dump_like(st_path, st)
out = {"from": OLD, "to": NEW, "note": __doc__, "eligibility": {"old": "deep-runs/m1125/elig-pre-boss-1201.json",
       "new": "deep-runs/m1125/elig-post-boss-1201.json", "moves": sorted(MOVED), "kind_or_list_changes": len(diff["kinds_moves"])},
       "carried": carried, "refused": refused, "state_moved": moved, "fingerprints_seen": dict(fps)}
if a.stamp:
    (HERE / "m1125" / f"stamp14-{NEW}.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(f"from {OLD} to {NEW}: {'carried' if a.stamp else 'would carry'} {len(carried)} blocks; refused {len(refused)}; "
      f"step state moved {len(moved)}; fingerprints seen {dict(fps)}")
for r in refused[:20]:
    print("  REFUSED", r)
