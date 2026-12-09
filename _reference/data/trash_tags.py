"""What a talent does on raid trash (2026-11-23; the user, via the audit session: "within raid settings we're also clearing trash mobs",
narrowed: the boss fight picks the build, and only points that are dead on a boss get the trash wording or move). Read from the Forever
tooltip (our reading; nothing measured): area damage, control put on enemies, more damage to a controlled enemy; and whether a talent
is a defensive button. A module of its own, not utility_tags.py: the leveling play check's inputs fingerprint hashes utility_tags.py,
and these readings change no tag (2026-11-23, the audit session's check of the pause's fingerprints).
"""
import functools
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

# What a talent does on raid trash (2026-11-23, the user, via the audit session: "within raid settings we're also clearing trash mobs"):
# area damage, control put on enemies, more damage to a controlled enemy. Read from the Forever tooltip (our reading; nothing measured).
_AREA_SPELLS = (r"blizzard|flamestrike|arcane explosion|cone of cold|blast wave|consecration|holy wrath|hurricane|volley|multi-shot|whirlwind|"
                r"cleave|thunder clap|hellfire|rain of fire|swipe|chain lightning|fire nova|magma totem|blade flurry|sweeping strikes|"
                r"explosive trap|immolation trap|holy nova|frost nova|demoralizing|piercing howl")
TRASH = [("area", r"all (?:nearby )?enem|nearby enem|enemies (?:within|in front|in a)|additional (?:nearby )?(?:targets?|opponents?|enem\w*)|"
                  r"up to \d+ (?:additional )?(?:targets|enemies)|in a cone|area of effect|\bradius\b|\b(?:" + _AREA_SPELLS + r")\b"),
         ("control", r"(?<!resist )(?<!immune to )\b(?:freez(?:e|es)|roots?(?! of)|immobiliz(?:e|es)|snares?|slows? (?:the|its|their|enem\w*|"
                     r"targets?|down)|daze[sd]?|stuns? (?:the|its|their|enem\w*|targets?|for|all)|fears? (?:the|its|their|enem\w*|targets?)|"
                     r"knock(?:back|s back|s down)|incapacitat\w*|disorient\w*|reduc\w* (?:the |their |its )?movement speed|"
                     r"movement speed (?:is )?reduced|chance to (?:stun|freeze|root|daze|immobilize|fear|incapacitate))\b"),
         ("on controlled", r"(?:against|to|on) (?:\w+ )?(?:frozen|stunned|rooted|immobilized|snared|slowed|dazed) (?:targets?|enemies)|"
                           r"targets? (?:that are )?(?:frozen|stunned|rooted|immobilized)")]
_SELF = r"(?:duration of|resist|immune to)[^.]*?\b(?:fears?|stuns?|disorients?|charms?|silences?|movement impairing)\b[^.]*?\byou\b"


@functools.lru_cache(maxsize=None)
def _tips(cls):
    return {t["name"]: str((t.get("ranks") or [""])[-1]) for tr in json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8"))["trees"]
            for t in tr["talents"]}


def _rank_tip(cls, name, rank):
    """The tooltip of `rank` points (1-based), else the top rank's (2026-12-09, the second read, item 33: a 2-point Booming Voice had
    quoted the 5-point numbers)."""
    for tr in json.load(open(HERE / "forever-talents" / f"{cls}.json", encoding="utf-8"))["trees"]:
        for t in tr["talents"]:
            if t["name"] == name and t.get("ranks"):
                return str(t["ranks"][min(max(int(rank), 1), len(t["ranks"])) - 1])
    return ""


def trash_use(cls, name, rank=None):
    """What a talent does on raid trash, as the tooltip's sentence that says it (2026-11-23), or None: a tooltip with area damage, control
    put on enemies or more damage to a controlled enemy; a resistance for you alone is none. With `rank`, that rank's numbers."""
    txt = (_rank_tip(cls, name, rank) if rank else _tips(cls).get(name)) or ""
    # (the second read, item 55) the client's own typo, "reduces the Rage cost by of your Shouts" (Booming Voice)
    txt = txt.replace("the Rage cost by of your", "the Rage cost of your")
    if not txt or (re.search(_SELF, txt, re.I) and not re.search(r"enem|target", txt, re.I)):
        return None
    for s in re.split(r"(?<=[.!?])\s", txt.strip()):   # the first sentence that names the trash use (Ice Lance: its frozen-target bonus)
        if any(re.search(rx, s, re.I) for _, rx in TRASH):
            s = s.rstrip(".")
            return s[:1].lower() + s[1:]
    return None


# (2026-12-04, the narrow re-pin; the Delegator's design answer on Balance) value to the raid the simulator does not play and no tag reads:
# a talent named here is credited by the raid play check's (c) and the page says what it does in one line
RAID_UTILITY = {("druid", "Dreamstate"): "in a raid your Innervate goes to a healer, and this gives you 20% of its effect a point as well; "
                                         "the simulator casts Innervate only on yourself"}


def raid_utility(cls, name):
    """The one-line raid value of a talent the simulator cannot see (RAID_UTILITY), or None."""
    return RAID_UTILITY.get((cls, name))


def defensive_button(cls, name):
    """True for a talent whose tooltip is a protection you press (2026-11-23: Ice Block, kept as a raid button though it changes no boss
    damage): "protecting you", immunity, an absorb, less damage taken."""
    return bool(re.search(r"protecting you|immune|absorb|damage taken|cannot be (?:attacked|harmed)", _tips(cls).get(name) or "", re.I))
