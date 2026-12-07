"""The live game's hotfix pushes, read from the client's own cache (2026-12-07, the December changes' re-pin trigger).

    python _reference/data/hotfix_cache.py [--since PUSH] [--cache PATH]

Blizzard's tuning goes live as hotfix pushes, not client builds (2026-12-04: the class tuning came as pushes on build 71309), and the
client writes every push it receives at login into _forever_/Cache/ADB/enUS/DBCache.bin. The official simulator's spell store records the
newest push it took per part (assets/db_inputs/spell_store_inputs.json, gzip JSON, key "Hotfixes"). A push in the cache above the store's
stamp is live tuning no simulator carries yet; client_gap.py prints the comparison. The cache changes only when the game runs: it is as
fresh as the user's last login.

Read only. The layout (XFTH v9: a 44-byte header, then records of magic, region, push, unique id, table hash, record id, data size, a
status byte and padding, then the data) and the table-name hash are those of the official simulator's tools/db2tool/wdc/hotfix.go (a Go
port of wowdev's DBCD and Marlamin's wow.tools.local). Records whose push id is not a hotfix push (the client's own item cache: -1, and ids
in the millions) are left out.
"""
import argparse
import collections
import datetime
import glob
import gzip
import json
import pathlib
import struct
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEFAULT_GAME = "D:/World of Warcraft/_forever_"
TABLES = ["Spell", "SpellEffect", "SpellName", "SpellMisc", "SpellCooldowns", "SpellCategories", "SpellCategory", "SpellAuraOptions",
          "SpellProcsPerMinute", "SpellPower", "SpellClassOptions", "SpellDuration", "SpellCastTimes", "SpellLevels", "SpellInterrupts",
          "SpellReagents", "SpellEquippedItems", "SpellTargetRestrictions", "SpellXSpellVisual", "SpellVisualKit", "SpellDescriptionVariables",
          "ItemSet", "ItemSetSpell", "ItemSparse", "Item", "ItemEffect", "ItemXItemEffect", "ItemSearchName", "TraitDefinition",
          "TraitDefinitionEffectPoints", "TraitNode", "TraitNodeEntry", "TraitEdge", "TraitCond", "Talent", "SkillLineAbility", "SkillLine",
          "ExpectedStat", "ExpectedStatMod", "ContentTuning", "Creature", "CreatureDifficulty", "QuestV2", "GameObjects",
          "SpellItemEnchantment", "CurrencyTypes", "Faction"]


def sstrhash(s):
    """Blizzard's SStrHash of the upper-cased table name (the DBCache table hash)."""
    t = [0x486E26EE, 0xDCAA16B3, 0xE1918EEF, 0x202DAFDB, 0x341C7DC7, 0x1C365303, 0x40EF2D37, 0x65FD5E49,
         0xD6057177, 0x904ECE93, 0x1C38024F, 0x98FD323B, 0xE3061AE7, 0xA39B0FA1, 0x9797F25F, 0xE4444563]
    v, x = 0x7fed7fed, 0xeeeeeeee
    for ch in s.upper().encode():
        v = (v + x) & 0xffffffff
        v ^= (t[(ch >> 4) & 0xf] - t[ch & 0xf]) & 0xffffffff
        x = (x * 33 + v + ch + 3) & 0xffffffff
    return v


NAMES = {sstrhash(n): n for n in TABLES}


def game_dir():
    """The game folder from a character's ForeverTape path (character.json "wow_dir" or "ahcopy"), else the default."""
    for p in sorted(glob.glob(str(ROOT / "_characters" / "*" / "character.json"))):
        try:
            cfg = json.load(open(p, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        w = cfg.get("wow_dir") or str((cfg.get("ah") or {}).get("ahcopy") or cfg.get("ahcopy") or "").split("/Interface/")[0]
        if w and pathlib.Path(w).exists():
            return w
    return DEFAULT_GAME


def cache_path():
    return pathlib.Path(game_dir()) / "Cache" / "ADB" / "enUS" / "DBCache.bin"


def read(path=None):
    """{"path", "build", "written", "records": [(push, table, record_id, valid, size, data)]}; hotfix pushes only."""
    p = pathlib.Path(path) if path else cache_path()
    b = p.read_bytes()
    if b[:4] != b"XFTH":
        raise ValueError(f"{p}: not a DBCache file")
    version, build = struct.unpack_from("<ii", b, 4)
    if version != 9:
        raise ValueError(f"{p}: DBCache version {version}, only 9 is read")
    pos, recs = 44, []
    while pos + 32 <= len(b):
        if b[pos:pos + 4] != b"XFTH":
            raise ValueError(f"{p}: bad record at {pos}")
        _region, push, _uniq, th, rec, size = struct.unpack_from("<iiiIii", b, pos + 4)
        valid = b[pos + 28] == 1
        pos += 32
        if 0 < push < 1_000_000:
            recs.append((push, NAMES.get(th, f"0x{th:08x}"), rec, valid, size, b[pos:pos + size]))
        pos += size
    written = datetime.datetime.fromtimestamp(p.stat().st_mtime).isoformat(timespec="minutes")
    return {"path": str(p), "build": build, "written": written, "records": recs}


def summary(path=None):
    """The cache's newest push, its build and when it was written; None when there is no cache."""
    try:
        c = read(path)
    except (OSError, ValueError):
        return None
    pushes = sorted({r[0] for r in c["records"]})
    return {"build": f"1.60.1.{c['build']}", "written": c["written"], "newest_push": pushes[-1] if pushes else None, "pushes": len(pushes)}


def store_stamp(clone, ref):
    """The newest hotfix push per part of the official simulator's spell store at a commit ({"druid": 114715, ...})."""
    raw = subprocess.run(["git", "-C", str(clone), "show", f"{ref}:assets/db_inputs/spell_store_inputs.json"], check=True,
                         capture_output=True, timeout=300).stdout
    try:
        raw = gzip.decompress(raw)
    except OSError:
        pass
    return json.loads(raw).get("Hotfixes") or {}


def by_push(recs, since=0):
    out = collections.defaultdict(collections.Counter)
    for push, table, *_ in recs:
        if push > since:
            out[push][table] += 1
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--since", type=int, default=0, help="list the pushes above this one, with their tables")
    ap.add_argument("--cache", help="a DBCache.bin (default: the game folder's)")
    a = ap.parse_args(argv)
    c = read(a.cache)
    pushes = sorted({r[0] for r in c["records"]})
    print(f"{c['path']}: build 1.60.1.{c['build']}, written {c['written']}, {len(pushes)} pushes, newest {pushes[-1] if pushes else '-'}")
    for push, tables in sorted(by_push(c["records"], a.since).items()):
        print(f"  {push}: " + ", ".join(f"{t} {n}" for t, n in tables.most_common()))


if __name__ == "__main__":
    main()
