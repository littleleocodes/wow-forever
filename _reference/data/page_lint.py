"""Page audit (2026-11-07, user: "constantly be auditing the GitHub pages for the classes ... make sure that any talent tree calculator links
are up to date with the builds"). Reads the class pages the way a player does and lists what would mislead one:

    python _reference/data/page_lint.py [classes] [--pushed] [--live] [--write]

  links      a relative link on a player page that leads nowhere;
  talents    a talentsforever.com link whose version label is not the one our talent order follows, whose digits make no legal build, or
             that differs from the link of the build the same line names (the page is behind its build);
  guide      a by-level guide whose build is not the one its spec page leads with;
  build      a talent a spec page's guide names that the page's lead build does not take (a guide left behind by its build);
  dead       a talent of a spec page's build that only improves spells or forms the page never uses, with no word on why it is there;
  free       a raid page's build holding points a measured filler pass moved at no loss and that were never applied (a stat talent such
             as parry passes the text rule above but does nothing for a damage dealer the boss never attacks);
  keys       a key whose spell on the hand-written keybinds page differs from the guide's keys block at 60;
  steps      a "How to play" line of a leveling page that leveling-steps.json no longer holds;
  macros     a macro on a keybinds or macro page that casts something the class cannot have;
  names      a bold name on a player page that is no spell, talent or known word of any class (a removed talent keeps turning up here);
  coverage   a recommended leveling spec without a by-level guide or a class without a keybinds page.

--pushed reads origin/main instead of the working tree: what the player sees on GitHub. --live also asks the outside world:
talentsforever.com's code version and talent order against render_start_here.TF_CODE_VERSION and our data, the simulator's upstream
master against the pin, and the client build of Blizzard's UI mirror against our data build (a new patch shows up here first).
--write puts the report in _reference/page-lint.md (generated). rebuild.py's regen step runs it. Exit code 0 always: it reports.

Why --live matters: the site moved from code version 7 to 12 between 2026-10-17 and 11-04 and our label stayed at 7; the site read our
digits in the old order and 216 of 330 links opened other talents, among them every mage, paladin and rogue link.
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE / "fightlab"), str(HERE / "scorer"), str(HERE)]
import level_guides as LG  # noqa: E402
import render_start_here as RS  # noqa: E402
import spec_modes as SM  # noqa: E402
import data_build as DB  # noqa: E402

TF = re.compile(r"https://talentsforever\.com/([a-z]+)/60/([0-9-]*?)-(\d+)(?![0-9-])")
LINK = re.compile(r"\]\(([^)#\s]+?\.md)(#[^)]*)?\)")
BOLD = re.compile(r"\*\*([A-Z][A-Za-z':-]+(?: (?:of|the|and|on|to|in|[A-Z][A-Za-z':-]+)){0,4})\*\*")
WORDS = {"Keys to set", "Your keys in this stage", "The trainer teaches", "New ranks to buy", "Talents", "What to press", "If the fight goes wrong", "The build",
         "Recommended", "Level by level", "Keybinds", "Signature spells", "Bar", "Rank", "Spec", "Note", "Open", "Advanced", "How to play", "Rotation", "Build",
         "Caveats", "Damage", "Tanking", "Healing", "Wand", "Melee", "Attack", "Auto Shot", "Shadow Trance", "Clearcasting"}
USER_AGENT = {"User-Agent": "wow-forever-page-lint"}


class Tree:
    """The pages: the working tree, or origin/main with --pushed."""

    def __init__(self, pushed):
        self.ref = "origin/main" if pushed else None
        if pushed:
            names = subprocess.run(["git", "ls-tree", "-r", "--name-only", "origin/main"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout
            self.names = set(names.splitlines())

    def exists(self, p):
        return p in self.names if self.ref else (ROOT / p).exists()

    def list(self, folder):
        if self.ref:
            return sorted(n for n in self.names if n.startswith(folder + "/") and n.count("/") == folder.count("/") + 1 and n.endswith(".md"))
        return sorted(q.relative_to(ROOT).as_posix() for q in (ROOT / folder).glob("*.md"))

    def text(self, p):
        if self.ref:
            return subprocess.run(["git", "show", f"{self.ref}:{p}"], cwd=ROOT, capture_output=True).stdout.decode("utf-8", "replace")
        return (ROOT / p).read_text(encoding="utf-8")


def talents(cls):
    return json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8"))["trees"]


def legal(cls, body):
    """None, or why the digits are no legal build in today's order."""
    total = 0
    trees = talents(cls)
    parts = body.split("-")
    if len(parts) > len(trees):
        return f"{len(parts)} segments"
    for s, tr in zip(parts, trees):
        ts = tr["talents"]
        if len(s) > len(ts):
            return f"more digits than the {tr['name']} tree has talents"
        per = {}
        for c, t in zip(s, ts):
            d = int(c)
            if d > t["maxRank"]:
                return f"{t['name']} {d} over its {t['maxRank']} ranks"
            per[t["row"]] = per.get(t["row"], 0) + d
            total += d
        for c, t in zip(s, ts):
            if int(c) and sum(v for r, v in per.items() if r < t["row"]) < 5 * t["row"]:
                return f"{t['name']} above its tier"
    return f"{total} points" if total > 51 else None


def builds(tree, cls):
    d = json.loads(tree.text(f"{cls}/research/talents/forever/proposed-builds.json"))
    return {b["id"]: b for b in (d["builds"] if isinstance(d, dict) else d)}


def body_of(cls, b):
    return TF.match(RS.tf_link(cls, RS.flat(b))).group(2)


def known_names():
    names = set(WORDS)
    for cls in SM.CLASSES:
        names |= set(LG.book(cls))
        names |= {t["name"] for tr in talents(cls) for t in tr["talents"]}
        names |= {tr["name"] for tr in talents(cls)}
    for v in SM.HYBRID_NAMES.values():
        names |= {x for x in (v if isinstance(v, tuple) else (v,)) if isinstance(x, str)}
        for x in (v if isinstance(v, tuple) else (v,)):
            if isinstance(x, dict):
                names |= {y for y in x.values() if isinstance(y, str) and len(y) < 30}
    return names


def check_links(tree, cls, out):
    pages = tree.list(f"{cls}/leveling") + tree.list(f"{cls}/raid") + tree.list(f"{cls}/pvp") + [f"{cls}/README.md"]   # pvp/: 2026-11-18
    for p in pages:
        for m in LINK.finditer(tree.text(p)):
            link = m.group(1)
            if link.startswith("http"):
                continue
            target = pathlib.PurePosixPath(p).parent / link
            parts = []
            for seg in target.parts:
                if seg == "..":
                    parts.pop()
                else:
                    parts.append(seg)
            if not tree.exists("/".join(parts)):
                out.append(("links", cls, f"{p}: `{link}` leads nowhere"))
    return pages


def check_talents(tree, cls, pages, out):
    bs = builds(tree, cls)
    n = 0
    for p in pages:
        for line in tree.text(p).splitlines():
            for m in TF.finditer(line):
                c, body, ver = m.group(1), m.group(2), m.group(3)
                n += 1
                if c not in SM.CLASSES:
                    continue
                if ver != RS.TF_CODE_VERSION:
                    out.append(("talents", cls, f"{p}: a link says version {ver}, our order is version {RS.TF_CODE_VERSION}"))
                    continue
                why = legal(c, body)
                if why:
                    out.append(("talents", cls, f"{p}: `{body}`: {why}"))
                ids = re.findall(r"builds/([a-z0-9-]+)\.md", line)
                if len(ids) == 1 and ids[0] in bs and c == cls and body_of(cls, bs[ids[0]]) != body:
                    out.append(("talents", cls, f"{p}: the link beside {ids[0]} is not that build's (`{body}`, the build `{body_of(cls, bs[ids[0]])}`)"))
    return n


