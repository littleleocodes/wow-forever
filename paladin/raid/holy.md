# Holy Paladin — Raid (group)

[Paladin](../README.md) > [Raid (group)](README.md) > Holy

**[Holy — Raid healing](../research/raid/builds/holy-ml-heal.md)** (32/5/14) — [open the talent tree](https://talentsforever.com/paladin/60/54320215001101151-5-250300202-12)

> 🔬 Derived build: found by this project's deep search over every legal build of the spec in the healer lab (this project's healing model; healers are not in the community simulator), then raced against the spec's builds; it beat the hand-made build (Holy — Raid Healer), which stays below as the alternative. A model of the beta, to check at launch.

## How to heal

<details open>
<summary>The healing priorities, why they work, and when to change them</summary>

You heal with **Holy Light** on the tank, in the rank that covers what he is missing, and **Flash of Light** on everyone else: in the healer lab they do 82% of your healing. **Light's Vigil** and then **Holy Shock** on the same target is your group heal (14%). **Divine Favor** and **Lay on Hands** are your emergency buttons, and your critical heals pay part of their mana back.

**Why it works**

- Keep **Oath of Light** on the tank: it adds up to 400 to each **Holy Light**, 115 to each **Flash of Light** and 229 to each **Holy Shock** the tank receives. It is the build's most valuable talent in the healer lab (about a fifth of its capacity). Start a **Holy Light** when the tank is missing at least half of one and more hits are coming.
- Downrank: cast the smallest rank that heals about what the target is missing. Forever gives ranks far below your level less of your +healing (TBC's rule, our assumption): **Holy Light** ranks 7 to 9 and **Flash of Light** ranks 5 and 6 lose nothing or almost nothing, while rank 6 **Holy Light** keeps 85% of the bonus and lower ranks less, so stay near the top.
- **Flash of Light** is your raid heal: the lab heals other raid members once they fall below half health. Anyone under a quarter of their health gets **Holy Shock** if it is ready, else a **Flash of Light**.
- Group heal: when two or more raid members are below half health, cast **Light's Vigil** (1.5 s, 1,340 mana, 6-second cooldown) on the lowest of them, then **Holy Shock** that target. This **Holy Shock** starts no cooldown and heals the target and their party for 684 to 724 each, plus 14.3% of your +healing. The pair costs about 1,665 mana for five heals, so keep it for real group damage: the lab casts it about four times in a five-minute fight.
- **Divine Favor** (2-minute cooldown) goes before a top-rank **Holy Light** on a tank who is missing most of one: a sure critical heal, which **Illumination** then refunds. **Infusion of Light** (one point) makes your next **Holy Light** within 15 seconds half a second faster after a critical **Flash of Light** or **Holy Shock**.
- Mana and crits: **Illumination** returns half the base cost of each critical **Holy Light**, **Flash of Light**, **Holy Shock** or **Light's Vigil**. **Holy Power** (five ranks) makes a critical heal heal 225% instead of 150%, as the community simulator reads hotfix 113554. **Conviction** adds 6% critical strike chance, **Healing Light** 12% healing, and **Reverence** keeps 30% of your mana regeneration going while you cast. Drink a mana potion as soon as you are below 80% mana (after the first 45 seconds).
- **Lay on Hands** is for a tank about to die (the lab uses it under 20% health): it heals him for your maximum health but drains all your mana, and its 20-minute cooldown makes it once a fight.

**Caveats**

- The healer lab is this project's model of stated assumptions: one tank under boss melee and four raid members under raid damage for five minutes, with no dispels and no spell pushback. Check its numbers at launch.
- The build is the deep search's winner: capacity 0.636 in the healer lab, against 0.502 for the hand-made build below (2026-11-09 report). The hand-made build predates **Oath of Light** and does not take it.
- **Infusion of Light** and **Benediction** measure under 1% in the lab, and **Boundless Light** nothing: the lab casts **Holy Shock** about four times a fight, almost always right after **Light's Vigil**. A second rank of **Infusion of Light** or **Boundless Light** measured 1% lower than the ranks this build takes instead.
- **Divine Strength** (4 points) fills the tiers: Holy needs 30 points before **Light's Vigil**. **Deflection** (2) and **Benediction** (5) open **Conviction** and the third Retribution row. **Purifying Power** (2: **Cleanse** and **Purify** 20% cheaper), **Unyielding Faith** (2: fears 30% shorter) and **Pursuit of Justice** (2: 15% movement speed) are raid utility the lab does not measure; they cost no capacity there.
- **Spiritual Focus** keeps 14% a point (70% at five) of your **Holy Light**, **Flash of Light** and **Light's Vigil** casts from being pushed back; the lab has no pushback, so its value there is unmeasured.

**When to change it**

- When a whole party is taking damage, put **Light's Vigil** and **Holy Shock** on its lowest member; between them, **Flash of Light** the lowest.
- **Cleanse** a harmful magic, poison or disease effect when it would cost more healing than the cast; the lab has no debuffs, so when is your call.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Holy | 32 | Spiritual Focus 5, Divine Strength 4, Healing Light 3, Reverence 2, Purifying Power 2, Divine Favor 1, Illumination 5, Infusion of Light 1, Oath of Light 1, Holy Shock 1, Boundless Light 1, Holy Power 5, Light's Vigil 1 |
| Protection | 5 | Divine Intellect 5 |
| Retribution | 14 | Deflection 2, Benediction 5, Conviction 3, Unyielding Faith 2, Pursuit of Justice 2 |

</details>

## The numbers

<details>
<summary>Healing capacity and the three gear lists</summary>

Healing capacity 0.64 (the raid damage it heals through in this project's healer lab), 370 healing per second. Healers are not in the community simulator.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.6.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Crown of the Penitent](https://www.wowhead.com/forever/item=13216) | quest: Houses of the Holy | [Lesser Arcane Amalgamation (+8 Intellect)](https://www.wowhead.com/forever/item=11648) |
| Neck | [Tooth of Gnarr](https://www.wowhead.com/forever/item=13141) | General Drakkisath, Blackrock Spire, about 25% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Devout Mantle](https://www.wowhead.com/forever/item=16695) | Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Back | [Cloak of the Cosmos](https://www.wowhead.com/forever/item=18389) | Immol'thar, Dire Maul, about 16% a run | - |
| Chest | [Mindsurge Robe](https://www.wowhead.com/forever/item=18532) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | - |
| Wrist | [Loomguard Armbraces](https://www.wowhead.com/forever/item=13969) | Kirtonos the Herald, Scholomance, about 20% a run | [Enchant Bracer - Superior Intellect](https://www.wowhead.com/forever/item=249538) |
| Hands | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554) | Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Waist | [Whipvine Cord](https://www.wowhead.com/forever/item=18327) | Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Legs | [Padre's Trousers](https://www.wowhead.com/forever/item=18386) | Illyanna Ravenoak, Dire Maul, about 19% a run | [Lesser Arcane Amalgamation (+8 Intellect)](https://www.wowhead.com/forever/item=11648) |
| Feet | [Firemoss Boots](https://www.wowhead.com/forever/item=22275) | Hurley Blackbreath, Blackrock Depths, about 21% a run | - |
| Finger | [Malefactor's End](https://www.wowhead.com/forever/item=260218) | quest: Blackmaw Reclamation | - |
| Finger | [Rosewine Circle](https://www.wowhead.com/forever/item=13178) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | Magister Kalendris, Dire Maul, about 17% a run | - |
| Main hand | [Hammer of the Grand Crusader](https://www.wowhead.com/forever/item=18717) | Grand Crusader Dathrohan, Stratholme, about 19% a run | [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) (Thorium Brotherhood, Honored) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | not raced | not raced | - |
| Neck | not raced | not raced | Pyrite x4, Rosecap x4 |
| Shoulders | not raced | not raced | - |
| Back | not raced | not raced | - |
| Chest | not raced | not raced | - |
| Wrist | not raced | not raced | - |
| Hands | not raced | not raced | - |
| Waist | not raced | not raced | - |
| Legs | not raced | not raced | - |
| Feet | not raced | not raced | - |
| Finger | not raced | not raced | - |
| Finger | not raced | not raced | - |
| Trinket | not raced | not raced | - |
| Trinket | not raced | not raced | - |
| Main hand | not raced | not raced | - |

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.1.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Living Crown](https://www.wowhead.com/forever/item=252561) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Intellect)](https://www.wowhead.com/forever/item=11648) |
| Neck | [Jeweled Amulet of Cainwyn](https://www.wowhead.com/forever/item=1443) *(an epic only the auction house sells (a world drop))* | world drop: the auction house | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510) | crafted, Leatherworking | - |
| Chest | [Breastplate of Salvation](https://www.wowhead.com/forever/item=250601) | crafted, Blacksmithing | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Loomguard Armbraces](https://www.wowhead.com/forever/item=13969) | Kirtonos the Herald, Scholomance, about 20% a run | [Enchant Bracer - Superior Intellect](https://www.wowhead.com/forever/item=249538) |
| Hands | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554) | Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Padre's Trousers](https://www.wowhead.com/forever/item=18386) | Illyanna Ravenoak, Dire Maul, about 19% a run | [Lesser Arcane Amalgamation (+8 Intellect)](https://www.wowhead.com/forever/item=11648) |
| Feet | [Soulforge Treads](https://www.wowhead.com/forever/item=226983) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Malefactor's End](https://www.wowhead.com/forever/item=260218) | quest: Blackmaw Reclamation | - |
| Finger | [Amalgam's Band](https://www.wowhead.com/forever/item=22326) | Tier 0.5 chain, Kormok, Scholomance | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Trinket | [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | Magister Kalendris, Dire Maul, about 17% a run | - |
| Main hand | [Hammer of the Grand Crusader](https://www.wowhead.com/forever/item=18717) | Grand Crusader Dathrohan, Stratholme, about 19% a run | [Enchant 2H Weapon - Mighty Healing Power](https://www.wowhead.com/forever/spell=1248636) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | not raced | not raced | - |
| Neck | *without the auction house:* [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about 0.1% less capacity<br>world drop: the auction house | not raced | Pyrite x4, Rosecap x4 |
| Shoulders | not raced | not raced | - |
| Back | not raced | not raced | - |
| Chest | not raced | not raced | - |
| Wrist | not raced | not raced | - |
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

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 64.2.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Crystalheart Skullcap](https://www.wowhead.com/forever/item=278914) *(a raid reward)* | Amethrax, The Barrow Deeps, about 8.1% a kill | [Lesser Arcane Amalgamation (+8 Intellect)](https://www.wowhead.com/forever/item=11648) |
| Neck | [Jeweled Amulet of Cainwyn](https://www.wowhead.com/forever/item=1443) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Gravesilk Mantle](https://www.wowhead.com/forever/item=278942) *(a raid reward)* | Khalith the Dreadspinner, The Barrow Deeps, about 13% a kill | - |
| Back | [Shroud of Vitality](https://www.wowhead.com/forever/item=278317) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 2 of 13 kills | - |
| Chest | [Gloomhide Chestguard](https://www.wowhead.com/forever/item=278422) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 6.8% a kill | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Deepwell Armguards](https://www.wowhead.com/forever/item=278657) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 12% a kill | [Enchant Bracer - Superior Intellect](https://www.wowhead.com/forever/item=249538) |
| Hands | [Hands of the Ancestors](https://www.wowhead.com/forever/item=278947) *(a raid reward)* | Elder Tangleclaw, The Barrow Deeps, about 6.0% a kill | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Springtide Sash](https://www.wowhead.com/forever/item=279514) *(a raid reward)* | Steelbark Ancient, Hyjal Summit, about 4.0% a kill | - |
| Legs | [Legplates of Mourning](https://www.wowhead.com/forever/item=278474) *(a raid reward)* | Kathris, Hyjal Summit, seen in 7 of 39 kills | [Lesser Arcane Amalgamation (+8 Intellect)](https://www.wowhead.com/forever/item=11648) |
| Feet | [Boots of Gentle Rain](https://www.wowhead.com/forever/item=279492) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 12 of 48 kills | [Enchant Boots - Spirit](https://www.wowhead.com/forever/item=16220) |
| Finger | [Votive Ring](https://www.wowhead.com/forever/item=278519) *(a raid reward)* | Bandalar, Hyjal Summit, about 11% a kill | - |
| Finger | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403) *(a raid reward)* | Onyxia's Lair, quest: Celebrating Good Times | - |
| Trinket | [Shard of the Scale](https://www.wowhead.com/forever/item=17064) *(a raid reward)* | Onyxia, Onyxia's Lair, about 8.7% a kill | - |
| Trinket | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832) | Ambassador Flamelash, Blackrock Depths, about 23% a run | - |
| Main hand | [Matron's Call](https://www.wowhead.com/forever/item=278551) *(a raid reward)* | Onyxia, Onyxia's Lair, about 8.7% a kill | [Enchant Weapon - Mighty Intellect](https://www.wowhead.com/forever/spell=23798) (Thorium Brotherhood, Revered) |
| Off hand | [Ancient Cornerstone Grimoire](https://www.wowhead.com/forever/item=17067) *(a raid reward)* | Onyxia, Onyxia's Lair, about 9.3% a kill | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Living Crown](https://www.wowhead.com/forever/item=252561), not raced<br>crafted, Leatherworking | not raced | - |
| Neck | *without the auction house:* [Tooth of Gnarr](https://www.wowhead.com/forever/item=13141), not raced<br>General Drakkisath, Blackrock Spire, about 25% a run | not raced | Pyrite x4, Rosecap x4 |
| Shoulders | *without the raids:* [Theramore Shoulderguards](https://www.wowhead.com/forever/item=272957), not raced<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | not raced | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), not raced<br>crafted, Leatherworking | not raced | - |
| Chest | *without the raids:* [Breastplate of Salvation](https://www.wowhead.com/forever/item=250601), not raced<br>crafted, Blacksmithing | not raced | - |
| Wrist | *without the raids:* [Loomguard Armbraces](https://www.wowhead.com/forever/item=13969), not raced<br>Kirtonos the Herald, Scholomance, about 20% a run | not raced | - |
| Hands | *without the raids:* [Theramore Handwraps](https://www.wowhead.com/forever/item=271945), not raced<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | not raced | - |
| Waist | *without the raids:* [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), not raced<br>crafted, Tailoring | not raced | - |
| Legs | *without the raids:* [Padre's Trousers](https://www.wowhead.com/forever/item=18386), not raced<br>Illyanna Ravenoak, Dire Maul, about 19% a run | not raced | - |
| Feet | *without the raids:* [Soulforge Treads](https://www.wowhead.com/forever/item=226983), not raced<br>Tier 0.5 chain, sold by Deliana | not raced | - |
| Finger | *without the raids:* [Malefactor's End](https://www.wowhead.com/forever/item=260218), not raced<br>quest: Blackmaw Reclamation | not raced | - |
| Finger | *without the raids:* [Malefactor's End](https://www.wowhead.com/forever/item=260218), not raced<br>quest: Blackmaw Reclamation | not raced | - |
| Trinket | *without the raids:* [Shard of the Splithooves](https://www.wowhead.com/forever/item=10659), not raced<br>quest: Heroes of Old | not raced | - |
| Trinket | not raced | not raced | - |
| Main hand | *without the raids:* [Hammer of Revitalization](https://www.wowhead.com/forever/item=22315), not raced<br>Tier 0.5 chain, Isalien, Dire Maul | not raced | - |
| Off hand | *without the raids:* [Tome of Divine Right](https://www.wowhead.com/forever/item=22319), not raced<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | not raced | Essence of Air, Essence of Water |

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
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | about 143 healing power | 14 |
| Lesser Mana Oil (main hand) | +20 healing, +10 mana every 5 sec, 30 min | about 92 healing power | 8 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | about 75 healing power | 14 |
| Sage's Tea | +44 healing (Well Fed), 15 min | about 44 healing power | 26 |
| Greater Cleric's Elixir | +40 healing, 1 hour | about 40 healing power | 14 |
| Elixir of Sages | +2% crit, +25 Spirit, 1 hour | about 32 healing power | 14 |
| Flask of Distilled Wisdom | +2,000 maximum mana, 2 hours | not measured (maximum mana is no stat in the lab) | 2 |
| Major Mana Potion | restores mana, once a pull | not measured (the lab drinks it in every run) | 20 |

The stats' values are measured with the whole set on, so the gains do not add up.

<details>
<summary>Where they come from</summary>

- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).
- **Lesser Mana Oil (main hand)**: Enchanting.
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Sage's Tea**: Cooking 250, from 1 Morning Glory Dew and 2 Mountain Silversage. The recipe drops from Deadwind Ogre Mages in Deadwind Pass (Wowhead Forever, read 2026-12-11).
- **Greater Cleric's Elixir**: Alchemy 195. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).
- **Elixir of Sages**: Alchemy 275. The recipe is sold for Merchant's Favor with the Azeroth Commerce Authority; we assume it needs Honored (not confirmed).
- **Flask of Distilled Wisdom**: Alchemy. The recipe drops from Grand Crusader Dathrohan in Stratholme, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Major Mana Potion**: Alchemy.

</details>

### Shopping list for one raid night

- [ ] 14 × Greater Mageblood Elixir
- [ ] 8 × Lesser Mana Oil
- [ ] 14 × Cerebral Cortex Compound (turn-in)
- [ ] 26 × Sage's Tea
- [ ] 14 × Greater Cleric's Elixir
- [ ] 14 × Elixir of Sages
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
| Symbol of Kings | the Greater Blessings |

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

- [Holy — Raid Healer](../research/raid/builds/holy-raid-healer.md) (31/2/18) — [open the talent tree](https://talentsforever.com/paladin/60/53320215002001151-2-352330002-12)
- [Holy (optimized)](../research/raid/builds/opt-holy-heal-raid-heal.md) (31/10/10) — [open the talent tree](https://talentsforever.com/paladin/60/53320215002001151-51022-25003-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427). Simulations, not in-game measurements. Do not hand-edit.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

