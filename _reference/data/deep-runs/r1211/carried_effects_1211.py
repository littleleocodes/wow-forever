"""After the versions (the Delegator, 2026-12-11): every trinket with an effect raced against each CARRIED version set, both trinket slots
(make_lists.carried's own race takes the 20 best by weights and only 5 more with an effect). One 0.2% ahead on seeds 1 and 2: the version is
made in full (make_lists_nosides_1211.py --fresh, no --carry). Record carried-effects-1211.json.   python carried_effects_1211.py"""
import argparse, json, os, pathlib, subprocess, sys
sys.path[:0] = ["F:/wow-forever/_reference/data/raidsim", "F:/wow-forever/_reference/data"]
import make_lists as M
GT, R, G = M.GT, M.GT.R, M.G
R.set_game("forever")
repo = R.repo_path(argparse.Namespace(repo=None))
db, zones = GT.load_db(repo)
H = pathlib.Path(__file__).resolve().parent
OUT = H / "carried-effects-1211.json"
out = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
M.CARRY_TOP, M.CARRY_EFFECTS = 20, 400   # every effect item past the 20 best
redo = []
for s in M.specs([], []):
    for k, g in (json.load(open(s["record"], encoding="utf-8")).get("gear") or {}).items():
        if not (g.get("carried") or {}).get("on", "") >= "2026-12-11" or "alliance" in k or "horde" in k:
            continue
        tag = f"{s['cls']}|{s['spec']}|{k}"
        tier, suf = k.split("-", 1)
        kw = {"nopvp": suf == "nopvp", "rank": suf == "rank"}
        if tag not in out:
            vv = M.set_items(GT.set_path(s["cls"], s["spec"], tier, **kw))
            w = g.get("weights") or {}
            guard = lambda v: GT.list_guard(v, tier, db, zones, repo, cls=s["cls"], **kw)   # noqa: E731
            r = M.slot_race(s, vv, (12, 13), GT.pool_of(tier, zones, repo, **kw), tier, w, repo, db, zones, guard, f"careff-{s['cls']}-{GT.SM.slug(s['spec'])}-{k}")
            b = r["best"]
            out[tag] = {**r, "hit": bool(b and min(b[2], b[3]) >= M.CARRY_BAR)}
            OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
            print(tag, r, "HIT" if out[tag]["hit"] else "", flush=True)
        if out[tag]["hit"] and not out[tag].get("remade"):
            redo.append((tag, s, suf, tier))
for tag, s, suf, tier in redo:
    cmd = [sys.executable, "-u", str(H / "make_lists_nosides_1211.py"), s["cls"], "--spec", s["spec"], "--only", "bis" if tier == "bis" else "prebis", "--phases", suf, "--fresh"]   # (2026-12-12) stage B
    print("in full:", " ".join(cmd[2:]), flush=True)
    if subprocess.run(cmd).returncode:
        sys.exit(1)
    out[tag]["remade"] = True
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print("=== done:", len(out), "carried sets raced;", sum(v["hit"] for v in out.values()), "made in full", flush=True)