def check_guides(tree, cls, out):
    data = LG.load(cls)
    if not data:
        out.append(("coverage", cls, "no by-level guide yet"))
        return
    if not tree.exists(f"{cls}/leveling/keybinds.md"):
        out.append(("coverage", cls, "no keybinds page"))
    for g in LG.own_guides(data):   # a guide by reference (same_as, 2026-11-21) has no page of its own
        slug = SM.spec_slug(cls, g["spec"])
        page, guide = f"{cls}/leveling/{slug}.md", f"{cls}/leveling/{LG.page_name(cls, g['spec'])}"
        if not tree.exists(guide):
            out.append(("coverage", cls, f"{guide} is missing"))
            continue
        lead = re.search(r"\*\*\[[^\]]*\]\([^)]*builds/([a-z0-9-]+)\.md\)\*\*.*?(https://talentsforever\.com/\S+?)\)", tree.text(page)) if tree.exists(page) else None
        mine = TF.search(tree.text(guide))
        if lead and mine and TF.search(lead.group(2)) and TF.search(lead.group(2)).group(2) != mine.group(2):
            out.append(("guide", cls, f"{guide} teaches `{mine.group(2)}`, {page} leads with {lead.group(1)} `{TF.search(lead.group(2)).group(2)}`"))
        if g is data["guides"][0]:   # the keybinds page is written for the class's first guide; other specs keep their own keys (2026-11-07)
            check_keys(tree, cls, g, out)


def check_keys(tree, cls, g, out):
    p = f"{cls}/leveling/keybinds.md"
    if not tree.exists(p) or not g.get("keys"):
        return
    rows, lines, suffix = {}, {}, ""
    bar = False
    for line in tree.text(p).splitlines():
        if line.startswith("## "):
            bar = line.startswith("## Bar")
            suffix = " (prowling)" if "prowling" in line else " (bear)" if "Bear Form" in line else " (cat)" if "Cat Form" in line else ""
        m = re.match(r"\| ([^|]+?) \| ([^|]*?) \|", line)
        if bar and m and m.group(1) not in ("Key", "---"):
            for k in re.split(r", ", m.group(1)):
                k = re.sub(r" \(.*side button\)", "", k).strip()
                rows[k + suffix if not k.startswith("Shift") else k] = m.group(2)
                lines[k + suffix if not k.startswith("Shift") else k] = line
    for k in LG.key_slots(g["keys"]):
        key = k["key"]
        if key not in rows:
            continue
        have = rows[key]
        binds = sorted(k["binds"], key=lambda b: b["from"])
        if not binds:
            # (2026-12-09) a page built on another build of the class says in the row that the guide's build leaves the key free
            # (the mage page, built on Arcane-Frost: "Free with the Frost build")
            free_here = re.search(r"Free with the " + re.escape(str(g.get("spec") or "")) + r" build", lines.get(key, ""))
            if have.strip() and not have.strip().startswith("Free") and not free_here:
                out.append(("keys", cls, f"{key}: free in the guide, `{have[:50]}` on the keybinds page"))
            continue
        last = binds[-1].get("spell") or binds[-1].get("text")
        if have.strip() == "Free":
            out.append(("keys", cls, f"{key}: {last} in the guide, free on the keybinds page"))
        elif binds[-1].get("spell") and last not in have and not any((b.get("spell") or "") in have for b in binds):
            out.append(("keys", cls, f"{key}: {last} in the guide, `{have[:50]}` on the keybinds page"))


def check_macros(tree, cls, out):
    for p in (f"{cls}/leveling/keybinds.md", f"{cls}/macros.md"):
        if tree.exists(p):
            check_macro_page(tree, cls, p, out)
    if not tree.exists(f"{cls}/macros.md"):
        out.append(("coverage", cls, "no macro page"))


# Racials a macro may cast (the class books hold none). Names as the check reads them, "!" removed: Eureka! is the Gnome's
# (2026-11-08, user: a macro so they use it more).
RACIALS = {"Eureka", "Stoneform", "Blood Fury", "Berserking"}


def check_macro_page(tree, cls, p, out):
    book = set(LG.book(cls)) | {t["name"] for tr in talents(cls) for t in tr["talents"]} | {"Attack", "Shoot", "Auto Shot"} | RACIALS
    fence = False
    for line in tree.text(p).splitlines():
        if line.startswith("```"):
            fence = not fence
            continue
        if not fence:
            continue
        m = re.match(r"(/cast|/castsequence|#showtooltip)\s+(.*)", line)
        if not m or not m.group(2):
            continue
        text = re.sub(r"\[[^\]]*\]", "", re.sub(r"reset=\S+", "", m.group(2))).replace("!", "")
        for name in (x.strip() for x in re.split(r"[,;]", text)):
            if name and name not in book:
                out.append(("macros", cls, f"`{line}`: {name} is no {cls} spell or talent"))


def check_steps(tree, cls, pages, out):
    """The "How to play" list of a leveling page against leveling-steps.json: a page left behind by a corrected rotation."""
    steps = json.loads(tree.text("_reference/data/leveling-steps.json") or "{}").get(cls, {})   # the same tree as the pages (--pushed)
    allowed = {x for v in steps.values() for k in ("before", "steps", "between") for x in v.get(k) or []}
    # render_modes drops "(if your build has it)" after a talent the page's build takes (2026-12-09, the Delegator's read G34)
    allowed |= {re.sub(r"(\*\*[^*]+\*\*) \(if your build has it\)", r"\1", x) for x in allowed}
    # and drops a step's later clauses that name a talent the build lacks (2026-12-09, the second read of G34)
    import itertools
    for x in list(allowed):
        parts = x.split("; ")
        for keep in itertools.product((True, False), repeat=min(len(parts) - 1, 6)):
            y = "; ".join([parts[0]] + [c for c, k in zip(parts[1:], keep) if k])
            allowed.add(y if y.endswith((".", ")", ":")) else y.rstrip(",;") + ".")
    for p in pages:
        if "/leveling/" not in p or p.endswith(("README.md", "keybinds.md", "-by-level.md")):
            continue
        m = re.search(r"## How to play(.*?)(?=\n## )", tree.text(p), re.S)
        for ln in (m.group(1).splitlines() if m else []):
            line = re.sub(r"^(\d+\.|-)\s+", "", ln).strip()
            if re.match(r"^(\d+\.|-)\s", ln) and len(line) > 25 and line not in allowed:
                out.append(("steps", cls, f"{p}: `{line[:90]}` is not in leveling-steps.json"))


NEGATE = ("no ", "without", "not ", "lacks", "skip", "instead of", "unlike", "never", "nor ", "other builds", "drop",
          # another player's talent ("a feral druid's Leader of the Pack", 2026-11-09)
          "druid's ", "shaman's ", "paladin's ", "priest's ", "mage's ", "warrior's ", "rogue's ", "hunter's ", "warlock's ")
NEGATE_AFTER = ("is not in", "are not in", "isn't", "aren't", "not taken", "lacks", "does not take", "doesn't take", "is missing",
                "are missing", "not in this build", "not in the build", "the build skips", "this build skips", "a build that takes",
                "builds that take", "if your build has")


WORDNUM = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5"}
# "**Holy Power** (five ranks)", "**Totemic Focus** (5 points, ...)", "this build's 5 points in **Naturalist**", "two ranks of **X**"
# (a level path, "(1 rank at 23, all 3 by 53)", is no claim about the build at 60)
RANK_SAID = re.compile(r"\*\*(?P<n1>[^*]+)\*\* \((?P<k1>\d|one|two|three|four|five) (?:points?|ranks?)\b(?! at \d)"
                       r"|\b(?P<k2>\d|one|two|three|four|five) (?:points?|ranks?) (?:in|of) \*\*(?P<n2>[^*]+)\*\*", re.I)


