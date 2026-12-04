"""Search a raid spec's rotation (the simulator's action priority list, APL) for a better one.

    python _reference/data/raidsim/apl_opt.py mage --spec frost-raid [--rounds 15] [--write]
    python _reference/data/raidsim/apl_opt.py --all [--write]

Local search over the priority list, starting from the rotation the spec uses now (our optimized one when specs.json names
`apl_opt`, else the simulator's): move an action up, to the top or down; drop it; show a hidden one; drop its condition or one
part of an and/or; change a numeric threshold (mana %, seconds, stacks); insert an action taken from the class's other
rotations in the simulator (at the top, in the middle or before the filler). Every candidate runs through the ElliotWood/Forever
simulator with common random numbers (seed 1, `--iterations`) on the spec's tuning builds (our best build and the simulator's best
preset from the last race, or the `--tune` builds), in the setting the spec is ranked in (the training dummy for DPS, the raid
setting for tanks, where the score is the tank value). The best candidates are run again on seed 2 with `--confirm` iterations on
every build the entry lists, and a change is kept only when it wins there by more than `--min-gain` on the tuning builds and costs no
listed build more than `--max-loss` (against the current rotation and against the pass's start). The loop stops when no change wins.
Until 2026-10-07 every candidate ran on every listed build and the score averaged over all of them (see `search`).

With --write: the rotation goes to `_reference/data/raidsim/apls/<class>/<spec>.apl.json` (changed items carry a note), the
search record to `<class>/research/raid/raidsim/<spec>-rotation-search.json`, and specs.json gets `apl_opt` pointing at the file, so the
races, calibrations and rotation pages use it from then on (run.py `apl_path`).
"""
import argparse
import contextlib
import copy
import datetime
import functools
import importlib.util
import json
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "_reference/data"))
import paths  # noqa: E402
sys.path.insert(0, str(HERE))
import raid_signature as SIG  # noqa: E402  (signature spells, user rule 2026-10-22)
import flags_bench as FB  # noqa: E402  (internal sub-actions a rotation must not cast, 2026-11-20)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# this folder's run.py under its own name: render_sim_presets imports the fight lab's run.py as `run`
R = _load("raidrun", HERE / "run.py")


@functools.lru_cache(maxsize=None)
def RSP():
    return _load("render_sim_presets_mod", ROOT / "_reference/data/render_sim_presets.py")

OUT_DIR = HERE / "apls"
CLASS = [None]   # the class being searched (spell_ranks)


# ------------------------------------------------------------------------------------------------ simulator calls
def bench(entry, repo, builds, iterations, seed, setting, tag, extra=None, env=None):
    """{label: result row} for builds [{label, talents, apl_json?, gear_json?}] in one simulator run. The rotation is the setting's own
    (run.py apl_path(entry, repo, setting)): until 2026-10-01 this took the entry's ranking setting, so raid-setting calls of damage
    entries (talent_opt.py --setting raid, fullraid_search.py, setting_audit.py's raid half) ran the dummy rotation in a full raid."""
    cfg = {"class": entry["sim_class"], "race": entry.get("race", "RaceHuman"), "gear": R.sim_path(entry["gear"]), "apl": str(R.apl_path(entry, repo, setting)),
           "spec": entry.get("spec", {}), **R.setting_cfg(entry, setting),
           "profession1": entry.get("profession1", "Engineering"), "profession2": entry.get("profession2", ""),
           "distanceFromTarget": entry.get("distance", 5), "inFrontOfTarget": entry.get("in_front", False), "reactionTimeMs": 200,
           "iterations": iterations, "duration": R.FIGHT, "seed": R.sim_seed(seed), "isTank": entry.get("tank", False), "builds": builds,
           **(extra or {})}   # extra config keys: {"link": true, "api_version": n} makes share links (gear_links.py)
    d = repo / "bench"
    d.mkdir(exist_ok=True)
    import threading
    worker = threading.current_thread() is not threading.main_thread()   # threaded callers (the family polish) get their own file
    p = d / (f"aplopt-{tag}-{os.getpid()}" + (f"-t{threading.get_ident()}" if worker else "") + ".json")
    p.write_text(json.dumps(cfg), encoding="utf-8")
    bench_exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
    # env: switches for this call only (2026-12-03, 3x: upstream_lint.UPSTREAM_RULE for the official side of a parity race)
    r = subprocess.run([str(bench_exe), "--config", str(p), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**os.environ, **env} if env else None)
    if r.returncode:
        raise SystemExit(f"bench failed: {r.stderr[-1500:]}")
    R.check_bench_stderr(r, f"bench {tag}")
    if worker:
        p.unlink(missing_ok=True)
    rows = {}
    for line in r.stdout.splitlines():
        if line.startswith("{"):
            x = json.loads(line)
            rows[x["label"]] = x
    return rows


def value(row, ref, tank):
    """A candidate's result against the current rotation's on the same build: DPS ratio, or tank value for tanks."""
    if not row or row.get("error") or not ref:
        return None
    if tank:
        return R.tank_value(row, ref)
    return (row.get("dps") or 0.0) / (ref.get("dps") or 1.0)


def score(rows, cur, labels, tank):
    vals = [value(rows.get(lab), cur.get(b), tank) for lab, b in labels]
    if any(v is None for v in vals) or not vals:
        return None
    return sum(vals) / len(vals)


# ------------------------------------------------------------------------------------------------ rotation edits
def items(apl):
    return apl.get("priorityList") or []


def text(item, N):
    return ("(hidden) " if item.get("hide") else "") + RSP().action(item.get("action", {}), N)


def const_paths(x, path=()):
    """Paths to every numeric constant ({"const": {"val": "30%"}}) under x."""
    if isinstance(x, dict):
        c = x.get("const")
        if len(x) == 1 and isinstance(c, dict) and isinstance(c.get("val"), str):
            yield path + ("const", "val"), c["val"]
            return
        for k, v in x.items():
            yield from const_paths(v, path + (k,))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from const_paths(v, path + (i,))


def set_path(x, path, v):
    for k in path[:-1]:
        x = x[k]
    x[path[-1]] = v


NUM = re.compile(r"^(-?[0-9]*\.?[0-9]+)(ms|s|%)?$")


def fmt(y, unit):
    s = f"{y:.3f}".rstrip("0").rstrip(".")
    return (s if s not in ("", "-0") else "0") + unit


def const_variants(s):
    m = NUM.match(s.strip())
    if not m:
        return []
    x, unit = float(m.group(1)), m.group(2) or ""
    out = set()
    if unit == "%":
        out |= {x + d for d in (-20, -10, -5, 5, 10, 20) if 0 <= x + d <= 100}
    elif unit in ("s", "ms"):
        step = 1000.0 if unit == "ms" else 1.0
        out |= {x * f for f in (0.0, 0.5, 0.75, 1.5, 2.0)} | {x + d * step for d in (-1.0, -0.5, 0.5, 1.0) if x + d * step >= 0}
    else:
        if x == int(x):
            out |= {x + d for d in (-2, -1, 1, 2) if x + d >= 0}
        out |= {x * f for f in (0.5, 0.75, 1.5, 2.0)}
    return [fmt(y, unit) for y in sorted(out) if fmt(y, unit) != s.strip()]


def mana_ge(x):
    return {"cmp": {"op": "OpGe", "lhs": {"currentManaPercent": {}}, "rhs": {"const": {"val": f"{x}%"}}}}


def mana_lt(x):
    return {"cmp": {"op": "OpLt", "lhs": {"currentManaPercent": {}}, "rhs": {"const": {"val": f"{x}%"}}}}


def time_ge(x):
    return {"cmp": {"op": "OpGe", "lhs": {"remainingTime": {}}, "rhs": {"const": {"val": f"{x}s"}}}}


def add_cond(action, c):
    old = action.get("condition")
    if not old:
        action["condition"] = c
    elif isinstance(old.get("and"), dict):
        old["and"]["vals"] = list(old["and"].get("vals", [])) + [c]
    else:
        action["condition"] = {"and": {"vals": [old, c]}}


CASTS = ("castSpell", "channelSpell", "multidot")


