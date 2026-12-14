"""Is the data behind the live game? (2026-11-21, the audit session's guard, after the project ran four days and two client builds behind
the live game unnoticed: clients 1.60.1.70959 and 71037 against data on 70938, the simulator pin 529 commits behind upstream.)

    python _reference/data/client_gap.py [--write] [--offline]

Asks wago.tools for the newest WoW: Forever client build (product wowf) and the official simulator's upstream for its head (a fetch in the
local clone), and compares them with the data (the talent snapshot's build, data_build.BUILD, and the newest live spell pull, raw/*-live-
<build>) and the simulator pin (raidsim/setup.py). Prints the gap. --write keeps it in client-gap.json; render_modes then puts a line in
every page's footer while the live client is newer than the data, and each known difference of client-gap-known.json (hand-kept: what is
already known to differ until the update) on its class's pages; page_lint lists the gap as a finding. Run it at the start of every lane and
at every regen (rebuild.py's regen step runs it). Since 2026-12-07 it also compares the live game's newest hotfix push (the client's
cache, hotfix_cache.py; as fresh as the user's last login) with the spell store's push stamp at the pin and at upstream's head: Blizzard's
tuning arrives as pushes, not builds, and a push above the head's stamp is live tuning no simulator carries. --offline skips the network and keeps the last record's live side. A failed request keeps
the last record's answer for that side and says so."""
import argparse
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "client-gap.json"
KNOWN = HERE / "client-gap-known.json"
sys.path.insert(0, str(HERE))


def vkey(v):
    return tuple(int(x) for x in re.findall(r"\d+", v or "0"))


def data_side():
    import data_build
    pulls = sorted((vkey(m.group(1)), "1.60.1." + m.group(1)) for p in (HERE / "raw").glob("*-live-*")
                   for m in [re.search(r"-live-(\d{5,})$", p.name)] if m)
    spells = pulls[-1][1] if pulls else None
    client = max([b for b in (data_build.BUILD, spells) if b], key=vkey)
    return {"talents": data_build.BUILD, "spells": spells, "client": client}


def pin_and_clone():
    s = (HERE / "raidsim" / "setup.py").read_text(encoding="utf-8")
    m = re.search(r'"forever":\s*\{.*?"dir":\s*"([^"]+)".*?"commit":\s*"([0-9a-f]{40})"', s, re.S)
    clone = pathlib.Path(os.environ.get("WOW_FOREVER_SIM") or (pathlib.Path.home() / ".wow-forever-tools" / m.group(1)))
    return m.group(2), clone


def live_client():
    req = urllib.request.Request("https://wago.tools/api/builds", headers={"User-Agent": "forever-tools"})
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.load(r)
    rows = d.get("wowf") or []
    best = max(rows, key=lambda x: vkey(x.get("version")))
    return {"build": best["version"], "date": (best.get("created_at") or "")[:10]}


def upstream(pin, clone):
    git = ["git", "-C", str(clone)]
    subprocess.run(git + ["fetch", "-q", "origin"], check=True, capture_output=True, timeout=180)
    ref = next((r for r in ("origin/master", "origin/main")
                if subprocess.run(git + ["rev-parse", "-q", "--verify", r], capture_output=True).returncode == 0), None)
    head = subprocess.run(git + ["rev-parse", ref], check=True, capture_output=True, text=True).stdout.strip()
    date = subprocess.run(git + ["log", "-1", "--format=%cd", "--date=short", ref], check=True, capture_output=True, text=True).stdout.strip()
    # the first-parent line (master's merges and direct commits): on the shallow clone a plain count reached past the shallow boundary
    # and read 30553 for 54 (2026-12-07)
    behind = int(subprocess.run(git + ["rev-list", "--count", "--first-parent", f"{pin}..{ref}"], check=True, capture_output=True,
                                text=True).stdout.strip())
    return {"head": head, "date": date, "behind": behind}


def hotfix_side(pin, clone, up_head):
    """The live game's newest hotfix push (the client's cache, as fresh as the last login) against the spell store's stamp at the pin and
    at upstream's head (2026-12-07: the December tuning came as pushes on 71309, not as a client build). A cache push above the head's
    stamp is live tuning no simulator carries yet; above the pin's, tuning the re-pin brings."""
    import hotfix_cache
    out = {"cache": hotfix_cache.summary()}
    for k, ref in (("pin", pin), ("upstream", up_head)):
        if not ref:
            continue
        try:
            st = hotfix_cache.store_stamp(clone, ref)
            out[k] = max(st.values()) if st else None
        except Exception as e:   # noqa: BLE001 - an older store without the stamp
            out[k] = None
            out.setdefault("errors", []).append(f"{k}: {type(e).__name__}: {e}")
    return out


