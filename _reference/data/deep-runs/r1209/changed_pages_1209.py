"""(2026-12-09) The player pages the December re-pin's render changed against the pushed state (origin/main), for the Delegator's read before
any push line: each page sorted into pick changed, numbers changed, wording changed, or footer and date only. Writes
deep-runs/r1209/changed-pages.md and .json. Read-only otherwise."""
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT = pathlib.Path(__file__).resolve().parent
CLASSES = "druid hunter mage paladin priest rogue shaman warlock warrior".split()


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def pages():
    out = ["README.md", "tier-list.md"]
    for c in CLASSES:
        out.append(f"{c}/README.md")
        for m in ("leveling", "raid", "pvp"):
            out += sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / c / m).glob("*.md"))
    return out


FOOT = re.compile(r"(client build|1\.60\.1\.\d+|Generated|generated|9d41fb0|03b1a2c1e|496baf7|simulator commit|\b20\d\d-\d\d-\d\d\b)")
PICK = re.compile(r"^\*\*\[[^\]]+\]\(\.\./research/(?:raid|leveling)/builds/([a-z0-9-]+)\.md\)\*\*")
TF = re.compile(r"talentsforever\.com/[a-z]+/60/([0-9-]+)")


def norm(lines):
    return [l for l in lines if not FOOT.search(l)]


def digits(lines):
    return [re.sub(r"\d+(?:\.\d+)?", "#", l) for l in lines]


def main():
    rows = []
    for p in pages():
        old = git("show", f"origin/main:{p}")
        newp = ROOT / p
        new = newp.read_text(encoding="utf-8") if newp.exists() else ""
        if old.replace("\r\n", "\n") == new.replace("\r\n", "\n"):
            continue
        if not old:
            rows.append({"page": p, "kind": "new page"})
            continue
        if not new:
            rows.append({"page": p, "kind": "removed"})
            continue
        ol, nl = old.splitlines(), new.splitlines()
        pick_o = [m.group(1) for l in ol for m in [PICK.match(l)] if m][:1]
        pick_n = [m.group(1) for l in nl for m in [PICK.match(l)] if m][:1]
        tf_o, tf_n = TF.findall(old)[:1], TF.findall(new)[:1]
        if pick_o != pick_n or (pick_o and tf_o != tf_n):
            kind = f"pick: {pick_o[0] if pick_o else '-'} -> {pick_n[0] if pick_n else '-'}" + (" (talents or order)" if pick_o == pick_n else "")
        elif norm(ol) == norm(nl):
            kind = "footer or dates only"
        elif digits(norm(ol)) == digits(norm(nl)):
            kind = "numbers only"
        else:
            kind = "wording (and numbers)"
        rows.append({"page": p, "kind": kind})
    order = {"pick": 0, "new page": 1, "removed": 1, "wording (and numbers)": 2, "numbers only": 3, "footer or dates only": 4}
    rows.sort(key=lambda r: (order.get(r["kind"].split(":")[0], 0 if r["kind"].startswith("pick") else 5), r["page"]))
    (OUT / "changed-pages.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    md = ["# Player pages changed against origin/main (" + git("rev-parse", "--short", "origin/main").strip() + "), 2026-12-09", ""]
    for r in rows:
        md.append(f"- {r['page']}: {r['kind']}")
    (OUT / "changed-pages.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    from collections import Counter
    print(Counter(r["kind"] if not r["kind"].startswith("pick") else "pick" for r in rows))
    for r in rows:
        if r["kind"].startswith("pick") or r["kind"] in ("new page", "removed"):
            print(" ", r["page"], r["kind"])


if __name__ == "__main__":
    main()
