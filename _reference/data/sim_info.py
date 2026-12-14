"""Which raid simulator a record's numbers came from, and how the pages name it (2026-10-22, sim-port: `_reference/sim-port.md`).

Until 2026-10-18 every raid number was simulated with the ElliotWood/Forever fork of wowsims (deleted in the night of 2026-10-17/18);
since then the pipeline runs the official github.com/wowsims/forever. A record's `sim` block (raidsim/run.py) names the checkout it ran
in (`repo`) and the `commit`; records written since 2026-10-22 also carry `simulator` and `client` (the game client the simulator's
spell and item data come from). Older records are read through the commit table below. The renderers print what each record says, so
a page whose numbers are still the fork's says so, and a footer names the client build of the simulation, not only the talent data's.

    import sim_info as SI
    SI.label(rec["sim"])              # "the ElliotWood/Forever fork (deleted 2026-10-18) at 2ce8265 (client 1.60.1.70291)"
    SI.summary([r["sim"] for r in records])
"""
import functools
import os
import pathlib
import re
import subprocess

OFFICIAL, FORK, CLASSIC = "official", "fork", "classic"
NAME = {OFFICIAL: "the official wowsims/forever simulator", FORK: "the ElliotWood/Forever fork (deleted 2026-10-18)",
        CLASSIC: "the upstream wowsims/classic simulator (Classic Era)"}
SHORT = {OFFICIAL: "wowsims/forever", FORK: "ElliotWood/Forever fork", CLASSIC: "wowsims/classic"}
URL = {OFFICIAL: "https://github.com/wowsims/forever", FORK: "https://github.com/ElliotWood/Forever (deleted 2026-10-18)",
       CLASSIC: "https://github.com/wowsims/classic"}
