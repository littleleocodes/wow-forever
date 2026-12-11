"""Fury's True Pre-BiS put back to its pushed set (2026-12-11): the make kept the items and moved three enchants, 0.18% / 0.17% below it on
two seeds (fury-ench-1211.json: no mix of the three is ahead of the pushed one). As make_lists' feedbacks write a set."""
import argparse, json, os, sys, pathlib
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
GT, G, R, GL = M.GT, M.G, M.GT.R, M.GL
R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, zones = GT.load_db(repo)
s = next(x for x in M.specs(["warrior"], ["Fury"]))
new = M.set_items(pathlib.Path("before/tiers/warrior-fury-prebis.gear.json"))
assert not GT.list_guard(new, "prebis", db, zones, repo, cls="warrior")
r = json.load(open("fury-ench-1211.json"))["dps"]
race = {"fights": 12000, "dps": {sd: {"full": r[sd]["nnn"], "the pushed set": r[sd]["ooo"]} for sd in r}}
how = "the pushed set, its enchants kept (the gains check, 2026-12-11)"
p = GT.set_path("warrior", "Fury", "prebis")
p.write_text(json.dumps({"items": new, "list": GL.LABEL["prebis"], "rules": GL.RULES, "feedback": f"{how}: {r['1']['ooo']} / {r['2']['ooo']} against the make's "
                         f"{r['1']['nnn']} / {r['2']['nnn']}, 12000 fights"}, indent=1) + "\n", encoding="utf-8")
M.update_record(s, lambda rec: rec["gear"].update(prebis=M.redescribe(s, rec["gear"]["prebis"], new, "prebis", db, zones, repo, how, race)))
g = json.load(open(s["record"], encoding="utf-8"))["gear"]["prebis"]
print(g["chosen"], g.get("maker_fp"), g["ilvl"], g["hit"].get("error"))
