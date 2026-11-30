"""The buffs, debuffs and consumables our bench configs send, against the pinned simulator (2026-11-23; a gate of the re-pin, next to
spec_check.py, which reads the entries' `spec` fragments only).

Why: the 57df2a7a5 races stopped a minute after they started. Upstream's d09b43130 (2026-11-20) had made Debuffs.judgement_of_the_crusader
a TristateEffect, and run.py's buff ladder still sent true; the bench died in the environments run, after the race. Nothing had read the
buff and debuff values our settings send, nor the consumables, which the bench leaves out with a note on stderr and no failure.

What it checks, for every damage, tank and showcase entry of specs.json in every setting run.py builds (dummy, dummy-surplus, every ladder
step, raid, max, none):
- buffs_on / debuffs_on: the field exists in the pinned proto/buffs.proto (proto name, JSON name or the bench's fieldAliases) and the
  value has a kind foreverbench's setField takes (a bool field: true/false or a number; an enum: a number or one of its value names;
  an int32: a number or true/false; a double: a number);
- buffs_off / debuffs_off / never_buffs: the field exists (the bench dies on an unknown one; checked here before a run);
- consumables: every key is one foreverbench reads (its legacyConsumables switch), and every id is in the simulator's catalogue
  (assets/database/db.json "consumables", which core.GetConsumableByID serves; imbue ids through legacyImbueItems first). The bench
  leaves out an unknown key or id with a note on stderr and runs on, so here it fails.
- the fork's switches and ids (2026-11-30, the step-2 pause): listed per entry with what each becomes, from the bench's legacyItems and
  legacyImbueItems: goblinSapper maps to nothing (an explosive is never in a page number), dragonbreathChili to 12217 in extra_ids, a
  fork imbue id to its item. The official lists elixirIds / extraIds are checked id by id.

    python _reference/data/raidsim/config_check.py [--repo PATH]     exit 1 on any failure
"""
import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import run as R  # noqa: E402

BENCH = HERE / "foreverbench" / "main.go"
SETTINGS = ["dummy", "dummy-surplus", "raid", "max", "none"] + [f"ladder-{g}" for g, _, _ in R.LADDER]
BUFF_MSGS, DEBUFF_MSGS = ("RaidBuffs", "PartyBuffs", "IndividualBuffs"), ("Debuffs",)
CHILI = "dragonbreathChili"


def camel(s):
    return re.sub(r"_(\w)", lambda m: m.group(1).upper(), s)


def proto_fields(repo):
    """{message: {field: type}} of proto/buffs.proto and {enum: {value names}} of buffs.proto and common.proto."""
    buffs = (repo / "proto/buffs.proto").read_text(encoding="utf-8")
    common = (repo / "proto/common.proto").read_text(encoding="utf-8")
    enums = {m.group(1): set(re.findall(r"(\w+)\s*=\s*\d+", m.group(2))) for m in re.finditer(r"enum (\w+) \{(.*?)\}", buffs + common, re.S)}
    fields = {}
    for m in re.finditer(r"message (\w+) \{(.*?)\n\}", buffs, re.S):
        for f in re.finditer(r"^\s*(\w+)\s+(\w+)\s*=\s*\d+;", m.group(2), re.M):
            fields.setdefault(m.group(1), {})[f.group(2)] = f.group(1)
    return fields, enums


