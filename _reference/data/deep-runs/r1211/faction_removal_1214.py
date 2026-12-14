"""E-lite part B: the Alliance-only lists (the user, 2026-12-11: "Alliance only, no friend uses Horde so it can be totally scraped";
gear_lists.ALLIANCE_ONLY): the 124 faction sets made before that rule (-alliance, -horde blocks of the ML records and their files under
raidsim/gear_sets/forever/tiers/) go. Stage A's report said "removed at stage E"; the Delegator moved it before part B's fatal lists-final
(2026-12-14). Each removed block is kept in r1211/faction-removed-1214.json (record, key, block). Refuses when the count is not 124, when
a file a block names is also named by a kept block, or when a heal/tank record holds side sets. --write removes; without it prints.
    python _reference/data/deep-runs/r1211/faction_removal_1214.py [--write]"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
D = HERE.parents[1]
ROOT = D.parents[1]
ML = D / "raidsim" / "ml"
TIERS = D / "raidsim" / "gear_sets" / "forever" / "tiers"
EXPECTED = 124
write = "--write" in sys.argv
removed, kept_files, changed = [], set(), {}
for f in sorted(ML.glob("*.json")):
    rec = json.load(open(f, encoding="utf-8"))
    g = rec.get("gear") or {}
    for k, b in list(g.items()):
        if not isinstance(b, dict):
            continue
        if k.endswith(("-alliance", "-horde")):
            removed.append({"record": f.name, "key": k, "block": b})
            del g[k]
            changed[f] = rec
        elif b.get("gear"):
            kept_files.add(b["gear"])
files = sorted({x["block"]["gear"] for x in removed if x["block"].get("gear")})
on_disk = sorted(p.relative_to(ROOT).as_posix() for p in TIERS.glob("*.gear.json") if p.stem.endswith(("-alliance.gear", "-horde.gear")))
if len(removed) != EXPECTED:
    raise SystemExit(f"STOP: {len(removed)} faction blocks, expected {EXPECTED}")
if set(files) & kept_files:
    raise SystemExit(f"STOP: a removed block's file is named by a kept block: {sorted(set(files) & kept_files)}")
if set(on_disk) != set(files):
    raise SystemExit(f"STOP: faction files on disk and in the blocks differ: only on disk {sorted(set(on_disk) - set(files))[:5]}, "
                     f"only in blocks {sorted(set(files) - set(on_disk))[:5]}")
hg = json.load(open(D / "heallab" / "heal-gear.json", encoding="utf-8"))
if any(sp.get("side_sets") for sp in hg.get("specs", {}).values()):
    raise SystemExit("STOP: heal-gear.json holds side sets")
print(f"faction blocks {len(removed)} in {len(changed)} records; files {len(files)}")
if write:
    (HERE / "faction-removed-1214.json").write_text(json.dumps(removed, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for f, rec in changed.items():
        f.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    for p in files:
        (ROOT / p).unlink()
    print("removed; blocks kept in r1211/faction-removed-1214.json")
