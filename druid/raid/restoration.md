# Restoration Druid — Raid (group)

[Druid](../README.md) > [Raid (group)](README.md) > Restoration

**[Restoration — Raid healing](../research/raid/builds/restoration-ml-heal.md)** (11/0/40) — [open the talent tree](https://talentsforever.com/druid/60/25002101--4403035153103251-12)

> 🔬 Derived build: found by this project's deep search over every legal build of the spec in the healer lab (this project's healing model; healers are not in the community simulator), then raced against the spec's builds; it beat the hand-made build (Restoration — Raid Healer), which stays below as the alternative. A model of the beta, to check at launch.

## How to heal

<details open>
<summary>The healing priorities, why they work, and when to change them</summary>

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

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Balance | 11 | Genesis 5, Starlight Wrath 2, Nature's Majesty 2, Nature's Reach 1, Nature's Splendor 1 |
| Restoration | 40 | Heart of the Wild 4, Nature's Focus 4, Reflection 3, Bloom 1, Gift of Nature 5, Subtlety 3, Improved Rejuvenation 3, Swiftmend 1, Tranquil Spirit 5, Improved Tranquility 2, Living Spirit 3, Improved Regrowth 5, Wild Growth 1 |

</details>

## The numbers

<details>
<summary>Healing capacity and the three gear lists</summary>

