"""The town checklist page: what to do on a visit to town, drawn from the character's plan (2026-11-09, user: "an easy to look at
almost to-do list of every time I'm in a city, what spells I need to train, what my current keybind should be, what I need to level my
professions to, what recipes I need to learn, what I need to craft, what I need to buy, any upgrades ... A sort of step-by-step guide,
but an easy-to-read page").

plan.py fills plan.CTX while it writes the README and calls write(); this module adds the by-level guide's keys and fight stage
(`_reference/data/level-guides/<class>.json`) and writes `_characters/<name>/checklist.html`, a self-contained page published as a claude.ai
Artifact (its link: character.json "checklist_url"; republish the same file after every refresh). Ticks are kept in the viewer's
browser per refresh, so a new refresh starts a clean list.
"""
import hashlib
import html
import json
import pathlib
import re

import own_keys as OWNK

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
SHORT_WORD = "faster"   # "better" for a tank (render sets it from the plan)
KIND = {"bags": "In your bags", "dungeon": "Dungeon", "quest": "Quest", "craft": "Craft", "auction": "Auction House", "market": "Auction House", "vendor": "Vendor"}


def esc(t):
    return html.escape(str(t), quote=True)


def md(t):
    """The guides' and the plan's light markdown: **bold** and [text](link) (the link is dropped: the page stands alone)."""
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)


def coins(c):
    if c is None:
        return '<span class="muted">no price</span>'
    c = int(round(c))
    g, s, cp = c // 10000, c // 100 % 100, c % 100
    parts, words = [], []
    for v, cls, w in ((g, "cg", "gold"), (s, "cs", "silver"), (cp, "cc", "copper")):
        if v or (cls == "cc" and not parts):
            parts.append(f'<span class="coin {cls}">{v}</span>')
            words.append(f"{v} {w}")
    return f'<span class="money" aria-label="{" ".join(words)}">' + "".join(parts) + "</span>"


def net(c):
    """A net cost in coins, or what it makes when that is below zero."""
    return coins(c) if c is None or c >= 0 else f'<span class="gain">makes {coins(-c)}</span>'


def tid(*parts):
    return "t" + hashlib.sha1("|".join(map(str, parts)).encode("utf-8")).hexdigest()[:10]


def todo(key, body, sub=None):
    i = tid(key)
    return (f'<li class="todo"><input type="checkbox" id="{i}"><label for="{i}"><span class="box" aria-hidden="true"></span>'
            f'<span class="txt">{body}{f"<span class=sub>{sub}</span>" if sub else ""}</span></label></li>')


def info(body, sub=None):
    return f'<li class="info"><span class="txt">{body}{f"<span class=sub>{sub}</span>" if sub else ""}</span></li>'


def item(r):
    return f'<span class="q q{min(max(r.get("quality") or 2, 1), 5)}">{esc(r["item"])}</span>'


def upgrade_line(r, lv, why=True):
    when = "now" if r["level"] <= lv else f"wear at {r['level']}"
    head = f'{item(r)} <span class="slot">{esc(r["slot"])}</span> <span class="pct">{esc(r["pct"])} {esc(SHORT_WORD)}</span>'
    bits = [f"{when}", f"saves about {r['minutes']} min"]
    if r.get("until"):
        bits.append(f"until {r['until']}")
    sub = " · ".join(bits)
    if r.get("price"):
        sub += f" · {coins(r['price'])}" + (f" · {esc(r['budget'])}" if r.get("budget") else "")
    if r["kind"] == "market":
        sub += " · usually listed, not this hour" if "not this hour" in r["where"] else ""
    if r["kind"] in ("quest", "dungeon", "craft", "vendor", "bags"):
        sub += f'<br>{md(r["where"])}'
    if r.get("mats"):
        sub += f"<br>Materials: {md(r['mats'])}"
    if r.get("fallback"):
        sub += f'<br><span class="alt">{esc(r["miss"])}: {md(r["fallback"])}</span>'
    if r.get("wait"):
        sub += f'<br><strong>{md(r["wait"])}</strong>'
    if r.get("off_route"):
        sub += f'<br><span class="why">{md(r["off_route"])}</span>'
    if r.get("route_unknown"):
        sub += f'<br><span class="why">{md(r["route_unknown"])}</span>'
    if r.get("on_route"):
        sub += f'<br><span class="why">{md(r["on_route"])}</span>'
    if why and r.get("why"):
        sub += f'<br><span class="why">Kept long because: {md(r["why"])}</span>'
    return head, sub


def guide(cls, spec):
    p = DATA / "level-guides" / f"{cls}.json"
    if not p.exists():
        return None
    return next((g for g in json.load(open(p, encoding="utf-8"))["guides"] if g.get("spec") == spec), None)


def with_own_keys(g, extra):
    """The guide with a chosen talent path's own keys put on its bars (2026-11-22, Arcea's path for open-world PvP: Ice Block, Ice Barrier,
    Cold Snap): each {"key", "spell", "from", "role"} joins the slot of that key from its level, or a slot of its own on the last bar."""
    if not g or not extra or not g.get("keys"):
        return g
    import copy
    g = copy.deepcopy(g)
    bars = g["keys"].get("bars") or []
    for k in extra:
        slot = next((s for bar in bars for s in bar.get("slots") or [] if s.get("key") == k["key"]), None)
        if slot is None and bars:
            slot = {"key": k["key"], "role": k.get("role", ""), "binds": []}
            bars[-1].setdefault("slots", []).append(slot)
        if slot is not None:
            binds = [b for b in slot.get("binds") or [] if b["from"] < k.get("from", 1)]
            slot["binds"] = binds + [{"from": k.get("from", 1), "spell": k["spell"]}]
            if k.get("role"):
                slot["role"] = k["role"]
    return g


def own_keys_html(k, lv):
    """Under a character's own bars: the rebind list (until character.json says it is done), the set-up and the macros."""
    if not k:
        return ""
    out = []
    moved = [s for bar in k["bars"] for s in bar.get("slots") or [] if s.get("was")]
    if moved and not k.get("rebound"):
        items = "".join(f'<li><span class="kbd">{esc(s["key"])}</span> {md(s["was"])}</li>' for s in moved)
        items += "".join(f"<li>{md(x)}</li>" for x in k.get("rebind_extra") or [])
        out.append(f'<details class="keynotes" open><summary>Rebind once</summary><ul class="small">{items}</ul></details>')
    if k.get("setup"):
        out.append('<details class="keynotes"><summary>Set up once</summary><ol class="small">'
                   + "".join(f"<li>{md(x)}</li>" for x in k["setup"]) + "</ol></details>")
    if k.get("macros"):
        def table(t):   # (an item-id macro's key: which item each id is)
            if not t:
                return ""
            head = "".join(f"<th>{esc(c)}</th>" for c in t[0])
            rows = "".join("<tr>" + "".join(f"<td>{md(str(c))}</td>" for c in r) + "</tr>" for r in t[1:])
            return f'<div class="tablewrap"><table class="small"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
        mac = "".join(f'<div class="macro"><h4><span class="kbd">{esc(m["key"])}</span> {esc(m["name"])}</h4>'
                      f'<pre>{esc(chr(10).join(m["lines"]))}</pre><p class="small muted">{md(m.get("note", ""))}</p>{table(m.get("table"))}</div>'
                      for m in k["macros"])
        out.append(f'<details class="keynotes"><summary>Your macros ({esc(k.get("macros_status_short", "none tested in game yet"))})'
                   f'</summary>{mac}</details>')
    return "".join(out)


