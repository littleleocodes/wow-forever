"""The raid pages' layout pass (2026-12-12; the user via the Delegator: "the GitHub overhauled" is the page layout).

Applied to a rendered raid page's text, after its consumables sections (raidsim/consumables_section.py). It changes how the page shows
what it already says, never a number:
- each gear table becomes a short table (Slot | Item | Enchant) and a fold with where each item comes from and the 2nd and 3rd best;
  the set's detail lines (hit, set bonuses, currency) go into that fold;
- the per-list DPS line becomes a small table;
- the simulator links go into a fold, one line a list;
- "Notes on the lists" and the 2nd/3rd-best note become a NOTE box;
- no money figure (the user, 2026-12-11: "Keep price stuff off", then "Yes remove those prices too"): an auction house price goes, the
  words stay ("world drop: the auction house", "rarely listed" where the auction history shows it); the weapon lines in "The numbers"
  read "(on the auction house)". Respec fees are not touched (they are not on raid pages).
apply(text) is idempotent: a page that already has the layout is returned unchanged.
"""
import re

LAYOUT = "B"   # "B": a visible "Where it comes from" column (the Delegator's recommendation to the user, 2026-12-12); "A": the source in the fold
FOLDS = True   # (the user, 2026-12-12) every "## " section's body folded under its heading, each gear list its own fold (fold())
FOLD_HORDE = True   # (the user, 2026-12-11: Alliance only) each Horde gear table folded whole under "Horde set"; no table removed
MARKS = ("| Slot | Item | Enchant |", "| Slot | Item | Where it comes from | Enchant |")
ROW = re.compile(r"^\| (?P<slot>[^|]+?) \| (?P<best>.*?) \| (?P<second>.*?) \| (?P<third>.*?) \|$")
GOLD = r"[0-9][0-9,.]*\s*(?:gold|g)\b"
PRICE_SUBS = [
    (re.compile(r", asking about " + GOLD + r" \(rarely sold\)"), ""),
    (re.compile(r", about " + GOLD), ""),
    (re.compile(r"(the auction house), about \d+ copper each"), r"\1"),   # the hunters' ammo lines
    (re.compile(r" \(about " + GOLD + r" on one realm's (?:Alliance |Horde )?auction house, [A-Z][a-z]+ \d{4}\)"), " (on the auction house)"),
]
MONEY = re.compile(r"\b\d[\d,.]*\s*(?:gold|silver|copper|g|s|c)\b(?![-\w])")


def strip_prices(text):
    for rx, new in PRICE_SUBS:
        text = rx.sub(new, text)
    return text


def money_hits(text):
    """Money figures left outside code blocks (the gate after the render)."""
    hits, code = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            code = not code
            continue
        if code:
            continue
        for m in re.finditer(r"\b\d[\d,.]*\s*(?:gold|silver|copper)\b", line):
            hits.append((n, line[max(0, m.start() - 60): m.end() + 20]))
    return hits


def split_best(cell):
    """(item, enchant, source) of a Best cell: the item link (and a note in italics after it), the Enchant segment, the rest."""
    segs = cell.split("<br>")
    item, ench, src = segs[0], [], []
    for s in segs[1:]:
        (ench if s.startswith("Enchant: ") else src).append(s[len("Enchant: "):] if s.startswith("Enchant: ") else s)
    return item, "<br>".join(ench) or "-", "<br>".join(src) or "-"


def split_needs(ench):
    """'[Enchant](url) (needs Pyrite x4, Rosecap x4)' -> ('[Enchant](url)', 'Pyrite x4, Rosecap x4')."""
    m = re.match(r"(.*?) \(needs ([^()]*)\)$", ench)
    return (m.group(1), m.group(2)) if m else (ench, "")


