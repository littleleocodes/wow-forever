# Discipline Priest — Raid (group)

[Priest](../README.md) > [Raid (group)](README.md) > Discipline

**[Discipline — Raid healing](../research/raid/builds/discipline-ml-heal.md)** (29/22/0) — [open the talent tree](https://talentsforever.com/priest/60/10431503133001103-3150102323002--12)

> 🔬 Derived build: found by this project's deep search over every legal build of the spec in the healer lab (this project's healing model; healers are not in the community simulator), then raced against the spec's builds; it beat the hand-made build (Discipline — Penance / Divine Aegis / Power Infusion), which stays below as the alternative. A model of the beta, to check at launch.

## How to heal

<details open>
<summary>The healing priorities, why they work, and when to change them</summary>

The healer lab plays Discipline with the class's heal choices: **Penance** on the tank whenever it is ready, downranked **Greater Heal** on the tank, **Prayer of Healing** when the group drops below 60%, and **Power Word: Shield** and **Flash Heal** for emergencies. **Divine Aegis** and **Soul Warding** are what the deep Discipline points buy here; this build, the deep search's winner, takes neither **Power Infusion** nor **Renewed Hope**.

**Why it works**

- **Penance** goes on the tank whenever it comes off cooldown and he is missing most of what it heals: 425 healing at once and every second for 2 seconds, 385 mana less **Improved Healing**'s 15%. It heals more per mana than **Heal** and **Greater Heal**, and the healer lab measured about 4% more capacity than keeping it for emergencies.
- **Greater Heal** on the tank is your biggest heal. Start it when he is missing about half of what it heals and a boss swing is coming, at the lowest rank that covers the damage.
- In an emergency (anyone below 20% health): **Power Word: Shield** on the tank if Weakened Soul is gone, then **Penance** if it is ready, then a full-rank **Flash Heal**. **Soul Warding** removes the shield's 4-second cooldown and cuts its cost by 15%; **Improved Power Word: Shield** makes it absorb 20% more.
- Each critical direct heal leaves an absorb of 15% of the heal on the target (**Divine Aegis**, at most 1,200) and gives him 25% more armor for 15 seconds (**Inspiration**); **Holy Specialization** makes the crits more common.
- **Inner Focus** on a full-rank **Greater Heal** when the tank is missing more than half of one; **Prayer of Healing** when two or more of the group drop below 60% (the tuned policy; the default was 70%); **Renew** on the tank once he is missing a fifth of his health.

**Caveats**

- Mana runs out first. **Meditation** keeps half your regeneration going while you cast; the tuned policy takes a mana potion below 40% of your mana.
- The lab shields only in emergencies: shielding the tank every time Weakened Soul ends measured slightly worse there, because the shields cost mana the fight runs short of.
- Ranks far below your level get less from your healing power (a Forever change; the formula is our assumption). In our model **Greater Heal** ranks 3 to 5 lose nothing, so downranking within **Greater Heal** still pays.
- This build gives up **Power Infusion**, **Renewed Hope**, **Spiritual Guidance**, **Spiritual Healing** and **Prayer of Mending**; in the healer lab it holds about 6% less than the Holy page's build (0.65 against 0.69).
- **Silent Resolve** (3 points) cuts the threat your spells cause by 30%: the healer lab models no threat, so it measures nothing there.

**When to change it**

- **Litany of Light** (2 points) gives back 10% of a heal's base cost when it differs from your previous heal: alternate heals when two fit equally well. The second point measured +3.6% capacity in the healer lab (2026-11-09).
- With mana to spare, shield the tank more often: the lab's shields only went out in emergencies because mana ran out first.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Discipline | 29 | Power in Light 1, Twin Disciplines 4, Silent Resolve 3, Holy Precision 1, Mental Strength 5, Mental Agility 3, Inner Focus 1, Improved Power Word: Shield 3, Meditation 3, Soul Warding 1, Penance 1, Divine Aegis 3 |
| Holy | 22 | Twilight Focus 3, Improved Renew 1, Holy Specialization 5, Divine Fury 1, Blessed Recovery 2, Inspiration 3, Holy Reach 2, Improved Healing 3, Litany of Light 2 |