def check_build(tree, cls, pages, out):
    """A talent the spec page's guide ("Why this rotation" / "How to heal") names in bold that the page's lead build does not take,
    unless the words before it say so (no, without, not, lacks, never ...). Found 2026-11-07: the Retribution leveling guide of 10-25
    still taught Holy Conduit and talent levels of an older build while the page led with 12/9/30."""
    trees = talents(cls)
    tnames = {t["name"] for tr in trees for t in tr["talents"]}
    for p in pages:
        if not re.match(rf"{cls}/(leveling|raid)/[a-z0-9-]+\.md$", p) or p.endswith(("README.md", "keybinds.md", "-by-level.md")):
            continue
        text = tree.text(p)
        m = TF.search(text)
        sec = re.search(r"## (Why this rotation|How to heal)(.*?)(?=\n## |\Z)", text, re.S)
        if not m or not sec:
            continue
        have = {t["name"] for s, tr in zip(m.group(2).split("-"), trees) for c, t in zip(s, tr["talents"]) if c.isdigit() and int(c)}
        # a page that also shows the class's tank build (the druid's bear under "## Tanking" on the Feral page, 2026-11-22): the guide may
        # name that build's talents too (Primal Bite)
        tank = re.search(r"\n## Tanking\n(.*?)(?=\n## |\Z)", text, re.S)
        mt = TF.search(tank.group(1)) if tank else None
        if mt:
            have |= {t["name"] for s, tr in zip(mt.group(2).split("-"), trees) for c, t in zip(s, tr["talents"]) if c.isdigit() and int(c)}
        body = sec.group(2)
        def negated(b):
            if any(k in body[max(0, b.start() - 40):b.start()].lower() for k in NEGATE):
                return True
            # or after it: "Riposte is not in this build", "Setup, which this build lacks" (2026-11-08)
            if any(k in body[b.end():b.end() + 45].lower() for k in NEGATE_AFTER):
                return True
            # 2026-11-09: the sentence it stands in. A list after "has no" / "takes no" / "without" ("This build has no **Riposte**,
            # **Preparation** ... or **Relentless Strikes**"), and a build-membership phrase later in the sentence ("**Eclipse** (each
            # **Wrath** ...) is not in the raid build")
            s0 = max(body.rfind(". ", 0, b.start()), body.rfind("\n", 0, b.start())) + 1
            e = [x for x in (body.find(". ", b.end()), body.find("\n", b.end())) if x >= 0]
            s1 = min(e) if e else len(body)
            before, after = body[s0:b.start()], body[b.end():s1].lower()
            nm = re.search(r"\b(?:has|have|takes|take|with) no\b|\bwithout\b|\bgives up\b|\btakes neither\b", before, re.I)
            if nm and re.fullmatch(r"(?:\s*\*\*[^*]+\*\*\s*(?:,|\bor\b|\band\b)?)*\s*", before[nm.end():]):
                return True
            return any(k in after for k in NEGATE_AFTER + ("never uses", "this rotation never", "not in the raid build", "does not apply",
                                                          "not been simulated"))
        miss = sorted({b.group(1) for b in BOLD.finditer(body) if b.group(1) in tnames and b.group(1) not in have and not negated(b)})
        if miss:
            out.append(("build", cls, f"{p}: the guide names {', '.join(miss)}, which the page's build does not take"))
        # the reverse (2026-11-09): the guide says the build lacks a talent it takes. The Holy paladin raid guide said "This build takes
        # no **Holy Shock**" and "takes neither **Holy Shock** nor **Light's Vigil**" after the deep search's new winner took both
        def says_lacks(b):
            s0 = max(body.rfind(". ", 0, b.start()), body.rfind("\n", 0, b.start())) + 1
            e = [x for x in (body.find(". ", b.end()), body.find("\n", b.end())) if x >= 0]
            before, after = body[s0:b.start()], body[b.end():min(e) if e else len(body)].lower()
            # a condition ("if your build has no ...", "Before 25 you have no **Stormstrike**") is no claim
            if re.search(r"\bif\b|\bwhen\b|\bunless\b|\bbefore\b|\buntil\b", before, re.I):
                return False
            nm = re.search(r"\b(?:takes|take|has|have) (?:no|neither)\b|\bdoes not take\b|\bskips\b", before, re.I)
            if nm and re.fullmatch(r"(?:\s*\*\*[^*]+\*\*\s*(?:,|\bor\b|\band\b|\bnor\b)?)*\s*", before[nm.end():]):
                return True
            return bool(re.match(r"\s*(?:\([^)]*\)\s*)?(?:is|are) not (?:in|taken)|\s*(?:,\s*)?which (?:this|the) build (?:lacks|skips)", after))
        wrong = sorted({b.group(1) for b in BOLD.finditer(body) if b.group(1) in have and says_lacks(b)})
        if wrong:
            out.append(("build", cls, f"{p}: the guide says the build lacks {', '.join(wrong)}, which the page's build takes"))
        # and the points it gives a talent (2026-11-09: a guide that says "four ranks" after the build went to five)
        ranks = {t["name"]: int(c) for s, tr in zip(m.group(2).split("-"), trees) for c, t in zip(s, tr["talents"]) if c.isdigit() and int(c)}
        said = []
        for q in RANK_SAID.finditer(body):
            n, k = (q.group("n1"), q.group("k1")) if q.group("n1") else (q.group("n2"), q.group("k2"))
            k = WORDNUM.get(k.lower(), k)
            if n in ranks and k.isdigit() and int(k) != ranks[n]:
                said.append(f"{n} ({k} said, {ranks[n]} taken)")
        if said:
            out.append(("build", cls, f"{p}: the guide gives {', '.join(sorted(set(said)))}"))


FORMS = {"Bear Form", "Dire Bear Form", "Cat Form", "Moonkin Form", "Travel Form", "Aquatic Form", "Ghost Wolf", "Battle Stance", "Defensive Stance",
         "Berserker Stance", "Stealth", "Shadowform"}
EXPLAINED = ("gate", "filler", "tier point", "to reach", "for the tier")
# a tooltip that also does something general (a stat, every spell, all damage) is no dead talent for a page that skips its named spells
GENERIC = re.compile(r"\ball\b|\byour (?:spells|attacks|abilities|melee|ranged|healing|damage)|\b(?:Intellect|Stamina|Spirit|Strength|Agility|armor|Armor)\b|"
                     r"attack power|spell power|chance to (?:dodge|parry|hit|be hit)|movement speed|damage (?:you deal|done by you|taken)|maximum (?:health|mana)|"
                     r"\binstant(?: cast)? spells\b",   # Mental Agility: "your Smite, Holy Fire, and instant cast spells" (2026-11-09)
                     re.I)


# a spell named only as the condition of a talent's effect is no spell the talent improves (2026-11-22, the Shadow priest's point at 56:
# Power in Light, "Your Smite and Penance spells deal 2% increased damage to targets afflicted with your Holy Fire or Shadow Word: Pain",
# had read as live because Shadow casts Shadow Word: Pain)
CONDITION = re.compile(r"\b(?:afflicted with|affected by|targets? with|under the effects? of|gives your)\s+(?:your\s+)?([^.;]+)", re.I)
# a talent whose effect needs a named spell's critical strike ("Your Shadow Bolt critical strikes increase Shadow damage taken by the
# target"): dead when the build never uses that spell, however general the effect (2026-11-22: the Affliction filler pass had put a point
# in Improved Shadow Bolt, and Nightfall's "gives your Corruption ... a 4% chance" had read its triggers as what it improves)
TRIGGER = re.compile(r"\b[Yy]our ((?:[A-Z][\w':-]*\s?)+?) (?:critical strikes?|critical hits?|crits)\b")


def trigger_names(tip, names):
    """The spells of `names` a tooltip's effect needs to fire (TRIGGER): none used means the talent does nothing."""
    trig = " ".join(m.group(1) for m in TRIGGER.finditer(tip))
    return {n for n in names if re.search(rf"\b{re.escape(n)}\b", trig)}


