"""Read only (the Delegator, 2026-12-11): every item a list takes today whose use has a cooldown of 10 to under 30 minutes, and the ones of
30 minutes or more that are worn for the use (the new rule takes them out). -> mid-cooldown-1211.md"""
import argparse, glob, json, os, pathlib, sys, collections
os.environ.setdefault("WOW_FOREVER_NO_RACIALS", "1")
H = pathlib.Path(__file__).resolve().parent; D = H.parents[1]
sys.path[:0] = [str(D / "raidsim"), str(D)]
import gear_tiers as GT, gear_lists as GL
R = GT.R; R.set_game("forever"); repo = R.repo_path(argparse.Namespace(repo=None)); db, z = GT.load_db(repo); ctx = GT.rules_ctx(z, repo)
worn = collections.Counter(i["id"] for f in glob.glob(str(D / "raidsim/gear_sets/forever/tiers/*.json")) for i in json.load(open(f))["items"] if i and i.get("id"))
NM = {"dungeon": "Easy", "prebis": "True Pre-BiS", "bis": "True BiS"}
rows = []
for it in db.values():
    cd = max([int((e.get("onUse") or {}).get("cooldownMs") or 0) for e in it.get("itemEffects") or []] or [0])
    if cd < 600000: continue
    ls = [l for l in NM if GL.in_list(it, l, ctx)] + ([l for l in ("prebis-rank", "bis-rank") if GL.in_list(it, l, ctx)])
    st = {k: v for k, v in (it["scalingOptions"]["0"].get("stats") or {}).items()}
    bare = not any(v for k, v in st.items() if k != "27") and not it["scalingOptions"]["0"].get("weaponDamageMax")
    rows.append((cd / 60000, it["id"], it["name"], it["scalingOptions"]["0"].get("ilvl"), [NM.get(l, l) for l in ls], bare, worn[it["id"]], it["itemEffects"][0].get("buffName")))
rows.sort()
o = ["# Use cooldowns of 10 minutes and more among the lists' items (2026-12-11, read only)", "", "| Minutes | Item | Item level | Lists | Worn for the use alone | Sets that wear it | The use |", "|---|---|---|---|---|---|---|"]
for r in rows:
    if r[4]: o.append(f"| {r[0]:.0f} | {r[2]} ({r[1]}) | {r[3]} | {', '.join(r[4])} | {'yes' if r[5] else 'no'} | {r[6]} | {r[7]} |")
(H / "mid-cooldown-1211.md").write_text("\n".join(o) + "\n", encoding="utf-8"); print("\n".join(o[2:]))