def bars_html(g, lv):
    """The guide's keys at this level, and what arrives on them in the next six levels."""
    if not g or not g.get("keys"):
        return "", []
    out, coming = [], []
    for bar in g["keys"].get("bars") or []:
        cells = []
        for sl in bar.get("slots") or []:
            binds = sorted(sl.get("binds") or [], key=lambda b: b["from"])
            now = [b for b in binds if b["from"] <= lv]
            nxt = [b for b in binds if lv < b["from"] <= lv + 6]
            cur = now[-1] if now else None
            label = (cur.get("spell") or md(cur.get("text", ""))) if cur else ""
            new = any(b["from"] == lv or b["from"] == lv - 1 for b in now[-1:])
            cells.append(f'<div class="key{" empty" if not cur else ""}{" fresh" if new else ""}" title="{esc(sl.get("role", ""))}">'
                         f'<span class="cap">{esc(sl["key"])}</span><span class="spell">{label if cur else "free"}</span></div>')
            for b in nxt:
                coming.append((b["from"], sl["key"], b.get("spell") or re.sub(r"\*\*|\[|\]\([^)]*\)", "", b.get("text", ""))))
        out.append(f'<div class="bar"><h4>{md(bar.get("title", ""))}</h4><div class="keys">{"".join(cells)}</div></div>')
    return "".join(out), sorted(coming)


def stage_html(g, lv, notes_on=True):
    if not g:
        return ""
    st = [s for s in g.get("stages") or [] if s["from"] <= lv]
    if not st:
        return ""
    s = st[-1]
    nxt = next((x for x in g["stages"] if x["from"] > lv), None)
    press = "".join(f"<li>{md(x)}</li>" for x in s.get("press") or [])
    # (a chosen talent path plays the guide's rotation, but the stage notes are about the page build's talents: left out, 2026-11-22)
    notes = "".join(f"<li>{md(x)}</li>" for x in (s.get("notes") or [])[:3]) if notes_on else ""
    return (f'<p class="stage-title">{md(s["title"])} <span class="muted">from level {s["from"]}</span></p><ol class="press">{press}</ol>'
            + (f'<ul class="notes">{notes}</ul>' if notes else "")
            + (f'<p class="muted small">Next change at {nxt["from"]}: {md(nxt["title"])}.</p>' if nxt else ""))


