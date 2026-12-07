"""A character's own key layout (2026-11-22, Arcea: one layout for questing and for fighting players).

The user, to the audit session: "I want the keybinds to be both practical for Arcea questing and PvP. This doesn't need tyo be the
default for everything, just specific for this case", then "I think X, C, and V can be utlized more."

character.json `keys` holds the layout in the by-level guides' shape: bars of slots, each slot's binds by level ({"from", "spell"} or
{"from", "text"}; no bind yet = a free key). It adds what the guides' keys lack:
- per slot: `kind` (how it is pressed), `why` (why this key), `was` (its key on the old bars, for the rebind list) and, for a
  slot macro such as /use 13, `item_slot` (its label names the item worn there: plan.py passes the worn trinkets);
- `intro`, `source`, `ranking` (how fast each key is while strafing: an assumption the user's reach test overrides), `ahead` (what
  changes as the character levels), `setup`, `macros`, `options`, `no_key` (the active spells with no key, and why) and `needs`
  (clicked spells the keys rely on, for the training list).

For that character it replaces the guide's keys on the checklist (checklist.py) and gets a "Your keys" section in the README (plan.py).
The by-level guides, the class keybinds pages and every other character are untouched.
"""
import re


def block(cfg):
    """The character's own key layout, or None."""
    k = cfg.get("keys")
    return k if isinstance(k, dict) and k.get("bars") else None


def bind_at(slot, lv):
    """The bind a slot holds at level lv, or None (a free key)."""
    now = [b for b in sorted(slot.get("binds") or [], key=lambda b: b["from"]) if b["from"] <= lv]
    return now[-1] if now else None


def label(b):
    return b.get("spell") or re.sub(r"\*\*", "", b.get("text", ""))


def spells(cfg):
    """Spell names the layout uses: each bind's spell, the bold names of its text, and the clicked spells it relies on."""
    k = block(cfg)
    if not k:
        return set()
    out = set(k.get("needs") or [])
    for bar in k["bars"]:
        for s in bar.get("slots") or []:
            for b in s.get("binds") or []:
                if b.get("spell"):
                    out.add(b["spell"])
                out |= set(re.findall(r"\*\*([^*]+)\*\*", b.get("text", "")))
    return out


def resolved(k, worn):
    """The layout with each item-slot key (a slot macro such as /use 13: `item_slot` "trinket1") naming what is worn there now."""
    import copy
    k = copy.deepcopy(k)
    for bar in k["bars"]:
        for s in bar.get("slots") or []:
            if s.get("item_slot"):
                name = (worn or {}).get(s["item_slot"])
                for b in s.get("binds") or []:
                    b["text"] = f"{label(b)}: {name or 'nothing worn'}"
                    b.pop("spell", None)
    return k


def _cell(t):
    return str(t).replace("|", "/").replace("\n", " ")


def readme(cfg, lv, worn=None):
    """The README section: the bars at this level, what changes ahead, the rebind list, the set-up, the macros, the options and the
    spells with no key. `worn`: {item slot: name} for the item-slot keys."""
    k = block(cfg)
    if not k:
        return []
    k = resolved(k, worn)
    o = [f"## Your keys: {k.get('name') or 'questing and PvP'}", ""]
    o += [k["intro"], ""] if k.get("intro") else []
    for bar in k["bars"]:
        o += [f"**{bar['title']}**", "", f"| Key | At level {lv} | How you press it | Why here |", "|---|---|---|---|"]
        for s in bar.get("slots") or []:
            b = bind_at(s, lv)
            held = label(b) if b else "free" + (f" ({s['free']})" if s.get("free") else "")
            o.append(f"| {s['key']} | {_cell(held)} | {_cell(s.get('kind', ''))} | {_cell(s.get('why', ''))} |")
        o.append("")
    later = [a for a in k.get("ahead") or [] if a[0] is None or a[0] > lv]
    if later:
        o += ["**As you level** (each key keeps its job):", ""]
        o += [f"- {'Level ' + str(L) if L else 'Any time'}: {t}" for L, t in later] + [""]
    if not k.get("rebound"):
        moved = [s for bar in k["bars"] for s in bar.get("slots") or [] if s.get("was")]
        if moved:
            o += ["**Rebind once** (your old bars to this layout):", ""]
            o += [f"- {s['key']}: {s['was']}" for s in moved]
            o += [f"- {x}" for x in k.get("rebind_extra") or []] + [""]
    if k.get("setup"):
        o += ["**Set up once:**", ""] + [f"{i}. {x}" for i, x in enumerate(k["setup"], 1)] + [""]
    if k.get("macros"):
        o += ["**Macros** (Esc, Macros, New; pick the question-mark icon so the button shows the spell; "
              + k.get("macros_status", "none is tested in game yet") + "):", ""]
        for m in k["macros"]:
            o += [f"**{m['key']}**: {m['name']}", "", "```"] + m["lines"] + ["```", ""]
            o += [m["note"], ""] if m.get("note") else []
            if m.get("table"):   # (an item-id macro's key: which item each id is)
                head = m["table"][0]
                o += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
                o += ["| " + " | ".join(_cell(c) for c in row) + " |" for row in m["table"][1:]] + [""]
    if k.get("options"):
        o += ["**Options:**", ""] + [f"- {x}" for x in k["options"]] + [""]
    if k.get("no_key"):
        o += ["**No key, and why:**", ""] + [f"- **{n}**: {w}" for n, w in k["no_key"]] + [""]
    if k.get("ranking"):
        o += [k["ranking"], ""]
    if k.get("source"):
        o += [f"*{k['source']}*", ""]
    return o


