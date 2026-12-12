"""The pushed-sets snapshot against origin/main (2026-12-12, the Delegator's fatal pre-check after the 04:0x gap): every set file under
raidsim/gear_sets/forever/tiers on origin/main that today's rule can read as a counterpart (every file but the -horde ones) exists in
r1211/before/tiers with the same items and enchants, slot by slot. A miss stops the stage before its first make (exit 1). Fetches origin
first; reads git objects only. -> prints the misses; r1211/snapshot-check-1212.json"""
import json, pathlib, subprocess, sys, datetime
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[3]
T = "_reference/data/raidsim/gear_sets/forever/tiers"; B = H / "before" / "tiers"
git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, encoding="utf-8")  # noqa: E731
f = git("fetch", "-q", "origin")
if f.returncode:
    raise SystemExit(f"STOP: git fetch failed: {f.stderr[:200]}")
head = git("rev-parse", "origin/main").stdout.strip()
names = [n for n in git("ls-tree", "--name-only", "origin/main", T + "/").stdout.split() if n.endswith(".gear.json")]
key = lambda its: [(x.get("id"), x.get("enchant")) if x else (None, None) for x in (list(its) + [{}] * 17)[:17]]  # noqa: E731
miss, n = [], 0
for p in names:
    b = pathlib.Path(p).name
    if b.endswith("-horde.gear.json"):
        continue
    n += 1
    o = json.loads(git("show", f"origin/main:{p}").stdout)
    if not (B / b).exists():
        miss.append(f"{b}: not in the snapshot")
    elif key(o["items"]) != key(json.load(open(B / b, encoding="utf-8"))["items"]):
        miss.append(f"{b}: items or enchants differ from origin/main")
(H / "snapshot-check-1212.json").write_text(json.dumps({"at": datetime.datetime.now().isoformat(timespec="seconds"), "origin": head,
                                                         "files": n, "misses": miss}, indent=1) + "\n", encoding="utf-8")
print(f"origin/main {head[:8]}: {n} files a counterpart can be read from, {len(miss)} misses", flush=True)
for m in miss:
    print("  " + m, flush=True)
sys.exit(1 if miss else 0)