</details>

## The numbers

<details>
<summary>Healing capacity and the three gear lists</summary>

Healing capacity 0.65 (the raid damage it heals through in this project's healer lab), 357 healing per second. Healers are not in the community simulator.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.2.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Bad Hat](https://www.wowhead.com/forever/item=260212) | quest: Deadliest Catch | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Tooth of Gnarr](https://www.wowhead.com/forever/item=13141) | General Drakkisath, Blackrock Spire, about 25% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [Robes of the Exalted](https://www.wowhead.com/forever/item=13346) | Baron Rivendare, Stratholme, about 14% a run | - |
| Wrist | [Wyrmthalak's Shackles](https://www.wowhead.com/forever/item=13958) | quest: Maxwell's Mission | [Enchant Bracer - Mana Regeneration](https://www.wowhead.com/forever/spell=23795) |
| Hands | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554) | Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Waist | [Whipvine Cord](https://www.wowhead.com/forever/item=18327) | Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Legs | [Padre's Trousers](https://www.wowhead.com/forever/item=18386) | Illyanna Ravenoak, Dire Maul, about 19% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Faith Healer's Boots](https://www.wowhead.com/forever/item=22247) | Warchief Rend Blackhand, Blackrock Spire, about 16% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Finger | [Rosewine Circle](https://www.wowhead.com/forever/item=13178) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | Magister Kalendris, Dire Maul, about 17% a run | - |
| Main hand | [Gift of the Elven Magi](https://www.wowhead.com/forever/item=13360) | Grand Crusader Dathrohan, Stratholme, about 17% a run | [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) (Thorium Brotherhood, Honored) |
| Off hand | [Penelope's Rose](https://www.wowhead.com/forever/item=15805) | quest: Kirtonos the Herald | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Cairnstone Sliver](https://www.wowhead.com/forever/item=9654) | quest: The Morrow Stone | - |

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
| Ranged/relic | not raced | not raced | - |

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 60.4.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Crown](https://www.wowhead.com/forever/item=226947) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Jeweled Amulet of Cainwyn](https://www.wowhead.com/forever/item=1443) *(an epic only the auction house sells (a world drop))* | world drop: the auction house | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Virtuous Mantle](https://www.wowhead.com/forever/item=226951) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) | crafted, Leatherworking | - |
| Chest | [Embrace of the Wind Serpent](https://www.wowhead.com/forever/item=12462) | Shade of Hakkar, The Temple of Atal'Hakkar, about 1.6% a run | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Virtuous Bracers](https://www.wowhead.com/forever/item=226949) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) |
| Hands | [Virtuous Mitts](https://www.wowhead.com/forever/item=226950) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Virtuous Belt](https://www.wowhead.com/forever/item=226948) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Padre's Trousers](https://www.wowhead.com/forever/item=18386) | Illyanna Ravenoak, Dire Maul, about 19% a run | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Virtuous Sandals](https://www.wowhead.com/forever/item=226952) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Band of Mending](https://www.wowhead.com/forever/item=22334) | Grand Crusader Dathrohan, Stratholme, about 2.0% a run | - |
| Finger | [Emerald Flame Ring](https://www.wowhead.com/forever/item=18395) | Prince Tortheldrin, Dire Maul, about 17% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | Magister Kalendris, Dire Maul, about 17% a run | - |
| Main hand | [Glowing Brightwood Staff](https://www.wowhead.com/forever/item=812) | world drop: the auction house | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761) | Death Knight Darkreaver, Scholomance, about 25% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | not raced | not raced | - |
| Neck | *without the auction house:* [Tempest Talisman](https://www.wowhead.com/forever/item=18317), about 0.5% less capacity<br>dungeon, Hydrospawn, Dire Maul | not raced | Pyrite x4, Rosecap x4 |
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
| Ranged/relic | not raced | not raced | - |

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 64.2. Here it differs from True Pre-BiS outside the raid slots, in Finger (Rosewine Circle): the True BiS make chose it with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Headdress of Enduring Faith](https://www.wowhead.com/forever/item=278318) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 3 of 13 kills | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Neck | [Jeweled Amulet of Cainwyn](https://www.wowhead.com/forever/item=1443) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Pauldrons of Conviction](https://www.wowhead.com/forever/item=280917) *(a raid reward)* | Corrupted Pauldrons of the Sentinel from Kathris (Hyjal Summit; seen in 20 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Shroud of Vitality](https://www.wowhead.com/forever/item=278317) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 2 of 13 kills | - |
| Chest | [Robe of Unseen Whispers](https://www.wowhead.com/forever/item=278420) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 11% a kill | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Shackles of Lost Sisters](https://www.wowhead.com/forever/item=278505) *(a raid reward)* | Kathris, Hyjal Summit, seen in 1 of 39 kills | [Enchant Bracer - Healing Power](https://www.wowhead.com/forever/spell=23796) |
| Hands | [Last Seer's Handwraps](https://www.wowhead.com/forever/item=278508) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 11% a kill | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of Restorative Gales](https://www.wowhead.com/forever/item=278272) *(a raid reward)* | Sylvestris Dusksong, Hyjal Summit, seen in 4 of 36 kills | - |
| Legs | [Moonwoven Leggings](https://www.wowhead.com/forever/item=278203) *(a raid reward)* | Bandalar, Hyjal Summit, about 12% a kill | [Lesser Arcane Amalgamation (+8 Spirit)](https://www.wowhead.com/forever/item=11649) |
| Feet | [Virtuous Sandals](https://www.wowhead.com/forever/item=226952) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Votive Ring](https://www.wowhead.com/forever/item=278519) *(a raid reward)* | Bandalar, Hyjal Summit, about 11% a kill | - |
| Finger | [Rosewine Circle](https://www.wowhead.com/forever/item=13178) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Trinket | [Shard of the Scale](https://www.wowhead.com/forever/item=17064) *(a raid reward)* | Onyxia, Onyxia's Lair, about 8.7% a kill | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Main hand | [Gallowsbough](https://www.wowhead.com/forever/item=278664) *(a raid reward)* | Khalith the Dreadspinner, The Barrow Deeps, about 9.1% a kill | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) |
| Ranged/relic | [Torch of Light](https://www.wowhead.com/forever/item=279246) *(a raid reward)* | crafted, Enchanting (raid materials: Hyjal Summit and The Barrow Deeps) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Virtuous Crown](https://www.wowhead.com/forever/item=226947), not raced<br>Tier 0.5 chain, sold by Deliana | not raced | - |
| Neck | *without the auction house:* [Tooth of Gnarr](https://www.wowhead.com/forever/item=13141), not raced<br>General Drakkisath, Blackrock Spire, about 25% a run | not raced | Pyrite x4, Rosecap x4 |
| Shoulders | *without the raids:* [Mantle of Lost Hope](https://www.wowhead.com/forever/item=22234), not raced<br>dungeon, Lord Roccor, Blackrock Depths | not raced | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), not raced<br>crafted, Leatherworking | not raced | - |
| Chest | *without the raids:* [Virtuous Robe](https://www.wowhead.com/forever/item=226945), not raced<br>Tier 0.5 chain, sold by Deliana | not raced | - |
| Wrist | *without the raids:* [Virtuous Bracers](https://www.wowhead.com/forever/item=226949), not raced<br>Tier 0.5 chain, sold by Deliana | not raced | Living Essence x6; Argent Dawn, Revered |
| Hands | *without the raids:* [Virtuous Mitts](https://www.wowhead.com/forever/item=226950), not raced<br>Tier 0.5 chain, sold by Deliana | not raced | - |
| Waist | *without the raids:* [Whipvine Cord](https://www.wowhead.com/forever/item=18327), not raced<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | not raced | - |
| Legs | *without the raids:* [Padre's Trousers](https://www.wowhead.com/forever/item=18386), not raced<br>Illyanna Ravenoak, Dire Maul, about 19% a run | not raced | - |
| Feet | not raced | not raced | - |
| Finger | *without the raids:* [Band of Mending](https://www.wowhead.com/forever/item=22334), not raced<br>Grand Crusader Dathrohan, Stratholme, about 2.0% a run | not raced | - |
| Finger | not raced | not raced | - |
| Trinket | *without the raids:* [Shard of the Splithooves](https://www.wowhead.com/forever/item=10659), not raced<br>quest: Heroes of Old | not raced | - |
| Trinket | not raced | not raced | - |
| Main hand | *without the raids:* [Glowing Brightwood Staff](https://www.wowhead.com/forever/item=812), not raced<br>world drop: the auction house | not raced | Fel Crystal x4, Azerothium Bar x4, Stranglevine x4, Torbernite x4 |
| Ranged/relic | *without the raids:* [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), not raced<br>Death Knight Darkreaver, Scholomance, about 25% a run | not raced | - |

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
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | about 115 healing power | 14 |
| Lesser Mana Oil (main hand) | +20 healing, +10 mana every 5 sec, 30 min | about 78 healing power | 8 |
| Elixir of Sages | +2% crit, +25 Spirit, 1 hour | about 58 healing power | 14 |
| Sage's Tea | +44 healing (Well Fed), 15 min | about 44 healing power | 26 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | about 42 healing power | 14 |
| Greater Cleric's Elixir | +40 healing, 1 hour | about 40 healing power | 14 |
| Flask of Distilled Wisdom | +2,000 maximum mana, 2 hours | not measured (maximum mana is no stat in the lab) | 2 |
| Major Mana Potion | restores mana, once a pull | not measured (the lab drinks it in every run) | 20 |

The stats' values are measured with the whole set on, so the gains do not add up.

<details>
<summary>Where they come from</summary>

- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).
- **Lesser Mana Oil (main hand)**: Enchanting.
- **Elixir of Sages**: Alchemy 275. The recipe is sold for Merchant's Favor with the Azeroth Commerce Authority; we assume it needs Honored (not confirmed).
- **Sage's Tea**: Cooking 250, from 1 Morning Glory Dew and 2 Mountain Silversage. The recipe drops from Deadwind Ogre Mages in Deadwind Pass (Wowhead Forever, read 2026-12-11).
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Greater Cleric's Elixir**: Alchemy 195. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).
- **Flask of Distilled Wisdom**: Alchemy. The recipe drops from Grand Crusader Dathrohan in Stratholme, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Major Mana Potion**: Alchemy.

</details>

### Shopping list for one raid night

- [ ] 14 × Greater Mageblood Elixir
- [ ] 8 × Lesser Mana Oil
- [ ] 14 × Elixir of Sages
- [ ] 26 × Sage's Tea
- [ ] 14 × Cerebral Cortex Compound (turn-in)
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
| Sacred Candle | Prayer of Fortitude, Prayer of Spirit and Prayer of Shadow Protection. In Forever each one buffs the whole raid for 1 hour, and a death removes it, so a night of wipes takes about 14 candles a prayer (one an hour, and one after each wipe). |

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

- [Discipline — Penance / Divine Aegis / Power Infusion](../research/raid/builds/disc-penance-healer.md) (31/20/0) — [open the talent tree](https://talentsforever.com/priest/60/005203031330011531-215050030301--12)

</details>

## Builds that play as a hybrid

<details>
<summary>Builds with 30+ points here that are ranked on a hybrid's page</summary>

- Discipline/Holy — Smite (31/17/3): 30+ points in Discipline, but it plays as the [Smite](smite.md); it is ranked there

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427). Simulations, not in-game measurements. Do not hand-edit.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

