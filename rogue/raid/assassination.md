# Assassination Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Assassination

**[Assassination — Raid](../research/raid/builds/assassination-open-raid.md)** (31/19/1) — [open the talent tree](https://talentsforever.com/rogue/60/00530320250151031-30331300020103-001-12)

**Points with no effect on a boss:** **Deflection** (1) is a tier point for **Flawless Execution**; **Lightning Reflexes** (3) is a tier point for **Puncturing Wounds**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds). A model of the beta, to check at launch.

## How to play

**Keep up all fight:** **Slice and Dice**.

**Then press the first one that is ready**, top to bottom:

1. **Garrote**: keep it on the target (timing: see below)
2. **Vanish** when Garrote is not on the target (timing: see below); no global cooldown, so press it alongside the others
3. **Shank** (timing: see below)
4. **Eviscerate** (timing: see below)
5. **Mutilate** (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Assassination in a raid is a Mutilate rotation: **Mutilate** builds combo points two at a time, **Slice and Dice** stays up, and every 3 or more points go into **Eviscerate**. **Shank** goes on cooldown to keep **Venom** going, and **Vanish** opens one **Garrote** early in the fight.

**Why it works**

- **Slice and Dice** is 30% more attack speed: more white hits (22% of your damage in a full raid, 28% with Windfury Totem's extra swings) and more chances for your poisons, which can proc on every weapon strike. Put it back up the moment it drops, even with 1 combo point; the list never refreshes it early.
- **Eviscerate** goes at 3 or more points: **Mutilate** brings 2 at once, **Seal Fate** adds a third when it crits (**Puncturing Wounds** gives **Mutilate** 15% more crit chance), and **Ruthlessness** adds a point after 60% of your finishers, so waiting for 5 wastes points. The rotation search measured 3 or more 0.6% better than 5.
- Each **Eviscerate** pays for itself: **Flawless Execution** cuts its cost from 35 to 20 energy, and **Relentless Strikes** gives each combo point a 20% chance to restore 25 energy. In the removal runs of 2026-11-10 (before client 1.60.1.71309) these were the build's two most valuable talents (removing **Relentless Strikes** cost 12% of its damage, **Flawless Execution** 9%). **Coup de Grace** and **Aggression** add 20% and 30% to **Eviscerate**, about a quarter of your damage.
- **Mutilate** is your builder and filler: 60 energy, both weapons for 100% weapon damage plus 88 each, 2 combo points, 50% more damage against a poisoned target; about 43 a fight and 23% of your damage. Its tooltip, unlike **Backstab**'s, does not ask you to stand behind the target. **Malice** and **Lethality** make its crits more frequent and bigger, and every crit feeds **Seal Fate**.
- **Shank** goes on its 10-second cooldown at 80 energy or less: it costs 5 energy, gives back 25, and with **Venom** raises your poison damage by 30% and your chance to apply poisons by 20% for 6 seconds (removing **Venom** cost 7% in the runs of 2026-11-10). Poisons are 18% of your damage in a full raid: **Instant Poison** on the main hand, **Deadly Poison** on the off hand, with **Vile Poisons** adding 20% to their damage and **Improved Poisons** 2% to their chance to land.

**Caveats**

- **Garrote** is on the list, but it only works from stealth: the simulator presses **Vanish** a second into the fight and opens a **Garrote** right after, once a fight (**Vanish** has a 5-minute cooldown; that **Garrote** is under 1% of your damage). Starting the fight in **Stealth** was not simulated.
- There is no **Expose Armor** in the list: in a full raid a warrior keeps Sunder Armor on the boss, and the two do not stack (only the stronger one counts).
- The list ends with **Backstab**, but this build never casts it: **Mutilate** is the builder whenever you have under 5 points. Blizzard built Forever's Assassination around **Mutilate** and **Venom**, and the simulator agrees: our hand-made Seal Fate **Backstab** build (assassination-seal-fate-raid, 28/21/2, under Other builds in the research pages) is far behind it in a full raid (15% on the earlier simulator version; not raced again).
- Poisons now go on a weapon together with a sharpening stone (Blizzard's rogue deep dive, 2026-10-07), so use both.

**When to change it**

- In the last 6 seconds, start no **Slice and Dice**: keep putting 3 or more points into **Eviscerate** even with it down.
- If no warrior keeps Sunder Armor on the target (a small group or a dungeon), keep **Expose Armor** up. The simulator's list has a switch for it, off in a raid: at 5 points, renew it when it has 16 seconds or less left, before any other finisher. An earlier search on the training dummy, where nothing else lowers armor, measured about 9% from it.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Assassination | 31 | Malice 5, Ruthlessness 3, Improved Slice and Dice 3, Vigor 2, Lethality 2, Vile Poisons 5, Improved Poisons 1, Relentless Strikes 5, Venom 1, Seal Fate 3, Mutilate 1 |
| Combat | 19 | Coup de Grace 3, Lightning Reflexes 3 (tier point: needed to reach Puncturing Wounds), Puncturing Wounds 3, Deflection 1 (tier point: needed to reach Flawless Execution), Precision 3, Composure 2, Flawless Execution 1, Aggression 3 |
| Subtlety | 1 | Opportunity 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-10 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-08): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1068 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 936; True Pre-BiS 1068 (+14.1% over Easy Pre-BiS); True BiS 1071 (+14.4% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.3.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404) | The Unforgiven, Stratholme, about 19% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098) | General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Barman Shanker](https://www.wowhead.com/forever/item=12791) | Plugger Spazzring, Blackrock Depths, about 26% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 8.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404) | The Unforgiven, Stratholme, about 19% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098) | General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815) | Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Barman Shanker](https://www.wowhead.com/forever/item=12791) | Plugger Spazzring, Blackrock Depths, about 26% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 8.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.2.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) | crafted, Leatherworking | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 11.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Stormshroud Armor (2pc), Stormshroud Armor (3pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) | crafted, Leatherworking | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 11.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Stormshroud Armor (2pc), Stormshroud Armor (3pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 61.4.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.2% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) | crafted, Leatherworking | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 12.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Stormshroud Armor (2pc), Stormshroud Armor (3pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +0.9% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Off hand: [Premier Grand Marshal's Dirk](https://www.wowhead.com/forever/item=272843) (Alliance only; Horde: [Premier High Warlord's Razor](https://www.wowhead.com/forever/item=272596)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Satyr's Bow](https://www.wowhead.com/forever/item=18323).

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.2% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) | crafted, Leatherworking | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 12.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Stormshroud Armor (2pc), Stormshroud Armor (3pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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); True Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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); True BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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).

**Consumables:** Food: Poached Sunscale Salmon (made by cooks; about 6 silver); Potion: Major Frenzy Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 2 gold); Conjured: Thistle Tea (made by cooks; about 9 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)); Dragonbreath Chili; Main hand: Instant Poison VI and Dense Sharpening Stone (made by blacksmiths; about 6 silver); Off hand: Deadly Poison IV and Dense Sharpening Stone (made by blacksmiths; about 6 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food; Make your poisons with your own Poisons skill: they cannot be traded for now (Blizzard, 2026-11-25).

**Notes on the lists:**

- Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update.

---
*Generated by `_reference/data/render_modes.py` on 2026-12-09 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; raid numbers: the official wowsims/forever simulator at 9d41fb0 (client 1.60.1.71309)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