SITE = {OFFICIAL: "https://wowsims.com/forever", FORK: "https://elliotwood.github.io/Forever/forever (gone)", CLASSIC: "https://wowsims.github.io/classic"}
PORT_DATE = "2026-10-18"
# The fork's commits our records name and the client build of their data (setup.py's pin history; CLAUDE.md). b7083fa was marked
# 70425 but carried the 14-15 Oct spell store (audit 2026-10-17 finding 43). 40be98e predates the project's client tracking.
FORK_COMMITS = {"40be98e": None, "b0f0df3": "1.60.1.70205", "2ce8265": "1.60.1.70291", "b7083fa": "1.60.1.70425"}
CLIENT_NOTE = {"b7083fa": "its spell data of 14-15 Oct"}
OFFICIAL_COMMITS = {"09e7398": "1.60.1.70450", "30f67f5": "1.60.1.70450",   # 30f67f5: 2026-10-22 master (mage hotfix of 10-20, items of 10-22)
                    "b90e2b9": "1.60.1.70707",   # b90e2b9: 2026-10-30 master (live client, hotfix pushes 113531/113554; paladin, priest not yet)
                    "54ceac6": "1.60.1.70707",   # 54ceac6: 2026-10-31 master (the paladin and priest ports of push 113554, items of 10-31)
                    "bac92db": "1.60.1.70707",   # bac92db: 2026-11-02 master (same game data; book ranks registered, raid buffs as rank selects at the trainer's rank, Ferocious Bite attack power, Seal of Command, hunter pet attack power, Omen per Hurricane tick)
                    "5ad0894": "1.60.1.70707",   # 5ad0894: 2026-11-03 master (spell data still 70707; the mage's 11-02 notes: Clearcasting kept under Missile Barrage, Arcane Missiles procs Clearcasting (#831); items of 11-03 (#819), warrior Whirlwind/Cleave APL (#818), rogue Riposte/Setup (#802))
                    "d97252f": "1.60.1.70755",   # d97252f: 2026-11-03 master (the paladin on 70755: Vengeance 5 stacks, Two-Handed Weapon Specialization on Holy, Holy Shield Rank 4 (#834); the druid's Poised (#836), the mage's Missile Barrage tooltip (#833), items of 11-03 (#832, #837); the other classes' spell data still 70707)
                    "02bd77c": "1.60.1.70755",   # 02bd77c: 2026-11-03 master (the warrior on 70755 up to hotfix push 113583: Fury tree rework, Flurry, Slam (#841); the priest's push 113578 (#835))
                    "6ee3c30": "1.60.1.70755",   # 6ee3c30: 2026-11-04 master (the rogue rework of pushes 113351/113483 on 70755 up to 113583 (#840, #849): Mutilate capstone, Shank with Venom, Boot Knife and Flash of Steel, Poised; not modelled: Death Mark, Quick Getaway, Camouflage)
                    "7c3453f": "1.60.1.70755",   # 7c3453f: 2026-11-04 master (the shaman's 11-02 notes from push 113596: Lava Burst and Elemental Mastery out, Call of Thunder, Lightning Mastery (#839, #846, #847); the hunter's live hotfix shot buffs and push 113578 (#824); per-target execute phases and target death (#826); items of 11-04 (#844))
                    "92c4c35": "1.60.1.70755",   # 92c4c35: 2026-11-04 master (the warlock's 11-02 notes up to push 113600 (#827): Agony, Shadow and Flame, Wrack builds; health costs from base health (#843); rogue poisons' attack-power scaling doubled (#851) and default rotation tuning (#854); warrior rotation and presets (#845); items of 11-04 without the End of Beta event items (#850, #852))
                    "16e8542": "1.60.1.70790",   # 16e8542: 2026-11-06 master (every class, the racials and the items on 70790 up to hotfix push 113715: Chain Lightning 2.5 s, the feral hotfix rows, warrior threat, new warlock and rogue rotations)
                    "ff9babb": "1.60.1.70888",   # ff9babb: 2026-11-10 master (client 70888 with the hotfixes of 2026-11-10: Lightning Overload at 50%, Arcane Concentration split, items; tonight_1110.sh)
                    "2e6e77d": "1.60.1.70938",   # 2e6e77d: 2026-11-16 master (client 70938 with the hotfixes as of 2026-11-16: Stormstrike 100% weapon damage on an 8 s cooldown and Maelstrom Weapon by rank, Wrack, the overload copies, Wild Growth, items; Lacerating Strikes overwrites upstream; tonight_1116.sh)
                    "57df2a7": "1.60.1.71037",   # 57df2a7: 2026-11-23 master (client 71037 with the hotfixes as of 2026-11-22; 626 commits after 2e6e77d: item procs (Masterwork Stormhammer, Barovian Family Sword, Blackhand Doomsaw, Wildheart and Feralheart Raiment), the items on 71037; tonight_1123.sh)
                    "03b1a2c": "1.60.1.71037",   # 03b1a2c: 2026-11-24 master (client 71037 with the hotfixes as of 2026-11-24; 64 commits after 57df2a7: item proc rates from three sweeps (about 50 items), the consumables rework (one elixir per group, scrolls with elixirs, raid buffs overwrite elixirs), Spell Piercing above the baseline only, warrior presets; repin_1124.sh)
                    "496baf7": "1.60.1.71139",   # 496baf7: 2026-12-04 master (client 71139 with the hotfixes as of 2026-12-04: the Balance rework of push 114344, Stamina 15 health above 20 (f56d0f214), Expose Armor removes Sunder Armor (7780b14f1, 9f56a4da1), Improved Tracking only while Track is up (e26d635da); the narrow re-pin of 2026-12-04)
                    "9d41fb0": "1.60.1.71309",   # 9d41fb0: 2026-12-08 master (client 71309 with the hotfixes to push 114836: the class tuning of 2026-12-04 (hunter, rogue, paladin, priest, shaman, druid), pets take Pet Scaling's -20% auto attack damage (EV-0280, demons included by upstream's ruling), creature values regenerated; the December re-pin of 2026-12-08)
                    "3f7c259": "1.60.1.71346",   # 3f7c259: 2026-12-11 master (client 71346, items with the hotfixes as of 2026-12-11: the raids' items; Holy Power 175%, EV-0290; the combined gear run)
                    "9774cb9": "1.60.1.71346",   # 9774cb9: 2026-12-11 08:55 master, the combined gear run's pin (3f7c259 plus Darkmoon Card: Heroism's landings without damage, Rain of Fire's resist)
                    "3e9640d": "1.60.1.71346",   # 3e9640d: 2026-12-14 master, the re-pin of 2026-12-14 (client 71346 tables with the hotfix pushes to 115028: the 71427 client build's talent and spell numbers; #1423 rolls, #1513 boss swing, Molten Core sources out)
                    "14ebe87": "1.60.1.71346"}   # 14ebe87: 2026-12-10 master (client 71346 with the hotfixes to push 114916: pets' auto attack cut -20% -> -17%, Tier 1 4-piece stats, the Shadow 5-piece on Shadow Word: Death, the Hunter 5-piece adds Strider Kick; enchants without a phase-1 source Unknown; Explosive Trap's ground effect its own spell; Touch of the Grave read from its rows; the refresh after the raids opened, 2026-12-10)
