"""R2 (2026-12-10), step 11's sweep, made from the run's own records (the Delegator's finding on b7c91712: four hunter sentences kept the
numbers of before; the stage D sweep had taken its old numbers from a typed list). Every build whose page number moved between the page
records before the run (deep-runs/r1210/before/, pin 9d41fb062) and after (14ebe8735): its old number as the pages print it (rounded, and
with one decimal) and its old seed numbers (one decimal). Each is searched as a whole number in the pages and hand-kept texts of the
classes that moved, the cross-class pages and every hand-kept source (guides, page texts, spec_modes, level guides, the class READMEs'
hand-written sections). An old form that equals a number some current page record prints (any build) is marked "also a current number" and read by hand;
digits inside a share link's base64 are skipped. A line that also holds the build's new number is listed apart (most are "X against Y" lines where one side did
not move). Read-only.
    python _reference/data/deep-runs/r1210/old_number_sweep_1210.py [--all-classes]"""
import glob, json, pathlib, re, sys

ROOT = pathlib.Path("F:/wow-forever")
B = ROOT / "_reference/data/deep-runs/r1210/before"
old = {}      # text -> [(class, entry, label, new page number)]
moved_classes = set()
for f in sorted(glob.glob(str(ROOT / "*/research/raid/raidsim/*-page.json"))):
    rel = pathlib.Path(f).relative_to(ROOT).as_posix()
    bf = B / rel.replace("/", "_")
    if not bf.exists():
        continue
    a, b = json.load(open(bf, encoding="utf-8")), json.load(open(f, encoding="utf-8"))
    da = {r["label"]: r["dps"] for r in a["results"] if r.get("dps")}
    db = {r["label"]: r["dps"] for r in b["results"] if r.get("dps")}
    for k, x in da.items():
        y = db.get(k)
        if not y or x.get("page") == y.get("page"):
            continue
        moved_classes.add(b["class"])
        forms = set()
        for key in ("page", "seed1", "seed2"):
            v, w = x.get(key), y.get(key)
            if v is None:
                continue
            if f"{v:.1f}" != f"{(w or 0):.1f}":
                forms.add(f"{v:.1f}")
            if key == "page" and round(v) != round(w or 0):
                forms.add(str(round(v)))
        for t in forms:
            old.setdefault(t, []).append((b["class"], b["entry"], k, y["page"]))

classes = sorted(moved_classes) if "--all-classes" not in sys.argv else \
    ["druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior"]
files = []
for c in classes:
    files += [p for p in (ROOT / c).rglob("*.md")]
files += [ROOT / "README.md", ROOT / "tier-list.md", ROOT / "_reference/dps-rankings.md"]
D = ROOT / "_reference/data"
files += [D / "raidsim/page-texts.json", D / "spec_modes.py"] + [D / f"guides/{c}.json" for c in classes] + \
         [D / f"level-guides/{c}.json" for c in classes]
files = [f for f in files if f.exists()]
print(f"classes that moved: {', '.join(sorted(moved_classes))}; {len(old)} old forms; {len(files)} files searched")
for t, who in sorted(old.items(), key=lambda kv: float(kv[0])):
    print(f"  old {t}: " + "; ".join(f"{c}/{e} {l} -> {n:.1f}" for c, e, l, n in who))
pat = {t: re.compile(r"(?<![\w.+/=])" + re.escape(t) + r"(?![\w+/=]|\.\d)") for t in old}   # not inside a share link's base64
cur = set()   # every number a current page record prints (any class): an old form equal to one is listed apart
for f in glob.glob(str(ROOT / "*/research/raid/raidsim/*-page.json")):
    for r in json.load(open(f, encoding="utf-8"))["results"]:
        for key in ("page", "seed1", "seed2"):
            v = (r.get("dps") or {}).get(key)
            if v is not None:
                cur.add(f"{v:.1f}")
                if key == "page":
                    cur.add(str(round(v)))
hits = []
for f in files:
    gen = "generated" if "/research/" in f.as_posix() else "page" if f.suffix == ".md" else "source"
    for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for t, p in pat.items():
            for m in p.finditer(line):
                news = {f"{n:.1f}" for *_, n in old[t]} | {str(round(n)) for *_, n in old[t]}
                both = any(re.search(r"(?<![\d.])" + re.escape(n) + r"(?![\d]|\.\d)", line) for n in news)
                s = max(0, m.start() - 90)
                hits.append(("also a current number: " + gen if t in cur else gen, both, f.relative_to(ROOT).as_posix(), i, t,
                             line[s:m.end() + 60].replace("\n", " ")))
print(f"{len(hits)} hits, {sum(not h[0].startswith('also') for h in hits)} not a current number anywhere")
for gen, both, f, i, t, ctx in sorted(hits):
    print(f"[{gen}{', new number on the line' if both else ''}] {f}:{i} old {t}: ...{ctx}...")