@functools.lru_cache(maxsize=None)
def spell_ranks(cls):
    """{spell id: (name, rank, [(rank, id), ...] of that spell)} from the beta spellbook (forever-spells/<class>.json)."""
    out = {}
    p = ROOT / "_reference/data/forever-spells" / f"{cls}.json"
    if not p.exists():
        return out
    for tab in json.load(open(p, encoding="utf-8")).get("tabs", []):
        for sp in tab.get("spells", []):
            ranks = []
            cooldown = any((r.get("cooldown") or "").strip() for r in sp.get("ranks", []))
            for r in sp.get("ranks", []):
                m = re.search(r"(\d+)", r.get("rank") or "")
                if r.get("id") and m:
                    ranks.append((int(m.group(1)), int(r["id"])))
            ranks.sort()
            for rk, sid in ranks:
                out[sid] = (sp.get("name"), rk, tuple(ranks), cooldown)
    return out


@functools.lru_cache(maxsize=None)
def rank_levels(cls):
    """{spell id: the level the trainer teaches that rank} from the beta spellbook."""
    out = {}
    p = ROOT / "_reference/data/forever-spells" / f"{cls}.json"
    if p.exists():
        for tab in json.load(open(p, encoding="utf-8")).get("tabs", []):
            for sp in tab.get("spells", []):
                for r in sp.get("ranks", []):
                    if r.get("id"):
                        out[int(r["id"])] = int(r.get("level") or 1)
    return out


def rank_level(cls, sid):
    return rank_levels(cls).get(int(sid), 60)


# Class code that reads spell power itself, outside BonusDamage, and stays outside the below-20 rule with a reason (2026-12-03, the
# Delegator's finding 2B): {file: why}. A site with ForeverLowLevel on its line is wrapped (edits.json). Any other site in the checkout
# makes low_level_modelled() False, so the low ranks close again until it is wrapped or listed.
HAND_PRICED_OK = {
    "sim/core/spell_result.go": "BonusDamage itself (wrapped as a whole) and a debug log line",
    "sim/core/unit.go": "GetSpellDamageValue's own body, read through Spell.SpellDamage by the sites above",
    "sim/paladin/seal_of_command.go": "every rank is taught at 20 or above",
    "sim/mage/ice_barrier.go": "an absorb, not damage",
    "sim/mage/defensives.go": "an absorb, not damage",
    "sim/warlock/hellfire.go": "the burn on the caster; Hellfire is taught from 30",
    "sim/warlock/pets.go": "the demons' own stats and Demonic Brand, one rank",
}
_HAND_SITE = re.compile(r"\.SpellDamage\(|GetStat\(stats\.SpellDamage\)|GetSpellDamageValue\(|ownerStats\[stats\.SpellDamage\]")


def hand_priced_unlisted(repo=None):
    """[(file, line, text)]: spell power read by class code outside BonusDamage, neither wrapped with core.ForeverLowLevel nor listed in
    HAND_PRICED_OK, in the simulator checkout (default: the one run.py uses)."""
    import setup as S
    repo = pathlib.Path(repo) if repo else S.checkout("forever")
    out = []
    for f in sorted((repo / "sim").rglob("*.go")):
        rel = f.relative_to(repo).as_posix()
        if rel.endswith("_test.go") or rel in HAND_PRICED_OK or "/spelldata/" in rel or rel.startswith("sim/core/proto/"):
            continue
        for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if _HAND_SITE.search(line) and "ForeverLowLevel" not in line and not line.lstrip().startswith("//") and "func " not in line:
                out.append((rel, i, line.strip()[:140]))
    return out


@functools.lru_cache(maxsize=None)
def _low_level_sites_ok(repo_s):
    bad = hand_priced_unlisted(repo_s or None)
    for rel, i, line in bad:
        print(f"  low-level rule: {rel}:{i} reads spell power outside BonusDamage, unwrapped and unlisted: {line}", file=sys.stderr)
    return not bad


def low_level_modelled(repo=None):
    """Whether the simulator models Classic's below-20 rule (2026-12-03, re-pin prep): our patch
    patches/forever/sim/core/forever_low_level.go is in the patch set, WOW_FOREVER_LOW_LEVEL_PENALTY is not 0, and no class code in the
    checkout reads spell power outside the rule (hand_priced_unlisted; the Delegator's finding 2B). While it holds, a low rank is priced by
    the simulator itself, so the search may offer it and the play check does not fail it."""
    if not (HERE / "patches" / "forever" / "sim" / "core" / "forever_low_level.go").exists() or os.environ.get("WOW_FOREVER_LOW_LEVEL_PENALTY") == "0":
        return False
    return _low_level_sites_ok(str(repo) if repo else "")


def low_ranks(cls, apl):
    """[(part, index, id, level)]: casts of a rank the trainer teaches below level 20 of a spell that has a rank taught at 20 or above
    (a deliberate low rank; single-rank abilities such as Judgement or Bloodrage are not one). The simulator does not model Classic's
    penalty for them (2026-11-20)."""
    import flags_bench as FB
    sr, lv = spell_ranks(cls), rank_levels(cls)
    out = []
    for part, i, sid, tag in FB.casts(apl):
        if sid in sr and lv.get(sid, 60) < 20 and any(lv.get(i2, 0) >= 20 for _, i2 in sr[sid][2]):
            out.append((part, i, sid, lv[sid]))
    return out


def key(item):
    return json.dumps({k: v for k, v in item.items() if k != "notes"}, sort_keys=True)


INSERT_ONLY = [False]   # set by --insert-only (2026-09-29): the spellbook sweep tries only insertions of spells no rotation casts


