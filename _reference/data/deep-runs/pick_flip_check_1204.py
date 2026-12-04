"""The narrow re-pin's flip list (2026-12-04; the Delegator's GO: any pick change goes to the user at STOP B, never adopted): every pick of
the pick table rebuilt on the new pin (m1125/pick-table-1201.json) against the table before the re-pin (m1125/pick-table-1201.before-repin
.json, copied by step3_tail_1204.sh before the rebuild), with each spec's number before and after. Read-only; exit 0 always (the lane goes
on: nothing is pushed before STOP D), the flips are printed and written to m1125/pick-flips-1204.json for the read list."""
import json
import pathlib

M = pathlib.Path(__file__).resolve().parent / "m1125"
a = json.load(open(M / "pick-table-1201.before-repin.json", encoding="utf-8"))["table"]
b = json.load(open(M / "pick-table-1201.json", encoding="utf-8"))["table"]
rows, flips = [], []
for k in sorted(set(a) | set(b)):
    pa, pb = (a.get(k) or {}).get("pick") or {}, (b.get(k) or {}).get("pick") or {}
    na, nb = pa.get("number"), pb.get("number")
    r = {"spec": k, "before": {"build": pa.get("build"), "entry": pa.get("entry"), "number": na},
         "after": {"build": pb.get("build"), "entry": pb.get("entry"), "number": nb},
         "change": round(nb / na - 1, 5) if na and nb else None,
         "flip": (pa.get("build"), pa.get("entry")) != (pb.get("build"), pb.get("entry"))}
    rows.append(r)
    if r["flip"]:
        flips.append(r)
(M / "pick-flips-1204.json").write_text(json.dumps({"rows": rows, "flips": flips}, indent=1) + "\n", encoding="utf-8", newline="\n")
print(f"{len(b)} picks, {len(flips)} flips")
for r in rows:
    c = f"{r['change']:+.2%}" if r["change"] is not None else "-"
    print(("FLIP " if r["flip"] else "     ") + f"{r['spec']}: {r['before']['build']} {r['before']['number']} -> "
          f"{r['after']['build']} {r['after']['number']} ({c})")
