"""Legacy points for the character planner (2026-11-10, user: "work on a Legacy talent build", "Yes, both" to builds, challenges and
measured perks for Arcea and Tara; "Arcea is most likely my main, and will be the one that I am leveling most of the time. Tara is my
group character").

Points are earned account-wide from challenges (achievements; `legacy_challenges.json`: the client's TraitCurrencySource rows for currency
4225, build 70888, with Blizzard's static achievement names and criteria; the client lists each challenge under two id ranges, a challenge
counts when either is complete) and each character spends up to 16 of them in its own three trees. The planner reads the account's
progress from the character's achievements (bnet.py's /achievements part; account-wide) and the character's spend order from
character.json "legacy" {"order": [[perk, ranks], ...], "why": text}. Measured values: legacy_value.py (`legacy/<character>.json`).
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
CAP = 16   # TraitCurrency 4225 SourcedMax: points a character can spend (launch)
CHALLENGES = json.load(open(HERE / "legacy_challenges.json", encoding="utf-8"))["challenges"]
# The trees' gates (2026-11-29, the audit session's approval of the fix; the user: Frequent Flier "I don't think I can reach that one
# without multiple legacy points already"): legacy_trees.json (legacy_trees_build.py, from the client's trait tables). A node needs its
# `needs` at full rank and `spent` points spent first. GATE_SCOPE says what "spent" counts: "tree" (the node's own tree, as a retail
# talent tree counts) or "total" (all three trees). The tables do not say; "tree" is the assumption until the user reads a gated node's
# tooltip in game ("Spend N more points ..."), and the page says so.
GATE_SCOPE = "tree"
GATE_SCOPE_CONFIRMED = False
TREES = json.load(open(HERE / "legacy_trees.json", encoding="utf-8"))["trees"]
NODE = {n["name"]: dict(n, tree=t["tree"]) for t in TREES for n in t["nodes"]}


def status(ach, level_of=None):
    """{"points", "done": [names], "next": [(fraction done, text)]} from an achievements document (account-wide progress) and
    {class name: (character, level)} of the account's characters the planner knows (class-level challenges carry no progress)."""
    mine = {}
    for doc in (ach if isinstance(ach, list) else [ach]):   # every character's document: one shows what another lacks
        for a in (doc or {}).get("achievements", []):
            old = mine.get(a["id"])
            if old is None or (a.get("completed_timestamp") and not old.get("completed_timestamp")):
                mine[a["id"]] = a
            elif not old.get("completed_timestamp"):
                ka = {k["id"]: k for k in (a.get("criteria") or {}).get("child_criteria", [])}
                for k in (old.get("criteria") or {}).get("child_criteria", []):
                    if k["id"] in ka:
                        k["amount"] = max(k.get("amount", 0), ka[k["id"]].get("amount", 0))
                        k["is_completed"] = k.get("is_completed") or ka[k["id"]].get("is_completed")
    by_name = {}
    for c in CHALLENGES:
        by_name.setdefault(c["name"], []).append(c)
    done, nxt = [], []
    for name, cs in by_name.items():
        got = [mine.get(c["id"]) for c in cs if mine.get(c["id"])]
        if any(g.get("completed_timestamp") for g in got):
            done.append(name)
            continue
        c = cs[0]
        m = re.match(r"Reach (\d+) skill in (\w+)", c["requirement"])
        if m:
            need, prof = int(m.group(1)), m.group(2)
            have = max([k.get("amount", 0) for g in got for k in (g.get("criteria") or {}).get("child_criteria", [])] or [0])
            if have:
                nxt.append((have / need, f"{name}: {prof} {have}/{need}", prof, need))
            continue
        m = re.match(r"Reach Level (\d+) for the first time on an? (\w+)", c["requirement"])
        if m:
            need, cls = int(m.group(1)), m.group(2)
            who = (level_of or {}).get(cls)
            if who and who[1] < need:
                nxt.append((who[1] / need, f"{name}: {who[0]} {who[1]}/{need}", cls, need))
            continue
        if c["parts"] and "Spelunker" in name:
            ids = {k["id"] for k in c["parts"]}
            crit = {}
            for g in got:
                for k in (g.get("criteria") or {}).get("child_criteria", []):
                    crit[k["id"]] = k.get("is_completed")
            for alt in cs[1:]:   # the other id range's parts, by position
                for k0, k1 in zip(c["parts"], alt["parts"]):
                    if crit.get(k1["id"]):
                        crit[k0["id"]] = True
            left = [k["text"] for k in c["parts"] if not crit.get(k["id"])]
            if len(left) < len(ids):
                nxt.append(((len(ids) - len(left)) / len(ids), f"{name}: {len(ids) - len(left)} of {len(ids)} dungeons; left: {', '.join(left)}", name, 0))
    first = {}
    for x in nxt:   # only the closest open step of each track (Journeyman before Expert, level 25 before 45)
        if x[2] not in first or x[3] < first[x[2]][3]:
            first[x[2]] = x
    nxt = sorted(((f, t) for f, t, _, _ in first.values()), key=lambda x: -x[0])
    return {"points": len(done), "done": sorted(done), "next": nxt}


