"""Balance's raid guide cut to what is true of the simulator's rotation and this build (2026-12-01, the audit session's read, finding 3):
the page plays the official simulator's Balance list (apls/druid/upstream/balance-default.apl.json: Moonfire and Insect Swarm when off the
boss, Hurricane on four or more targets, Starfire while Eclipse is up, Wrath the filler and the pre-pull cast, Innervate on a mana
condition); the numbers are the page record's (druid/research/raid/raidsim/balance-dps-page.json, balance-eclipse-preset-raid: casts and
shares a full-raid fight). Every sentence about our old rotation searches and the training dummy goes. The file keeps its own format."""
import json
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "guides" / "druid.json"
b = P.read_bytes()
t = b.decode("utf-8")
crlf = "\r\n" in t
g = json.loads(t)


def find(d, spec):
    for k, v in d.items():
        if k == spec:
            return v
        if isinstance(v, dict):
            r = find(v, spec)
            if r:
                return r


r = find(g, "Balance")["raid"]
assert r["why"][3].startswith("**Starfire** is your filler"), "STOP: the guide is not the one read"
r["why"] = [
    "**Moonkin Form** for the whole fight: it gives all party or raid members within 45 yards 3% spell critical strike chance and doubles "
    "how often **Omen of Clarity** makes your next spell free. You cannot heal while in the form.",
    "**Moonfire** whenever it is off the boss, then **Insect Swarm** whenever it is off: 13 and 12 casts a fight, 16% and 15% of your "
    "damage. Recast each one when it runs out, not before: recasting a running one throws away the ticks it had left.",
    "**Starfire** while **Eclipse** is up: your **Wrath** casts build it, and the list casts **Starfire** for as long as it lasts. 44 casts "
    "a fight, 55% of your damage.",
    "**Wrath** fills every other gap and is the cast you start before the pull: 25 casts a fight, 14% of your damage.",
    "**Innervate** when your mana runs low: in a full raid, with Blessing of Wisdom and Mana Spring, about one fight in three.",
]
r["caveats"] = [r["caveats"][0], r["caveats"][1]]   # moving; pushback (the training-dummy caveat goes)
assert r["caveats"][0].startswith("Moving") and r["caveats"][1].startswith("Damage taken"), "STOP: caveats not as read"
r["diverge"] = [
    "When the boss will die before a 3-second **Starfire** can land, cast an instant **Moonfire** instead: its first hit lands at once.",
    "In the last 10 seconds of a fight, skip a new **Insect Swarm**: most of its ticks would land on nothing.",
    "On four or more enemies the list casts **Hurricane**: it hits every enemy in the area each second for 10 seconds.",
    "If you end fights with mana to spare, your raid may want **Innervate** on a healer instead: it works on any target.",
]
ea = json.dumps(json.loads(t), indent=1, ensure_ascii=False) + "\n" != t.replace("\r\n", "\n")
out = json.dumps(g, indent=1, ensure_ascii=ea) + "\n"
P.write_bytes((out.replace("\n", "\r\n") if crlf else out).encode("utf-8"))
print("written", P)