def improved_names(tip, names):
    """The spells of `names` a tooltip improves: the ones it names outside its condition clauses (a spell named in both stays). When
    every named spell is in such a clause, they are the talent's own spells: the trigger it needs (Rapid Recuperation, "Afflicting a target
    with Serpent Sting allows ...") or the spell it extends (Overgrowth, "targets you may have affected by Entangling Roots"), so all of
    them count, as before."""
    cond = " ".join(m.group(1) for m in CONDITION.finditer(tip))
    outside = CONDITION.sub(" ", tip)
    return {n for n in names if not re.search(rf"\b{re.escape(n)}\b", cond) or re.search(rf"\b{re.escape(n)}\b", outside)} or set(names)


def rank_text(t):
    r = (t.get("ranks") or [""])[-1]
    return r if isinstance(r, str) else (r.get("text") or r.get("description") or "")


# a tooltip naming a family of spells by its last word (Shock, Sting, Totem ...) is about every member: never read it as dead
FAMILY = re.compile(r"\b(?:Shocks?|Stings?|Totems?|Seals?|Blessings?|Curses?|Banes?|Aspects?|Shouts?|Traps?|Wards?|Poisons?|Shots?|Strikes?|Judgements?)\b")
IDLE_LINE = "**Points the fight lab measures at nothing:**"   # the note render_modes writes (2026-11-08); the check reads around it
BOSS_LINE = "**Points with no effect on a boss:**"   # (2026-11-23) the raid pages' note, with each point's trash use


def dead_talents(cls, text, body):
    """The lead build's talents (digits `body`) that do nothing on a page (`text`): [(talent, ranks, tree, spells or None)], spells None
    for a talent ability the page never uses, else the only spells or forms it improves, none of which the page uses. The tooltip's spell
    names are matched with every non-spell talent name cut out first ("Improved Wrath" is no mention of Wrath); a tooltip that also does
    something general (a stat, all spells) is never dead. The page's own note on such points is left out of the reading."""
    trees = talents(cls)
    book = set(LG.book(cls)) | FORMS
    tnames = sorted({t["name"] for tr in trees for t in tr["talents"]} - book, key=len, reverse=True)
    lead = text[:text.find("\n## Other builds")] if "\n## Other builds" in text else text
    lead = "\n".join(ln for ln in lead.splitlines() if IDLE_LINE not in ln and BOSS_LINE not in ln and not ln.startswith("**Taken for raid utility:**"))
    # the talent tables list every talent the build takes (2026-11-09: raid pages got one, S16): a listing is no use of a spell
    lead = re.sub(r"\n## Talents(?: while leveling)?\n.*?(?=\n## |\Z)", "\n", lead, flags=re.S)
    cut = lead
    for n in tnames:
        cut = cut.replace(n, " ")
    prose = "\n".join(ln for ln in lead.splitlines() if "|" not in ln)
    found = []
    for s, tr in zip(body.split("-"), trees):
        for c, t in zip(s, tr["talents"]):
            if not (c.isdigit() and int(c)):
                continue
            if t["name"] in book:   # a talent that grants an ability: the page must use the ability
                if not re.search(rf"\b{re.escape(t['name'])}\b", prose):
                    found.append((t["name"], int(c), tr["name"], None))
                continue
            tip = rank_text(t)
            names = {n for n in book if re.search(rf"\b{re.escape(n)}\b", tip)}
            names -= {n for n in names if any(n != o and n in o for o in names)}   # "Bear Form" inside "Dire Bear Form"
            rest = tip
            for n in names:
                rest = rest.replace(n, " ")
            trig = trigger_names(tip, names)   # its effect needs a spell the page never uses (TRIGGER, 2026-11-22)
            if trig and not any(re.search(rf"\b{re.escape(n)}\b", cut) for n in trig):
                found.append((t["name"], int(c), tr["name"], sorted(trig)))
                continue
            if FAMILY.search(rest):   # "your Shock and Lightning Shield spells": every shock counts (the shaman audit, 2026-11-08)
                continue
            imp = improved_names(tip, names)   # a spell named only as the effect's condition is not what it improves (2026-11-22)
            if imp and not GENERIC.search(rest) and not any(re.search(rf"\b{re.escape(n)}\b", cut) for n in imp):
                found.append((t["name"], int(c), tr["name"], sorted(imp)))
    return found


def classify_dead(cls, body, dead):
    """Why each dead talent is there: {talent: {"free": points removable at no loss of legality, "gate": points that open a deeper talent,
    "opens": the deeper talents}}. Points come off the dead talents one at a time, deepest row first, while the build stays legal (tier
    gating and prerequisites, validate_builds.check_state); the talent a failed removal would break is what the rest opens."""
    import validate_builds as VB
    trees = talents(cls)
    vb = VB.load_forever()[cls]
    state = {tr["name"]: {t["name"]: int(c) for c, t in zip(s, tr["talents"]) if c.isdigit() and int(c)}
             for s, tr in zip(body.split("-"), trees)}
    row = {t["name"]: t["row"] for tr in trees for t in tr["talents"]}
    out = {n: {"free": 0, "gate": r, "opens": set()} for n, r, _, _ in dead}
    tree_of = {n: tr for n, _, tr, _ in dead}
    for n in sorted(out, key=lambda x: -row.get(x, 0)):
        while state[tree_of[n]].get(n, 0) > 0:
            state[tree_of[n]][n] -= 1
            errors = []
            VB.check_state(vb, {t: {k: v for k, v in a.items() if v} for t, a in state.items()}, "x", errors)
            if errors:
                state[tree_of[n]][n] += 1
                for e in errors:
                    m = re.search(r": (.+?) \(tier \d+\) needs", e) or re.search(r": (.+?) requires ", e)
                    if m:
                        out[n]["opens"].add(m.group(1))
                break
            out[n]["free"] += 1
            out[n]["gate"] -= 1
    return out


def raid_utility(cls, name):
    """Why a raid build keeps a talent its rotation never uses, when the raid filler audit's utility tags give one (2026-11-09: the feral
    raid page called Feral Charge, the filler audit's interrupt, a point that does nothing): its interrupt, or its threat cut."""
    t = next((x for tr in talents(cls) for x in tr["talents"] if x["name"] == name), None)
    txt = rank_text(t) if t else ""
    if re.search(r"losing casting time|pushback|lose (?:.* )?casting time", txt, re.I):   # Martyrdom's Focused Casting (2026-11-21:
        return "its protection from pushback"                                            # it had read "its interrupt")
    if re.search(r"\binterrupt", txt, re.I):
        return "its interrupt"
    if re.search(r"threat generated by your", txt, re.I):
        return "its threat cut"
    return None