# Racials of records written before run.py recorded them (audit 2026-10-18 rows 79 and 96): the final 2ce8265 races of 2026-10-15/16 ran
# race-neutral (WOW_FOREVER_NO_RACIALS=1, HANDOFF.md), the b7083fa confirm runs of 2026-10-16/17 did not (sweep_70425.sh).
RACIALS_BY_COMMIT = {"2ce8265": ("2026-10-15", "off"), "b7083fa": ("2026-10-16", "on")}
DIRS = {"wowsims-forever": OFFICIAL, "wowsims-forever-next": OFFICIAL, "forever-repo": FORK, "forever-upstream": FORK, "classic-repo": CLASSIC}


def display_path(p):
    """A path as the records and reports write it (2026-11-23, the audit session's privacy finding: no account folder in a tracked file):
    the home folder as "~", forward slashes. sim_info.kind reads only a checkout's folder name, which this keeps."""
    if p is None:
        return None
    s = str(p).replace("\\", "/")
    h = str(pathlib.Path.home()).replace("\\", "/")
    return "~" + s[len(h):] if s.lower().startswith(h.lower()) else s


def _tools():
    return pathlib.Path(os.environ.get("WOW_FOREVER_TOOLS", pathlib.Path.home() / ".wow-forever-tools"))


def _git(repo, *args):
    try:
        r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20)
        return r.stdout.strip() if r.returncode == 0 else ""
    except Exception:   # noqa: BLE001 - no git or no clone: fall back to the tables
        return ""


def pin():
    """The pinned simulator commit (raidsim/setup.py GAMES["forever"]["commit"], 7 characters)."""
    m = re.search(r'"forever":\s*\{.*?"commit":\s*"([0-9a-f]{7})', (pathlib.Path(__file__).resolve().parent / "raidsim" / "setup.py")
                  .read_text(encoding="utf-8"), re.S)
    return m.group(1) if m else "?"


def commit_of_date(date):
    """The pin a record of that date ran on when it names no commit (setup.py's pin history): 40be98e until 2026-10-03, b0f0df3 until
    2026-10-08, 2ce8265 until 2026-10-16, b7083fa until the port on 2026-10-18, then the current pin."""
    d = (date or "")[:10]
    for until, c in (("2026-10-03", "40be98e"), ("2026-10-08", "b0f0df3"), ("2026-10-16", "2ce8265"), (PORT_DATE, "b7083fa")):
        if d and d < until:
            return c
    return pin()


@functools.lru_cache(maxsize=None)
def _in_official(commit):
    return bool(commit) and bool(_git(_tools() / "wowsims-forever", "rev-parse", "--verify", "--quiet", f"{commit}^{{commit}}"))


def kind(sim, game=None):
    """official, fork or classic for a record's `sim` block (a dict, or a bare commit string)."""
    sim = sim if isinstance(sim, dict) else {"commit": sim}
    if (game or sim.get("game")) in ("classic-era", "classic"):
        return CLASSIC
    s = (sim.get("simulator") or "").lower()
    if s:
        return OFFICIAL if s.startswith("wowsims/forever") else CLASSIC if "classic" in s else FORK
    d = pathlib.Path(str(sim.get("repo") or "")).name
    if d in DIRS:
        return DIRS[d]
    c = (sim.get("commit") or "")[:7]
    if c in FORK_COMMITS:
        return FORK
    if c in OFFICIAL_COMMITS or _in_official(c):
        return OFFICIAL
    return FORK if (sim.get("date") or "9999")[:10] < PORT_DATE else OFFICIAL


