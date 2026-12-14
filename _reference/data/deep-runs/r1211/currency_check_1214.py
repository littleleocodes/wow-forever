"""E-lite fatal check (2026-12-14; the user through the Delegator: "The items that come from Pix Xizzix also need to be looked at. Both
the GitHub and GearCheck. It's said they are sold for gold but they all cost a different currency", then "Show the amount of reals needed
for those items"). A vendor row that is not gold on Wowhead Forever (raidsim/vendor-costs.json, read 2026-12-14) must say so everywhere:
  1. table: gear_lists.CURRENCY_PRICES (what the pages print) equals the read amount for every item in it;
  2. Levels files (characters/addon/forever-gear-leveling-<class>.json): no such vendor source carries a copper `price`, and each has a
     `cost` with an amount (a vendor that sells nothing for gold: `cost_unread` is named, and fatal);
  3. guide export (characters/addon/forever-gear-guide.json): each such vendor source has `cost` with its amount, its text and page_text
     name the amount, a currency vendor's group is "<vendor>: for <currency>";
  4. pages (--pages): every Pix Xizzix source on a generated page reads "Pix Xizzix, Booty Bay, <n> Tarnished Undermine Reals" (or the
     flask recipes' "sells it in Booty Bay for <n> Tarnished Undermine Reals"); page_lint carries the same rule.
    python _reference/data/deep-runs/r1211/currency_check_1214.py [--pages] [--fatal] [--out FILE]"""
import argparse
import glob
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
ROOT = DATA.parent.parent
ADDON = DATA / "characters" / "addon"
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
VC = json.load(open(DATA / "raidsim" / "vendor-costs.json", encoding="utf-8"))["vendors"]
PIX_OK = re.compile(r"Pix Xizzix, Booty Bay, \d+ Tarnished Undermine Reals|Pix Xizzix sells it in Booty Bay for \d+ Tarnished Undermine Reals")
PAGE_DIRS = ("druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior")


def amount_words(c):
    return f"{c['amount']} {c['currency']}"


def check_table():
    import gear_lists as GL
    pix = VC["227853"]["items"]
    bad = [f"{i}: CURRENCY_PRICES {n}, read {pix.get(str(i), [{}])[0].get('amount')}" for i, n in GL.CURRENCY_PRICES.items()
           if pix.get(str(i), [{}])[0].get("amount") != n]
    missing = sorted(int(i) for i in pix if int(i) not in GL.CURRENCY_PRICES)
    return bad, missing


def check_levels():
    bad, n, unread = [], 0, []
    for f in sorted(glob.glob(str(ADDON / "forever-gear-leveling-*.json"))):
        cls = pathlib.Path(f).stem.split("-")[-1]
        for iid, it in json.load(open(f, encoding="utf-8"))["items"].items():
            for s in it.get("sources") or []:
                v = VC.get(str(s.get("npc"))) if s.get("kind") == "vendor" else None
                if not v or not (v["items"].get(iid) or v.get("all_rows_not_gold")):
                    continue
                n += 1
                if "price" in s:
                    bad.append(f"{cls} {iid} {it.get('name')}: {v['name']} copper price {s['price']}")
                if s.get("cost_unread"):
                    unread.append(f"{cls} {iid} {it.get('name')}: {v['name']} does not list it (read 2026-12-14)")
                elif not (s.get("cost") or {}).get("amount"):
                    bad.append(f"{cls} {iid} {it.get('name')}: {v['name']} with no cost amount")
    return n, bad, unread


def check_guide():
    g = json.load(open(ADDON / "forever-gear-guide.json", encoding="utf-8"))
    bad, n = [], 0
    for iid, it in g["items"].items():
        for s in it.get("sources") or []:
            v = VC.get(str(s.get("npc_id"))) if s.get("kind") == "vendor" else None
            if not v or not (v["items"].get(iid) or v.get("all_rows_not_gold")):
                continue
            n += 1
            c = s.get("cost") or {}
            want = (v["items"].get(iid) or [None])[0]
            if not c.get("amount"):
                bad.append(f"{iid} {it.get('name')}: {v['name']} with no cost amount")
                continue
            if want and (c.get("id"), c.get("amount")) != (want["id"], want["amount"]):
                bad.append(f"{iid} {it.get('name')}: cost {c.get('id')} x{c.get('amount')}, read {want['id']} x{want['amount']}")
            w = amount_words(c) if c["amount"] == 1 or c["kind"] == "item" else f"{c['amount']} {c['currency']}s"
            for k in ("text", "page_text"):
                if s.get(k) and str(c["amount"]) not in s[k]:
                    bad.append(f"{iid} {it.get('name')}: {k} has no amount: {s[k]!r} (want {w!r})")
            if c["kind"] == "currency" and not str(s.get("group", "")).endswith(f"for {c['currency']}s"):
                bad.append(f"{iid} {it.get('name')}: group {s.get('group')!r}")
    return n, bad


def check_pages():
    files = subprocess.run(["git", "ls-files", "--", *PAGE_DIRS, "README.md", "_reference/dps-rankings.md"], cwd=ROOT,
                           capture_output=True, text=True).stdout.split()
    # (2026-12-14, the Delegator's hold on the E-lite push) every .md the top README links, as page_lint reads them
    import page_lint as PLINT
    files = sorted(set(files) | set(PLINT.linked_pages(PLINT.Tree(False))))
    n, bad = 0, []
    for f in files:
        if not f.endswith(".md"):
            continue
        t = (ROOT / f).read_text(encoding="utf-8")
        for m in re.finditer(r"Pix Xizzix", t):
            n += 1
            if not PIX_OK.match(t, m.start()) and not PIX_OK.search(t[max(0, m.start() - 60):m.start() + 80]):
                bad.append(f"{f}: ...{t[max(0, m.start() - 40):m.start() + 60]!r}...")
    return n, bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--pages", action="store_true")
    ap.add_argument("--fatal", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    tb, tm = check_table()
    ln, lb, lu = check_levels()
    gn, gb = check_guide()
    rep = {"table_mismatch": tb, "read_not_in_table": tm, "levels_sources": ln, "levels_bad": lb, "levels_unread": lu,
           "guide_sources": gn, "guide_bad": gb}
    if a.pages:
        pn, pb = check_pages()
        rep.update(pages_mentions=pn, pages_bad=pb)
    print(f"table: {len(tb)} mismatches; {len(tm)} read items not in CURRENCY_PRICES (not gear: {tm})")
    print(f"Levels: {ln} not-gold vendor sources, {len(lb)} bad, {len(lu)} not on the vendor's list")
    print(f"guide: {gn} not-gold vendor sources, {len(gb)} bad")
    if a.pages:
        print(f"pages: {pn} Pix Xizzix mentions, {len(pb)} without the amount")
    for k in ("table_mismatch", "levels_bad", "levels_unread", "guide_bad", "pages_bad"):
        for x in rep.get(k, [])[:12]:
            print(f"  {k}: {x}")
    if a.out:
        pathlib.Path(a.out).write_text(json.dumps(rep, indent=1) + "\n", encoding="utf-8")
    fails = tb or lb or lu or gb or rep.get("pages_bad")
    if a.fatal and fails:
        sys.exit(1)


if __name__ == "__main__":
    main()