def load():
    try:
        return json.load(open(OUT, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def footer_line(rec=None):
    """The footer line while the live client is newer than the spell or the talent text, else "".

    (2026-12-14, the Delegator: "name both builds plainly, without 'a balance patch'") Both builds are named: the spell text and the talent
    text move separately (a live spell pull moves only the spells), and the line stays while either lags. Before, it read `data.client`,
    the newer of the two, so a spell pull on the live build dropped the line while the talent text still lagged."""
    rec = rec if rec is not None else load()
    live = (rec.get("live") or {}).get("build")
    d = rec.get("data") or {}
    spells, talents = d.get("spells") or d.get("client"), d.get("talents") or d.get("client")
    if not live or not spells or not talents or (vkey(live) <= vkey(spells) and vkey(live) <= vkey(talents)):
        return ""
    when = (rec.get("live") or {}).get("date")
    # (2026-11-24, the audit session's page read item 5) the raid numbers name their own simulator and client; what lags is our text data
    text = (f"the spell and talent text these pages quote is on {spells}" if spells == talents
            else f"the spell text these pages quote is on {spells} and the talent text on {talents}")
    return text[0].upper() + text[1:] + f"; the live client is {live}" + (f" ({when})" if when else "") + "."


def known(cls, mode):
    """The hand-kept known differences for a class's pages of one mode (client-gap-known.json), while the live client is newer."""
    if not footer_line():
        return []
    try:
        items = json.load(open(KNOWN, encoding="utf-8")).get("items") or []
    except (OSError, ValueError):
        return []
    return [it["text"] for it in items if cls in (it.get("classes") or []) and mode in (it.get("modes") or [])]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args(argv)
    last = load()
    rec = {"checked": datetime.datetime.now().isoformat(timespec="minutes"), "data": data_side(), "errors": []}
    pin, clone = pin_and_clone()
    rec["sim"] = {"pin": pin}
    if a.offline:
        rec["live"], rec["sim"]["upstream"] = last.get("live"), (last.get("sim") or {}).get("upstream")
        rec["errors"].append("offline: the live side is the last record's")
    else:
        try:
            rec["live"] = live_client()
        except Exception as e:   # noqa: BLE001 - a network failure keeps the last answer
            rec["live"] = last.get("live")
            rec["errors"].append(f"wago.tools: {type(e).__name__}: {e}")
        try:
            rec["sim"]["upstream"] = upstream(pin, clone)
        except Exception as e:   # noqa: BLE001
            rec["sim"]["upstream"] = (last.get("sim") or {}).get("upstream")
            rec["errors"].append(f"upstream: {type(e).__name__}: {e}")
    live, data = (rec.get("live") or {}).get("build"), rec["data"]["client"]
    up = rec["sim"].get("upstream") or {}
    rec["client_behind"] = bool(live and vkey(live) > vkey(data))
    rec["talents_behind"] = bool(live and vkey(live) > vkey(rec["data"]["talents"]))
    print(f"live client {live or '?'} ({(rec.get('live') or {}).get('date', '?')})")
    print(f"  spell numbers on {rec['data']['spells']}{'  << BEHIND' if live and rec['data']['spells'] and vkey(live) > vkey(rec['data']['spells']) else ''}")
    print(f"  talent data on {rec['data']['talents']}{'  << BEHIND (the older of the two; talent_client_diff.py compares the trees)' if rec['talents_behind'] else ''}")
    print(f"simulator pin {pin[:9]}; upstream {up.get('head', '?')[:9]} ({up.get('date', '?')}), {up.get('behind', '?')} commits ahead of the pin"
          + ("  << BEHIND" if up.get("behind") else ""))
    try:
        hf = rec["hotfix"] = hotfix_side(pin, clone, up.get("head"))
    except Exception as e:   # noqa: BLE001
        hf = rec["hotfix"] = {}
        rec["errors"].append(f"hotfix cache: {type(e).__name__}: {e}")
    c = hf.get("cache") or {}
    if c:
        newest, store = c.get("newest_push"), hf.get("upstream") or hf.get("pin")
        print(f"hotfix push: game cache {newest} (build {c.get('build')}, written {c.get('written')}); spell store at the pin "
              f"{hf.get('pin', '?')}, at upstream's head {hf.get('upstream', '?')}"
              + ("  << LIVE TUNING NO SIMULATOR CARRIES (hotfix_cache.py --since " + str(store) + ")" if newest and store and newest > store
                 else "  << the re-pin brings pushes" if newest and hf.get("pin") and newest > hf["pin"] else ""))
        rec["hotfix_ahead"] = bool(newest and store and newest > store)
    else:
        print("hotfix push: no game cache found")
    for e in rec["errors"]:
        print("  note:", e)
    if a.write:
        OUT.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        print(f"wrote {OUT.relative_to(HERE.parents[1])}")
    return rec


if __name__ == "__main__":
    main()