TALENTED_MAX = 5   # Talented's ranks: talent points one level early a rank (5/5: from level 5 instead of 10)


def held(cfg):
    """{perk: ranks} the character holds now (character.json "legacy_have", hand-kept since 2026-11-30: Blizzard's API does not show
    Legacy talents), only perks of the trees, each at most its ranks."""
    out = {}
    for p, r in ((cfg or {}).get("legacy_have") or {}).items():
        if p in NODE and int(r or 0) > 0:
            out[p] = min(int(r), NODE[p]["ranks"])
    return out


def talented(cfg):
    """Talented's rank the character holds (0-5): its class talent points come that many levels early (2026-11-30, Tara)."""
    return min(TALENTED_MAX, held(cfg).get("Talented", 0))


def talented_why(cfg):
    """How Talented's rank was read (character.json legacy_have_note), for the page."""
    return ((cfg or {}).get("legacy_have_note") or "").strip()


def talent_points(level, early=0):
    """Class talent points a character has at `level`: one a level from 10, from 10 - early with Talented, at most 51."""
    return max(0, min(51, level - 9 + early))


def walk(points, order, start=None):
    """(buy, blocked): the order bought point by point with what the game allows: [(perk, ranks held after the step, ranks the order
    asks)], and None or {"perk", "why", "needs"} for the first step the gates stop (a step after it is never bought: the order is the
    player's). A perk the trees do not have is blocked too. `start` ({perk: ranks}, held()): ranks the character already holds count as
    spent (2026-11-30): an order step they cover is held, not bought, and they leave fewer of the points to spend."""
    start = dict(start or {})
    have, credit = dict(start), dict(start)
    left, out = min(points, CAP) - sum(start.values()), []
    spent = {t["tree"]: 0 for t in TREES}
    for p, r in start.items():
        spent[NODE[p]["tree"]] += r
    for perk, ranks in order:
        nd = NODE.get(perk)
        if not nd:
            return out, {"perk": perk, "why": f"{perk} is not a node of the Legacy trees", "needs": []}
        c = min(credit.get(perk, 0), ranks)
        credit[perk] = credit.get(perk, 0) - c
        need = min(ranks - c, nd["ranks"] - have.get(perk, 0))
        if need <= 0:
            out.append((perk, c, ranks))
            continue
        if left <= 0:
            break
        short = [p for p in nd["needs"] if have.get(p, 0) < NODE[p]["ranks"]]
        got = spent[nd["tree"]] if GATE_SCOPE == "tree" else sum(spent.values())
        if short or got < nd["spent"]:
            why = []
            if short:
                why.append(" and ".join(f"{p} {NODE[p]['ranks']}/{NODE[p]['ranks']} (you have {have.get(p, 0)})" for p in short))
            if got < nd["spent"]:
                why.append(f"{nd['spent']} points spent in {'its tree' if GATE_SCOPE == 'tree' else 'the Legacy trees'} (you have {got})")
            return out, {"perk": perk, "why": f"{perk} needs " + " and ".join(why), "needs": short}
        n = min(need, left)
        out.append((perk, c + n, ranks))
        have[perk] = have.get(perk, 0) + n
        spent[nd["tree"]] += n
        left -= n
    return out, None


def spend(points, order, start=None):
    """[(perk, ranks held, ranks asked)] the first min(points, CAP) points of the order buy, as far as the trees' gates allow (walk)."""
    return walk(points, order, start)[0]


def check_order(order, start=None):
    """The first step of the whole order (all 16 points) the gates stop, or None: character.json orders are validated at load."""
    return walk(CAP, order, start)[1]


RESET_NOTE = ("Resetting: players report that once Talented is taken, Legacy talents cannot be reset without also resetting your class "
              "talents, and that the trainer's first Legacy reset costs 10 gold (player reports on Blizzard's forum, 2026-11-26/29, and "
              "Zockify; not Blizzard's statement).")
GATE_NOTE = ("Gates as the client's trait tables give them; \"points spent\" is read as the points in the perk's own tree (an assumption "
             "until a gated perk's tooltip in game says which).")


def measured(character):
    p = HERE / "legacy" / f"{character}.json"
    return json.load(open(p, encoding="utf-8")) if p.exists() else None