def spec2(cfg):
    """A character's second talent spec (character.json `spec2`, 2026-12-07: Arcea's dual spec, Fire for raids and dungeons), or None."""
    x = cfg.get("spec2")
    return x if isinstance(x, dict) and x.get("allocation") else None


def groups(snap):
    """Blizzard's talent groups: [(is_active, points, {talent: ranks})]."""
    out = []
    for g in (snap or {}).get("specializations", {}).get("specialization_groups") or []:
        have = {}
        for s in g.get("specializations") or []:
            for t in s.get("talents") or []:
                n = (t.get("talent") or {}).get("name") or ((t.get("spell_tooltip") or {}).get("spell") or {}).get("name")
                if n:
                    have[n] = have.get(n, 0) + (t.get("talent_rank") or 0)
        out.append((bool(g.get("is_active", True)), sum(have.values()), have))
    return out


def spec2_want(cfg):
    return {n: k for v in (spec2(cfg) or {}).get("allocation", {}).values() for n, k in v}


def split_groups(cfg, snap):
    """(spec 1's group, spec 2's group), each (is_active, points, {talent: ranks}) or None. Without a second spec: the active group and
    None. With one (2026-12-07, Arcea): of two groups the one sharing the most ranks with spec 2 is spec 2's and the other spec 1's;
    a single group is spec 2's when more than half its points are spec 2's, else spec 1's."""
    gs = groups(snap)
    if not spec2(cfg):
        return next((g for g in gs if g[0]), None), None
    want = spec2_want(cfg)
    near = lambda g: sum(min(k, want.get(n, 0)) for n, k in g[2].items())
    if len(gs) >= 2:
        two = max(gs, key=near)
        one = max((g for g in gs if g is not two), key=lambda g: (g[0], g[1]))
        return one, two
    if gs and near(gs[0]) > 0.5 * max(1, gs[0][1]):
        return None, gs[0]
    return (gs[0] if gs else None), None


def spec2_readme(cfg, lv, snap=None, link=None):
    """The README section of the second spec: its talents (with Blizzard's second group when the data hold one), its keys on the same
    physical keys, its macros, its rotation and dungeon lines, and the checks the switch needs."""
    x = spec2(cfg)
    if not x:
        return []
    want = {n: k for v in x["allocation"].values() for n, k in v}
    o = [f"## Spec 2: {x['name']}", "", f"Approved {x['decided']}. {x.get('source', '')}", ""]
    o += [f"**Talents: {x['split']}**, the Fire raid page's pick (`{x['build']}`)" + (f": [open the talent tree]({link})" if link else "") + ".", ""]
    o += [f"- {t}: " + ", ".join(f"{n} {k}" for n, k in v) for t, v in x["allocation"].items() if v] + [""]
    if lv < 60:
        o += [f"**At {lv}: 50 points, in this order** (each row opens in time; the talent window refuses an illegal step anyway):", ""]
        o += [f"{i}. {s}" for i, s in enumerate(x.get("order_59") or [], 1)] + [""]
        o += [f"**At 60, the 51st point: {x['point_60']}.** {x.get('point_60_why', '')}", ""]
    g2 = split_groups(cfg, snap)[1]
    if g2:
        act, pts, have = g2
        diff = sorted(n for n in set(want) | set(have) if have.get(n, 0) != want.get(n, 0))
        o += [f"Blizzard's data show this spec with {pts} points ("
              + ("the active one at your last logout" if act else "not the active one at your last logout") + ")"
              + (": **it matches the build.**" if not diff else
                 ", against this build: " + ", ".join(f"{n} {have.get(n, 0)} (want {want.get(n, 0)})" for n in diff) + "."), ""]
    else:
        o += ["Blizzard's data show one talent group so far: the second spec appears here once you have filled it and logged out.", ""]
    o += [f"### Your keys: {x['name']}", "", "The same physical keys; ten change, each keeping its kind of job.", "",
          "| Key | PvP and solo (Frost) | **Fire** | Why |", "|---|---|---|---|"]
    o += [f"| {a} | {_cell(b)} | **{_cell(c)}** | {_cell(d)} |" for a, b, c, d in x.get("keys") or []] + [""]
    if x.get("keys_same"):
        o += [f"**The same in both:** {x['keys_same']}", ""]
    if x.get("keys_note"):
        o += [x["keys_note"], ""]
    if x.get("macros"):
        o += ["**Fire macros (new):**", ""]
        for m in x["macros"]:
            o += [f"**{m['key']}**: {m['name']}", "", "```"] + m["lines"] + ["```", ""] + ([m["note"], ""] if m.get("note") else [])
    if x.get("rotation"):
        o += ["### Fire in a raid", ""] + [f"- {r}" for r in x["rotation"]] + [""]
    if x.get("dungeons"):
        o += ["### Fire in a five-player dungeon", ""] + [f"- {r}" for r in x["dungeons"]] + [""]
    if x.get("setup_checks"):
        o += ["### Checks when you set it up (one line each)", ""] + [f"{i}. {c}" for i, c in enumerate(x["setup_checks"], 1)] + [""]
    if x.get("gear_note"):
        o += [x["gear_note"], ""]
    return o
