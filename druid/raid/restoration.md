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
- **Swiftmend** heals a target with your **Rejuvenation** or **Regrowth** at once for that spell's whole periodic amount, every 15 seconds; on client 71309 its tooltip no longer says it consumes the heal over time, and the healer lab leaves it in place. The lab presses it when anyone falls under 35% health. It only works on a target with your heal over time, one more reason to keep **Rejuvenation** on the tank.
- This build has **Wild Growth** and no Nature's Swiftness. When two or more raid members are under 60% of their health, the lab channels **Tranquility** if it is ready (**Improved Tranquility** cuts its cooldown by 60%) and casts **Wild Growth** (a heal over time on the target's party, 6-second cooldown) otherwise.
- Mana shapes this build: **Reflection** (up to half your mana regeneration keeps going while you cast), **Living Spirit** and **Tranquil Spirit**, **Nature's Focus** (56% at 4 points) keeps your heals from being pushed back, and **Subtlety** (3 points) cuts the threat your heals make by 30%. **Starlight Wrath** (2 points) and **Nature's Reach** heal nothing: with **Genesis** 5 and **Nature's Majesty** 2 they are the 10 Balance points **Nature's Splendor** needs.

**Caveats**

- Mana runs out before cast time does. The lab drinks a mana potion as soon as you are 20% down, from the start of the fight, and casts **Innervate** on itself under 40% mana: for its 20 seconds all of your mana regeneration continues while you cast (its tooltip), which the lab models in full since 2026-10-17.
- Leave raid members above half health to their own regeneration and the other healers: the lab heals them only under 50%, the mana going to the tank.
- Forever gives low ranks less of your healing power (Blizzard's beta notes; the exact rule is not published). The lab assumes TBC's rule: **Healing Touch** ranks 9 to 11 keep their full bonus, rank 8 about 92% and rank 7 about 82%, so downrank only that far.
- If **Swiftmend** does use up the heal over time in game (Classic's did; the 71309 tooltip no longer says so), press it on a target whose **Rejuvenation** is worth losing and put a new one back after. The healer lab reads this from the tooltip.

**When to change it**

- A whole party hurt at once and standing together: **Tranquility** (a 10-second channel on your party within 20 yards).
- A tank or healer dies: **Rebirth** (30-minute cooldown) brings them back during the fight.
- Curses and poisons: **Remove Curse** and **Abolish Poison** are yours to cast. The lab does not model them, so dispel when the debuff would cost more health than your next heal restores.
- This build takes no **Nature's Swiftness**, **Naturalist** or **Moonglow**: the hand-made build under Other builds takes them, and a fifth point each in **Heart of the Wild** and **Nature's Focus**, in place of **Subtlety**, **Improved Tranquility**, **Bloom**, two of the five **Improved Regrowth** points and the Balance tier points (**Starlight Wrath**, **Nature's Reach**). In the lab's damage this build heals about 2.5% more.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Balance | 11 | Genesis 5, Starlight Wrath 2, Nature's Majesty 2, Nature's Reach 1, Nature's Splendor 1 |
| Restoration | 40 | Heart of the Wild 4, Nature's Focus 4, Reflection 3, Bloom 1, Gift of Nature 5, Subtlety 3, Improved Rejuvenation 3, Swiftmend 1, Tranquil Spirit 5, Improved Tranquility 2, Living Spirit 3, Improved Regrowth 5, Wild Growth 1 |

## The numbers

Healing capacity 0.70 (the raid damage it heals through in this project's healer lab), 417 healing per second. Healers are not in the community simulator.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.2.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Bad Hat](https://www.wowhead.com/forever/item=260212) | quest: Deadliest Catch (Alliance) or quest: Deadliest Catch (Horde) | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Dragon's Eye](https://www.wowhead.com/forever/item=10829) | Shade of Eranikus, The Temple of Atal'Hakkar, about 26% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Wildheart Spaulders](https://www.wowhead.com/forever/item=16718) | Gizrul the Slavener, Blackrock Spire, about 19% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [Robes of the Exalted](https://www.wowhead.com/forever/item=13346) | Baron Rivendare, Stratholme, about 14% a run | - |
| Wrist | [Bleak Howler Armguards](https://www.wowhead.com/forever/item=13208) | Gizrul the Slavener, Blackrock Spire, about 24% a run | [Enchant Bracer - Mana Regeneration](https://www.wowhead.com/forever/spell=23795) (needs Essence of Water x2; Argent Dawn, Honored) |
| Hands | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554) | Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Waist | [Whipvine Cord](https://www.wowhead.com/forever/item=18327) | Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Legs | [Devout Skirt](https://www.wowhead.com/forever/item=16694) | Baron Rivendare, Stratholme, about 9.0% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Faith Healer's Boots](https://www.wowhead.com/forever/item=22247) | Warchief Rend Blackhand, Blackrock Spire, about 16% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Finger | [Ring of Nature's Cycles](https://www.wowhead.com/forever/item=275740) | quest: Work Well Done | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Lucky Shovelnose Tuft](https://www.wowhead.com/forever/item=280060) | Bonesnout the Unbroken, Blackmaw Hold, about 33% a run | - |
| Main hand | [Gift of the Elven Magi](https://www.wowhead.com/forever/item=13360) | Grand Crusader Dathrohan, Stratholme, about 17% a run | [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) (Thorium Brotherhood, Honored) |
| Off hand | [Penelope's Rose](https://www.wowhead.com/forever/item=15805) | quest: Kirtonos the Herald | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |


#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 59.3.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Living Crown](https://www.wowhead.com/forever/item=252561) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Jeweled Amulet of Cainwyn](https://www.wowhead.com/forever/item=1443) *(an epic only the auction house sells (a world drop); otherwise [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about 1.0% less)* | world drop: the auction house, about 100 gold | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Feralheart Mantle](https://www.wowhead.com/forever/item=226785) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) | crafted, Leatherworking | - |
| Chest | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) | Shade of Hakkar, The Temple of Atal'Hakkar, about 1.6% a run | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Bleak Howler Armguards](https://www.wowhead.com/forever/item=13208) | Gizrul the Slavener, Blackrock Spire, about 24% a run | [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) (needs Living Essence x6; Argent Dawn, Revered) |
| Hands | [Feralheart Gauntlets](https://www.wowhead.com/forever/item=226784) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Caretaker's Cord](https://www.wowhead.com/forever/item=272398) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devout Skirt](https://www.wowhead.com/forever/item=16694) | Baron Rivendare, Stratholme, about 9.0% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Feralheart Sandals](https://www.wowhead.com/forever/item=226781) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Band of Mending](https://www.wowhead.com/forever/item=22334) | Grand Crusader Dathrohan, Stratholme, about 2.0% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Ankh of Life](https://www.wowhead.com/forever/item=1713) | world drop: the auction house, about 19 gold | - |
| Main hand | [Hammer of the Grand Crusader](https://www.wowhead.com/forever/item=18717) | Grand Crusader Dathrohan, Stratholme, about 19% a run | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) (needs Fel Crystal x4, Azerothium Bar x4, Stranglevine x4, Torbernite x4) |

*Currency: 100 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 59.3. It differs from True Pre-BiS in Neck (Wavefront Necklace, a summoned Abyssal lord's drop).

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Living Crown](https://www.wowhead.com/forever/item=252561) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Wavefront Necklace](https://www.wowhead.com/forever/item=20685) *(a summoned Abyssal lord's drop: a group fight; otherwise [Amulet of the Redeemed](https://www.wowhead.com/forever/item=22327), not raced)* | Lord Skwol, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 32% a kill by Classic's counts | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Grovekeeper Pauldrons](https://www.wowhead.com/forever/item=273894) *(a raid reward, from 2026-12-09; otherwise [Devout Mantle](https://www.wowhead.com/forever/item=16695), not raced)* | a raid of 2026-12-09, Leatherworking | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) | crafted, Leatherworking | - |
| Chest | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) | Shade of Hakkar, The Temple of Atal'Hakkar, about 1.6% a run | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Bleak Howler Armguards](https://www.wowhead.com/forever/item=13208) | Gizrul the Slavener, Blackrock Spire, about 24% a run | [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) (needs Living Essence x6; Argent Dawn, Revered) |
| Hands | [Feralheart Gauntlets](https://www.wowhead.com/forever/item=226784) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Caretaker's Cord](https://www.wowhead.com/forever/item=272398) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devout Skirt](https://www.wowhead.com/forever/item=16694) | Baron Rivendare, Stratholme, about 9.0% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Feralheart Sandals](https://www.wowhead.com/forever/item=226781) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Band of Mending](https://www.wowhead.com/forever/item=22334) | Grand Crusader Dathrohan, Stratholme, about 2.0% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Ankh of Life](https://www.wowhead.com/forever/item=1713) | world drop: the auction house, about 19 gold | - |
| Main hand | [Hammer of the Grand Crusader](https://www.wowhead.com/forever/item=18717) | Grand Crusader Dathrohan, Stratholme, about 19% a run | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) (needs Fel Crystal x4, Azerothium Bar x4, Stranglevine x4, Torbernite x4) |

*Currency: 100 Tarnished Undermine Reals.*

*Healer sets are chosen by the stat weights of this project's healer lab (healers are in no community simulator), with the lists' pools and rules and each list taking the list below's set when that is better; not yet for healers: set bonuses and item effects (the lab does not value them), no-PvP and faction sets, a check against published lists (the next pass).*

## Other builds of this spec

- [Restoration — Raid Healer](../research/raid/builds/resto-raid-healer.md) (11/0/40) — [open the talent tree](https://talentsforever.com/druid/60/05302001--5553005053113031-12)
- [Restoration — Regrowth / Nature's Grace, with a Balance dip](../research/raid/builds/resto-regrowth-natures-grace.md) (21/0/30) — [open the talent tree](https://talentsforever.com/druid/60/1532223110001--505300500311205-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-09 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309). Simulations, not in-game measurements. Do not hand-edit.*

*The live client is 1.60.1.71346 (2026-12-09); the spell and talent text these pages quote is on 1.60.1.71309; an update follows.*

