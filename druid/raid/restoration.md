# Restoration Druid — Raid (group)

[Druid](../README.md) > [Raid (group)](README.md) > Restoration

**[Restoration — Raid healing](../research/raid/builds/restoration-ml-heal.md)** (11/0/40) — [open the talent tree](https://talentsforever.com/druid/60/25002101--4403035153103251-12)

> 🔬 Derived build: found by this project's deep search over every legal build of the spec in the healer lab (this project's healing model; healers are not in the community simulator), then raced against the spec's builds; it beat the hand-made build (Restoration — Raid Healer), which stays below as the alternative. A model of the beta, to check at launch.

## How to heal

Keep **Rejuvenation** on the tank and heal it with **Healing Touch** at the rank that covers the health it is missing. **Regrowth** is for raid members who drop under half health, **Swiftmend** is your emergency button, **Tranquility** and **Wild Growth** your group heals, and mana is what runs out first.

**Why it works**

- **Healing Touch** is the biggest share of your healing in the healer lab. Start it on the tank when it is missing at least about half of what your top rank heals and the next boss hit is on its way: a 3.5-second cast (this build takes no **Naturalist**, which would shorten it), and a rank sized to the missing health saves mana over the top rank (840 mana, 10% less with **Tranquil Spirit**).
- **Rejuvenation** is the next biggest share. Keep it on the tank whenever it is missing more than 5% of its health, always at the top rank: it is instant and costs 360 mana, **Improved Rejuvenation**, **Gift of Nature** and **Genesis** (10% more periodic healing) add to it, and **Nature's Splendor** stretches it by 3 seconds. Its ticks can crit since the 24 Sep build (so can Wild Growth and **Tranquility**), which the lab counts since 2026-10-17.
- **Regrowth** is the fast heal: a 2-second cast with a direct heal and a heal over time (6 seconds longer with **Nature's Splendor**), and **Improved Regrowth** (5 points) adds 50% to its critical chance. The lab gives a raid member under half health a **Rejuvenation** first and a **Regrowth** if they still need it, and casts **Regrowth** on the tank when it is missing about a full one.
- **Bloom** (the build's newest point, in the healer lab since 2026-11-08): when a **Rejuvenation** or **Regrowth** of yours runs out by its duration, the target is healed for 100% of your Spirit (50% if it was dispelled). So let them run out where you can, and **Living Spirit** (+15% Spirit) feeds it.
- **Swiftmend** consumes the **Rejuvenation** or **Regrowth** on the target and heals at once for that spell's whole periodic amount, every 15 seconds (Forever's tooltip says "the consumed spell"). The lab presses it when anyone falls under 35% health. It only works on a target with your heal over time, one more reason to keep **Rejuvenation** on the tank.
- This build has **Wild Growth** and no Nature's Swiftness. When two or more raid members are under 60% of their health, the lab channels **Tranquility** if it is ready (**Improved Tranquility** cuts its cooldown by 60%) and casts **Wild Growth** (a heal over time on the target's party, 6-second cooldown) otherwise.
- Mana shapes this build: **Reflection** (up to half your mana regeneration keeps going while you cast), **Living Spirit** and **Tranquil Spirit**, **Nature's Focus** (56% at 4 points) keeps your heals from being pushed back, and **Subtlety** (3 points) cuts the threat your heals make by 30%. **Improved Wrath** (2 points) and **Nature's Reach** heal nothing: with **Genesis** 5 and **Nature's Majesty** 2 they are the 10 Balance points **Nature's Splendor** needs.

**Caveats**