@functools.lru_cache(maxsize=None)
def client_of_checkout(repo):
    """The game client of a checkout's data: the official clone's last spell-store regeneration ("[Spells] Regenerate spelldata from
    1.60.1.70450"), else the fork's assets/db_inputs/forever_client_build.txt; None when neither says."""
    repo = pathlib.Path(repo)
    for rel in ("sim/core/spelldata/spells_auto_gen.go", "assets/database/db.json"):
        m = re.search(r"\b1\.60\.1\.\d{5}\b", _git(repo, "log", "-20", "--format=%s", "--", rel))
        if m:
            return m.group(0)
    f = repo / "assets" / "db_inputs" / "forever_client_build.txt"
    if f.exists():
        m = re.search(r"\b1\.60\.1\.\d{5}\b", f.read_text(encoding="utf-8", errors="replace"))
        if m:
            return m.group(0)
    return None


def client(sim):
    """The client build of a record's simulation, or None."""
    sim = sim if isinstance(sim, dict) else {"commit": sim}
    if sim.get("client"):
        return sim["client"]
    c = (sim.get("commit") or "")[:7]
    if c in FORK_COMMITS:
        return FORK_COMMITS[c]
    if c in OFFICIAL_COMMITS:
        return OFFICIAL_COMMITS[c]
    return None


def client_text(sim, short=False):
    cl = client(sim)
    c = ((sim if isinstance(sim, dict) else {"commit": sim}).get("commit") or "")[:7]
    if not cl:
        return "client not recorded"
    note = CLIENT_NOTE.get(c)
    return f"client {cl[-5:] if short else cl}" + (f", {note}" if note and not short else "")


def racials(sim, date=None):
    """"on", "off" or None (not recorded): the record's own switch (run.py, since 2026-10-18), else RACIALS_BY_COMMIT by date."""
    sim = sim if isinstance(sim, dict) else {"commit": sim}
    if sim.get("racials") in ("on", "off"):
        return sim["racials"]
    c = (sim.get("commit") or "")[:7]
    since, val = RACIALS_BY_COMMIT.get(c, ("9999", None))
    d = (date or sim.get("date") or "")[:10]
    return val if d and d >= since else None


def name(sim, short=False):
    return (SHORT if short else NAME)[kind(sim)]


def label(sim, short=False):
    """"the official wowsims/forever simulator at 09e7398 (client 1.60.1.70450)"; short: "wowsims/forever 09e7398 (client 70450)"."""
    sim = sim if isinstance(sim, dict) else {"commit": sim}
    c = (sim.get("commit") or "?")[:7]
    if short:
        return f"{name(sim, True)} {c} ({client_text(sim, True)})"
    return f"{name(sim)} at {c} ({client_text(sim)})"


def summary(sims, short=False):
    """One phrase for the simulators behind a page's numbers: identical labels once, several joined ("... at 2ce8265 (client ...) and
    at b7083fa (client ...)" when they share a simulator)."""
    seen, by = [], {}
    for s in sims:
        if not s:
            continue
        s = s if isinstance(s, dict) else {"commit": s}
        k = kind(s)
        c = (s.get("commit") or "?")[:7]
        if (k, c) in seen:
            continue
        seen.append((k, c))
        by.setdefault(k, []).append(s)
    if not seen:
        return None
    parts = []
    for k, ss in by.items():
        commits = [f"{(s.get('commit') or '?')[:7]} ({client_text(s, short)})" for s in ss]
        parts.append(f"{SHORT[k] if short else NAME[k]} at " + (", ".join(commits[:-1]) + " and " + commits[-1] if len(commits) > 1 else commits[0]))
    return "; ".join(parts)


def clients(sims):
    """The distinct client builds of a set of records (None for unrecorded ones left out), in order."""
    out = []
    for s in sims:
        cl = client(s) if s else None
        if cl and cl not in out:
            out.append(cl)
    return out


def identity(repo):
    """What run.py records next to the commit (2026-10-22): the simulator and the client build of its data."""
    k = DIRS.get(pathlib.Path(str(repo)).name)
    if not k:
        url = _git(repo, "remote", "get-url", "origin").lower()
        k = OFFICIAL if "wowsims/forever" in url else CLASSIC if "wowsims/classic" in url else FORK
    return {"simulator": {OFFICIAL: "wowsims/forever", FORK: "ElliotWood/Forever", CLASSIC: "wowsims/classic"}[k],
            "client": client_of_checkout(str(repo))}