def steps_html(C, lv):
    """The town visit as numbered steps in the order you walk them (2026-11-09, user: "a to do list of almost a step by step guide. Like
    1. Make this gear 2. Do X on the auction house 3. Start working towards this piece of gear via quest or dungeon"): buy, learn,
    craft, sell, gear up, train, pick up quests, then what to work toward. A step with nothing to do is left out."""
    soon, later = C.get("soon") or [], C.get("later") or []
    profs = C.get("professions") or []
    steps = []

    # the craft steps worth doing now: those that make money (the rest is listed as the way on)
    craft_steps = [(pp, st) for pp in profs for st in pp["steps"] if st["cost"] < 0]
    mats = {}
    for pp, st in craft_steps:
        for n, k in st.get("mats") or []:
            mats[n] = mats.get(n, 0) + k
    can = {cr["item"]: cr["known"] or (cr.get("skill") or 0) <= cr["have"] for cr in C.get("crafts") or []}   # a recipe her skill
    gear_crafts = [r for r in soon if r["kind"] == "craft" and r["level"] <= lv + 3 and can.get(r["item"], True)]   # allows now

    # 1. buy
    items = []
    for r in soon:
        if r["kind"] in ("auction", "market") and r["get_at"] <= lv:
            head, sub = upgrade_line(r, lv, why=False)
            items.append(todo(f"buy{r['item']}{r['slot']}", f"Buy {head}", sub))
    own, when = C.get("owned") or {}, C.get("owned_when") or {}
    for cn in C.get("consumables") or []:
        have = own.get(cn["item"].lower(), 0)
        if cn["best"] and cn.get("worth") and cn.get("qty") and have >= cn["qty"]:   # bought already (bags.py)
            items.append(info(f"{esc(cn['item'])}: you have enough", f"{have} in your bags (as of {when.get(cn['item'].lower())})"))
            continue
        if cn["best"] and cn.get("worth") and cn.get("qty"):
            tr = C.get("trip") or {}
            keep = f"keeps it up for about {tr.get('minutes', 0) / 60:.1f} h of play · {esc(cn['effect'])}"
            if cn.get("mats"):   # you make it: buy its materials here, make it at the workbench (2026-11-14)
                items.append(todo(f"cons{cn['item']}", f"Buy the materials for ×{cn['qty']} {esc(cn['item'])} <span class=\"slot\">{esc(cn['kind'].lower())}</span>",
                                  ", ".join(f"{esc(n)} ×{k}" for n, k in cn["mats"]) + f" · {coins(cn['total'])} · then {esc(cn['how'])} · {keep}"))
            else:
                items.append(todo(f"cons{cn['item']}", f"Buy ×{cn['qty']} {esc(cn['item'])} <span class=\"slot\">{esc(cn['kind'].lower())}</span>",
                                  f"{coins(cn['total'])} · {keep}"))
    left = {n: k - own.get(n.lower(), 0) for n, k in mats.items() if k > own.get(n.lower(), 0)}
    if mats and not left:   # every material bought already (bags.py: the add-on's purchase record)
        items.append(info("The materials for your crafts are in your bags",
                          ", ".join(f"{esc(n)} ×{k}" for n, k in sorted(mats.items(), key=lambda kv: -kv[1]))
                          + f" · as of {max(when.get(n.lower(), '') for n in mats)}"))
        mats = {}
    elif left and len(left) < len(mats):
        mats = left
    if mats:   # what the materials cost: the step's net cost plus what selling its products brings back
        cost = sum(st["cost"] + (st["sell"][0] * min(st["crafts"], st["sell"][1] or st["crafts"]) if st.get("sell") else 0)
                   for pp, st in craft_steps)
        gold = (C.get("gold") or {}).get("gold")
        short = gold is not None and cost > gold
        items.append(todo("mats", f"Buy the materials for your crafts below, about {coins(cost)} (less what is in your bags)",
                          ", ".join(f"{esc(n)} ×{k}" for n, k in sorted(mats.items(), key=lambda kv: -kv[1]))
                          + ("<br><strong>More than your gold:</strong> craft what your bags allow, sell it, then buy the rest" if short else "")))
    steps.append(("Auction House", "Buy", items))

    # 2. learn
    items = []
    for cr in C.get("crafts") or []:   # only what your skill lets you learn now (a higher one is a goal under Work toward)
        if not cr["known"] and cr["level"] <= lv + 8 and (cr.get("skill") or 0) <= cr["have"]:
            items.append(todo(f"learn{cr['item']}", f"Learn {esc(cr['item'])}",
                              f"{esc(cr['profession'])} {cr.get('skill') or '?'} (you have {cr['have']}) · {esc(cr.get('learn') or 'source unknown')} · "
                              f"for your {esc(cr['slot'])} at {cr['level']}"))
    for pp in profs:
        if pp.get("capped"):
            items.append(todo(f"rank{pp['name']}{pp['cap']}", f"Train the next {esc(pp['name'])} rank", f"you are at its cap, {pp['skill']}/{pp['cap']}"))
    steps.append(("Profession trainer", "Learn", items))

    # 3. craft
    items = []
    for pp, st in craft_steps:
        items.append(todo(f"skill{pp['name']}{st['from']}", f"Craft {esc(st['recipe'])} ×{st['crafts']}",
                          f"{esc(pp['name'])} {st['from']}–{st['to']} · {net(st['cost'])} after selling them"))
    for r in gear_crafts:
        head, sub = upgrade_line(r, lv, why=False)
        items.append(todo(f"craft{r['item']}", f"Craft {head}", sub))
    for pp in profs:
        rest = [st for st in pp["steps"] if st["cost"] >= 0]
        if rest:
            more = sum(st["cost"] for st in rest)
            lrn = pp.get("learn") or []   # (2026-12-09) formulas the path learns on the way, with where and from which skill
            items.append(info(f"To keep raising {esc(pp['name'])}",
                              f"next {esc(rest[0]['recipe'])} ×{rest[0]['crafts']} ({coins(rest[0]['cost'])}); "
                              f"about {coins(more + sum(x['cost'] for x in lrn))} more to reach {pp['stop']}"
                              + (", learning included" if lrn else "")
                              + ("".join(f"<br>To learn: {esc(x['how'])}" for x in lrn))
                              + (f"<br>With only the recipes you know: about {coins(pp['known_only']['total'])} to reach "
                                 f"{pp['known_only']['stop']}" if pp.get("known_only") else "")))
    if C.get("timeline") is not None:   # (with a route: the goals sit here, the road list holds only what leaves the guide)
        for cr in C.get("crafts") or []:
            if not cr["known"] and cr["level"] <= lv + 8 and (cr.get("skill") or 0) > cr["have"]:
                items.append(info(f"Goal: {esc(cr['profession'])} {cr['skill']} (you have {cr['have']})",
                                  f"for {esc(cr['item'])} ({esc(cr['slot'])}, level {cr['level']}) · Classic's skill; Forever often asks less"))
    steps.append(("Workbench", "Craft", items))

    # 4. sell: the profit or loss of the sale (2026-11-10, user: "not how much total but either net profit or loss on the sale"): what each
    # sells for after the auction house's 5% cut less what its materials cost at today's prices (bought already or not)
    items = []
    for pp, st in craft_steps:
        if st.get("product") and st.get("sell"):
            each, limit = st["sell"]
            n = min(st["crafts"], limit) if limit else st["crafts"]
            per = (st["cost"] + each * n) / max(1, st["crafts"])   # the materials of one craft
            margin = each - per
            total = margin * n
            word = "profit" if total >= 0 else "loss"
            head = (f"Sell {esc(st['product'])} ×{n}: <span class=\"{'gain' if total >= 0 else 'loss'}\">{word} about {coins(abs(total))}</span>")
            rest = st["crafts"] - n
            items.append(todo(f"sell{st['product']}{st['from']}", head,
                              f"{coins(abs(margin))} {word} each: sells for about {coins(each)} after the auction house's cut, its materials cost "
                              f"about {coins(per)} · undercut today's cheapest listing"
                              + (f" · keep the other {rest} to list later" if rest > 0 else "")))
    steps.append(("Auction House", "Sell", items))

    # 5. gear up: wear and enchant
    items = []
    for r in soon:
        if r["kind"] in ("auction", "market", "craft", "vendor", "bags") and r["get_at"] <= lv:
            w = "Wear" if r["level"] <= lv else f"Keep for level {r['level']}:"
            items.append(todo(f"wear{r['item']}", f"{w} {item(r)} <span class=\"slot\">{esc(r['slot'])}</span>",
                              "in your bags" if r["kind"] == "bags" else None))
    for e in C.get("enchants") or []:
        tx = e[2:] if e.startswith("- ") else e
        if ": skip," not in tx:
            items.append(todo(f"ench{tx[:60]}", md(tx)))
    steps.append(("Bags", "Gear up", items))

    # 6. train
    items = []
    gold = C.get("gold") or {}
    if gold.get("gold") is not None and gold.get("reserve") and gold["gold"] < gold["reserve"]:
        items.append(info(f'<strong>You are {coins(gold["reserve"] - gold["gold"])} short of your next training</strong>',
                          "sell your crafts (the Sell step) before you buy anything else"))
    tr = C.get("training") or []
    est = set(C.get("training_estimated") or [])   # Forever's own ranks: Classic's price for the level, an estimate (2026-11-14)
    guess = lambda names: (" · " + ", ".join(sorted({esc(n.split(" (rank")[0]) for n in names if n.split(" (rank")[0] in est}))
                           + "'s price is an estimate (new in Forever)") if any(n.split(" (rank")[0] in est for n in names) else ""
    here = next((x for x in tr if x["level"] == lv), None)
    if here and here["need"]:
        items.append(todo(f"train{lv}", f"Train {', '.join(esc(n) for n in here['need'])}",
                          f"{coins(here['cost'])} · " + (f"missing from your spellbook ({esc(here['book'])})" if here.get("book")
                                                         else "skip what you already have") + guess(here["need"])))
    nxt = next((x for x in tr if x["level"] > lv and x["need"]), None)
    if nxt:
        items.append(info(f"Keep {coins(nxt['cost'])} for level {nxt['level']}", ", ".join(esc(n) for n in nxt["need"]) + guess(nxt["need"])))
    tal = C.get("talents") or {}
    if tal.get("respec"):   # points that follow another build: respec, then the order's points so far (none spent: just spend them)
        link = (f' · <a href="{esc(tal["link"])}" target="_blank" rel="noopener">open the build in the talent calculator</a>'
                if tal.get("link") else "")
        items.append(todo(f"respec{lv}", ("Spend your talent points: " if not tal.get("have") else "Respec at a trainer, then take ")
                          + ", ".join(f"{esc(t)} {n}" for t, n in tal["respec"]),
                          "in this order · next: " + " · ".join(f"{L} {esc(n)}" for L, n in tal["path"][:4]) + link))
    elif tal.get("path"):
        path = " · ".join(f"{L} {esc(n)}" for L, n in tal["path"][:4])
        if tal.get("raced"):   # the next points raced in the fight lab from your own talents (2026-11-17, next_talents.py)
            path += f" · {esc(tal['raced'])}"
        if tal.get("stale"):   # Blizzard's talents predate the spellbook (2026-11-14): the page's order through the book's level assumed
            path += (f" · this assumes your points follow the page's order through level {tal['stale']['level']}: Blizzard's talents are "
                     f"older than your spellbook, which has {esc(', '.join(tal['stale']['ahead']))}")
        if tal.get("have", 0) < tal.get("want", 0):
            items.append(todo(f"talent{lv}", "Spend your talent point", path))
        else:
            items.append(info("Next talents", path))
        rv = tal.get("respec_value")   # a respec to the page's order (2026-11-20, respec_value.py): the trainer step says whether it pays
        if rv:
            import respec_value as RV
            t = RV.text(rv, lv)
            if t and rv.get("pays"):
                items.append(todo(f"respecv{lv}", "A respec pays", esc(t.replace("**A respec pays:** ", ""))))
            elif t:
                items.append(info("Respec?", esc(t)))
    steps.append(("Class trainer", "Train", items))

    # 7. pick up quests before you leave (without a RestedXP route on this PC; with one, the road list below says when)
    items = []
    for r in (soon if C.get("timeline") is None else []):
        if r["kind"] == "quest":
            head, sub = upgrade_line(r, lv, why=False)
            items.append(todo(f"quest{r['item']}", f"Quest for {head}", sub))
    for dg in (C.get("dungeons") or []) if C.get("timeline") is None else []:
        if dg["run"] <= lv + 3 and dg.get("verdict") != "skip":
            qs = [q for q in dg["quests"] if not q["grey"] and not q["log"] and not q.get("route")]   # the guide picks up the rest
            if qs:
                items.append(todo(f"dq{dg['zone']}", f"Pick up the quests for {esc(dg['zone'])}"
                                  + (" your guide does not" if any(q.get("route") for q in dg["quests"]) else ""),
                                  "; ".join(f"{esc(q['title'])} ({q['level']}{', ' + esc(q['start']) if q['start'] else ''})" for q in qs)))
    steps.append(("Before you leave", "Pick up quests", items))

    # 8. work toward
    items = []
    skipped = []
    tl = C.get("timeline")
    for dg in C.get("dungeons") or []:
        if dg["run"] > lv + 3:
            continue
        if dg.get("verdict") == "skip":
            skipped.append(f"{esc(dg['zone'])} ({esc(dg['why'])})")
            continue
        if tl is None:   # (no RestedXP route on this PC: the dungeon list by level)
            items.append(todo(f"dg{dg['zone']}", f'Run <strong>{esc(dg["zone"])}</strong> at level {dg["run"]} <span class="muted">({dg["lo"]}–{dg["hi"]})</span>',
                              "once, with its quests · " + esc(dg.get("why", "")) + "".join(f"<br>Drop: {md(x)}" for x in dg["drops"])))
    for r in tl or []:   # when to leave the guide, in the route's order (plan.timeline, 2026-11-10): what, when, the facts, what to pick up
        if r["level"] <= lv + 4 or r["kind"] == "catchup":   # (a catch-up whatever its level: it keeps you in step with the guide)
            sub = (f'Level {r["level"]}, step {r["step"]} ({r["lo"]}–{r["hi"]} part): {md(r["anchor"])}<br>{md(r["facts"])}'
                   + (f' · {md(r["where"])}' if r["where"] else "")
                   + "".join(f"<br>• {md(x)}" for x in r["pickups"]))
            items.append(todo(r["key"], f'<strong>{esc(r["title"])}</strong> <span class="tag">{esc(r["tag"])}</span>', sub))
    if skipped:
        items.append(info("Skip", "; ".join(skipped)))
    for r in (soon if tl is None else []):
        if r["kind"] in ("auction", "market") and r["get_at"] > lv:
            head, sub = upgrade_line(r, lv, why=False)
            items.append(todo(f"watch{r['item']}", f"At {r['get_at']}: buy {head}", sub))
    for cr in (C.get("crafts") or []) if tl is None else []:
        if not cr["known"] and cr["level"] <= lv + 8 and (cr.get("skill") or 0) > cr["have"]:
            items.append(todo(f"goal{cr['item']}", f"Raise {esc(cr['profession'])} to {cr['skill']} (you have {cr['have']})",
                              f"to learn {esc(cr['item'])} for your {esc(cr['slot'])} at level {cr['level']} · "
                              f"{esc(cr.get('learn') or 'source unknown')} · Classic's skill; Forever is often lower, so check the trainer"))
    for r in (later[:4] if tl is None else []):
        head, sub = upgrade_line(r, lv, why=False)
        items.append(info(f"At {r['get_at']}: {KIND[r['kind']].lower()} {head}", sub))
    steps.append(("Off the guide", "Worth leaving the guide for", items) if tl is not None else ("Next levels", "Work toward", items))

    out, road, n = [], "", 0
    for where, title, its in steps:
        if not its:
            continue
        n += 1
        out.append(f'<section class="card step"><h3><span class="num">{n}</span><span class="where">{esc(where)}</span>{esc(title)}</h3>'
                   f'<ul class="list">{"".join(its)}</ul></section>')
    return "".join(out), road