def check_dead(tree, cls, pages, out):
    """A talent of a spec page's lead build that only improves spells or forms the page never uses, or a talent ability it never uses
    (2026-11-08, user: "the resto druid talent spec says to take Improved Wrath. Why would that ever be a thing? ... Check things like that
    constantly"). Gate points (they open a deeper talent) pass when the page's "Points that do nothing" note names them; free points are
    always a finding: the build should spend them on something."""
    bs = builds(tree, cls)
    for p in pages:
        if not re.match(rf"{cls}/(leveling|raid)/[a-z0-9-]+\.md$", p) or p.endswith(("README.md", "keybinds.md", "-by-level.md")):
            continue
        text = tree.text(p)
        m = TF.search(text)
        if not m:
            continue
        lead = text[:text.find("\n## Other builds")] if "\n## Other builds" in text else text
        lead_id = next(iter(re.findall(r"builds/([a-z0-9-]+)\.md", lead)), None)
        if "/leveling/" in p and lead_id and any("raid_path_leveling" in n for n in (bs.get(lead_id) or {}).get("notes", [])):
            continue   # a healer's or tank's leveling page levels in its raid build (user decision 2026-09-30): its raid page is checked
        dead = dead_talents(cls, text, m.group(2))
        # 2026-11-21 (the audit session's B13): a talent does nothing only when a removal run says so (zero_talents.py, the source
        # render_modes.idle_note writes from); the tooltip reading alone had called Trueshot Aura and the cat's Sharpened Claws dead
        import zero_talents as ZT
        if lead_id:
            lb = bs.get(lead_id) or {}
            if "/raid/" in p:
                zero = ZT.raid(cls, lead_id)
            else:
                zero = ZT.leveling(cls, p.rsplit("/", 1)[-1][:-3], lb.get("order"), build=lead_id)
            dead = [d for d in dead if d[0] in zero]
        if not dead:
            continue
        why = classify_dead(cls, m.group(2), dead)
        noted = IDLE_LINE in lead or BOSS_LINE in lead
        for n, r, _, names in dead:
            w = why[n]
            what = "is a talent ability the page never uses" if names is None else f"improves only {', '.join(names)}, which the page never uses"
            if w["free"] and "/raid/" in p and raid_utility(cls, n) and f"**{n}** ({r}) is not in the rotation" in lead:
                continue   # the raid filler audit's utility, and the page says so (render_modes.idle_note)
            if "/raid/" in p and f"**{n}** ({r}; " in lead:
                import trash_tags as TTG   # (2026-12-04) a point that works on trash or has raid value the simulator does not play,
                if TTG.trash_use(cls, n) or TTG.raid_utility(cls, n):   # and the page says so ("on trash: ..."): the play check's (c)
                    continue                                              # credits it (the Delegator's design answer on Balance)
            if w["free"]:
                out.append(("dead", cls, f"{p}: {n} ({r}) {what}; {w['free']} of its points could go elsewhere"))
            elif not noted:
                out.append(("dead", cls, f"{p}: {n} ({r}) {what}; it opens {', '.join(sorted(w['opens'])) or 'a deeper talent'}, and the page does not say so"))


def check_tiers(tree, cls, pages, out):
    """A raid page's tier table: Quests and dungeons <= Pre-BiS <= Raid BiS (every item of a lower tier is allowed in the higher), and
    Raid BiS no lower than the page's standard-set number when raidsim/tier_best.py found that set legal in Raid BiS (2026-11-21, the
    audit session: six pages had Raid BiS below Pre-BiS, four below their own standard set). The record is read from the working tree."""
    import spec_modes as SM
    p = HERE / "raidsim" / "tier-best.json"
    tb = {SM.slug(s): v for s, v in (json.load(open(p, encoding="utf-8")).get(cls) or {}).items()} if p.exists() else {}
    for pg in pages:
        if not re.match(rf"{cls}/raid/[a-z0-9-]+\.md$", pg) or pg.endswith("README.md"):
            continue
        text = tree.text(pg)
        rows = dict(re.findall(r"^\| (Quests and dungeons|Pre-BiS|Raid BiS) \| (\d+) \|", text, re.M))
        vals = [(n, int(rows[n])) for n in ("Quests and dungeons", "Pre-BiS", "Raid BiS") if n in rows]
        for (n1, v1), (n2, v2) in zip(vals, vals[1:]):
            if v2 < v1:
                out.append(("tiers", cls, f"{pg}: {n2} {v2} is below {n1} {v1}, whose items {n2} allows"))
        m = re.search(r"^\| Full raid, 3-minute fight[^|]*\| (\d+) \|", text, re.M)
        rec = tb.get(pg.rsplit("/", 1)[-1][:-3]) or {}
        # the page's standard-set number comes from another run (the race, 3,000 fights) than the tier table (tier_best.py): within 0.5%
        # is the two runs' noise (Retribution 767 against 768, the same set in both)
        if m and "Raid BiS" in rows and (rec.get("standard_legal") or {}).get("bis") and int(rows["Raid BiS"]) < 0.995 * int(m.group(1)):
            out.append(("tiers", cls, f"{pg}: Raid BiS {rows['Raid BiS']} is below the standard set's {m.group(1)}, a set Raid BiS allows"))


def check_gear(tree, cls, out):
    """A raid page's gear table against the set file its tier number comes from (2026-11-22, the audit session's G6: Survival's table was
    gear-links.json of 2026-11-20 while its sets were made again on 2026-11-21, and its Pre-BiS waist, trinket and ranged weapon and four
    Raid BiS items were not the set's). The table is raidsim/gear-links.json (gear_links.py); the set file is the one it names, else the
    spec's ML record's page set (ml_builds.page_gear). Items slot by slot, and enchants where the table records their effect id."""
    import spec_modes as SM
    try:
        links = json.loads(tree.text("_reference/data/raidsim/gear-links.json"))
    except ValueError:
        return
    for v in (links.get("specs") or {}).values():
        if v.get("class") != cls or v.get("role"):
            continue
        try:
            rec = json.loads(tree.text(f"_reference/data/raidsim/ml/{cls}-{SM.slug(v['spec'])}.json"))
        except ValueError:
            rec = {}
        for tier, rows in (v.get("gear") or {}).items():
            g = (rec.get("gear") or {}).get(f"{tier}-raid") or (rec.get("gear") or {}).get(tier) or {}
            path = (v.get("files") or {}).get(tier) or g.get("gear")
            if not path:
                continue
            try:
                items = [x for x in json.loads(tree.text(path)).get("items", []) if x and x.get("id")]
            except ValueError:
                out.append(("gear", cls, f"{v['spec']} {tier}: the set file {path} is missing or unreadable"))
                continue
            name = {"dungeon": "Quests and dungeons", "prebis": "Pre-BiS", "bis": "Raid BiS"}.get(tier, tier)
            have = [r["id"] for r in rows]
            want = [x["id"] for x in items]
            if have != want:
                diff = [r.get("slot", "?") for r, x in zip(rows, items) if r["id"] != x["id"]] or ["the slot count"]
                out.append(("gear", cls, f"{v['spec']} {name}: the gear table (gear-links.json of {links.get('date')}) is not the set file "
                                         f"{path.rsplit('/', 1)[-1]} ({', '.join(diff)}); run raidsim/gear_links.py --write"))
                continue
            ench = [(r.get("slot", "?"), (r.get("enchant") or {}).get("effect"), x.get("enchant")) for r, x in zip(rows, items)
                    if "effect" in (r.get("enchant") or {}) or (x.get("enchant") and not r.get("enchant"))]
            bad = [s for s, a, b in ench if a != b]
            if bad:
                out.append(("gear", cls, f"{v['spec']} {name}: the gear table's enchants are not the set file's ({', '.join(bad)}); run "
                                         f"raidsim/gear_links.py --write"))


def check_tagline(tree, cls, pages, out):
    """A raid page's opening lines (its hybrid line or summary, before "## How to play") that quote a DPS for the page's own build
    ("864 against 836 and 915 DPS", "(802 against 737 DPS ...)") against the page's own full-raid number: more than 2% apart is a stale
    quote (2026-11-22, the audit session: Beast-Survival's tagline said 9% ahead of Survival at 802 against 737 while the page showed
    864 and Survival's pick 915)."""
    for pg in pages:
        if not re.match(rf"{cls}/raid/[a-z0-9-]+\.md$", pg) or pg.endswith("README.md"):
            continue
        text = tree.text(pg)
        m = re.search(r"^\| Full raid, 3-minute fight[^|]*\| (\d+) \|", text, re.M)
        if not m:
            continue
        head = text.split("\n## ", 1)[0]
        own = int(m.group(1))
        for q in re.finditer(r"\b(\d{3,4}(?:\.\d)?) (?:DPS )?against \d", head):
            n = float(q.group(1))
            if abs(n / own - 1) > 0.02:
                out.append(("tagline", cls, f"{pg}: the opening lines quote {q.group(1)} DPS for the page's build; the page's full-raid number "
                                            f"is {own}"))