Healing capacity 0.70 (the raid damage it heals through in this project's healer lab), 417 healing per second. Healers are not in the community simulator.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.2.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Bad Hat](https://www.wowhead.com/forever/item=260212) | quest: Deadliest Catch | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Dragon's Eye](https://www.wowhead.com/forever/item=10829) | Shade of Eranikus, The Temple of Atal'Hakkar, about 26% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Wildheart Spaulders](https://www.wowhead.com/forever/item=16718) | Gizrul the Slavener, Blackrock Spire, about 19% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [Robes of the Exalted](https://www.wowhead.com/forever/item=13346) | Baron Rivendare, Stratholme, about 14% a run | - |
| Wrist | [Bleak Howler Armguards](https://www.wowhead.com/forever/item=13208) | Gizrul the Slavener, Blackrock Spire, about 24% a run | [Enchant Bracer - Mana Regeneration](https://www.wowhead.com/forever/spell=23795) |
| Hands | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554) | Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Waist | [Whipvine Cord](https://www.wowhead.com/forever/item=18327) | Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Legs | [Devout Skirt](https://www.wowhead.com/forever/item=16694) | Baron Rivendare, Stratholme, about 9.0% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Faith Healer's Boots](https://www.wowhead.com/forever/item=22247) | Warchief Rend Blackhand, Blackrock Spire, about 16% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Finger | [Ring of Nature's Cycles](https://www.wowhead.com/forever/item=275740) | quest: Work Well Done | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Lucky Shovelnose Tuft](https://www.wowhead.com/forever/item=280060) | Bonesnout the Unbroken, Blackmaw Hold, about 33% a run | - |
| Main hand | [Gift of the Elven Magi](https://www.wowhead.com/forever/item=13360) | Grand Crusader Dathrohan, Stratholme, about 17% a run | [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) (Thorium Brotherhood, Honored) |
| Off hand | [Penelope's Rose](https://www.wowhead.com/forever/item=15805) | quest: Kirtonos the Herald | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | not raced | not raced | - |
| Neck | not raced | not raced | Pyrite x4, Rosecap x4 |
| Shoulders | not raced | not raced | - |
| Back | not raced | not raced | - |
| Chest | not raced | not raced | - |
| Wrist | not raced | not raced | Essence of Water x2; Argent Dawn, Honored |
| Hands | not raced | not raced | - |
| Waist | not raced | not raced | - |
| Legs | not raced | not raced | - |
| Feet | not raced | not raced | - |
| Finger | not raced | not raced | - |
| Finger | not raced | not raced | - |
| Trinket | not raced | not raced | - |
| Trinket | not raced | not raced | - |
| Main hand | not raced | not raced | - |
| Off hand | not raced | not raced | Essence of Air, Essence of Water |

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 58.9.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Living Crown](https://www.wowhead.com/forever/item=252561) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Jeweled Amulet of Cainwyn](https://www.wowhead.com/forever/item=1443) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Feralheart Mantle](https://www.wowhead.com/forever/item=226785) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) | crafted, Leatherworking | - |
| Chest | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) | Shade of Hakkar, The Temple of Atal'Hakkar, about 1.6% a run | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Bleak Howler Armguards](https://www.wowhead.com/forever/item=13208) | Gizrul the Slavener, Blackrock Spire, about 24% a run | [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) |
| Hands | [Feralheart Gauntlets](https://www.wowhead.com/forever/item=226784) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Sash of Mercy](https://www.wowhead.com/forever/item=14553) | world drop: the auction house | - |
| Legs | [Leggings of Arcana](https://www.wowhead.com/forever/item=12756) | quest (its turn-in comes from the auction house), quest: Leggings of Arcana | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Feralheart Sandals](https://www.wowhead.com/forever/item=226781) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Band of Mending](https://www.wowhead.com/forever/item=22334) | Grand Crusader Dathrohan, Stratholme, about 2.0% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Ankh of Life](https://www.wowhead.com/forever/item=1713) | world drop: the auction house | - |
| Main hand | [Glowing Brightwood Staff](https://www.wowhead.com/forever/item=812) | world drop: the auction house | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | not raced | not raced | - |
| Neck | *without the auction house:* [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about 1.0% less capacity<br>world drop: the auction house | not raced | Pyrite x4, Rosecap x4 |
| Shoulders | not raced | not raced | - |
| Back | not raced | not raced | - |
| Chest | not raced | not raced | - |
| Wrist | not raced | not raced | Living Essence x6; Argent Dawn, Revered |
| Hands | not raced | not raced | - |
| Waist | not raced | not raced | - |
| Legs | not raced | not raced | - |
| Feet | not raced | not raced | - |
| Finger | not raced | not raced | - |
| Finger | not raced | not raced | - |
| Trinket | not raced | not raced | - |
| Trinket | not raced | not raced | - |
| Main hand | not raced | not raced | Fel Crystal x4, Azerothium Bar x4, Stranglevine x4, Torbernite x4 |

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 62.3.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Living Crown](https://www.wowhead.com/forever/item=252561) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Jeweled Amulet of Cainwyn](https://www.wowhead.com/forever/item=1443) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shoulders of the First Priestess](https://www.wowhead.com/forever/item=279487) *(a raid reward)* | Anara Chillwind, Hyjal Summit, seen in 1 of 23 kills | - |
| Back | [Shroud of Vitality](https://www.wowhead.com/forever/item=278317) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 2 of 13 kills | - |
| Chest | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) | Shade of Hakkar, The Temple of Atal'Hakkar, about 1.6% a run | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Shackles of Lost Sisters](https://www.wowhead.com/forever/item=278505) *(a raid reward)* | Kathris, Hyjal Summit, seen in 1 of 39 kills | [Enchant Bracer - Superior Spirit](https://www.wowhead.com/forever/item=16218) |
| Hands | [Hands of the Ancestors](https://www.wowhead.com/forever/item=278947) *(a raid reward)* | Elder Tangleclaw, The Barrow Deeps, about 6.0% a kill | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of Restorative Gales](https://www.wowhead.com/forever/item=278272) *(a raid reward)* | Sylvestris Dusksong, Hyjal Summit, seen in 4 of 36 kills | - |
| Legs | [Leggings of Arcana](https://www.wowhead.com/forever/item=12756) | quest (its turn-in comes from the auction house), quest: Leggings of Arcana | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Feralheart Sandals](https://www.wowhead.com/forever/item=226781) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Votive Ring](https://www.wowhead.com/forever/item=278519) *(a raid reward)* | Bandalar, Hyjal Summit, about 11% a kill | - |
| Finger | [Band of Mending](https://www.wowhead.com/forever/item=22334) | Grand Crusader Dathrohan, Stratholme, about 2.0% a run | - |
| Trinket | [Shard of the Scale](https://www.wowhead.com/forever/item=17064) *(a raid reward)* | Onyxia, Onyxia's Lair, about 8.7% a kill | - |
| Trinket | [Ankh of Life](https://www.wowhead.com/forever/item=1713) | world drop: the auction house | - |
| Main hand | [Gallowsbough](https://www.wowhead.com/forever/item=278664) *(a raid reward)* | Khalith the Dreadspinner, The Barrow Deeps, about 9.1% a kill | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | not raced | not raced | - |
| Neck | *without the auction house:* [Amulet of the Redeemed](https://www.wowhead.com/forever/item=22327), not raced<br>Tier 0.5 chain, Stratholme | not raced | Pyrite x4, Rosecap x4 |
| Shoulders | *without the raids:* [Theramore Shoulderpads](https://www.wowhead.com/forever/item=271953), not raced<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | not raced | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), not raced<br>crafted, Leatherworking | not raced | - |
| Chest | not raced | not raced | - |
| Wrist | *without the raids:* [Bleak Howler Armguards](https://www.wowhead.com/forever/item=13208), not raced<br>Gizrul the Slavener, Blackrock Spire, about 24% a run | not raced | - |
| Hands | *without the raids:* [Theramore Handwraps](https://www.wowhead.com/forever/item=271945), not raced<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | not raced | - |
| Waist | *without the raids:* [Wisdom of the Timbermaw](https://www.wowhead.com/forever/item=19047), not raced<br>crafted, Tailoring | not raced | - |
| Legs | not raced | not raced | - |
| Feet | not raced | not raced | - |
| Finger | *without the raids:* [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395), not raced<br>Prince Tortheldrin, Dire Maul, about 17% a run | not raced | - |
| Finger | not raced | not raced | - |
| Trinket | *without the raids:* [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), not raced<br>Ambassador Flamelash, Blackrock Depths, about 23% a run | not raced | - |
| Trinket | not raced | not raced | - |
| Main hand | *without the raids:* [Glowing Brightwood Staff](https://www.wowhead.com/forever/item=812), not raced<br>world drop: the auction house | not raced | Fel Crystal x4, Azerothium Bar x4, Stranglevine x4, Torbernite x4 |

</details>

</details>

> **Note**
>
> 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which. Healer sets are chosen by the stat weights of this project's healer lab (healers are in no community simulator), with the lists' pools and rules and each list taking the list below's set when that is better; not yet for healers: set bonuses and item effects (the lab does not value them), no-PvP and faction sets, a check against published lists (the next pass).

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The items our healer lab can value, most healing power first.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The values come from our healer lab's stat values for this build in its True Pre-BiS set (2026-12-01).

For a healer, "Gain (model)" is the item's stats valued in healing power by our healer lab's stat values for this build in its True Pre-BiS set (2026-12-01). A proc, a crit bonus, maximum mana and a potion's mana are "not measured" until the lab plays the item itself. Once the lab measures each item's remove-one capacity, the rows split into Core, Worth it and Marginal, as on the damage pages.

### The set (to be grouped)

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | about 102 healing power | 14 |
| Lesser Mana Oil (main hand) | +20 healing, +10 mana every 5 sec, 30 min | about 71 healing power | 8 |
| Elixir of Sages | +2% crit, +25 Spirit, 1 hour | about 57 healing power | 14 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | about 56 healing power | 14 |
| Sage's Tea | +44 healing (Well Fed), 15 min | about 44 healing power | 26 |
| Greater Cleric's Elixir | +40 healing, 1 hour | about 40 healing power | 14 |
| Flask of Distilled Wisdom | +2,000 maximum mana, 2 hours | not measured (maximum mana is no stat in the lab) | 2 |
| Major Mana Potion | restores mana, once a pull | not measured (the lab drinks it in every run) | 20 |

The stats' values are measured with the whole set on, so the gains do not add up.

<details>
<summary>Where they come from</summary>

- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).
- **Lesser Mana Oil (main hand)**: Enchanting.
- **Elixir of Sages**: Alchemy 275. The recipe is sold for Merchant's Favor with the Azeroth Commerce Authority; we assume it needs Honored (not confirmed).
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Sage's Tea**: Cooking 250, from 1 Morning Glory Dew and 2 Mountain Silversage. The recipe drops from Deadwind Ogre Mages in Deadwind Pass (Wowhead Forever, read 2026-12-11).
- **Greater Cleric's Elixir**: Alchemy 195. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).
- **Flask of Distilled Wisdom**: Alchemy. The recipe drops from Grand Crusader Dathrohan in Stratholme, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Major Mana Potion**: Alchemy.

</details>

### Shopping list for one raid night

- [ ] 14 × Greater Mageblood Elixir
- [ ] 8 × Lesser Mana Oil
- [ ] 14 × Elixir of Sages
- [ ] 14 × Cerebral Cortex Compound (turn-in)
- [ ] 26 × Sage's Tea
- [ ] 14 × Greater Cleric's Elixir
- [ ] 2 × Flask of Distilled Wisdom
- [ ] 20 × Major Mana Potion

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Major Mender's Potion | +88 healing for 30 sec when the raid takes heavy damage. It shares the potion cooldown. |
| Wild Thornroot | Gift of the Wild |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.

The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).

</details>

<details>
<summary>How this was chosen</summary>

- **How healers are measured.** Healers are not in the community's simulator. Our healer lab keeps a five-player group alive for five minutes, and a build's capacity is the damage it can heal through.
- **What was left out, and why.**
  - Brilliant Mana Oil and Mageblood Elixir need the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Greater Mageblood Elixir, Elixir of Sages, Greater Cleric's Elixir: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Distilled Wisdom, 1 Greater Mageblood Elixir, 1 Elixir of Sages, 1 Greater Cleric's Elixir, 4 Sage's Tea, 1 Cerebral Cortex Compound, 2 Lesser Mana Oil (main hand).
  - Per boss pull: 1 Major Mana Potion.
  - Per death, to put back: 1 each of Greater Mageblood Elixir, Elixir of Sages, Greater Cleric's Elixir, Sage's Tea, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil stays on the weapon through a death (checked in game).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Restoration — Raid Healer](../research/raid/builds/resto-raid-healer.md) (11/0/40) — [open the talent tree](https://talentsforever.com/druid/60/05302001--5553005053113031-12)
- [Restoration — Regrowth / Nature's Grace, with a Balance dip](../research/raid/builds/resto-regrowth-natures-grace.md) (21/0/30) — [open the talent tree](https://talentsforever.com/druid/60/1532223110001--505300500311205-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427). Simulations, not in-game measurements. Do not hand-edit.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

