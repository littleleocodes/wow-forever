"""Stage D's list blocks (2026-12-14, the Delegator's approval of deep-runs/r1211/stage-d-design-1214.md): every gear-list block a page
or GearCheck shows, its set file and what it was measured on, in one place for the three readers:
  * deep-runs/r1211/d_slots_1214.py, which races each block's 2nd and 3rd choices (record deep-runs/d1214/slots-d.json);
  * gear_tables.ranked_alts, which shows them only while the block's set is the one they were raced against;
  * raidsim/fresh_gate.py's "alts" and "first" checks.

A block's key is gear_tables' own: "<class>|<spec>|<list key>" for a damage spec, "<class>|<spec>|<list key>|tank" and "...|heal" for the
tanks' and healers' (the role last, so a block key always starts with the spec key gear_tables.data()["specs"] uses, minus its role).
Its sha is page_setting.content_sha's (the set's items with their enchants, trailing empty slots dropped, and a hunter's bag):
`items_sha` below is the same function, kept here so gear_tables need not import raidsim's run.py (d_blocks_tests.py checks they agree).
"""
import hashlib
import json
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
D_DIR = pathlib.Path(os.environ.get("WOW_FOREVER_D_DIR") or HERE / "deep-runs" / "d1214")   # another folder for smoke tests only
RECORD = D_DIR / "slots-d.json"
SNAPSHOT = D_DIR / "snapshot.json"
SMOKE = bool(os.environ.get("WOW_FOREVER_D_SMOKE"))
if SMOKE and D_DIR == HERE / "deep-runs" / "d1214":
    raise SystemExit("d_blocks: a smoke test (WOW_FOREVER_D_SMOKE) must write elsewhere: set WOW_FOREVER_D_DIR")
DAMAGE_LISTS = ("dungeon", "prebis", "prebis-nopvp", "bis", "bis-nopvp")
ROLE_LISTS = ("dungeon", "prebis", "bis")


def items_sha(items, bag=None):
    items = [x or {} for x in items]
    while items and not items[-1]:
        items.pop()
    return hashlib.sha256(json.dumps({"items": items, "bag": bag}, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def _slug(spec):
    import spec_modes as SM
    return SM.slug(spec)


def _ml(cls, spec):
    p = HERE / "raidsim" / "ml" / f"{cls}-{_slug(spec)}.json"
    return json.load(open(p, encoding="utf-8")) if p.exists() else {}


def key_of(cls, spec, lk, role=None):
    return f"{cls}|{spec}|{lk}" + (f"|{role}" if role else "")


def blocks(spec_keys):
    """[{key, cls, spec, lk, role, set (path relative to the root), bag}] for gear_tables' spec keys ("class|spec", "class|spec|tank",
    "class|spec|heal"), in the order damage, tanks, healers. A block whose set file the records do not name is left out (the caller
    compares the count)."""
    tg = json.load(open(HERE / "raidsim" / "tank-gear.json", encoding="utf-8"))
    hg = json.load(open(HERE / "heallab" / "heal-gear.json", encoding="utf-8"))["specs"]
    out = {"dps": [], "tank": [], "heal": []}
    for sk in spec_keys:
        parts = sk.split("|")
        cls, spec, role = parts[0], parts[1], (parts[2] if len(parts) > 2 else None)
        if role is None:
            g = _ml(cls, spec).get("gear") or {}
            for lk in DAMAGE_LISTS:
                b = g.get(lk) or {}
                if not b.get("gear"):
                    continue
                bag = (b.get("bag") or (g.get(lk.split("-")[0]) or {}).get("bag") or {}).get("quiverBonus") if cls == "hunter" else None
                out["dps"].append({"key": key_of(cls, spec, lk), "cls": cls, "spec": spec, "lk": lk, "role": None, "set": b["gear"],
                                   "bag": bag})
        elif role == "tank":
            t = tg.get(cls) or {}
            for lk in ROLE_LISTS:
                if (t.get(lk) or {}).get("gear"):
                    out["tank"].append({"key": key_of(cls, spec, lk, role), "cls": cls, "spec": spec, "lk": lk, "role": role,
                                        "set": t[lk]["gear"], "bag": None})
        elif role == "heal":
            s = (hg.get(f"{cls}|{spec}") or {}).get("sets") or {}
            for lk in ROLE_LISTS:
                if (s.get(lk) or {}).get("gear"):
                    out["heal"].append({"key": key_of(cls, spec, lk, role), "cls": cls, "spec": spec, "lk": lk, "role": role,
                                        "set": s[lk]["gear"], "bag": None})
    return out["dps"] + out["tank"] + out["heal"]


def set_items(b, root=ROOT):
    return json.load(open(pathlib.Path(root) / b["set"], encoding="utf-8"))["items"]


def block_sha(b, root=ROOT):
    return items_sha(set_items(b, root), b.get("bag"))


def load(path=RECORD):
    return json.load(open(path, encoding="utf-8")) if pathlib.Path(path).exists() else {}


_CACHE = {}


def current(key, b=None, rec=None, root=ROOT):
    """The D record of block `key` when it was raced against the set on disk now (its set_sha equals the block's sha), else None.
    `b`: the block dict (found by key in the record's own "block" when not given)."""
    rec = load() if rec is None else rec
    r = (rec.get("blocks") or {}).get(key)
    if not r or not r.get("done"):
        return None
    b = b or r.get("block")
    if not b:
        return None
    ck = (key, b["set"], b.get("bag"), str(root))
    if ck not in _CACHE:
        try:
            _CACHE[ck] = block_sha(b, root)
        except (OSError, ValueError, KeyError):
            _CACHE[ck] = None
    return r if _CACHE[ck] and _CACHE[ck] == r.get("set_sha") else None