def lev_ranking(tree, cls):
    """{page slug: (seconds per kill, spec name)} from the class page's leveling ranking: the integer the table shows refined by its
    "behind the fastest" percentage (the fastest row's own number is rounded, so the refinement is at best within half a second)."""
    text = tree.text(f"{cls}/README.md")
    sec = text.split("### Leveling (solo)", 1)[1].split("\n### ", 1)[0] if "### Leveling (solo)" in text else ""
    rows = re.findall(r"^\| \d+ \| \[([^\]]+)\]\(leveling/([a-z0-9-]+)\.md\)[^|]*\| (\d+) \| (fastest|[+-][\d.]+%) \|", sec, re.M)
    fast = next((int(s) for _, _, s, b in rows if b == "fastest"), None)
    out = {}
    for name, slug, s, b in rows:
        v = float(s) if b == "fastest" or fast is None else fast * (1 + float(b.rstrip("%")) / 100)
        out[slug] = (v, name)
    return out


def check_quoted(tree, cls, pages, out):
    """A leveling page's sentence that quotes level-weighted seconds per kill for its own build, or for a sibling spec's page build ("the
    Frost page's (28.5)"), against the class page's ranking: more than a second apart is a stale quote (2026-11-22, the audit session: the
    Arcane-Frost guide still quoted the 2026-11-20 race, 27.9 against Arcane's 27.8 and Frost's 28.5, in the reverse order of the
    ranking the same push carried, 26 / 27 / 27)."""
    rank = lev_ranking(tree, cls)
    if not rank:
        return
    by_name = {name.lower(): slug for slug, (_, name) in rank.items()}
    for pg in pages:
        m = re.match(rf"{cls}/leveling/([a-z0-9-]+)\.md$", pg)
        if not m or m.group(1) in ("README", "keybinds") or m.group(1).endswith("-by-level"):
            continue
        slug = m.group(1)
        text = tree.text(pg).split("\n---\n")[0]
        for sent in re.split(r"(?<=[.;])\s+(?=[A-Z*])", text.replace("\n", " ")):
            if "level-weighted" not in sent:
                continue
            own = (re.search(r"(\d+(?:\.\d)?) against \d+(?:\.\d)? seconds", sent)   # "38 against 27 seconds": the page's own first
                   or re.search(r"(\d+(?:\.\d)?) seconds (?:per|a) kill", sent))
            if own and slug in rank and abs(float(own.group(1)) - rank[slug][0]) > 1.0:
                out.append(("quoted", cls, f"{pg}: quotes {own.group(1)} s a kill level-weighted for its build; the class ranking shows "
                                           f"{rank[slug][0]:.1f}"))
            for nm, v in re.findall(r"the ([A-Z][\w-]*(?: [A-Z][\w-]*)?) page's(?: build)? \(?(\d+(?:\.\d)?)\b", sent):
                s2 = by_name.get(nm.lower())
                if s2 and abs(float(v) - rank[s2][0]) > 1.0:
                    out.append(("quoted", cls, f"{pg}: quotes {v} s a kill for the {nm} page's build; the class ranking shows {rank[s2][0]:.1f}"))


def check_timing(tree, cls, pages, out):
    """A raid page whose list marks a line "(timing: see below)" must explain the timing below it: the page's guide ("## Why this
    rotation" with text, not the rewrite placeholder) or its block of the simulator's named conditions ("**The timing**") (2026-11-20, the
    audit session: the cat's page marked seven of its eight lines and its guide was a placeholder, so Ferocious Bite stood at line 2 with
    no condition at all)."""
    for p in pages:
        if not re.match(rf"{cls}/raid/[a-z0-9-]+\.md$", p) or p.endswith("README.md"):
            continue
        text = tree.text(p)
        if "(timing: see below)" not in text:
            continue
        guide = text.split("## Why this rotation", 1)[1].split("\n## ", 1)[0] if "## Why this rotation" in text else ""
        explained = "**The timing**" in text or (guide.strip() and "Guide being rewritten" not in guide)
        if not explained:
            out.append(("timing", cls, f"{p}: its list says \"(timing: see below)\" and nothing below explains the timing"))


def check_free(tree, cls, pages, out):
    """A raid page's lead build, ours or the simulator's, holding points a measured filler pass moved elsewhere at no loss, not applied
    (2026-11-20, the audit session after the user's question on Deflection in the simulator's Survival build: parry is a general stat, so
    the text rule of check_dead passes it, but a damage dealer the boss never attacks gets nothing from it). Reads raidsim/filler_audit.py's
    records and the credited simulator builds' exact pass (raidsim/credited-fillers.json, its `ok` records): a record whose starting
    allocation is the page's build and whose moves the build does not hold yet. The records are read from the working tree."""
    bs = builds(tree, cls)
    recs = []
    for cred in sorted((HERE / "raidsim").glob("credited-fillers*.json")):   # each exact pass keeps its own record
        for k, x in json.load(open(cred, encoding="utf-8")).items():
            if k.startswith(cls + "/") and x.get("ok"):
                recs.append((k.split("/", 1)[1], x, f"the exact filler pass ({cred.name})"))
    for f in sorted((ROOT / cls / "research" / "raid" / "raidsim").glob("*-fillers-*.json")):
        try:
            x = json.load(open(f, encoding="utf-8"))
        except ValueError:
            continue
        recs.append((x.get("build"), x, f"the filler audit ({f.name})"))

    def flat(al):
        return {n: r for items in (al or {}).values() for n, r in items if r}
    for p in pages:
        if not re.match(rf"{cls}/raid/[a-z0-9-]+\.md$", p) or p.endswith("README.md"):
            continue
        text = tree.text(p)
        lead = text[:text.find("\n## Other builds")] if "\n## Other builds" in text else text
        lead_id = next(iter(re.findall(r"builds/([a-z0-9-]+)\.md", lead)), None)
        b = bs.get(lead_id)
        if not b:
            continue
        have = flat(b.get("allocation"))
        for bid, x, src in recs:
            if bid != lead_id or not x.get("moves") or flat(x.get("start")) != have:
                continue
            mv = "; ".join(f"{m['from']} -> {m['to']}" for m in x["moves"])
            out.append(("free", cls, f"{p}: {lead_id} holds points {src} moved at no loss ({mv}), not applied"))


