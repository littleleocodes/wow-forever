"""The proving check of the narrow re-pin (2026-12-04, the Delegator's GO (a): "one simulator per page ... only 496baf7 in every footer",
the tank pages too). Reads every page a player reads raid numbers on (<class>/raid/*.md, <class>/README.md, the top README, the
rankings and tier-list pages) and lists every mention of a simulator commit or a client build other than the pin's, after taking out the
one sentence that names the earlier version on purpose (page-texts.json's gear-lists sentence, the Delegator's (b)).

    python _reference/data/deep-runs/proving_check_1204.py        exit 1 when any page names another commit or client build
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[1]
sys.path[:0] = [str(DATA), str(DATA / "raidsim")]
import sim_info  # noqa: E402
import setup as ST  # noqa: E402

PIN = ST.GAMES["forever"]["commit"]
CLIENT = sim_info.OFFICIAL_COMMITS.get(PIN[:7]) or "1.60.1.71139"
CLASSES = ("druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior")
# the sentence that names the earlier version by design (the footer's gear-lists sentence)
ALLOWED = ["Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, "
           "2026-11-24 to 12-01)."]
OTHER_COMMITS = sorted({k for k in sim_info.OFFICIAL_COMMITS if not PIN.startswith(k)} | {"b7083fa", "2ce8265", "b0f0df3", "40be98e"})
CLIENT_RX = re.compile(r"\b(?:1\.60\.1\.)?(7\d{4})\b")


def pages():
    for c in CLASSES:
        yield ROOT / c / "README.md"
        yield from sorted((ROOT / c / "raid").glob("*.md"))
    yield ROOT / "README.md"
    yield ROOT / "tier-list.md"
    for n in ("dps-rankings.md",):   # player pages; raidsim-summary.md is research and names every record's simulator
        p = ROOT / "_reference" / n
        if p.exists():
            yield p


def main():
    bad = []
    for p in pages():
        if not p.exists():
            continue
        t = p.read_text(encoding="utf-8")
        for s in ALLOWED:
            t = t.replace(s, "")
        # not raid numbers (2026-12-04): the hand-written class overviews date their talent text ("beta client build 1.60.1.70753"), and
        # history names the build a change came in ("since client 70425"); neither says which simulator made a number
        t = re.sub(r"\(beta client build 1\.60\.1\.\d{5}", "(", t)
        t = re.sub(r"(?:since|in|from) client \d{5}", "", t)
        t = re.sub(r"\b\d{5} and later", "", t)
        for k in OTHER_COMMITS:
            for m in re.finditer(rf"\b{k}[0-9a-f]*\b", t):
                bad.append((p, f"commit {m.group(0)}", t[max(0, m.start() - 80):m.end() + 40].replace("\n", " ")))
        for m in CLIENT_RX.finditer(t):
            b = m.group(1)
            # client builds other than the pin's; the talent and spell data's own builds are named as such ("talent data: client build")
            if b != CLIENT.split(".")[-1] and "raid" in t[max(0, m.start() - 120):m.start()].lower():
                bad.append((p, f"client {m.group(0)}", t[max(0, m.start() - 80):m.end() + 40].replace("\n", " ")))
    for p, what, ctx in bad:
        print(f"{p.relative_to(ROOT).as_posix()}: {what}: ...{ctx}...")
    print(f"proving check: pin {PIN[:9]} (client {CLIENT}); {len(bad)} mention(s) of another simulator or client in "
          f"{sum(1 for p in pages() if p.exists())} pages")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