def gear_block(rows, details, layout=None):
    """One gear table in the layout: "A" (Slot | Item | Enchant; the best item's source in the fold) or "B" (Slot | Item | Where it
    comes from | Enchant; the enchant's materials in the fold with the 2nd and 3rd best)."""
    layout = layout or LAYOUT
    if layout == "B":
        head = ["| Slot | Item | Where it comes from | Enchant |", "|---|---|---|---|"]
        fold = ["| Slot | 2nd best | 3rd best | Enchant materials |", "|---|---|---|---|"]
        summary = "The 2nd and 3rd best, the enchants' materials, and the set's details"
    else:
        head = ["| Slot | Item | Enchant |", "|---|---|---|"]
        fold = ["| Slot | Where the best comes from | 2nd best | 3rd best |", "|---|---|---|---|"]
        summary = "Where each item comes from, the 2nd and 3rd best, and the set's details"
    for r in rows:
        m = ROW.match(r)
        item, ench, src = split_best(m["best"])
        if layout == "B":
            e, needs = split_needs(ench)
            head.append(f"| {m['slot']} | {item} | {src} | {e} |")
            fold.append(f"| {m['slot']} | {m['second']} | {m['third']} | {needs or '-'} |")
        else:
            head.append(f"| {m['slot']} | {item} | {ench} |")
            fold.append(f"| {m['slot']} | {src} | {m['second']} | {m['third']} |")
    out = head + ["", "<details>", f"<summary>{summary}</summary>", ""] + fold
    if details:
        out += [""] + details
    return out + ["", "</details>"]


def dps_table(line):
    """'**This build in each list's set** (...): Easy Pre-BiS 814; True Pre-BiS 945 (+16.1% over Easy Pre-BiS); ...' -> a table."""
    m = re.match(r"(\*\*This build in each list's set\*\* \([^)]*\)): (.*)\.$", line)
    if not m:
        return None
    rows, after = [], []
    for part in top_split(m.group(2), "; "):
        # a part: "<list> <number>", then "(<against Easy Pre-BiS>)", then a remark on True BiS against True Pre-BiS:
        # ", 0.6% below True Pre-BiS (why)" or ", 0.2% below True Pre-BiS: inside the 0.5% the pages count as a tie (why)"
        p = re.match(r"(.+?) (\d[\d,.]*)(?: \(([^()]*)\))?(?:, (.*?))?(?: \((.*)\))?$", part)
        if not p:
            return None
        cell = "; ".join(x for x in (p.group(3), p.group(4)) if x) or "-"
        rows.append(f"| {p.group(1)} | {p.group(2)} | {cell} |")
        if p.group(5):
            after.append(f"*{p.group(1)}: {p.group(5)}.*")
    col = "Tank value" if "tank value" in m.group(1) else "DPS"
    return ([m.group(1) + ":", "", f"| List | {col} | Against Easy Pre-BiS |", "|---|---|---|"] + rows
            + (["", *after] if after else []))


def top_split(s, sep):
    """s split on sep outside parentheses."""
    out, depth, cur, i = [], 0, "", 0
    while i < len(s):
        if depth == 0 and s.startswith(sep, i):
            out.append(cur)
            cur, i = "", i + len(sep)
            continue
        depth += {"(": 1, ")": -1}.get(s[i], 0)
        cur += s[i]
        i += 1
    return out + [cur]


def sim_links(line):
    m = re.match(r"\*\*Open in the simulator\*\* \(([^)]*)\): (.*)\.$", line)
    if not m:
        return None
    parts = m.group(2).split("; ")
    return (["<details>", "<summary>Open each list in the simulator</summary>", "", m.group(1)[0].upper() + m.group(1)[1:] + ".", ""]
            + [f"- {p}" for p in parts] + ["", "</details>"])