def check_privacy(out):
    """(2026-11-23, the audit session's privacy finding) every tracked file holding the home folder in a path (C:\\Users\\<account>,
    C:/Users/<account>, /c/Users/<account>, JSON-escaped too). The account name is read at run time and never printed."""
    import subprocess
    acct = pathlib.Path.home().name
    pat = r"users(\\\\|\\|/)+" + re.escape(acct) + r"([^a-z0-9]|$)"   # (POSIX ERE: no \b; case-insensitive below)
    r = subprocess.run(["git", "-C", str(ROOT), "grep", "-I", "-i", "-c", "-E", pat, "--", "."], capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    rows = [ln.rsplit(":", 1) for ln in r.stdout.splitlines() if ":" in ln]
    for f, n in rows[:40]:
        out.append(("privacy", "all", f"{f}: {n} line(s) hold the home folder in a path (write ~/... : sim_info.display_path)"))
    if len(rows) > 40:
        out.append(("privacy", "all", f"... and {len(rows) - 40} more files"))


NOT_SPELL_MARKS = {"PvP",   # (2026-11-23) the gear lists' bold mark of an item only PvP puts in a list (gear_tables.list_rows)
                   "Alliance"}   # (2026-11-24) the faction heading of a gear table whose sets differ by faction (the Horde's gone 2026-12-14)


CONS_HEAD = "## Consumables: raid ready"


def check_money(tree, cls, pages, out):
    """(2026-12-12) A raid spec page carries no money figure outside code blocks (the user, 2026-12-11: "Keep price stuff off"), and its
    gear tables are in the layout of page_layout.py (an old "| Slot | Best | 2nd best | 3rd best |" table means the pass did not run)."""
    import page_layout as PL
    for p in pages:
        if f"{cls}/raid/" not in p or p.endswith(("README.md", "keybinds.md")):
            continue
        text = tree.text(p)
        for n, s in PL.money_hits(text)[:5]:
            out.append(("money", cls, f"{p}:{n}: a money figure ({s.strip()})"))
        # (2026-12-14, the Delegator's cleanup brief, item 2) Alliance only (the user, 2026-12-11): no Horde set section and no Horde
        # wording on a raid page (gear_tables.ONE_SIDE renders the Alliance's words)
        if "<summary>Horde set</summary>" in text or "**Horde**" in text.splitlines():
            out.append(("faction", cls, f"{p}: a Horde set section"))
        hl = [i + 1 for i, ln in enumerate(text.splitlines()) if "Horde" in ln]
        if hl:
            out.append(("faction", cls, f"{p}: Horde wording on line(s) {', '.join(map(str, hl[:6]))}{' ...' if len(hl) > 6 else ''}"))
        if "| Slot | Best | 2nd best | 3rd best |" in text:
            out.append(("layout", cls, f"{p}: a gear table not in the page layout (page_layout.apply)"))
        opened = text.count("<details>") + text.count("<details open>")   # (2026-12-12) "How to play" / "How to heal" open at load
        if opened != text.count("</details>"):
            out.append(("layout", cls, f"{p}: {opened} folds opened, {text.count('</details>')} closed"))


PIX_OK = re.compile(r"Pix Xizzix, Booty Bay, \d+ Tarnished Undermine Reals|Pix Xizzix sells it in Booty Bay for \d+ Tarnished Undermine Reals")


def check_currency(tree, cls, pages, out):
    """(2026-12-14, the user through the Delegator: "It's said they are sold for gold but they all cost a different currency", then "Show
    the amount of reals needed for those items") every Pix Xizzix source on a page names the Reals and their amount: "Pix Xizzix, Booty
    Bay, 100 Tarnished Undermine Reals" (gear_tables.currency_words), or a flask recipe's "Pix Xizzix sells it in Booty Bay for 50
    Tarnished Undermine Reals". A currency amount is not a gold price: check_money's rule stays for gold and the auction house."""
    for p in pages:
        if not p.endswith(".md"):
            continue
        text = tree.text(p)
        bad = [n for n, ln in enumerate(text.splitlines(), 1)
               for m in re.finditer("Pix Xizzix", ln) if not PIX_OK.match(ln, m.start()) and not PIX_OK.search(ln[max(0, m.start() - 60):m.start() + 90])]
        if bad:
            out.append(("currency", cls, f"{p}: Pix Xizzix without its Tarnished Undermine Reals amount on line(s) "
                                         f"{', '.join(map(str, bad[:6]))}{' ...' if len(bad) > 6 else ''}"))


LINKED_BY_NAME = ("_reference/dps-rankings.md",)   # (2026-12-14) the rankings page, by name as well
# (2026-12-14, the Delegator) logs and research history a reader can reach, kept as written: their Horde and vendor words are facts of
# their day, not sources a player acts on
LINKED_EXCEPTIONS = {
    "_reference/launch-checklist.md": "log: open launch questions",
    "_reference/wow-forever-overview.md": "research history: the game's races and factions",
    "_reference/page-audit.md": "log: the page findings and their fixes",
    "_reference/search-improvements.md": "log: the search process's changes",
}


def linked_pages(tree):
    """(2026-12-14, the Delegator's hold on the E-lite push: _reference/dps-rankings.md, linked from README.md, still named the Horde and
    Pix Xizzix without the Reals) every .md the top README links outside the class folders (whose pages the class checks read), and the
    rankings page by name."""
    def links(src):
        out = []
        for m in LINK.finditer(tree.text(src)):
            link = m.group(1).split("#", 1)[0]
            if link.startswith("http") or not link.endswith(".md"):
                continue
            parts = []
            for seg in (pathlib.PurePosixPath(src).parent / link).parts:
                if seg == "..":
                    if parts:
                        parts.pop()
                elif seg != ".":
                    parts.append(seg)
            q = "/".join(parts)
            if parts and parts[0] not in SM.CLASSES and tree.exists(q):
                out.append(q)
        return out
    first = set(links("README.md")) | {p for p in LINKED_BY_NAME if tree.exists(p)}
    second = {q for p in first for q in links(p)}   # (2026-12-14, the Delegator) one level further: the pages those link
    return sorted((first | second) - set(LINKED_EXCEPTIONS))


def check_linked(tree, out):
    """The faction and currency rules on the README-linked pages (fatal, as on the raid pages): no Horde wording, every Pix Xizzix
    source with its Tarnished Undermine Reals amount."""
    pages = [p for p in linked_pages(tree) if tree.exists(p)]
    for p in pages:
        hl = [i + 1 for i, ln in enumerate(tree.text(p).splitlines()) if "Horde" in ln]
        if hl:
            out.append(("faction", "all", f"{p}: Horde wording on line(s) {', '.join(map(str, hl[:6]))}{' ...' if len(hl) > 6 else ''}"))
    check_currency(tree, "all", pages, out)
    return pages


ITEM_LINK = re.compile(r"wowhead\.com/forever/item=(\d+)")


def check_side_items(tree, cls, pages, out):
    """(2026-12-14, the Delegator: Helm of Latent Power, a Horde quest's reward, had shown as an Alliance third choice) no item shown on
    a raid page or a README-linked page, as a choice or an alternative, whose only ways are the Horde's (gear_tables.other_side_only).
    Fatal with the faction rule."""
    import gear_tables as GT
    for p in pages:
        if not (f"{cls}/raid/" in p or cls == "all") or not p.endswith(".md"):
            continue
        bad = sorted({int(i) for i in ITEM_LINK.findall(tree.text(p)) if GT.other_side_only(int(i))})
        if bad:
            out.append(("faction", cls, f"{p}: Horde-only item(s) shown: {', '.join(map(str, bad[:8]))}"))


def check_guide_sides(out):
    """The same rule on the guide export's lists (characters/addon/forever-gear-guide.json): every item a list slot holds."""
    import gear_tables as GT
    g = json.load(open(ROOT / "_reference/data/characters/addon/forever-gear-guide.json", encoding="utf-8"))
    bad = set()

    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, path + "/" + str(k))
            i = o.get("item") if isinstance(o.get("item"), int) else o.get("id") if "/slots/" in path and isinstance(o.get("id"), int) else None
            if i and GT.other_side_only(i):
                bad.add((path, i))
        elif isinstance(o, list):
            for v in o:
                if isinstance(v, int) and "/slots/" in path and path.endswith("/items") and GT.other_side_only(v):
                    bad.add((path, v))
                else:
                    walk(v, path)
    walk(g.get("lists") or {}, "lists")
    for path, i in sorted(bad)[:20]:
        out.append(("faction", "all", f"forever-gear-guide.json {path}: Horde-only item {i}"))


def check_names(tree, cls, pages, known, out):
    seen = {}
    for p in pages:
        if p.endswith("keybinds.md"):
            continue
        text = tree.text(p)
        while CONS_HEAD in text:   # (2026-12-11) the consumables sections' bold names are items (raidsim/consumables_section.py; its own gate)
            a = text.index(CONS_HEAD)
            b = min([i for i in (text.find("\n## ", a + 1), text.find("\n---\n", a + 1)) if i > 0] or [len(text)])
            text = text[:a] + text[b:]
        for n in BOLD.findall(text):
            if n not in known and n not in NOT_SPELL_MARKS and not n.endswith(("s:", ":")) and n.rstrip(":") not in known:
                seen[n] = seen.get(n, 0) + 1
    for n, c in sorted(seen.items(), key=lambda kv: -kv[1])[:12]:
        out.append(("names", cls, f"**{n}** ({c}x) is no spell or talent"))


def fetch(url):
    try:
        return urllib.request.urlopen(urllib.request.Request(url, headers=USER_AGENT), timeout=30).read().decode("utf-8", "replace")
    except OSError:   # Windows' certificate store refuses some sites to urllib; popular_builds.py met the same
        return subprocess.run(["curl", "-s", "-A", "Mozilla/5.0", url], capture_output=True, timeout=60).stdout.decode("utf-8", "replace")


