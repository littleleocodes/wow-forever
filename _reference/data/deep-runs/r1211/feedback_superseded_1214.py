"""E-lite part B, stop 3 item 4 (the Delegator's yes, 2026-12-14): a feedback entry an earlier make left in an ML record after stage A made
the list again (its chosen_source now "the previous set") is moved to lists.feedback_superseded with a dated note. Records only; no set
changes. The entries: warrior-arms.json side_feedback.dungeon (the set is item for item the pushed one) and paladin-retribution.json
down_feedback.prebis (the set changed in stage A, as its report says: +0.64% / +0.57%). Refuses to move an entry whose block's
chosen_source still starts with the feedback (then the entry is current). --write writes; without it prints.
    python _reference/data/deep-runs/r1211/feedback_superseded_1214.py [--write]"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ML = HERE.parents[1] / "raidsim" / "ml"
MOVES = [("warrior-arms.json", "side_feedback", "dungeon", "the side feedback"),
         ("paladin-retribution.json", "down_feedback", "prebis", "the list above's set")]
write = "--write" in sys.argv
for f, kind, tier, prefix in MOVES:
    p = ML / f
    rec = json.load(open(p, encoding="utf-8"))
    lists = rec.setdefault("lists", {})
    fb = (lists.get(kind) or {}).get(tier)
    src = str(((rec.get("gear") or {}).get(tier) or {}).get("chosen_source") or "")
    if fb is None:
        print(f"{f} {kind}.{tier}: no entry (already moved?)")
        continue
    if src.startswith(prefix):
        raise SystemExit(f"STOP {f} {kind}.{tier}: the block's chosen_source still names the feedback ({src[:60]}); the entry is current")
    lists.setdefault("feedback_superseded", {})[f"{kind}.{tier}"] = {
        **fb, "kind": kind, "moved": "2026-12-14",
        "why": ("left by the make before stage A: stage A made this list again and keep-on-tie chose " + repr(src[:60])
                + "; moved here so the record's feedback names only the current set (the Delegator's yes, E-lite stop 3)")}
    del lists[kind][tier]
    if not lists[kind]:
        del lists[kind]
    print(f"{f} {kind}.{tier}: moved to lists.feedback_superseded (chosen_source {src[:50]!r})")
    if write:
        p.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