- Mana runs out before cast time does. The lab drinks a mana potion as soon as you are 20% down, from the start of the fight, and casts **Innervate** on itself under 40% mana: for its 20 seconds all of your mana regeneration continues while you cast (its tooltip), which the lab models in full since 2026-10-17.
- Leave raid members above half health to their own regeneration and the other healers: the lab heals them only under 50%, the mana going to the tank.
- Forever gives low ranks less of your healing power (Blizzard's beta notes; the exact rule is not published). The lab assumes TBC's rule: **Healing Touch** ranks 9 to 11 keep their full bonus, rank 8 about 92% and rank 7 about 82%, so downrank only that far.
- **Swiftmend** uses up the heal over time it heals from, so press it on a target whose **Rejuvenation** is worth losing, and put a new one back after. The healer lab reads this from the tooltip.

**When to change it**

- A whole party hurt at once and standing together: **Tranquility** (a 10-second channel on your party within 20 yards).
- A tank or healer dies: **Rebirth** (30-minute cooldown) brings them back during the fight.
- Curses and poisons: **Remove Curse** and **Abolish Poison** are yours to cast. The lab does not model them, so dispel when the debuff would cost more health than your next heal restores.
- This build takes no **Nature's Swiftness**, **Naturalist** or **Moonglow**: the hand-made build under Other builds takes them, and a fifth point each in **Heart of the Wild** and **Nature's Focus**, in place of **Subtlety**, **Improved Tranquility**, **Bloom**, two of the five **Improved Regrowth** points and the Balance tier points (**Improved Wrath**, **Nature's Reach**). In the lab's damage this build heals about 2.5% more.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Balance | 11 | Improved Wrath 2, Genesis 5, Nature's Majesty 2, Nature's Reach 1, Nature's Splendor 1 |
| Restoration | 40 | Nature's Focus 4, Heart of the Wild 4, Reflection 3, Subtlety 3, Gift of Nature 5, Bloom 1, Tranquil Spirit 5, Improved Rejuvenation 3, Swiftmend 1, Living Spirit 3, Improved Tranquility 2, Improved Regrowth 5, Wild Growth 1 |

## The numbers

Healing capacity 0.70 (the raid damage it heals through in this project's healer lab), 417 healing per second. Healers are not in the community simulator.

**The gear** (average item level: Pre-BiS 60.7; Raid BiS 62.0; chosen by the stat weights this project's healer lab measures for this build, the healing capacity each stat adds; healers are in no community simulator, so this is our model; each item opens its Wowhead page, with where it drops and its enchant):

| Slot | Pre-BiS | Raid BiS |
|---|---|---|
| Head | [Living Crown](https://www.wowhead.com/forever/item=252561) · *Leatherworking*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11649) | [Living Crown](https://www.wowhead.com/forever/item=252561) · *Leatherworking*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11649) |
| Neck | [Wavefront Necklace](https://www.wowhead.com/forever/item=20685) · *Lord Skwol, Silithus* | [Wavefront Necklace](https://www.wowhead.com/forever/item=20685) · *Lord Skwol, Silithus* |
| Shoulders | [Mantle of the Scarlet Crusade](https://www.wowhead.com/forever/item=22405) · *Cannon Master Willey, Stratholme* | [Mantle of the Scarlet Crusade](https://www.wowhead.com/forever/item=22405) · *Cannon Master Willey, Stratholme* |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) · *Leatherworking* | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) · *Leatherworking* |
| Chest | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) · *Avatar of Hakkar, The Temple of Atal'Hakkar*<br>+ [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) · *Avatar of Hakkar, The Temple of Atal'Hakkar*<br>+ [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bleak Howler Armguards](https://www.wowhead.com/forever/item=13208) · *Gizrul the Slavener, Blackrock Spire*<br>+ [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) | [Bleak Howler Armguards](https://www.wowhead.com/forever/item=13208) · *Gizrul the Slavener, Blackrock Spire*<br>+ [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) |
| Hands | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554) · *Princess Moira Bronzebeard, Blackrock Depths* | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554) · *Princess Moira Bronzebeard, Blackrock Depths* |
| Waist | [Wisdom of the Timbermaw](https://www.wowhead.com/forever/item=19047) · *Tailoring* | [Corehound Belt](https://www.wowhead.com/forever/item=19162) · *Leatherworking* |
| Legs | [Devout Skirt](https://www.wowhead.com/forever/item=16694) · *Baron Rivendare, Stratholme*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11649) | [Devout Skirt](https://www.wowhead.com/forever/item=16694) · *Baron Rivendare, Stratholme*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11649) |
| Feet | [Ogreseer Tower Boots](https://www.wowhead.com/forever/item=13282) · *Spirestone Lord Magus, Blackrock Spire*<br>+ [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) | [Ogreseer Tower Boots](https://www.wowhead.com/forever/item=13282) · *Spirestone Lord Magus, Blackrock Spire*<br>+ [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Warden's Signet of Resolve](https://www.wowhead.com/forever/item=275983) · *The Watchers reputation* | [Warden's Signet of Resolve](https://www.wowhead.com/forever/item=275983) · *The Watchers reputation* |
| Finger | [Band of Mending](https://www.wowhead.com/forever/item=22334) · *Balnazzar, Stratholme* | [Cauterizing Band](https://www.wowhead.com/forever/item=19140) · *Majordomo Executus, Molten Core* |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) · *Ambassador Flamelash, Blackrock Depths* | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) · *Ambassador Flamelash, Blackrock Depths* |
| Trinket | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) · *Magister Kalendris, Dire Maul* | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) · *Magister Kalendris, Dire Maul* |
| Main hand | [Gift of the Elven Magi](https://www.wowhead.com/forever/item=13360) · *Balnazzar, Stratholme*<br>+ [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) | [Gift of the Elven Magi](https://www.wowhead.com/forever/item=13360) · *Balnazzar, Stratholme*<br>+ [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) |
| Off hand | [Thaurissan's Royal Scepter](https://www.wowhead.com/forever/item=11928) · *Emperor Dagran Thaurissan, Blackrock Depths* | [Thaurissan's Royal Scepter](https://www.wowhead.com/forever/item=11928) · *Emperor Dagran Thaurissan, Blackrock Depths* |

*Molten Core is not in Forever: no raid is open yet, and the raids of 2026-12-09 are The Barrow Deeps, Hyjal Summit and Onyxia's Lair. These sets still count raid gear (Raid BiS: Corehound Belt, Cauterizing Band (Molten Core)). The gear lists are being made again.*

## Other builds of this spec

- [Restoration — Raid Healer](../research/raid/builds/resto-raid-healer.md) (11/0/40) — [open the talent tree](https://talentsforever.com/druid/60/05302001--5553005053113031-12)
- [Restoration — Regrowth / Nature's Grace, with a Balance dip](../research/raid/builds/resto-regrowth-natures-grace.md) (21/0/30) — [open the talent tree](https://talentsforever.com/druid/60/1532223110001--505300500311205-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-11-23 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938). Simulations, not in-game measurements. Do not hand-edit.*

*The live client is 1.60.1.71037 (2026-11-20); these pages are on 1.60.1.70938; an update follows. Windfury Totem's buff changed in client 1.60.1.71037 and the raid simulator used here predates it: full-raid numbers of melee builds assume the old totem.*

