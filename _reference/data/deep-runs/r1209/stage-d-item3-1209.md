# Stage D, item 3 (read-only), 2026-12-09

Nothing here is adopted. The cache read is D:/World of Warcraft/_forever_/Cache/ADB/enUS/DBCache.bin: build 71346, written 2026-12-09 22:28,
newest push 114950. Pin 9d41fb062.

## Pushes 114837 and later, by what they touch

| Push | Touches |
|---|---|
| 114837, 114848, 114871, 114885, 114947 | SpellMisc rows only (no spell name decoded) |
| 114844 | Symbol of Divinity, Symbol of Life (items) |
| 114847 | Summon Warhorse, Teach Summon Felsteed (effects) |
| 114850 | Moonsilver Blade |
| 114852 | four aura-option rows (the 12-08 weapon procs' family) |
| 114854 | Warlock Pet Scaling (416189) effect 20: auto attack -20% (as at the pin) |
| 114858 | Life Tap |
| 114860 | Tier 1 Balance 5P (Insect Swarm), Tier 1 Hunter 5P (Aimed and Multi-Shot) |
| 114863 | Tier 1 Hunter 5P (adds Strider Kick), Tier 1 Shadow 5P (now Shadow Word: Death) |
| 114864 | 28 items and the set-bonus spells (Tier 1 sets) |
| 114896 | 14 spells: Serpent Sting, Rupture, Tranquility, Burning Blade, Fiery Armaments, Poison Spear, Rotting Spit and seven unnamed |
| 114905 | one interrupt row |
| 114913 | Aura of Zeal |
| **114915** | **Hunter Pet Scaling (415429) effect 19 and Warlock Pet Scaling (416189) effect 20: auto attack -20% -> -17%** |
| 114921 | item 22268 |
| 114930 | Enrage |
| 114932 | one duration row, one SpellMisc row |
| 114935, 114945 | spell 1334683 and three effects |

**Finding (push 114915):** the pets' auto attack cut is now -17%, not -20%. The simulator reads -20% from its spell store at the pin
(sim/hunter/pets.go line 101, Hunter Pet Scaling's A_MOD_AUTOATTACK_DAMAGE). A hunter pet's white swing is 0.83/0.80 = 3.75% above
what every pet hunter number of ours models. The demons are not affected by our default (`WOW_FOREVER_DEMON_SWING_CUT` off: no cut),
and the demon question stays the live logs' (a demon that does take the cut would take -17%, not -20%).

## Parity's research-entry breaks (parity-1208.md)

Every break sits in an entry with no page pick, and each upstream build that wins there is already on a page through another entry:
- hunter melee-dps: upstream's SV Melee build (892 there) is the Beast-Survival pick (beast-survival-sv-melee-preset-raid, 985.6 in
  survival-pet-raid's page record); the Survival pick (996.5) is above it.
- warlock fire-destro-raid, incinerate-raid, sb-raid: upstream's Destro build (909 there) is the Destruction page's entry, destro-raid,
  level with its preset by construction (949.6 / 949.6 in the page record).
- hunter mm-lonewolf-raid: its page pick moved to marksmanship-ml-raid in mm-raid (2026-12-08), the build upstream's arm used.
No page consequence.

## Class books

No source names a class book in The Barrow Deeps or Hyjal Summit; the raids opened today and their loot is not public yet (the fan
guides say so). The simulator's database has neither raid. The trainer-ranks assumption stays; re-check after the first kills are
logged on Wowhead.

## Still to do in item 3

Live logs (the demon swing, Hunter's Mark rank 4 in a log), reachable reputations (The Watchers), and the Tier 1 5-piece changes above
when a simulator carries them.