def neighbors(apl, pool, N):
    """[(description, new apl)] one edit away."""
    out = []
    lst = items(apl)
    vis = [i for i, it in enumerate(lst) if not it.get("hide")]

    def with_list(new, desc):
        a = copy.deepcopy(apl)
        a["priorityList"] = new
        out.append((desc, a))

    for pos, i in (() if INSERT_ONLY[0] else enumerate(vis)):   # --insert-only: skip every edit but the insertions below
        it = lst[i]
        t = text(it, N)
        # drop
        with_list([x for j, x in enumerate(lst) if j != i], f"drop: {t}")
        # move up by one, to the top, down by one (among the shown items)
        if pos > 0:
            j = vis[pos - 1]
            new = list(lst)
            new[i], new[j] = new[j], new[i]
            with_list(new, f"move up above '{text(lst[j], N)}': {t}")
            if pos > 1:
                new = [x for j2, x in enumerate(lst) if j2 != i]
                new.insert(vis[0], it)
                with_list(new, f"move to the top: {t}")
        if pos < len(vis) - 1:
            j = vis[pos + 1]
            new = list(lst)
            new[i], new[j] = new[j], new[i]
            with_list(new, f"move down below '{text(lst[j], N)}': {t}")
        # conditions: drop it, or one part of an and / or
        cond = it.get("action", {}).get("condition")
        if cond:
            new_it = copy.deepcopy(it)
            del new_it["action"]["condition"]
            new = list(lst)
            new[i] = new_it
            with_list(new, f"drop the condition: {t}")
            for op in ("and", "or"):
                vals = (cond.get(op) or {}).get("vals") if isinstance(cond.get(op), dict) else None
                if vals and len(vals) >= 2:
                    for k in range(len(vals)):
                        rest = [v for n, v in enumerate(vals) if n != k]
                        new_it = copy.deepcopy(it)
                        new_it["action"]["condition"] = rest[0] if len(rest) == 1 else {op: {"vals": rest}}
                        new = list(lst)
                        new[i] = new_it
                        with_list(new, f"drop '{RSP().val(vals[k], N)}' from the condition: {t}")
        # thresholds
        for path, s in const_paths(it.get("action", {})):
            for v in const_variants(s):
                new_it = copy.deepcopy(it)
                set_path(new_it["action"], path, v)
                new = list(lst)
                new[i] = new_it
                with_list(new, f"threshold {s} -> {v}: {t}")
    # guards: only with enough mana, only with enough fight left
    for i in (() if INSERT_ONLY[0] else vis):
        it = lst[i]
        kind = next((k for k in it.get("action", {}) if k != "condition"), None)
        if kind not in CASTS + ("sequence", "strictSequence"):
            continue
        t = text(it, N)
        for x in (10, 25, 40, 60):
            new_it = copy.deepcopy(it)
            add_cond(new_it["action"], mana_ge(x))
            new = list(lst)
            new[i] = new_it
            with_list(new, f"only above {x}% mana: {t}")
        for x in (3, 6, 10, 20):
            new_it = copy.deepcopy(it)
            add_cond(new_it["action"], time_ge(x))
            new = list(lst)
            new[i] = new_it
            with_list(new, f"only with {x}s or more of the fight left: {t}")
    # lower spell ranks: always, or while mana is low (inserted just above the item)
    for i in (() if INSERT_ONLY[0] else vis):
        it = lst[i]
        kind = next((k for k in it.get("action", {}) if k != "condition"), None)
        if kind not in ("castSpell", "channelSpell"):
            continue
        sid = (it["action"][kind].get("spellId") or {}).get("spellId")
        info = spell_ranks(CLASS[0]).get(sid) if sid else None
        if not info:
            continue
        name, rk, ranks, cooldown = info
        # only ranks the trainer teaches at level 20 or above (2026-11-20, the audit session): the simulator gives a rank taught below 20
        # its full spell power coefficient, where Classic's rule cuts it by 3.75% a level below 20 (Smite rank 2, level 6: x0.475), so
        # a low rank won as a mana tool on a model gap; the rule goes in as a simulator patch at the next re-pin, and the low ranks with it
        lower = sorted({r for r in (rk - 1, rk - 2, max(1, rk // 2)) if any(r == x for x, _ in ranks) and r < rk
                        and (low_level_modelled() or rank_level(CLASS[0], next(i2 for x, i2 in ranks if x == r)) >= 20)}, reverse=True)
        for r in lower:
            rid = next(i2 for x, i2 in ranks if x == r)
            low = copy.deepcopy(it)
            # keep the action id's other fields (2026-10-31): Heroic Strike, Cleave, Maul and Raptor Strike are cast as tag 1 (the
            # on-next-swing queue); an untagged rank was cast as an instant extra attack on b90e2b9 (Fury +17%, 32 casts a fight, not 14)
            low["action"][kind]["spellId"] = {**it["action"][kind]["spellId"], "spellId": rid, "rank": r}
            new = list(lst)
            new[i] = low
            with_list(new, f"always rank {r} instead of rank {rk}: {t if False else text(it, N)}")
            if cooldown:
                # a spell with a cooldown: the simulator gives every rank its own cooldown (the game shares it), so a second rank next
                # to the first would be cast twice (Lay on Hands three times a fight, 2026-09-27): only the replacement above
                continue
            for x in (15, 30, 50):
                guard = copy.deepcopy(low)
                add_cond(guard["action"], mana_lt(x))
                new = list(lst)
                new.insert(i, guard)
                with_list(new, f"rank {r} below {x}% mana, above: {text(it, N)}")
    # show a hidden item
    for i, it in (() if INSERT_ONLY[0] else enumerate(lst)):
        if it.get("hide"):
            new_it = copy.deepcopy(it)
            new_it.pop("hide", None)
            new = list(lst)
            new[i] = new_it
            with_list(new, f"show the hidden: {text(new_it, N)}")
    # insert an action from the class's other rotations
    have = {key(x) for x in lst}
    # top, middle, before the filler and (2026-09-29) after everything: a spell used only when nothing else is ready (the traps won there)
    spots = sorted({vis[0] if vis else 0, vis[len(vis) // 2] if vis else 0, vis[-1] if vis else 0, len(lst)})
    for cand in pool:
        if key(cand) in have:
            continue
        for s in spots:
            new = list(lst)
            new.insert(s, copy.deepcopy(cand))
            where = "at the top" if s == (vis[0] if vis else 0) else ("before the filler" if vis and s == vis[-1] else ("at the end" if s == len(lst) else "in the middle"))
            with_list(new, f"insert {where}: {text(cand, N)}")
    seen, uniq = set(), []
    for d, a in out:
        k = json.dumps(a.get("priorityList"), sort_keys=True)
        if k not in seen:
            seen.add(k)
            uniq.append((d, a))
    return uniq


def key_list(apl):
    return json.dumps([key(x) for x in items(apl)])


def sim_base(entry, repo):
    """The entry's base rotation (the simulator's, or our base file), or None when it cannot be read."""
    p = R.sim_path(entry["apl"])
    p = pathlib.Path(p) if pathlib.Path(p).is_absolute() else repo / entry["apl"]
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return None


NOT_COMBAT = ("Teleport", "Revive", "Call of the", "Totemic Recall", "Totemic Projection", "Enchanted Flare", "Confounding Flash",
              "Contingency Plan", "Voice of Truth",
              # 2026-11-19 (the independent audit, D7 and blind spot 6): Dark Sacrifice is a racial the simulator does not know (the priest
              # raid rotations carried a dead line of it); Windfury Totem stays out of the pool for the raid settings' reason: the full
              # raid already holds the totem, so the shaman's own cast adds nothing there, and a caster gains nothing from it. (Until
              # 2026-11-30 this read that the game forbids the Enhancement shaman the totem's benefit with Windfury Weapon on the main
              # hand; Blizzard's hotfix of 2026-11-10 removed that, and client 71139's tooltip no longer says it.)
              "Dark Sacrifice", "Windfury Totem")


def new_spell_pool(cls):
    """Casts of the class's spellbook, the top rank of each: every spell that could deal damage or raise it (2026-09-29, user request
    "make sure we are not missing a spell in a rotation"; until then only the spells the beta spellbook marks new against Classic Era,
    which left Arcane Shot and the hunter's traps untried). Pet abilities, travel, utility and crowd control are left out
    (NOT_COMBAT_SPELLS, and a tooltip must speak of damage, attack power, speed, crit, spell power, armor or mana). A spell with a
    duration ("over N sec") also comes guarded by "only while its dot is not ticking", so a bleed or a dot is not re-cast on every
    GCD. A spell the simulator does not know is dropped from the rotation by its validator, so such a candidate changes nothing."""
    p = ROOT / "_reference/data/forever-spells" / f"{cls}.json"
    if not p.exists():
        return []
    # trainer ranks only (2026-11-19, the audit's H18; trainer_ranks.py): a class book's rank is not the top rank on offer
    tr = HERE / "trainer-ranks.json"
    book = {int(b) for b in json.load(open(tr, encoding="utf-8"))["map"]} if tr.exists() else set()
    out = []
    for tab in json.load(open(p, encoding="utf-8")).get("tabs", []):
        if tab.get("name") == "Pets":
            continue
        for sp in tab.get("spells", []):
            ranks = [r for r in sp.get("ranks", []) if r.get("id") and int(r["id"]) not in book]
            if not ranks or "Passive" in (ranks[-1].get("rank") or "") or (sp.get("name") not in COMBAT_ALLOW
                                                                            and any(sp.get("name", "").startswith(x) for x in NOT_COMBAT + NOT_COMBAT_SPELLS)):
                continue
            text_all = " ".join(str(r.get("text", "")) for r in ranks)
            if not COMBAT_TEXT.search(text_all):
                continue
            top = max(ranks, key=lambda r: (r.get("level") or 0, int(re.search(r"\d+", r.get("rank") or "0").group() or 0) if re.search(r"\d+", r.get("rank") or "") else 0))
            sid = int(top["id"])
            out.append({"action": {"castSpell": {"spellId": {"spellId": sid}}}})
            if re.search(r"over \d+ sec", str(top.get("text", ""))):
                out.append({"action": {"condition": {"not": {"val": {"dotIsActive": {"spellId": {"spellId": sid}}}}},
                                       "castSpell": {"spellId": {"spellId": sid}}}})
            # a lasting debuff or buff ("for 5 min", "for 30 sec": curses, Sunder Armor, marks, armors): a plain cast recasts it on every
            # GCD, so it also comes guarded by "only while its aura is not on the target" and "... not on you" (2026-09-29: a plain Curse
            # of the Elements took a warlock to 0 DPS)
            if re.search(r"for \d+ (sec|min)", str(top.get("text", ""))):
                for unit in ("CurrentTarget", "Self"):
                    out.append({"action": {"condition": {"auraIsInactive": {"sourceUnit": {"type": unit}, "auraId": {"spellId": sid}}},
                                           "castSpell": {"spellId": {"spellId": sid}}}})
    R.queue_tag(out, R.queue_ids(cls))   # Heroic Strike, Cleave, Maul, Raptor Strike: cast through the queue (run.QUEUE_SPELLS)
    return out


def point_blank_ids(cls):
    """Spell ids whose tooltip reaches only enemies near the caster ("within 10 yards", "nearby", "in a cone", "in front of the caster"):
    the spellbook sweep of 2026-09-29 kept Blast Wave and Cone of Cold for a mage standing 20 yards away, where they cannot reach."""
    p = ROOT / "_reference/data/forever-spells" / f"{cls}.json"
    out = set()
    for tab in (json.load(open(p, encoding="utf-8")).get("tabs", []) if p.exists() else []):
        for sp in tab.get("spells", []):
            text = " ".join(str(r.get("text", "")) for r in sp.get("ranks", []))
            if re.search(r"radiates? outward from the caster|enemies within \d+ yards(?! of the (?:target|totem))|in a cone|in front of the caster|"
                         r"around the caster|nearby enemies(?! of the target)(?!.*(?:jump|bounc|chain))", text, re.I) and "Totem" not in sp.get("name", ""):
                out |= {int(r["id"]) for r in sp.get("ranks", []) if r.get("id")}
    return out


# spells no damage rotation should try (travel, summons, crowd control, stealth, resurrection, pet care)
NOT_COMBAT_SPELLS = ("Summon", "Conjure", "Create", "Track", "Find ", "Portal", "Resurrect", "Redemption", "Ancestral Spirit", "Rebirth", "Travel Form",
                     "Aquatic Form", "Ghost Wolf", "Water Walking", "Water Breathing", "Levitate", "Slow Fall", "Unending Breath", "Detect", "Sense",
                     "Eye of", "Far Sight", "Mind Vision", "Beast Lore", "Tame", "Feed Pet", "Dismiss", "Revive Pet", "Mend Pet", "Eyes of the Beast",
                     "Disenchant", "Pick Lock", "Sap", "Distract", "Stealth", "Vanish", "Prowl", "Shadowmeld", "Fade", "Feign Death", "Soulstone",
                     "Ritual", "Enslave", "Banish", "Fear", "Hibernate", "Polymorph", "Shackle", "Mind Control", "Scare", "Turn Undead",
                     "Psychic Scream", "Howl of Terror", "Seduction", "Blind", "Gouge", "Freezing Trap", "Frost Trap", "Scatter Shot", "Repentance")
COMBAT_ALLOW = ("Summon Hawk",)   # damage spells the prefixes above would drop (2026-10-01: Summon Hawk is a Beast Mastery damage talent)
COMBAT_TEXT = re.compile(r"damage|attack power|attack speed|haste|critical|spell power|chance to hit|armor by|mana regen|restores? \d+ mana|increas\w+ (your|all)", re.I)


def inline_refs(apl):
    """The rotation's priority items with its value variables written out and its action groups expanded (2026-10-24 audit: the
    official simulator's rotations define conditions as `valueVariables` and bundle lines in `groups`; the pool copied the lines without
    them, the simulator drops a `variableRef` it cannot find and an and/or then drops that branch, so the rogue lines inserted from them
    read "not V and V and V and not Garrote" and ran as "if Garrote is not on the target"). Items that still name an unknown variable or
    group are left out."""
    var = {v.get("name"): v.get("value") for v in apl.get("valueVariables") or [] if v.get("name")}
    grp = {g.get("name"): g.get("actions") or [] for g in apl.get("groups") or [] if g.get("name")}

    def sub(x, depth=0):
        if isinstance(x, dict):
            if set(x) == {"variableRef"}:
                n = (x["variableRef"] or {}).get("name")
                if n not in var or depth > 8:
                    raise KeyError(n)
                return sub(var[n], depth + 1)
            return {k: sub(v, depth) for k, v in x.items()}
        if isinstance(x, list):
            return [sub(v, depth) for v in x]
        return x

    out = []
    for it in items(apl):
        gref = (it.get("action") or {}).get("groupReference")
        for x in (grp.get((gref or {}).get("groupName"), []) if gref else [it]):
            try:
                out.append(sub(x))
            except KeyError:
                continue
    return out


def class_pool(repo, entry):
    """Every priority item of the class's rotations in the simulator (all its spec folders), hidden or not, shown; variables and
    groups inlined (inline_refs)."""
    cls_dir = repo / "ui/specs" / entry["sim_spec"].split("/")[0]
    pool, seen = [], set()
    for f in sorted(cls_dir.glob("*/apls/*.apl.json")):
        try:
            a = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        for it in inline_refs(a):
            it = {k: v for k, v in it.items() if k not in ("hide", "notes")}
            k = key(it)
            if k not in seen and it.get("action"):
                seen.add(k)
                pool.append(it)
    return pool


BOOK_SPELL = re.compile(r'("spellId"\s*:\s*)(\d+)(\s*,\s*"rank"\s*:\s*\d+)?')


def book_map():
    """{class-book rank id: (the trainer's top rank id, its rank number)} from trainer-ranks.json (2026-11-19, the audit's H18)."""
    tr = HERE / "trainer-ranks.json"
    if not tr.exists():
        return {}
    return {int(b): (v["trainer"], v["trainer_rank"]) for b, v in json.load(open(tr, encoding="utf-8"))["map"].items()}


def book_casts(apl):
    """The class-book rank ids a rotation names anywhere (casts and conditions), as text."""
    mp = book_map()
    return sorted({m.group(2) for m in BOOK_SPELL.finditer(json.dumps(apl)) if int(m.group(2)) in mp})


def trainer_pool(pool):
    """The pool with every class-book rank swapped for the trainer's top rank, casts and conditions alike (2026-11-22, the audit session:
    the simulator's own rotations cast book ranks, and the warrior tank tune of 2026-11-21 inserted Revenge 25288 and Heroic Strike 25286
    from them); duplicates the swap makes are dropped."""
    mp = book_map()

    def sub(m):
        old = int(m.group(2))
        if old not in mp:
            return m.group(0)
        new, rank = mp[old]
        return f"{m.group(1)}{new}" + (re.sub(r"\d+$", str(rank), m.group(3)) if m.group(3) else "")
    out, seen = [], set()
    for c in pool:
        c = json.loads(BOOK_SPELL.sub(sub, json.dumps(c)))
        k = key(c)
        if k not in seen:
            seen.add(k)
            out.append(c)
    return out


def explicit_ids(apl):
    """(kind, id) of every spell and item the rotation casts by name."""
    out = set()

    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in CASTS and isinstance(v, dict) and isinstance(v.get("spellId"), dict):
                    for kind in ("spellId", "itemId"):
                        if v["spellId"].get(kind):
                            out.add((kind, v["spellId"][kind]))
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(apl)
    return out


def cooldown_pool(entry, repo, builds, setting, tag, apls):
    """Explicit casts of the cooldowns the builds use (2026-09-28): every action with no damage of its own that a run of the given
    rotations casts 1 to 4 times a fight (trinkets, potions, racials, Bestial Wrath, Intimidation). `use every other cooldown` is
    all or nothing, so without these the search could only keep or drop the lot: the Beast Mastery dummy rotation dropped it (+3%)
    and with it the mana potion and Bestial Wrath, because Intimidation spent mana for nothing on a dummy. One line per cooldown
    lets the search keep the useful ones."""
    found = {}
    for n, ap in enumerate(apls):
        bl = [{"label": f"{n}|{i}", "talents": b["talents"], "apl_json": ap, **gear_of(b)} for i, b in enumerate(builds)]
        for r in bench(entry, repo, bl, 300, 1, setting, tag + "-cd").values():
            for x in r.get("actions") or []:
                if (x.get("damage") or 0) == 0 and 0 < (x.get("casts") or 0) <= 4:
                    kind = "itemId" if x.get("itemId") else "spellId" if x.get("spellId") else None
                    if kind:
                        found[(kind, x[kind])] = True
    have = set().union(*(explicit_ids(ap) for ap in apls))
    return [{"action": {"castSpell": {"spellId": {kind: i}}}} for kind, i in sorted(found) if (kind, i) not in have]


# ------------------------------------------------------------------------------------------------ targets
def gear_of(b):
    """A tuning build's own gear (bench gear_json), when it carries one."""
    return {"gear_json": b["gear_json"]} if b.get("gear_json") else {}


def tune_builds(path, cls, trees):
    """--tune: builds to tune on, from a JSON list of {label, allocation ({talent: rank} or by tree) or talents, gear (a .gear.json
    path, optional)}, on top of the entry's main builds, which stay protected (2026-10-01: ml_pipeline.py tunes each entry's rotation
    on the talent search's winners in their tier gear; a first version tuned on them alone, so a change could cost the hand drafts)."""
    out = []
    for b in json.load(open(path, encoding="utf-8")):
        al = b.get("allocation")
        if isinstance(al, dict) and al and all(isinstance(v, list) for v in al.values()):
            al = {n: r for items in al.values() for n, r in items}
        t = b.get("talents") or R.talents_string(trees, al)
        g = b.get("gear")
        out.append({"label": b["label"], "talents": t, **({"gear_json": {"items": json.load(open(ROOT / g, encoding="utf-8"))["items"]}, "gear": g} if g else {})})
    return out


def main_builds(cls, spec, entry, repo, trees, where=None, rows_on_base=None):
    """The builds a spec's rotation is tuned on: our best build and the simulator's best preset in the last race, the entry's
    `tune_builds` (builds whose own lines the rotation carries), and since 2026-10-02 every other build of ours the entry lists (the
    pages show them as alternatives; parse builds only in the raid setting): no change may cost any of them more than --max-loss.
    Before, an alternative was unprotected: the 2026-10-01 pass dropped the Frost rotation's Evocation line and cost the 1/13/37 Frost
    build, which has no Arcane mana talents, 6.1%.
    rows_on_base (a fresh tune, 2026-11-20): rows of a race on the base rotation itself (race_on_base), used instead of the last race
    report, which was made under another rotation (search-improvements 0n: frost-raid's fresh tune on upstream's frost rotation had
    read the race of our old rotation and tuned on a 598-DPS build and the Arcane preset)."""
    rep_path = paths.raidsim_dir(cls) / f"{spec}.json"
    tank = bool(entry.get("tank"))
    out = []
    data = {b["id"]: b for b in json.load(open(ROOT / cls / "research/talents/forever/proposed-builds.json", encoding="utf-8"))["builds"]}
    raid = (where or R.setting(entry)) == "raid"
    if rows_on_base is not None or rep_path.exists():
        rep = {"results": rows_on_base} if rows_on_base is not None else json.load(open(rep_path, encoding="utf-8"))
        # 2026-10-09: only builds the entry still lists (the 70291 re-tune of the Frostfire raid rotation was tuned on frostfire-open-raid,
        # removed days before but still in the last race's report, and missed a +1.0% to +2.4% change for every current build)
        rows = [x for x in rep["results"] if x.get("dps") and not x.get("error") and not x["label"].startswith("cand-")
                and (not x["ours"] or x["label"] in entry.get("builds", []))]
        # the full-raid rotation is tuned on the best build in a full raid (the environments run's raid column, what the pages rank on),
        # not on the training dummy's best (2026-10-09: the Frostfire dummy race had the old hand draft level with the 0/29/22 page pick,
        # which leads it by 6% in a full raid)
        env = paths.raidsim_dir(cls) / f"{spec}-environments.json"
        rd = {}
        if raid and not tank and env.exists() and rows_on_base is None:   # a race on the base is in the tune's own setting already
            rd = {x["label"]: (x.get("dps") or {}).get("raid") for x in json.load(open(env, encoding="utf-8")).get("results", [])}
        keyf = (lambda x: (0, x.get("value") or 0)) if tank else (lambda x: (1, rd[x["label"]]) if rd.get(x["label"]) else (0, x["dps"]))
        ours = sorted([x for x in rows if x["ours"]], key=keyf, reverse=True)
        # 2026-10-24 audit: tune on our best build that holds its spec's signature talents (the Assassination rotation had been tuned on
        # assassination-ml-raid, a Backstab build without Mutilate); the others stay protected below
        sig_ok = [x for x in ours if x["label"] not in data or SIG.talents_ok(
            cls, SIG.entry_spec(cls, spec, data[x["label"]]["allocation"], data[x["label"]]), data[x["label"]]["allocation"],
            SIG._entry_trees(cls, spec))]
        ours = sig_ok + [x for x in ours if x not in sig_ok]
        theirs = sorted([x for x in rows if not x["ours"]], key=keyf, reverse=True)
        for x in ours[:1] + theirs[:1]:
            if x.get("talents") and x["talents"] not in {b["talents"] for b in out}:
                out.append({"label": x["label"], "talents": x["talents"]})
    if not out:
        for bid in entry["builds"][:1]:
            out.append({"label": bid, "talents": R.talents_string(trees, R.alloc_of(data[bid]))})
        for pr in R.sim_presets(repo, entry)[:1] if "preset_names" in entry else []:   # a rotation-only tree before its first race
            out.append({"label": pr["label"], "talents": pr["talents"]})
    # the builds below are protected, not tuned on (2026-10-08: an --all pass scored every candidate on every listed build, 6 to 8 builds
    # an entry, several times the work of the two tuning builds; only our best build and the simulator's best preset above are tuned on)
    for bid in entry.get("tune_builds", []):   # builds of another rotation family sharing the entry (2026-09-28: the Arcane Power Frost draft)
        t = R.talents_string(trees, R.alloc_of(data[bid]))
        if t not in {b["talents"] for b in out}:
            out.append({"label": bid, "talents": t, "protect_only": True})
    for bid in entry.get("builds", []):   # every alternative the pages show is protected too
        if bid in data and (raid or not bid.endswith("-parse")):
            t = R.talents_string(trees, R.alloc_of(data[bid]))
            if t not in {b["talents"] for b in out}:
                out.append({"label": bid, "talents": t, "protect_only": True})
    return out


def base_rotation(entry, repo):
    """The entry's base rotation file wherever it lives: the simulator's checkout or our own file (2026-11-19)."""
    return (ROOT / entry["apl"]) if entry["apl"].startswith("_reference/") else (repo / entry["apl"])


def race_on_base(cls, spec, entry, repo, trees, setting, iterations=3000):
    """A fresh tune's own race (2026-11-20, search-improvements 0n): every build of ours the entry lists and the simulator's presets for
    it, on the base rotation, in the tune's setting, 3,000 fights on seed 1, as report rows ({label, talents, dps, ours[, value]}), so
    the tuning builds are the best under the rotation the tune starts from."""
    data = {b["id"]: b for b in json.load(open(ROOT / cls / "research/talents/forever/proposed-builds.json", encoding="utf-8"))["builds"]}
    base = str(base_rotation(entry, repo))
    bl = [{"label": bid, "talents": R.talents_string(trees, R.alloc_of(data[bid])), "apl": base, "ours": True}
          for bid in entry.get("builds", []) if bid in data]
    bl += [{"label": pr["label"], "talents": pr["talents"], "apl": base, "ours": False} for pr in R.sim_presets(repo, entry)]
    seen, uniq = set(), []
    for b in bl:
        if b["label"] not in seen:
            seen.add(b["label"])
            uniq.append(b)
    rows = bench(entry, repo, [{k: v for k, v in b.items() if k != "ours"} for b in uniq], iterations, 1, setting, f"{cls}-{spec}-base")
    out = []
    ref = rows.get(uniq[0]["label"]) if uniq else None
    for b in uniq:
        r = rows.get(b["label"]) or {}
        if r.get("error") or not r.get("dps"):
            continue
        row = {"label": b["label"], "talents": b["talents"], "dps": r["dps"], "ours": b["ours"]}
        if entry.get("tank") and ref:
            row["value"] = R.tank_value(r, ref)
        out.append(row)
    best = sorted(out, key=lambda x: -(x.get("value") or x["dps"]))[:4]
    print(f"  raced on the base ({pathlib.Path(base).name}, {setting}, {iterations} fights): "
          + ", ".join(f"{x['label']} {x.get('value') or x['dps']:.1f}" for x in best), flush=True)
    return out


# ------------------------------------------------------------------------------------------------ signature spells (2026-10-22)
class Signature:
    """The user rule of 2026-10-22 ("make sure that the specs we're testing are actually using the spells for that spec, or else it's
    pointless ... You're testing too much for pure optimizations"; signature_spells.json, raid_signature.py) in the rotation search:
    - structure: no edit may drop or hide a line that casts a required spell of a spec the entry serves (spec_modes.RAID_ENTRY_TREES and
      the specs of the builds it lists or tunes on, hybrids by the build's spec), nor move one below the filler (apl_violation);
    - casts: on every build of a spec with a rule, a required spell the build can cast may not fall under half of its casts under the
      current rotation (a condition that cannot hold, a guard that starves it);
    - core share: no build's core share (the spec's core sources' share of its damage) may fall below min(min_share, its share under the
      current rotation and under the pass's start) - 0.5 points; a rotation already below min_share can only move towards it.
    WOW_FOREVER_SIGNATURE=0 switches it off."""

    def __init__(self, cls, entry_name, entry, builds, repo, trees):
        self.cls, self.on = cls, SIG.enabled()
        data = {b["id"]: b for b in json.load(open(ROOT / cls / "research/talents/forever/proposed-builds.json", encoding="utf-8"))["builds"]}
        self.names = R.spell_names(repo, cls)
        self.spec, self.held = {}, {}
        for bi, b in enumerate(builds):
            flat = SIG.flat_of(R.preset_allocation(trees, b["talents"]))
            self.held[bi] = flat
            self.spec[bi] = SIG.entry_spec(cls, entry_name, flat, data.get(b.get("label")))
        listed = [data[x] for x in entry.get("builds", []) if x in data]
        own = SIG._entry_trees(cls, entry_name)
        import spec_modes as SM
        specs = SIG.entry_specs(cls, entry_name, listed) | {s for s in self.spec.values() if SIG.rule(cls, s) and (not own or SM.rotation_allows(s, own))}
        self.specs = sorted(specs)
        self.req_ids = SIG.required_ids(cls, self.specs, self.names)
        self.known, self.cds = SIG.book_ids(cls)
        self.rejected = {"structure": 0, "casts": 0, "core_share": 0}

    def structural(self, cur, cands):
        """The candidates that keep every required line (the others are counted)."""
        if not self.on or not self.req_ids:
            return cands
        out = [(d, ap) for d, ap in cands if not SIG.apl_violation(cur, ap, self.req_ids, self.cds, self.known)]
        self.rejected["structure"] += len(cands) - len(out)
        return out

    def bad(self, rows, refs, idx):
        """A reason when the candidate's rows (per build index) break the rule against any of the reference row sets, else None."""
        if not self.on:
            return None
        for bi in idx:
            # only builds of the specs the entry serves (a simulator preset of another tree raced here is not protected by this rule)
            rl = SIG.rule(self.cls, self.spec.get(bi)) if self.spec.get(bi) in self.specs else None
            row = rows.get(bi)
            if not rl or not row or not row.get("actions"):
                continue
            can = [s for s in rl["required"] if s not in SIG._talents(self.cls)[0] or self.held[bi].get(s)]
            c1 = SIG.casts_of(row["actions"], self.names)
            cs1 = SIG.core_share(self.cls, self.spec[bi], SIG.shares_of(row["actions"], self.names))
            for ref in refs:
                r0 = ref.get(bi)
                if not r0 or not r0.get("actions"):
                    continue
                why = SIG.cast_drop(SIG.casts_of(r0["actions"], self.names), c1, can)
                if why:
                    self.rejected["casts"] += 1
                    return f"build {bi} ({self.spec[bi]}): {why}"
                cs0 = SIG.core_share(self.cls, self.spec[bi], SIG.shares_of(r0["actions"], self.names))
                if cs0 is not None and cs1 is not None and cs1 < min(rl["min_share"], cs0) - SIG.SHARE_TOL:
                    self.rejected["core_share"] += 1
                    return f"build {bi} ({self.spec[bi]}): core share {cs0:.1%} -> {cs1:.1%} (min {rl['min_share']:.0%})"
                u0, u1 = SIG.cd_use(rl, SIG.casts_of(r0["actions"], self.names)), SIG.cd_use(rl, c1)
                if u0 is not None and u1 is not None and u1 < min(float(rl.get("min_cd_use") or 0.0), u0) - SIG.SHARE_TOL:
                    self.rejected["core_share"] += 1
                    return f"build {bi} ({self.spec[bi]}): cooldown use {u0:.1%} -> {u1:.1%} (min {float(rl['min_cd_use']):.0%})"
        return None

    def record(self):
        return {"specs": self.specs, "required": sorted(self.req_ids), "rejected": dict(self.rejected), "on": self.on}


# ------------------------------------------------------------------------------------------------ search
def internal_casts(entry, repo, trees, setting):
    """(id, tag) pairs the character registers only without SpellFlagAPL, with every talent at full rank (flags_bench.py, 2026-11-20,
    the audit's D12: the simulator's rotation lookup falls back to such a spell without a warning, and the bear's rotation had fired
    Maul's swing damage off the swing timer). Empty, with a warning, when the flags bench is not built in this checkout."""
    full = "-".join("".join(str(t["maxPoints"]) for t in tr["talents"]) for tr in trees)
    try:
        reg = FB.registered(entry, repo, [{"label": "all", "talents": full}], setting).get("all") or {}
    except SystemExit as e:
        print(f"  WARNING: no internal-cast guard ({e})", flush=True)
        return set()
    return {k for k, flagged in reg.items() if not flagged}


def no_internal(cands, internal):
    """The candidates whose rotation casts no internal sub-action."""
    if not internal:
        return cands
    return [(d, ap) for d, ap in cands if not any((x[2], x[3]) in internal for x in FB.casts(ap))]


def search(cls, spec, a, repo, N, where=None):
    entry = R.SPECS[cls][spec]
    CLASS[0] = cls
    tank = bool(entry.get("tank"))
    setting = where or R.setting(entry)
    trees = R.load_trees(repo, cls)
    rows_on_base = race_on_base(cls, spec, entry, repo, trees, setting) if getattr(a, "fresh", False) else None
    builds = main_builds(cls, spec, entry, repo, trees, setting, rows_on_base=rows_on_base)
    if getattr(a, "tune", None):   # the given builds first; the entry's main builds stay protected (no change may cost them 0.1% either)
        extra = tune_builds(a.tune, cls, trees)
        builds = extra + [dict(b, protect_only=True) for b in builds if b["talents"] not in {x["talents"] for x in extra}]
    builds = [{k: v for k, v in b.items() if k != "protect_only"} if not b.get("protect_only") else b for b in builds]
    # A build the simulator rejects (2026-10-31: the paladin's stale race report named "sim preset: Twist of Light", a talent string of the
    # tree before hotfix 113554) makes every candidate's score None, and the search ended "no candidates" without trying one: drop it.
    chk = bench(entry, repo, [{"label": str(i), "talents": b["talents"], **gear_of(b)} for i, b in enumerate(builds)], 50, 1, setting, f"{cls}-{spec}-chk")
    bad = [i for i in range(len(builds)) if not chk.get(str(i)) or chk[str(i)].get("error")]
    if bad:
        print(f"  dropped {len(bad)} build(s) the simulator rejects: " + "; ".join(f"{builds[i]['label']} ({(chk.get(str(i)) or {}).get('error', 'no row')})"[:160] for i in bad), flush=True)
        builds = [b for i, b in enumerate(builds) if i not in bad]
    # Tuning builds and protected builds (2026-10-07): candidates are scored on the tuning builds only (the --tune builds, else our best
    # build, the simulator's best preset and the entry's tune_builds) and run on them alone on seed 1; the protected builds (every
    # other build the entry lists) are run only for the confirmed few on seed 2, where no change may cost any build --max-loss against
    # the current rotation or against this pass's start. Before, every candidate ran on every build and the score averaged over all of
    # them: a re-tune of the hunter's bm-raid rotation ran 365 candidates on 6 builds for one round that kept nothing (2 h 17 min),
    # and a gain on the tuned build alone was diluted by the number of protected builds (6 builds: +0.6% on the winner read +0.1%).
    tune_idx = [bi for bi, b in enumerate(builds) if not b.get("protect_only")] or list(range(len(builds)))
    tune_labels = [(bi, bi) for bi in tune_idx]
    # --fresh starts from the entry's base wherever it lives: the simulator's checkout, or our own file (2026-11-19: our copies of the
    # simulator's build-file rotations under apls/<class>/upstream/; the condition had read "not ours", so a fresh tune of an entry with
    # its own base started from the old tuned rotation instead)
    if getattr(a, "fresh", False):
        base_path = base_rotation(entry, repo)
    else:
        base_path = R.apl_path(entry, repo, setting)
    base = json.load(open(base_path, encoding="utf-8"))
    internal = internal_casts(entry, repo, trees, setting)
    bad_base = [x for x in FB.casts(base) if (x[2], x[3]) in internal]
    if bad_base:
        raise SystemExit(f"{base_path.name} casts spells the simulator registers only as internal sub-actions (flags_bench.py; the audit's "
                         f"D12): {', '.join(f'{p}[{i}] {sid} tag {t}' for p, i, sid, t in bad_base)}: fix the rotation before tuning it")
    books = book_casts(base)
    if books:
        raise SystemExit(f"{base_path.name} casts class-book ranks ({', '.join(books)}): map them with trainer_ranks.py --apply before tuning")
    pool = trainer_pool(class_pool(repo, entry))
    tag = f"{cls}-{spec}"
    sim_apl = sim_base(entry, repo)
    cds = cooldown_pool(entry, repo, builds, setting, tag, [base] + ([sim_apl] if sim_apl and key_list(sim_apl) != key_list(base) else []))
    pool += [c for c in cds if key(c) not in {key(x) for x in pool}]
    have_ids = explicit_ids({"priorityList": pool}) | explicit_ids(base)
    news = [c for c in new_spell_pool(cls) if ("spellId", c["action"]["castSpell"]["spellId"]["spellId"]) not in have_ids]
    if entry.get("distance", 5) > 8:   # a caster at range: no point-blank spells (the simulator does not range-check Blast Wave or Cone of Cold)
        pb = point_blank_ids(cls)
        news = [c for c in news if c["action"]["castSpell"]["spellId"]["spellId"] not in pb]
    pool += news
    if INSERT_ONLY[0]:
        pool = news
    pool = [c for c in pool if not any((x[2], x[3]) in internal for x in FB.casts({"priorityList": [c]}))]
    print(f"== {cls} {spec}: {len(items(base))} actions from {base_path.name}, {len(pool)} pool actions ({len(cds)} cooldowns, {len(news)} spellbook spells), tuned on "
          + ", ".join(builds[bi]["label"] for bi in tune_idx)
          + (("; protected: " + ", ".join(b["label"] for bi, b in enumerate(builds) if bi not in tune_idx)) if len(tune_idx) < len(builds) else "")
          + f" ({setting}{', tank value' if tank else ''})", flush=True)

    def run_set(apls, iterations, seed, which=None):
        """{"<candidate>|<build>": row} for the candidate rotations on the builds `which` (indices; default every build)."""
        idx = list(range(len(builds))) if which is None else which
        bl = [{"label": f"{ci}|{bi}", "talents": builds[bi]["talents"], "apl_json": ap, **gear_of(builds[bi])} for ci, ap in enumerate(apls) for bi in idx]
        return bench(entry, repo, bl, iterations, seed, setting, tag)

    def per_build(rows, ci):
        return {bi: rows.get(f"{ci}|{bi}") for bi in range(len(builds))}

    sig = Signature(cls, spec, entry, builds, repo, trees)
    if sig.on and sig.req_ids:
        print(f"  signature spells kept ({', '.join(sig.specs)}): {', '.join(sorted(sig.req_ids))}", flush=True)

    cur = base
    cur1 = per_build(run_set([cur], a.iterations, 1), 0)
    start_rows = {1: cur1, 2: per_build(run_set([cur], a.confirm, 2), 0)}
    log = []
    for rnd in range(1, a.rounds + 1):
        cands = no_internal(sig.structural(cur, neighbors(cur, pool, N)), internal)
        rows = run_set([ap for _, ap in cands], a.iterations, 1, tune_idx)
        scored = []
        for ci, (d, ap) in enumerate(cands):
            sc = score({bi: r for bi, r in per_build(rows, ci).items()}, cur1, tune_labels, tank)
            if sc is not None and sc > 1 + a.screen_gain and sig.bad(per_build(rows, ci), [cur1], tune_idx):
                continue   # a signature spell starved or the core share down (counted in sig.rejected)
            if sc is not None:
                scored.append((sc, ci, d, ap))
        scored.sort(key=lambda x: -x[0])
        top = [x for x in scored if x[0] > 1 + a.screen_gain][: a.top]
        if not top and a.lookahead and scored:
            # no single edit wins: expand the best few one step further (two edits that only pay together)
            seeds_ = scored[: a.lookahead]
            pairs = []
            for sc_a, ci_a, d_a, ap_a in seeds_:
                for d_b, ap_b in no_internal(sig.structural(cur, neighbors(ap_a, pool, N)), internal):
                    pairs.append((f"{d_a} + {d_b}", ap_b))
            prow = run_set([ap for _, ap in pairs], a.iterations, 1, tune_idx)
            ps = []
            for ci, (d, ap) in enumerate(pairs):
                sc = score(per_build(prow, ci), cur1, tune_labels, tank)
                if sc is not None and sc > 1 + a.screen_gain and sig.bad(per_build(prow, ci), [cur1], tune_idx):
                    continue
                if sc is not None:
                    ps.append((sc, ci, d, ap))
            ps.sort(key=lambda x: -x[0])
            top = [x for x in ps if x[0] > 1 + a.screen_gain][: a.top]
            if top:
                print(f"  round {rnd}: no single edit ahead; {len(pairs)} two-edit candidates, {len(top)} ahead on seed 1", flush=True)
        if not top:
            print(f"  round {rnd}: {len(cands)} candidates, none ahead on seed 1 (best {scored[0][0] - 1:+.2%}: {scored[0][2][:110]})" if scored else f"  round {rnd}: no candidates", flush=True)
            break
        conf = run_set([cur] + [x[3] for x in top], a.confirm, 2)
        ref2 = per_build(conf, 0)
        best = None
        for k, (sc1, ci, d, ap) in enumerate(top, start=1):
            rows_k = per_build(conf, k)
            sc2 = score(rows_k, ref2, tune_labels, tank)
            # a change must not cost any of the builds (a preset's gain cannot pay for our build's loss), neither against the current
            # rotation nor against this pass's start (so kept changes cannot wear a protected build down round by round)
            worst = min((value(rows_k.get(bi), ref2.get(bi), tank) or 0.0) for bi in range(len(builds)))
            worst0 = min((value(rows_k.get(bi), start_rows[2].get(bi), tank) or 0.0) for bi in range(len(builds)))
            if worst < 1 - a.max_loss or worst0 < 1 - a.max_loss:
                continue
            why = sig.bad(rows_k, [ref2, start_rows[2]], range(len(builds)))   # every build, the protected ones too
            if why:
                print(f"  round {rnd}: the signature rule rejects '{d[:90]}': {why}", flush=True)
                continue
            if sc2 is not None and (best is None or sc2 > best[0]):
                best = (sc2, sc1, d, ap)
        if not best or best[0] <= 1 + a.min_gain:
            print(f"  round {rnd}: {len(cands)} candidates, {len(top)} ahead on seed 1, none confirmed on seed 2 (best {best[0] - 1 if best else 0:+.2%})", flush=True)
            break
        sc2, sc1, d, ap = best
        log.append({"round": rnd, "change": d, "gain_seed1": sc1 - 1, "gain_seed2": sc2 - 1, "candidates": len(cands)})
        print(f"  round {rnd}: {d[:150]}  ({sc1 - 1:+.2%} seed 1, {sc2 - 1:+.2%} seed 2; {len(cands)} candidates)", flush=True)
        cur = ap
        cur1 = per_build(run_set([cur], a.iterations, 1), 0)
    # final check on a third seed, in the setting searched
    final = {}
    for st in [setting]:
        extra = [sim_apl] if sim_apl is not None and key_list(sim_apl) != key_list(base) else []
        rows = run_set([base, cur] + extra, a.confirm, 3)
        final[st] = {b["label"]: {"before": (rows.get(f"0|{bi}") or {}).get("dps"), "after": (rows.get(f"1|{bi}") or {}).get("dps"),
                                   "base": (rows.get(f"{2 if extra else 0}|{bi}") or {}).get("dps"),
                                   "before_value": 1.0 if tank else None,
                                   "after_value": R.tank_value(rows.get(f"1|{bi}"), rows.get(f"0|{bi}")) if tank and rows.get(f"1|{bi}") and rows.get(f"0|{bi}") else None,
                                   "oom_before": (rows.get(f"0|{bi}") or {}).get("oom_seconds"), "oom_after": (rows.get(f"1|{bi}") or {}).get("oom_seconds")}
                     for bi, b in enumerate(builds)}
    for st, rows in final.items():
        for lab, v in rows.items():
            if v["before"] and v["after"]:
                print(f"  {st:6s} {lab[:44]:44s} {v['before']:8.1f} -> {v['after']:8.1f} DPS ({v['after'] / v['before'] - 1:+.2%})"
                      + (f", tank value {v['after_value']:.3f}" if v.get("after_value") else ""), flush=True)
    return {"class": cls, "spec": spec, "date": datetime.date.today().isoformat(), "commit": R.git_commit(repo), "setting": setting, "tank": tank,
            "simulator_apl": entry["apl"],
            "start": str(base_path.relative_to(repo) if str(base_path).startswith(str(repo)) else base_path.relative_to(ROOT)),
            "builds": [{k: v for k, v in b.items() if k != "gear_json"} for b in builds], "tuned_on": [builds[bi]["label"] for bi in tune_idx], "iterations": a.iterations, "confirm": a.confirm, "changes": log, "final": final,
            "signature": sig.record()}, base, cur


def write(cls, spec, rec, base, cur, N):
    OUT_DIR.joinpath(cls).mkdir(parents=True, exist_ok=True)
    entry = R.SPECS[cls][spec]
    k = R.apl_key(entry, rec["setting"])
    out = OUT_DIR / cls / (f"{spec}.apl.json" if k == "apl_opt" else f"{spec}-raid.apl.json")
    started_from_ours = str(R.apl_path(entry, R.repo_path(__import__("argparse").Namespace(repo=None)), rec["setting"])).startswith(str(ROOT))
    if not rec["changes"] and not started_from_ours:
        # nothing beat the simulator's rotation: keep it (no copy, no apl_opt key); the record says the search found nothing
        rep = paths.raidsim_dir(cls) / f"{spec}-rotation-search.json"
        allrec = json.load(open(rep, encoding="utf-8")) if rep.exists() else {}
        if "changes" in allrec:
            allrec = {allrec.get("setting", "dummy"): allrec}
        allrec[rec["setting"]] = rec
        rep.write_text(json.dumps(allrec, indent=1), encoding="utf-8")
        print(f"  no change beat the simulator's rotation ({rec['setting']}): kept it; recorded in {rep.relative_to(ROOT)}", flush=True)
        return
    rep = paths.raidsim_dir(cls) / f"{spec}-rotation-search.json"
    allrec = json.load(open(rep, encoding="utf-8")) if rep.exists() else {}
    if "changes" in allrec:   # an older single-setting record
        allrec = {allrec.get("setting", "dummy"): allrec}
    prior = allrec.get(rec["setting"])
    if started_from_ours and prior and prior.get("changes"):
        # a later pass from our tuned rotation (2026-09-28: the bench's potion fix): the changes accumulate, and the third-seed
        # check compares the entry's base rotation (run again now) with the final one
        n0, p0 = len(prior["changes"]), prior.get("passes", 1)
        rec = dict(rec, start=prior.get("start", rec["start"]), first_date=prior.get("first_date", prior.get("date")), passes=p0 + 1,
                   changes=[dict(c, **{"pass": c.get("pass", 1)}) for c in prior["changes"]]
                   + [dict(c, round=n0 + c["round"], **{"pass": p0 + 1}) for c in rec["changes"]])
        for rows in rec["final"].values():
            for v in rows.values():
                if v.get("base"):
                    v["before"] = v["base"]
    if rec["changes"]:
        # note the items that differ from the starting rotation
        before = {key(x) for x in items(base)}
        for it in items(cur):
            if key(it) not in before:
                it["notes"] = f"apl_opt {rec['date']}: changed or added by the rotation search (see {spec}-rotation-search.json)"
    out.write_text(json.dumps(cur, indent=1), encoding="utf-8")
    allrec[rec["setting"]] = rec
    rep.write_text(json.dumps(allrec, indent=1), encoding="utf-8")
    # specs.json: point the spec at our rotation for this kind of setting (text edit keeps the file's layout)
    sp = HERE / "specs.json"
    with specs_lock():   # several searches may run at once (one per class): read and write specs.json under a lock
        _point_specs(sp, cls, spec, k, out)
    print(f"  wrote {out.relative_to(ROOT)} and {rep.relative_to(ROOT)}", flush=True)


@contextlib.contextmanager
def specs_lock():
    """An exclusive lock on specs.json.lock (Linux and Windows: filelock.py), so searches of different classes can run in parallel."""
    from filelock import locked
    with locked(HERE / "specs.json.lock"):
        yield


def _point_specs(sp, cls, spec, k, out):
    s = sp.read_text(encoding="utf-8")
    rel = out.relative_to(ROOT).as_posix()
    data = json.loads(s)
    block = re.search(r'"' + re.escape(cls) + r'": \{.*?\n  \}', s, re.S)
    if data[cls][spec].get(k) != rel and block:
        sub = s[block.start():block.end()]
        if f'"{k}": ' in sub.split(f'"{spec}": {{', 1)[1].split('"sim_class"', 1)[0]:
            head, tail = sub.split(f'"{spec}": {{', 1)
            tail = re.sub(r'"' + k + r'": "[^"]*"', f'"{k}": "{rel}"', tail, count=1)
            sub = head + f'"{spec}": {{' + tail
        else:
            m = re.search(r'("' + re.escape(spec) + r'": \{\n(\s+))', sub)
            if not m:
                raise SystemExit(f"specs.json: cannot find the {spec} entry")
            sub = sub[: m.end(1)] + f'"{k}": "{rel}",\n{m.group(2)}' + sub[m.end(1):]
        s = s[: block.start()] + sub + s[block.end():]
        json.loads(s)
        sp.write_text(s, encoding="utf-8")
        R.SPECS[cls][spec][k] = rel


def tuned_on(cls, spec, where, commit):
    """True when the entry's rotation-search record for this setting was written on this simulator commit."""
    f = paths.raidsim_dir(cls) / f"{spec}-rotation-search.json"
    if not f.exists():
        return False
    rec = json.load(open(f, encoding="utf-8"))
    if "changes" in rec:   # an older single-setting record
        rec = {rec.get("setting", "dummy"): rec}
    return str((rec.get(where) or {}).get("commit", "")).startswith(commit)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cls", nargs="?")
    ap.add_argument("--spec")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--rounds", type=int, default=15)
    ap.add_argument("--iterations", type=int, default=3000, help="iterations per candidate and build on seed 1")
    ap.add_argument("--confirm", type=int, default=20000, help="iterations per confirmation run on seed 2 (and the final check on seed 3)")
    ap.add_argument("--top", type=int, default=6, help="candidates confirmed per round")
    ap.add_argument("--screen-gain", type=float, default=0.001, help="gain on seed 1 a candidate needs to be confirmed")
    ap.add_argument("--min-gain", type=float, default=0.0015, help="gain on seed 2 a change needs to be kept")
    ap.add_argument("--lookahead", type=int, default=3, help="when no single edit wins, expand this many of the best one step further (0 = off)")
    ap.add_argument("--max-loss", type=float, default=0.001, help="a change may not cost any tuning build more than this on seed 2")
    ap.add_argument("--fresh", action="store_true", help="start from the simulator's rotation, not our tuned one")
    ap.add_argument("--setting", choices=["dummy", "raid"], help="search only this kind of setting (default: the dummy and the raid for DPS specs, the raid for tanks)")
    ap.add_argument("--repo")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--insert-only", action="store_true", help="try only insertions of spellbook spells the rotation does not cast (the sweep of 2026-09-29)")
    ap.add_argument("--tune", help="JSON list of builds to tune on instead of the last race's best (see tune_builds)")
    ap.add_argument("--skip-commit", help="skip an entry and setting whose rotation-search record was written on this simulator commit "
                                          "(a restarted --all pass, 2026-10-08)")
    a = ap.parse_args()
    INSERT_ONLY[0] = a.insert_only
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=a.repo))
    N = RSP().Names(repo)
    todo = [(c, s) for c, sp in R.SPECS.items() if not c.startswith("_") and isinstance(sp, dict) for s in sp if isinstance(sp[s], dict) and "apl" in sp[s]] if a.all else [(a.cls, a.spec)]
    for cls, spec in todo:
        entry = R.SPECS[cls][spec]
        wheres = [a.setting] if a.setting else (["raid"] if entry.get("tank") else ["dummy", "raid"])
        for where in wheres:
            if a.skip_commit and tuned_on(cls, spec, where, a.skip_commit):
                print(f"== {cls} {spec} ({where}): already tuned on {a.skip_commit}, skipped", flush=True)
                continue
            rec, base, cur = search(cls, spec, a, repo, N, where)
            if a.write:
                write(cls, spec, rec, base, cur, N)


if __name__ == "__main__":
    main()