def section(cfg, ach, level_of):
    """(markdown lines, checklist context) of the character's Legacy points, or ([], None) without an order in character.json."""
    lg = cfg.get("legacy")
    if not lg or not ach:
        return [], None
    st = status(ach, level_of)
    have = held(cfg)
    buy, now_blocked = walk(st["points"], lg["order"], have)
    blocked = check_order(lg["order"], have)
    order_txt = " → ".join(f"{p} {r}" for p, r in lg["order"])
    if blocked:
        print(f"WARNING: {cfg['name']}'s Legacy order cannot be followed: {blocked['why']}", flush=True)
    new = [(p, n - min(have.get(p, 0), n), n, r) for p, n, r in buy]   # (perk, ranks to buy now, ranks after, ranks asked)
    new = [(p, k, n, r) for p, k, n, r in new if k > 0]
    held_txt = ", ".join(f"**{p}** {r}/{NODE[p]['ranks']}" for p, r in have.items())
    o = ["## Legacy", "",
         f"**{st['points']} Legacy point{'s' if st['points'] != 1 else ''}** on the account (earned once, every character spends them; up to "
         f"{CAP} each). "
         + (f"You hold {held_txt} ({sum(have.values())} spent; from `character.json` `legacy_have`, hand-kept: Blizzard's data do not show "
            "Legacy talents). " if have else "")
         + ("Spend now: " + ", ".join(f"**{p}** to {n}/{r}" for p, k, n, r in new) + "."
            if new else ("Nothing left to spend." if have else "")), "",
         f"Order: {order_txt}. {lg.get('why', '')}".strip(), ""]
    if lg.get("proposed"):   # an order put to the user and not answered yet: what it would buy next from what is held
        pb = [(p, n - min(have.get(p, 0), n), n, r) for p, n, r in walk(st["points"], lg["proposed"], have)[0]]
        nxt = [f"**{p}** to {n}/{r}" for p, k, n, r in pb if k > 0]
        o += [f"Proposed, waiting for your answer: {' → '.join(f'{p} {r}' for p, r in lg['proposed'])}. "
              + (f"From what you hold it would spend next: {', '.join(nxt)}. " if nxt else
                 "From what you hold it spends nothing more now" + next((f"; your next earned points would go to **{p}** "
                                                                        f"({have.get(p, 0)}/{r})" for p, r in lg["proposed"]
                                                                        if have.get(p, 0) < r), "") + ". ")
              + (lg.get("proposed_why") or "") + " The order above stays until you answer.", ""]
    if have.get("Talented"):
        o += [RESET_NOTE, ""]
    if blocked:
        o += [f"**Your order's next step {blocked['perk']} cannot be bought as written:** {blocked['why']}."
              + (" The points before it are spent; the rest wait." if now_blocked else " Nothing is lost yet: you have not reached that step."), ""]
    if not GATE_SCOPE_CONFIRMED:
        o += [GATE_NOTE, ""]
    m = measured(cfg["name"])
    if m:
        lv = {int(k): v for k, v in m["levels"].items()}
        rows = [f"{L} {100 * (r['base'] - r['thrill']) / r['base']:.0f}% / {100 * (r['base'] - r['talented']) / r['base']:.0f}%"
                for L, r in sorted(lv.items()) if L >= m["from"] - 3]
        o += [f"Fight lab ({m['date']}, the page build): time per kill saved by Thrill of Adventure 5/5 / Talented 5/5 at level "
              + ", ".join(rows) + f". From {m['from']} to 60: Thrill about {m['minutes_saved']['thrill']:.0f} min of killing, Talented about "
              f"{m['minutes_saved']['talented']:.0f} min if held from {m['from']}, both {m['minutes_saved']['both']:.0f} (of "
              f"{m['killing_minutes']:.0f} min of killing). A model of the beta, not a measurement.", ""]
    if st["next"]:
        o += ["Closest next points: " + "; ".join(t for _, t in st["next"][:5]) + ".", ""]
    meas = None
    if m:
        cur = min((L for L in lv if L >= m["from"]), default=None)
        r = lv.get(cur) if cur else None
        meas = (f"Fight lab, your build: Thrill of Adventure 5/5 is about {100 * (r['base'] - r['thrill']) / r['base']:.0f}% less time per kill "
                f"at {cur} and saves about {m['minutes_saved']['thrill'] / 60:.1f} h of killing from {m['from']} to 60; Talented 5/5 about "
                f"{100 * (r['base'] - r['talented']) / r['base']:.0f}% at {cur}, fading to nothing at 60. A model of the beta, not a measurement."
                if r else None)
    return o, {"points": st["points"], "buy": [(p, n, r) for p, k, n, r in new], "held": have, "next": st["next"][:6], "order": lg["order"],
               "why": lg.get("why"), "measured": meas, "proposed": lg.get("proposed"), "reset_note": RESET_NOTE if have.get("Talented") else None,
               "blocked": blocked, "blocked_now": now_blocked, "gate_note": None if GATE_SCOPE_CONFIRMED else GATE_NOTE}