LISTS = ("#### Easy Pre-BiS", "#### True Pre-BiS", "#### True BiS")
OPEN = ("How to play", "How to heal")   # (the Delegator, 2026-12-12 09:23) open at load; every other section closed
SIM_SUMMARY = "<summary>Open each list in the simulator</summary>"
# (the Delegator, 2026-12-12 09:33) a section fold's summary says what is inside, not the heading's words again; a heading the map
# lacks keeps its own name
SUMMARIES = {
    "How to play": "The rotation, step by step",
    "How to heal": "The healing priorities, why they work, and when to change them",
    "Why this rotation": "Why it works, its caveats, and when to change it",
    "Talents": "Each tree's talents and ranks",
    "Consumables: raid ready": "What to bring, how much each adds, and the shopping list",
    "Consumables: raid ready (tanking)": "What to bring as a tank, how much each adds, and the shopping list",
    "Tanking": "The bear tank build, its tank value, how it was checked, and its three gear lists",
    "Other builds of this spec": "The other builds of this spec, with their talent links",
    "Builds that play as a hybrid": "Builds with 30+ points here that are ranked on a hybrid's page",
}


def summary_for(name, body):
    """The fold's summary for a "## " section: SUMMARIES, and for The numbers by what the section opens with (DPS, tank value or
    healing capacity)."""
    if name == "The numbers":
        first = next((x for x in body if x.strip()), "")
        if first.startswith("Healing capacity"):
            return "Healing capacity and the three gear lists"
        if first.startswith("Tank value"):
            return "Tank value, how the build was checked, and the three gear lists"
        return "DPS, how the build was checked, and the three gear lists"
    return SUMMARIES.get(name, name)


def _trim(body):
    while body and body[0] == "":
        body = body[1:]
    while body and body[-1] == "":
        body = body[:-1]
    return body


def _fold_lists(body):
    """Inside a section: each gear list (#### Easy Pre-BiS, True Pre-BiS, True BiS) keeps its heading and its rule line (the italic line
    right under it) visible, and the rest of the list goes into a fold. A list ends at the next list, at the simulator links' fold, at a
    NOTE box or at the section's end."""
    out, i, n = [], 0, len(body)
    while i < n:
        if body[i] not in LISTS:
            out.append(body[i])
            i += 1
            continue
        name = body[i][len("#### "):]
        j = i + 1
        while j < n and body[j] == "":
            j += 1
        head = [body[i], ""]
        if j < n and body[j].startswith("*") and not body[j].startswith("**"):   # the rule (and "Average item level N.")
            head += [body[j], ""]
            j += 1
        k = j
        while k < n and body[k] not in LISTS and body[k] != "> [!NOTE]" and not (
                body[k] == "<details>" and k + 1 < n and body[k + 1] == SIM_SUMMARY):
            k += 1
        inner = _trim(body[j:k])
        out += head + (["<details>", f"<summary>The {name} set</summary>", ""] + inner + ["", "</details>", ""] if inner else [])
        i = k
    return out


ALERT = re.compile(r"^> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]$")


def unalert(text):
    """GitHub's file view renders no alert box nested in another element ("alerts cannot be nested within other elements"): inside a
    fold "> [!TIP]" shows as a plain quote that starts with the literal "[!TIP]" (found on the pushed pages, 2026-12-12). Inside a fold
    an alert becomes an ordinary quote: the marker line goes when the box already opens with a bold line of its own, else it becomes a
    bold label ("> **Tip**") and a ">" line (the Delegator, 2026-12-12 09:43). Alerts outside every fold stay. Idempotent."""
    lines, out, depth = text.split("\n"), [], 0
    for i, x in enumerate(lines):
        if x.startswith("<details"):
            depth += 1
        elif x == "</details>":
            depth -= 1
        m = ALERT.match(x)
        if m and depth > 0:
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if not nxt.startswith("> **"):
                out += [f"> **{m.group(1).capitalize()}**", ">"]
            continue
        out.append(x)
    return "\n".join(out)