def legacy_html(leg):
    """The Legacy tab (2026-11-10): what to spend now (a box per perk, new boxes when the account earns a point), the character's
    order with what is bought, why, the fight lab's numbers and the closest next points with how far along they are."""
    if not leg:
        return '<p class="muted">No Legacy order for this character yet.</p>', 0
    pts = leg["points"]
    bought = {**(leg.get("held") or {}), **{p: n for p, n, _ in leg["buy"]}}   # held ranks (character.json legacy_have) count as bought
    spend = "".join(todo(f"legacy{pts}-{p}", f"<strong>{esc(p)}</strong> {n}/{r}") for p, n, r in leg["buy"])
    rows = []
    for p, r in leg["order"]:
        have = bought.get(p, 0)
        state = "done" if have >= r else "part" if have else "later"
        label = {"done": "bought", "part": f"{have} of {r}", "later": "later"}[state]
        rows.append(f'<li class="perk {state}"><span class="pname">{esc(p)}</span><span class="pr">{r} point{"s" if r != 1 else ""}</span>'
                    f'<span class="pstate">{label}</span></li>')
    nxt = []
    for f, t in leg.get("next") or []:
        name, _, detail = t.partition(": ")
        nxt.append(f'<li><span class="nname">{esc(name)}</span><span class="sub">{esc(detail)}</span>'
                   f'<div class="meter" role="img" aria-label="{100 * f:.0f}% done"><span style="width:{100 * f:.0f}%"></span></div></li>')
    html = (f'<div class="board"><div class="col"><section class="card"><h3><span class="where">Legacy</span>{pts} point{"s" if pts != 1 else ""} to spend</h3>'
            '<p class="small muted">Earned once for the whole account: every character spends the same points in its own trees, up to 16.</p>'
            + (f'<h4>Spend now</h4><ul class="list">{spend}</ul>' if spend else "")
            + f'<h4>Your order</h4><ol class="perks">{"".join(rows)}</ol>'
            + (f'<p class="why small">{esc(leg["why"])}</p>' if leg.get("why") else "")
            + (f'<p class="why small"><strong>Proposed, waiting for your answer:</strong> '
               f'{esc(" → ".join(f"{p} {r}" for p, r in leg["proposed"]))}. The order above stays until you answer.</p>' if leg.get("proposed") else "")
            + (f'<p class="small muted">{esc(leg["reset_note"])}</p>' if leg.get("reset_note") else "")
            + (f'<p class="small muted">{esc(leg["measured"])}</p>' if leg.get("measured") else "")
            + (f'<p class="why small"><strong>{esc(leg["blocked"]["perk"])} cannot be bought as written:</strong> {esc(leg["blocked"]["why"])}.</p>'
               if leg.get("blocked") else "")
            + (f'<p class="small muted">{esc(leg["gate_note"])}</p>' if leg.get("gate_note") else "")
            + '</section></div><div class="col"><section class="card"><h3><span class="where">Next points</span>Closest challenges</h3>'
            + (f'<ul class="next">{"".join(nxt)}</ul>' if nxt else '<p class="muted">No challenge in progress.</p>')
            + '<p class="small muted">Progress is the account\'s: any character can finish a challenge.</p></section></div></div>')
    return html, (pts if leg["buy"] else 0)