def live(out):
    notes = []
    try:
        pop = fetch("https://talentsforever.com/popular.js")
        vers = sorted({int(v) for v in re.findall(r"[a-z]+/60/[0-9-]*-(\d+)\"", pop)})
        site = str(vers[-1]) if vers else "?"
        js = fetch("https://talentsforever.com/talents.js")
        i = js.index("window.TALENT_DATA = ") + len("window.TALENT_DATA = ")
        data = json.JSONDecoder().raw_decode(js[i:])[0]
        same = all([[t["name"] for t in tr["talents"]] for tr in data[c.capitalize()]["trees"]] == [[t["name"] for t in tr["talents"]] for tr in talents(c)] for c in SM.CLASSES)
        notes.append(f"talentsforever.com: code version {site}, its talent order {'equals' if same else 'DIFFERS from'} ours; our label {RS.TF_CODE_VERSION}")
        if same and site != RS.TF_CODE_VERSION:
            out.append(("talents", "all", f"the site is on version {site} with our order: set render_start_here.TF_CODE_VERSION to {site} and regenerate"))
        if not same:
            out.append(("talents", "all", f"the site's talent order moved past our data (version {site}): keep the label on the version our order follows, refresh the data"))
    except Exception as e:   # noqa: BLE001
        notes.append(f"talentsforever.com: no answer ({type(e).__name__})")
    try:
        sys.path.insert(0, str(HERE / "raidsim"))
        import setup as ST
        repo = ST.checkout()
        subprocess.run(["git", "-C", str(repo), "fetch", "-q", "--filter=blob:none", "origin", "master"], capture_output=True, timeout=120)
        pin = ST.GAMES["forever"]["commit"]
        n = subprocess.run(["git", "-C", str(repo), "rev-list", "--count", f"{pin}..FETCH_HEAD"], capture_output=True, text=True).stdout.strip()
        notes.append(f"wowsims/forever: {n} commits past our pin {pin[:9]}")
        if n and int(n) > 0:
            subj = subprocess.run(["git", "-C", str(repo), "log", "--no-merges", "--format=%s", f"{pin}..FETCH_HEAD", "--", "sim", "assets/database"], capture_output=True, text=True).stdout
            db = [s for s in subj.splitlines() if s.startswith("[DB]")]
            if db:
                out.append(("patch", "all", f"the simulator has new game data past the pin: {db[0][:90]}"))
    except Exception as e:   # noqa: BLE001
        notes.append(f"wowsims/forever: no answer ({type(e).__name__})")
    try:
        msg = json.loads(fetch("https://api.github.com/repos/Gethe/wow-ui-source/branches/forever"))["commit"]["commit"]
        notes.append(f"Blizzard's UI mirror, branch forever: {msg['message'][:24]} ({msg['author']['date'][:10]}); our data {DB.BUILD}")
        m = re.search(r"\((\d{5})\)", msg["message"])
        if m and m.group(1) not in str(DB.BUILD):
            out.append(("patch", "all", f"the client is on build {m.group(1)}, our data on {DB.BUILD}: look for new notes and a data refresh"))
    except Exception as e:   # noqa: BLE001
        notes.append(f"Blizzard's UI mirror: no answer ({type(e).__name__})")
    return notes


def check_gap(out):
    """The live client against the data (client_gap.py's record; 2026-11-21, the audit session: "make the gap a finding that cannot be
    missed rather than a line in a log"): a finding while the live client is newer than the data, the simulator's upstream is ahead of
    the pin, or the record is more than a day old."""
    import client_gap as CG
    rec = CG.load()
    if not rec:
        out.append(("client", "all", "no client-gap.json: run `python _reference/data/client_gap.py --write`"))
        return
    line = CG.footer_line(rec)
    if line:
        out.append(("client", "all", f"{line} (talents {rec['data'].get('talents')}, spells {rec['data'].get('spells')}; the pages' footers say so)"))
    up = (rec.get("sim") or {}).get("upstream") or {}
    if up.get("behind"):
        out.append(("client", "all", f"the official simulator's upstream is {up['behind']} commits ahead of the pin {rec['sim']['pin'][:9]} "
                                     f"(head {up.get('head', '?')[:9]}, {up.get('date', '?')}): a re-pin is due"))
    try:
        age = (datetime.datetime.now() - datetime.datetime.fromisoformat(rec["checked"])).total_seconds() / 3600
    except (KeyError, ValueError):
        age = None
    if age is None or age > 24:
        out.append(("client", "all", f"client-gap.json was checked {rec.get('checked', 'never')}: run client_gap.py --write again"))
    for e in rec.get("errors") or []:
        out.append(("client", "all", f"client_gap.py: {e}"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*")
    ap.add_argument("--pushed", action="store_true")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    classes = [c for c in a.classes if c in SM.CLASSES] or SM.CLASSES
    tree = Tree(a.pushed)
    known = known_names()
    out, links = [], 0
    for cls in classes:
        pages = check_links(tree, cls, out)
        links += check_talents(tree, cls, pages, out)
        check_guides(tree, cls, out)
        check_macros(tree, cls, out)
        check_steps(tree, cls, pages, out)
        check_build(tree, cls, pages, out)
        check_dead(tree, cls, pages, out)
        check_free(tree, cls, pages, out)
        check_timing(tree, cls, pages, out)
        check_tiers(tree, cls, pages, out)
        check_gear(tree, cls, out)
        check_tagline(tree, cls, pages, out)
        check_quoted(tree, cls, pages, out)
        check_names(tree, cls, pages, known, out)
        check_money(tree, cls, pages, out)
        check_currency(tree, cls, pages, out)
        check_side_items(tree, cls, pages, out)
    linked = check_linked(tree, out)
    check_side_items(tree, "all", linked, out)
    if not a.pushed:
        check_guide_sides(out)
    check_gap(out)
    check_privacy(out)
    notes = live(out) if a.live else []
    # (2026-12-14) "faction" and "currency" had been collected but never counted or printed
    order = ["client", "patch", "privacy", "talents", "links", "guide", "build", "dead", "free", "timing", "tiers", "gear", "money", "faction", "currency", "layout",
             "tagline", "quoted", "keys", "steps", "macros", "coverage", "names"]
    src = "origin/main" if a.pushed else "the working tree"
    o = ["# Page audit", "", f"> Generated by `_reference/data/page_lint.py` on {datetime.date.today().isoformat()} from {src}: {len(classes)} classes, {links} talent links, "
         f"and {len(linked)} README-linked pages (two levels; not judged: "
         + "; ".join(f"{k} ({v})" for k, v in LINKED_EXCEPTIONS.items()) + "). Do not hand-edit.", ""]
    o += [f"- {n}" for n in notes] + ([""] if notes else [])
    o += ["| Check | Findings |", "|---|---|"] + [f"| {k} | {sum(1 for f in out if f[0] == k)} |" for k in order] + [""]
    for k in order:
        rows = [f for f in out if f[0] == k]
        if rows:
            o += [f"## {k}", ""] + [f"- {c}: {t}" for _, c, t in rows[:80]] + ([f"- and {len(rows) - 80} more"] if len(rows) > 80 else []) + [""]
    text = "\n".join(o) + "\n"
    if a.write:
        (ROOT / "_reference" / "page-lint.md").write_text(text, encoding="utf-8", newline="\n")
    print(text)
    fatal = [f for f in out if f[0] in ("faction", "currency")]
    if fatal:   # (2026-12-14, the Delegator) the faction and currency rules are fatal, on the class pages and the README-linked pages
        raise SystemExit(f"page_lint: {len(fatal)} faction or currency finding(s): " + "; ".join(t for _, _, t in fatal[:5]))


if __name__ == "__main__":
    main()