def bench_tables():
    """The bench's fieldAliases, its consumable keys and legacyImbueItems, read from foreverbench/main.go."""
    src = BENCH.read_text(encoding="utf-8")
    al = re.search(r"var fieldAliases = map\[string\]string\{(.*?)\n\}", src, re.S)
    aliases = dict(re.findall(r'"(\w+)":\s*"(\w+)"', al.group(1))) if al else {}
    sw = re.search(r"for k := range m \{\s*switch k \{\s*case (.*?):", src, re.S)
    keys = set(re.findall(r'"(\w+)"', sw.group(1))) if sw else set()
    im = re.search(r"var legacyImbueItems = map\[int32\]int32\{(.*?)\n\}", src, re.S)
    imbues = {int(a): int(b) for a, b in re.findall(r"(\d+)\s*:\s*(\d+)", im.group(1))} if im else {}
    li = re.search(r"var legacyItems = map\[string\]int32\{(.*?)\n\}", src, re.S)
    legacy = {k: int(v) for k, v in re.findall(r'"(\w+)":\s*(\d+)', li.group(1))} if li else {}
    if not keys:
        raise SystemExit(f"config_check: the consumable key list was not found in {BENCH}")
    return aliases, keys, imbues, legacy


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", default=None, help="the simulator checkout (default: the pinned clone)")
    a = ap.parse_args()
    R.set_game("forever")
    repo = pathlib.Path(R.repo_path(argparse.Namespace(repo=a.repo)))
    fields, enums = proto_fields(repo)
    aliases, keys, imbues, legacy = bench_tables()
    catalogue = {int(c["id"]): c for c in json.load(open(repo / "assets/database/db.json", encoding="utf-8")).get("consumables", [])}

    def find(name, msgs):
        for msg in msgs:
            for n, t in fields.get(msg, {}).items():
                if name in (n, camel(n)) or aliases.get(name) == n:
                    return msg, n, t
        return None

    def takes(t, v):
        if t == "bool":
            return isinstance(v, (bool, int, float))
        if t == "int32":
            return isinstance(v, (bool, int, float))
        if t == "double":
            return isinstance(v, (int, float)) and not isinstance(v, bool)
        if t in enums:
            return (isinstance(v, (int, float)) and not isinstance(v, bool)) or (isinstance(v, str) and v in enums[t])
        return False   # a message-typed field: the bench's setField takes none

    fails, notes, checked = set(), {}, 0
    legacy_seen = {}   # entry -> the fork's keys and ids and what each becomes
    for cls, ents in R.SPECS.items():
        if not isinstance(ents, dict):
            continue
        for ename, e in ents.items():
            if not isinstance(e, dict):
                continue
            where = f"{cls}/{ename}"
            for s in SETTINGS:
                cfg = R.setting_cfg(e, s)
                for key, msgs in (("buffs_on", BUFF_MSGS), ("debuffs_on", DEBUFF_MSGS)):
                    for n, v in (cfg.get(key) or {}).items():
                        checked += 1
                        f = find(n, msgs)
                        if not f:
                            fails.add(f"{where} {s} {key}: {n} is no {'/'.join(msgs)} field")
                        elif not takes(f[2], v):
                            fails.add(f"{where} {s} {key}: {n}={json.dumps(v)}, but {f[0]}.{f[1]} is {f[2]}"
                                      + (f" ({', '.join(sorted(enums[f[2]]))})" if f[2] in enums else ""))
                for key, msgs in (("buffs_off", BUFF_MSGS), ("debuffs_off", DEBUFF_MSGS)):
                    for n in cfg.get(key) or []:
                        checked += 1
                        if not find(n, msgs):
                            fails.add(f"{where} {s} {key}: {n} is no {'/'.join(msgs)} field")
            for n in e.get("never_buffs") or []:
                checked += 1
                if not find(n, BUFF_MSGS + DEBUFF_MSGS):
                    fails.add(f"{where} never_buffs: {n} is no buff or debuff field")
            for k, v in (e.get("consumables") or {}).items():
                checked += 1
                if k not in keys:
                    fails.add(f"{where} consumables: {k} is no field the bench reads (it would be left out)")
                    continue
                if isinstance(v, list) and k in ("elixirIds", "extraIds"):   # the official lists (2026-11-30)
                    for x in v:
                        if not isinstance(x, int) or int(x) not in catalogue:
                            fails.add(f"{where} consumables: {k} {x} is not in the simulator's catalogue (the bench would leave it out)")
                    continue
                if isinstance(v, bool):
                    # (2026-11-30, the step-2 pause) a fork switch: listed per entry with what it becomes (legacyItems); goblinSapper
                    # maps to nothing (an explosive is never in a page number), dragonbreathChili to 12217 in extra_ids
                    iid = legacy.get(k, 0) if v else 0
                    legacy_seen.setdefault(where, []).append(f"{k}={json.dumps(v)} -> " + (f"item {iid}" if iid else "dropped"))
                elif isinstance(v, (int, float)):
                    iid = imbues.get(int(v), int(v))
                    if iid != int(v):
                        legacy_seen.setdefault(where, []).append(f"{k}={int(v)} (the fork's id) -> item {iid}")
                else:
                    fails.add(f"{where} consumables: {k}={json.dumps(v)} is no item id")
                    continue
                if iid and iid not in catalogue:
                    fails.add(f"{where} consumables: {k} {iid} is not in the simulator's catalogue (the bench would leave it out)")
    for k, v in R.MANA_SURPLUS.items():
        for n, x in v.items():
            checked += 1
            f = find(n, BUFF_MSGS if k == "buffs" else DEBUFF_MSGS)
            if not f or not takes(f[2], x):
                fails.add(f"run.MANA_SURPLUS {k}: {n}={json.dumps(x)} ({f[0] + '.' + f[1] + ' is ' + f[2] if f else 'no field'})")
    print(f"config_check: {checked} buff, debuff and consumable values of {sum(isinstance(x, dict) for c in R.SPECS.values() if isinstance(c, dict) for x in c.values())} "
          f"entries against {repo.name} ({len(catalogue)} consumables in the catalogue)")
    for where, items in sorted(legacy_seen.items()):
        print(f"  legacy keys {where}: " + "; ".join(items))
    for f in sorted(fails):
        print("  FAIL", f)
    print("config_check:", "FAIL" if fails else "ok", f"({len(fails)} failures)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