def render(cfg, C):
    global SHORT_WORD
    h = C["head"]
    SHORT_WORD = h.get("short", "faster")
    lv = h["level"]
    g = (json.load(open(DATA.parent.parent / cfg["guide"], encoding="utf-8")) if cfg.get("guide") and (DATA.parent.parent / cfg["guide"]).exists()
         else guide(cfg["class"], h["spec"]))
    g = with_own_keys(g, C.get("keys_extra"))
    own = OWNK.block(cfg)   # the character's own key layout replaces the guide's keys (2026-11-22, Arcea: questing and PvP)
    if own:
        g = dict(g or {})
        g["keys"] = OWNK.resolved(own, C.get("worn_names"))   # (a trinket key names the trinket worn in its slot)
    keynotes = own_keys_html(own, lv)
    soon, later = C.get("soon") or [], C.get("later") or []
    gold = C.get("gold") or {}
    town, road = steps_html(C, lv)
    leg, leg_n = legacy_html(C.get("legacy"))

    # right column: bars, fight, judging, gold
    bars, coming = bars_html(g, lv)
    coming_html = "".join(f"<li><strong>{L}</strong>: {esc(s)} on <span class='kbd'>{esc(k)}</span></li>" for L, k, s in coming[:6])
    judge = C.get("judge") or []
    rates = C.get("rates") or {}
    jrows = "".join(f"<tr><td>{esc(j['slot'])}</td><td>{esc(j['item'])}</td><td class='n'>{j['have']}</td><td class='n'><strong>{j['need']}</strong></td></tr>"
                    for j in judge if j["slot"] not in ("trinket1", "trinket2") or j["have"])
    by40, mount = gold.get("by40") or 0, gold.get("mount") or 1
    mbar = min(100, 100 * max(0, by40) / mount)
    ch = C.get("changes")
    if ch:
        lines = []
        if ch.get("gold_then") is not None and h.get("gold") is not None:
            lines.append(f"Gold {coins(ch['gold_then'])} then, {coins(h['gold'])} now.")
        if ch["new"]:
            lines.append("New in the plan: " + esc(", ".join(ch["new"])) + ".")
        if ch["gone"]:
            lines.append("Left the plan: " + esc(", ".join(ch["gone"])) + ".")
        if ch["moved"]:
            lines.append("Moved: " + esc(", ".join(ch["moved"])) + ".")
        if not (ch["new"] or ch["gone"] or ch["moved"]):
            lines.append("Nothing new in the plan.")
        changes = f'<section class="changes"><h3>Changed since your last refresh ({esc(ch["time"])}, level {ch["level"]})</h3><p>{" ".join(lines)}</p></section>'
    else:
        changes = ""
    for n in C.get("notices") or []:   # e.g. the RestedXP guide text missing (plan.NOTICES, 2026-11-13)
        changes = f'<section class="changes"><h3>Heads up</h3><p>{esc(n)}</p></section>' + changes

    # coming up: the plan past the next few levels
    by_level = {}
    for r in later:
        by_level.setdefault(r["get_at"], []).append(r)
    runs_at, road_at = {}, {}
    tl = C.get("timeline")
    for dg in (C.get("dungeons") or []) if tl is None else []:
        if dg["run"] > lv + 3 and dg.get("verdict") != "skip":
            runs_at.setdefault(dg["run"], []).append(dg)
            by_level.setdefault(dg["run"], [])
    for r in tl or []:   # past the Town step: what is worth leaving the guide for, at its level (plan.LEAVE_GUIDE)
        if r["level"] > lv + 4:
            road_at.setdefault(r["level"], []).append(r)
            by_level.setdefault(r["level"], [])
    ahead = []
    for L in sorted(by_level)[:8]:
        rows = []
        for r in by_level[L]:
            price = f" · {coins(r['price'])}" if r.get("price") else ""
            rows.append(f'<li><span class="tag">{KIND[r["kind"]]}</span> {item(r)} <span class="slot">{esc(r["slot"])}</span> '
                        f'<span class="pct">{esc(r["pct"])}</span>{price}<span class="sub">{md(r["where"])}</span></li>')
        for dg in runs_at.get(L, []):
            n = len([q for q in dg["quests"] if not q["grey"] and not q.get("route")])   # the guide picks up the rest
            rows.append(f'<li><span class="tag">Dungeon</span> Run <strong>{esc(dg["zone"])}</strong>'
                        f'<span class="sub">{esc(dg.get("why", ""))} · '
                        + (f'{n} quest{"s" if n != 1 else ""} to pick up first' if n or not any(q.get("route") for q in dg["quests"])
                           else "your guide picks up its quests")
                        + "".join(f"<br>Drop: {md(x)}" for x in dg["drops"]) + "</span></li>")
        for r in road_at.get(L, []):
            rows.append(f'<li><span class="tag">{"Dungeon" if r["kind"] == "dungeon" else "Catch up" if r["kind"] == "catchup" else "Off the guide"}</span> <strong>{esc(r["title"])}</strong>'
                        f'<span class="sub">{esc(r["tag"])} · {md(r["facts"])}</span></li>')
        ahead.append(f'<div class="lvl"><div class="lvl-n">{L}</div><ul>{"".join(rows)}</ul></div>')

    T = C.get("todo")   # the To-do tab (characters/todo.py, 2026-12-06): a new first tab, the page's default from 60
    todo_tab = ('<button class="tab" role="tab" id="tab-todo" aria-controls="todo" aria-selected="false" tabindex="-1">To-do</button>'
                if T else "")
    todo_panel = (f'<section class="panel" id="todo" role="tabpanel" aria-labelledby="tab-todo" hidden>{T["panel"]}</section>' if T else "")
    RT = C.get("recipes")   # the recipe tabs (characters/recipe_tabs.py, 2026-12-14): two tabs after Legacy
    rec_tabs = "".join(f'\n  <button class="tab" role="tab" id="tab-{i}" aria-controls="{i}" aria-selected="false" tabindex="-1">{esc(lb)}</button>'
                       for i, lb, _ in (RT["tabs"] if RT else []))
    rec_panels = "".join(f'\n  <section class="panel" id="{i}" role="tabpanel" aria-labelledby="tab-{i}" hidden>{body}</section>'
                         for i, _, body in (RT["tabs"] if RT else []))
    refresh = esc(h["fetched"])
    ah = f" · auction prices {h['ah_age']:.1f} h old" if h.get("ah_age") is not None else ""
    profs = " · ".join(f"{esc(k)} {v[0]}" for k, v in h["professions"].items())
    return TEMPLATE.format(
        title=esc(f"{h['name'].split()[0]}'s Town Checklist"), refresh=refresh, seen=esc(h.get("seen") or h["fetched"]), name=esc(h["name"]), lv=lv,
        who=esc(f"{h['race']} {h['class']} · {h['spec']}"), gold=coins(h.get("gold")) if h.get("gold") is not None else '<span class="muted">log in for gold</span>',
        free=coins(gold.get("spend")) if gold.get("spend") is not None else "?", reserve=coins(gold.get("reserve")),
        ah=ah, profs=profs, changes=changes, town=town, road=road or '<p class="muted">Nothing to leave the guide for in the next levels.</p>',
        legacy=leg, legacy_badge=f' <span class="count" aria-label="{leg_n} points">{leg_n}</span>' if leg_n else "", bars=bars or '<p class="muted">No keybind plan for this spec yet.</p>',
        coming=f'<h4>Coming to your bars</h4><ul class="coming">{coming_html}</ul>' if coming_html else "", keynotes=keynotes,
        stage=stage_html(g, lv, not h.get("chosen")), jrows=jrows,
        rates=esc(", ".join((f"{k} = {v}" if k[:1].isdigit() else f"1 {k.replace('mp5', 'mana per 5 sec')} = {v}")   # ("1 100 armor", 2026-11-14)
                            for k, v in rates.items() if k != "armor")),
        unit=esc(C.get("unit", "spell power")),
        by40=coins(by40), mount=coins(mount), mlevel=gold.get("mount_level", 40), mbar=f"{mbar:.0f}",
        msrc=esc(gold.get("mount_source") or "an estimate"),
        mount_at=(f"enough at level {gold['mount_at']}" if gold.get("mount_at") else "not enough on income alone"),
        share=f"{100 * (gold.get('gear_share') or 0):.0f}%", gear40=coins(gold.get("gear_before40")), at60=coins(max(0, gold.get("at60") or 0)),
        ahead="".join(ahead) or '<p class="muted">Nothing planned past the next few levels yet.</p>',
        rec_tabs=rec_tabs, rec_panels=rec_panels, rec_css=RT["css"] if RT else "",
        todo_tab=todo_tab, todo_panel=todo_panel, todo_css=T["css"] if T else "", todo_script=T["script"] if T else "",
        gear_extra=T["gear"] if T else "", fight_extra=T["fight"] if T else "", char=esc(T["char"] if T else ""),
        default=T["default"] if T else "town",
        ticks_note=("Town ticks clear at each refresh; To-do boxes and numbers stay." if T else "Ticks stay in this browser until the next refresh."))