def fold(text):
    """(The user, 2026-12-12: "I like B layout, but want all the sections to foldable. So you can browse only what you need. Whether
    that's easy bis or true bis list. I also like the layout of the Consumable but think that entire section should be foldable.")
    Every "## " section keeps its heading where it is (GitHub's outline and the section's link are unchanged) and its body goes into a
    fold under it: "How to play" / "How to heal" open at load, every other section closed. Inside a section each gear list is a fold of
    its own (_fold_lists). The title and the lines above the first "## " and the footer (from its "---") stay outside every fold.
    Idempotent: a page whose first section is already folded is returned unchanged."""
    lines = text.split("\n")
    heads = [i for i, x in enumerate(lines) if x.startswith("## ")]
    if not heads:
        return text
    foot = max((i for i, x in enumerate(lines) if x == "---"), default=len(lines))
    h0 = heads[0]
    nxt = next((x for x in lines[h0 + 1:] if x != ""), "")
    if nxt.startswith("<details"):
        return unalert(text)
    out = lines[:h0]
    for a, h in enumerate(heads):
        if h >= foot:
            break
        end = min(heads[a + 1] if a + 1 < len(heads) else foot, foot)
        name = lines[h][3:]
        body = _trim(_fold_lists(lines[h + 1:end]))
        out += [lines[h], "", "<details open>" if name in OPEN else "<details>", f"<summary>{summary_for(name, body)}</summary>", ""] + body + [
            "", "</details>", ""]
    out += lines[foot:]
    return unalert(re.sub(r"\n{3,}", "\n\n", "\n".join(out)))


def apply(text, layout=None):
    if any(m in text for m in MARKS):
        return fold(text) if FOLDS else text
    text = strip_prices(text)
    lines = text.split("\n")
    out, i, n = [], 0, len(lines)
    in_gear = False
    note_23 = None
    horde = False
    while i < n:
        line = lines[i]
        if line.startswith("**Gear: the three lists**"):
            in_gear = True
        if in_gear and line.startswith("## "):
            in_gear = False
            if note_23:   # a gear section with no notes block: its 2nd/3rd-best note alone in the box, at the section's end (Feral
                # Combat has two gear sections, the cat's with no notes block: carried on, its note had been overwritten by the bear's)
                out += ["> [!NOTE]", "> " + note_23, ""]
                note_23 = None
        if in_gear and line == "| Slot | Best | 2nd best | 3rd best |":
            rows, j = [], i + 2
            while j < n and lines[j].startswith("| "):
                rows.append(lines[j])
                j += 1
            k, details = j, []
            while k < n and (lines[k] == "" or (lines[k].startswith("*") and lines[k].endswith("*") and not lines[k].startswith("**")
                                                 and not lines[k].startswith("*2nd and 3rd best:"))):
                if lines[k]:
                    details.append(lines[k])
                k += 1
            # keep the blank lines' rhythm: a fold, then one blank line before what follows
            out += gear_block(rows, details, layout) + [""]
            if horde:
                out += ["</details>", ""]
                horde = False
            i = k
            continue
        if in_gear and FOLD_HORDE and line == "**Horde**":
            out += ["<details>", "<summary>Horde set</summary>", ""]
            horde = True
            i += 1
            continue
        if in_gear:
            t = dps_table(line)
            if t:
                out += t
                i += 1
                continue
            t = sim_links(line)
            if t:
                out += t
                i += 1
                continue
            if line.startswith("*2nd and 3rd best:"):
                note_23 = line.strip("*")
                i += 1
                while i < n and lines[i] == "":
                    i += 1
                continue
            if line == "**Notes on the lists:**":
                j, notes = i + 1, []
                while j < n and (lines[j] == "" or lines[j].startswith("- ") or lines[j].startswith("  ")):
                    if lines[j]:
                        notes.append(lines[j])
                    j += 1
                    if j < n and lines[j] == "" and (j + 1 >= n or not lines[j + 1].startswith(("- ", "  "))):
                        break
                if note_23:
                    notes.append("- " + note_23)
                    note_23 = None
                out += ["> [!NOTE]", "> **Notes on the lists**", ">"] + ["> " + x for x in notes] + [""]
                i = j
                while i < n and lines[i] == "":
                    i += 1
                continue
        out.append(line)
        i += 1
    if note_23:   # a page with no notes block: the 2nd/3rd-best note alone in the box, before the section's end
        k = next((x for x in range(len(out)) if out[x].startswith("## Consumables")), len(out))
        out[k:k] = ["> [!NOTE]", "> " + note_23, ""]
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return fold(text) if FOLDS else text