TEMPLATE = """<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&display=swap">
<style>
/* Layout: a sticky character bar with tabs (2026-11-10, user: "make some things into tabs"): Town (the errands in the order you walk
   them, with what is worth leaving the guide for), Fight (bars and what to press), Gear & gold (the drop check, the mount fund and the
   plan past the next few levels), Legacy (points to spend, the order, the next challenges). Each tab is a #name link. The On the road
   tab went on 2026-11-15 (user: RestedXP's route is the leveling path; plan.LEAVE_GUIDE). */
:root {{
  --bg: #edf1f4; --panel: #ffffff; --ink: #16212b; --muted: #5b6a78; --line: #d3dbe2; --accent: #1d6aa3; --accent-soft: #e3eef7;
  --q1: #3d4853; --q2: #1d7f10; --q3: #0a5fbd; --q4: #7a2fc0; --q5: #b85a00;
  --gold: #c9a227; --silver: #a3acb6; --copper: #b06a3b; --tick: #2c7a3a; --why: #6b5a2e; --loss: #b3261e;
  --display: "Barlow Condensed", "Arial Narrow", "Roboto Condensed", sans-serif;
  --body: "Atkinson Hyperlegible", "Segoe UI", system-ui, sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #0d1318; --panel: #141c23; --ink: #e3eaf0; --muted: #8e9ba8; --line: #243140; --accent: #6db4e8; --accent-soft: #15283a;
  --q1: #cfd6dd; --q2: #3fd92c; --q3: #4ea6ff; --q4: #b583ff; --q5: #ff9a3c;
  --gold: #e6c44a; --silver: #c3cad2; --copper: #d68955; --tick: #6cc77a; --why: #d9c38a; --loss: #ff8a80; color-scheme: dark; }} }}
:root[data-theme="dark"] {{
  --bg: #0d1318; --panel: #141c23; --ink: #e3eaf0; --muted: #8e9ba8; --line: #243140; --accent: #6db4e8; --accent-soft: #15283a;
  --q1: #cfd6dd; --q2: #3fd92c; --q3: #4ea6ff; --q4: #b583ff; --q5: #ff9a3c;
  --gold: #e6c44a; --silver: #c3cad2; --copper: #d68955; --tick: #6cc77a; --why: #d9c38a; --loss: #ff8a80; color-scheme: dark; }}
* {{ box-sizing: border-box; }}
body {{ background: var(--bg); color: var(--ink); font: 15px/1.5 var(--body); }}
body::before {{ content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--panel); }}
.wrap {{ max-width: 1180px; margin: 0 auto; padding-block: 0 48px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }}
header.bar {{ position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--panel); border-bottom: 1px solid var(--line); }}
header.bar .wrap {{ display: flex; flex-wrap: wrap; gap: 6px 22px; align-items: baseline; padding-block: 10px 10px; }}
.name {{ font: 700 1.6rem/1.1 var(--display); letter-spacing: .01em; }}
.lvl-badge {{ font: 700 1.05rem var(--display); color: var(--accent); }}
.meta {{ color: var(--muted); font-size: .86rem; }}
.stat {{ display: flex; gap: 6px; align-items: baseline; font-size: .9rem; }}
.stat b {{ font: 600 .78rem var(--display); text-transform: uppercase; letter-spacing: .08em; color: var(--muted); }}
.money {{ font-variant-numeric: tabular-nums; white-space: nowrap; }}
.coin {{ margin-right: 4px; }}
.coin::after {{ content: ""; display: inline-block; width: .58em; height: .58em; border-radius: 50%; margin-left: 2px; vertical-align: .02em; }}
.cg::after {{ background: var(--gold); }} .cs::after {{ background: var(--silver); }} .cc::after {{ background: var(--copper); }}
h2 {{ font: 700 1.05rem var(--display); text-transform: uppercase; letter-spacing: .12em; color: var(--muted); margin: 26px 0 10px; }}
.board {{ display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 18px; align-items: start; }}
@media (max-width: 880px) {{ .board {{ grid-template-columns: minmax(0, 1fr); }} }}
.col {{ display: grid; gap: 14px; min-width: 0; }}
.card {{ background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 14px 16px; min-width: 0; }}
.card h3 {{ margin: 0 0 8px; font: 700 1.2rem/1.2 var(--display); display: flex; flex-wrap: wrap; gap: 4px 10px; align-items: baseline; }}
.num {{ font: 700 1.35rem/1 var(--display); color: var(--panel); background: var(--accent); border-radius: 50%; width: 1.6em; height: 1.6em; display: inline-grid; place-items: center; flex: none; }}
.card h3:has(.num) {{ align-items: center; }}
.where {{ font: 600 .74rem var(--display); text-transform: uppercase; letter-spacing: .12em; color: var(--accent); background: var(--accent-soft); padding: 2px 7px; border-radius: 4px; }}
h4 {{ margin: 12px 0 6px; font: 600 .82rem var(--display); text-transform: uppercase; letter-spacing: .1em; color: var(--muted); }}
ul.list {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 2px; }}
.todo label, .info {{ display: flex; gap: 10px; padding: 7px 4px; border-radius: 6px; }}
.todo label {{ cursor: pointer; }}
.todo label:hover {{ background: var(--accent-soft); }}
.todo input {{ position: absolute; opacity: 0; width: 1px; height: 1px; }}
.box {{ flex: none; width: 18px; height: 18px; margin-top: 2px; border: 2px solid var(--muted); border-radius: 4px; display: grid; place-items: center; }}
.todo input:checked + label .box {{ background: var(--tick); border-color: var(--tick); }}
.todo input:checked + label .box::after {{ content: ""; width: 5px; height: 9px; border: solid var(--panel); border-width: 0 2px 2px 0; transform: rotate(45deg) translate(-1px, -1px); }}
.todo input:checked + label .txt {{ opacity: .5; text-decoration: line-through; text-decoration-thickness: 1px; }}
.todo input:focus-visible + label {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
.info {{ padding-left: 32px; }}
.txt {{ min-width: 0; overflow-wrap: anywhere; }}
.sub {{ display: block; color: var(--muted); font-size: .86rem; margin-top: 1px; }}
.alt {{ color: var(--ink); }}
.why {{ color: var(--why); }}
.q {{ font-weight: 700; }} .q1 {{ color: var(--q1); }} .q2 {{ color: var(--q2); }} .q3 {{ color: var(--q3); }} .q4 {{ color: var(--q4); }} .q5 {{ color: var(--q5); }}
.slot, .tag {{ font: 600 .72rem var(--display); text-transform: uppercase; letter-spacing: .08em; color: var(--muted); border: 1px solid var(--line); border-radius: 4px; padding: 0 5px; white-space: nowrap; }}
.pct {{ font: 600 .92rem var(--display); color: var(--accent); white-space: nowrap; }}
.gain {{ color: var(--tick); font-weight: 700; }}
.loss {{ color: var(--loss); font-weight: 700; }}
.muted {{ color: var(--muted); }} .small {{ font-size: .85rem; }}
.skill {{ display: inline-block; width: 90px; height: 7px; border-radius: 4px; background: var(--line); vertical-align: middle; margin-left: 6px; overflow: hidden; }}
.skill span {{ display: block; height: 100%; background: var(--accent); }}
.changes {{ margin-top: 16px; border: 1px solid var(--line); border-left: 4px solid var(--accent); border-radius: 8px; background: var(--panel); padding: 10px 14px; }}
.changes h3 {{ margin: 0 0 4px; font: 700 1rem var(--display); text-transform: uppercase; letter-spacing: .08em; }}
.changes p {{ margin: 0; }}
.keys {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(96px, 1fr)); gap: 6px; }}
.key {{ border: 1px solid var(--line); border-radius: 7px; padding: 6px 7px; min-width: 0; background: var(--bg); }}
.key.fresh {{ border-color: var(--accent); box-shadow: inset 0 0 0 1px var(--accent); }}
.key.empty .spell {{ color: var(--muted); font-style: italic; }}
.cap, .kbd {{ display: inline-block; font: 700 .78rem var(--display); min-width: 1.6em; text-align: center; padding: 0 4px; border-radius: 4px; background: var(--ink); color: var(--panel); }}
.spell {{ display: block; font-size: .84rem; line-height: 1.25; margin-top: 4px; overflow-wrap: anywhere; }}
ul.coming {{ margin: 0; padding-left: 18px; }}
.keynotes {{ margin-top: 12px; }}
.keynotes summary {{ cursor: pointer; font-weight: 600; }}
.keynotes ul, .keynotes ol {{ margin: 6px 0 0; padding-left: 20px; display: grid; gap: 3px; }}
.macro h4 {{ margin: 10px 0 4px; font-size: .9rem; }}
.macro pre {{ margin: 0; padding: 6px 8px; border: 1px solid var(--line); border-radius: 6px; background: var(--bg); font: .8rem ui-monospace, Consolas, monospace; white-space: pre-wrap; overflow-wrap: anywhere; }}
.macro p {{ margin: 4px 0 0; }}
.stage-title {{ font: 700 1.1rem var(--display); margin: 0 0 6px; }}
ol.press {{ margin: 0; padding-left: 20px; display: grid; gap: 4px; }}
ul.notes {{ margin: 10px 0 0; padding-left: 18px; color: var(--muted); font-size: .88rem; }}
.tablewrap {{ overflow-x: auto; }}
table {{ border-collapse: collapse; width: 100%; font-size: .86rem; }}
td, th {{ text-align: left; padding: 4px 6px; border-bottom: 1px solid var(--line); }}
th {{ font: 600 .72rem var(--display); text-transform: uppercase; letter-spacing: .08em; color: var(--muted); }}
td.n, th.n {{ text-align: right; font-variant-numeric: tabular-nums; }}
.meter {{ height: 10px; border-radius: 6px; background: var(--line); overflow: hidden; margin: 6px 0; }}
.meter span {{ display: block; height: 100%; background: var(--gold); }}
.ahead {{ display: grid; gap: 10px; }}
.lvl {{ display: grid; grid-template-columns: 48px minmax(0, 1fr); gap: 10px; background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; }}
.lvl-n {{ font: 700 1.6rem/1 var(--display); color: var(--accent); }}
.lvl ul {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; }}
nav.tabs {{ display: flex; gap: 2px; overflow-x: auto; scrollbar-width: none; margin-top: 2px; }}
nav.tabs::-webkit-scrollbar {{ display: none; }}
.tab {{ flex: none; font: 600 .95rem var(--display); text-transform: uppercase; letter-spacing: .08em; color: var(--muted); background: none;
  border: 0; border-bottom: 3px solid transparent; padding: 6px 12px 7px; cursor: pointer; white-space: nowrap; }}
.tab:hover {{ color: var(--ink); }}
.tab[aria-selected="true"] {{ color: var(--accent); border-bottom-color: var(--accent); }}
.tab:focus-visible {{ outline: 2px solid var(--accent); outline-offset: -2px; }}
.count {{ display: inline-grid; place-items: center; min-width: 1.4em; height: 1.4em; margin-left: 4px; padding: 0 4px; border-radius: 999px;
  background: var(--accent); color: var(--panel); font: 700 .75rem var(--display); letter-spacing: 0; vertical-align: .1em; }}
.panel {{ padding-top: 6px; }}
.panel > h2:first-child {{ margin-top: 16px; }}
.steps {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 440px), 1fr)); gap: 14px; align-items: start; }}
ol.perks {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 4px; counter-reset: perk; }}
.perk {{ display: grid; grid-template-columns: 1.6em minmax(0, 1fr) auto auto; gap: 4px 10px; align-items: baseline; padding: 6px 4px;
  border-bottom: 1px solid var(--line); counter-increment: perk; }}
.perk::before {{ content: counter(perk); font: 700 1rem var(--display); color: var(--muted); }}
.pname {{ font-weight: 700; min-width: 0; }}
.pr {{ color: var(--muted); font-size: .86rem; font-variant-numeric: tabular-nums; }}
.pstate {{ font: 600 .72rem var(--display); text-transform: uppercase; letter-spacing: .08em; padding: 1px 6px; border-radius: 4px; border: 1px solid var(--line); color: var(--muted); }}
.perk.done .pstate {{ color: var(--tick); border-color: var(--tick); }}
.perk.part .pstate {{ color: var(--accent); border-color: var(--accent); background: var(--accent-soft); }}
.perk.later .pname {{ color: var(--muted); font-weight: 400; }}
ul.next {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }}
.nname {{ font-weight: 700; }}
ul.next .meter span {{ background: var(--accent); }}
button.reset {{ font: 600 .8rem var(--display); text-transform: uppercase; letter-spacing: .08em; color: var(--accent); background: none; border: 1px solid var(--line); border-radius: 6px; padding: 4px 10px; cursor: pointer; }}
button.reset:focus-visible {{ outline: 2px solid var(--accent); }}
footer {{ color: var(--muted); font-size: .8rem; margin-top: 28px; }}
@media (prefers-reduced-motion: no-preference) {{ .todo label {{ transition: background .15s; }} }}
{todo_css}
{rec_css}
</style>
<header class="bar"><div class="wrap">
  <span class="name">{name}</span><span class="lvl-badge">Level {lv}</span><span class="meta">{who}</span>
  <span class="stat"><b>As of</b>{seen}</span>
  <span class="stat"><b>Gold</b>{gold}</span><span class="stat"><b>Free for gear</b>{free}</span>
  <span class="stat"><b>Keep for training</b>{reserve}</span>
</div><div class="wrap"><nav class="tabs" role="tablist" aria-label="Checklist sections">
  {todo_tab}<button class="tab" role="tab" id="tab-town" aria-controls="town" aria-selected="true">Town</button>
  <button class="tab" role="tab" id="tab-fight" aria-controls="fight" aria-selected="false" tabindex="-1">Fight</button>
  <button class="tab" role="tab" id="tab-gear" aria-controls="gear" aria-selected="false" tabindex="-1">Gear &amp; gold</button>
  <button class="tab" role="tab" id="tab-legacy" aria-controls="legacy" aria-selected="false" tabindex="-1">Legacy{legacy_badge}</button>{rec_tabs}
</nav></div></header>
<main class="wrap" data-refresh="{refresh}" data-char="{char}" data-default="{default}">
  {todo_panel}
  <section class="panel" id="town" role="tabpanel" aria-labelledby="tab-town">
  {changes}
  <h2>Your steps this visit</h2>
  <div class="steps">{town}</div>
  </section>
  <section class="panel" id="fight" role="tabpanel" aria-labelledby="tab-fight" hidden>
  <h2>Your fight at level {lv}</h2>
  <div class="board">
      <section class="card"><h3><span class="where">Your bars</span>Keys at level {lv}</h3>{bars}{coming}{keynotes}</section>
      <section class="card"><h3><span class="where">The fight</span>What to press</h3>{stage}</section>
  </div>
  {fight_extra}
  </section>
  <section class="panel" id="gear" role="tabpanel" aria-labelledby="tab-gear" hidden>
  <h2>Gear and gold</h2>
  <div class="board">
      <section class="card"><h3><span class="where">Loot check</span>Is this drop better?</h3>
        <p class="small muted">Add up a piece's stats in {unit}: {rates}. Wear it when it reaches the bold number.</p>
        <div class="tablewrap"><table><thead><tr><th>Slot</th><th>You wear</th><th class="n">Worth</th><th class="n">Beat with</th></tr></thead><tbody>{jrows}</tbody></table></div>
      </section>
      <section class="card"><h3><span class="where">Gold</span>Mount at {mlevel}</h3>
        <div class="meter" role="img" aria-label="{mbar}% of the mount by level {mlevel}"><span style="width:{mbar}%"></span></div>
        <p class="small">About {by40} by level {mlevel} of the {mount} the mount costs ({msrc}): {mount_at}. Gear gets {share} of each level's income after training; the plan spends {gear40} on gear before {mlevel} and reaches 60 with about {at60}.</p>
      </section>
  </div>
  {gear_extra}
  <h2>Coming up</h2>
  <div class="ahead">{ahead}</div>
  </section>
  <section class="panel" id="legacy" role="tabpanel" aria-labelledby="tab-legacy" hidden>
  <h2>Legacy talents</h2>
  {legacy}
  </section>{rec_panels}
  <footer><p>Refreshed {refresh}{ah} · {profs}. Generated by the character planner; numbers are the fight lab's estimates for this build, not measurements. {ticks_note}
  <button class="reset" type="button" id="reset">Clear ticks</button></p></footer>
</main>
<script>
(function () {{
  var root = document.querySelector("main"), key = "town-" + (root && root.dataset.refresh || "");
  var state = {{}};
  try {{ state = JSON.parse(localStorage.getItem(key) || "{{}}"); }} catch (e) {{ state = {{}}; }}
  var boxes = document.querySelectorAll(".todo input");
  boxes.forEach(function (b) {{
    b.checked = !!state[b.id];
    b.addEventListener("change", function () {{
      state[b.id] = b.checked;
      try {{ localStorage.setItem(key, JSON.stringify(state)); }} catch (e) {{}}
    }});
  }});
  var tabs = Array.prototype.slice.call(document.querySelectorAll(".tab")), names = tabs.map(function (t) {{ return t.getAttribute("aria-controls"); }});
  function show(name, focus) {{
    if (names.indexOf(name) < 0) name = (root && root.dataset.default) || "town";
    tabs.forEach(function (t) {{
      var on = t.getAttribute("aria-controls") === name;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      if (on && focus) t.focus();
    }});
    try {{ localStorage.setItem("tab:" + (root && root.dataset.refresh || ""), name); }} catch (e) {{}}
  }}
  tabs.forEach(function (t, i) {{
    t.addEventListener("click", function () {{
      var n = t.getAttribute("aria-controls");
      if (location.hash === "#" + n) show(n); else location.hash = n;
    }});
    t.addEventListener("keydown", function (e) {{
      var k = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
      if (!k) return;
      e.preventDefault();
      var n = names[(i + k + names.length) % names.length];
      location.hash = n;
      show(n, true);
    }});
  }});
  window.addEventListener("hashchange", function () {{ show(location.hash.slice(1)); }});
  var start = location.hash.slice(1);
  var dflt = (root && root.dataset.default) || "town";
  if (names.indexOf(start) < 0) {{ try {{ start = localStorage.getItem("tab:" + (root && root.dataset.refresh || "")) || dflt; }} catch (e) {{ start = dflt; }} }}
  show(start);
  var r = document.getElementById("reset");
  if (r) r.addEventListener("click", function () {{
    state = {{}};
    boxes.forEach(function (b) {{ b.checked = false; }});
    try {{ localStorage.removeItem(key); }} catch (e) {{}}
  }});
}})();
{todo_script}
</script>
"""


def write(cfg, d, ctx):
    p = pathlib.Path(d) / "checklist.html"
    p.write_text(render(cfg, ctx), encoding="utf-8")
    return p
