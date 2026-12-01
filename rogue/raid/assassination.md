# Assassination Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Assassination

**✅ Recommended** for raid (the best rogue spec here, or within 3% of it).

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

- **Slice and Dice** is 30% more attack speed: more white hits (35% of your damage in a full raid) and more chances for your poisons, which can proc on every weapon strike. Put it back up the moment it drops, even with 1 combo point; the list never refreshes it early.
- **Eviscerate** goes at 3 or more points: **Mutilate** brings 2 at once, **Seal Fate** adds a third when it crits (**Puncturing Wounds** gives **Mutilate** 15% more crit chance), and **Ruthlessness** adds a point after 60% of your finishers, so waiting for 5 wastes points. The rotation search measured 3 or more 0.6% better than 5.
- Each **Eviscerate** pays for itself: **Flawless Execution** cuts its cost from 35 to 20 energy, and **Relentless Strikes** gives each combo point a 20% chance to restore 25 energy. In the simulator these are the build's two most valuable talents (removing **Relentless Strikes** costs 12% of its damage, **Flawless Execution** 8%). **Coup de Grace** and **Aggression** add 20% and 15% to **Eviscerate**, about a quarter of your damage.
- **Mutilate** is your builder and filler: 60 energy, both weapons, 2 combo points, 20% more damage against a poisoned target; about 36 a fight and 20% of your damage. Its tooltip, unlike **Backstab**'s, does not ask you to stand behind the target. **Malice** and **Lethality** make its crits more frequent and bigger, and every crit feeds **Seal Fate**.
- **Shank** goes on its 10-second cooldown at 80 energy or less: it costs 5 energy, gives back 25, and with **Venom** raises your poison damage by 30% and your chance to apply poisons by 20% for 6 seconds (removing **Venom** costs 7%). Poisons are 18% of your damage in a full raid: **Instant Poison** on the main hand, **Deadly Poison** on the off hand, with **Vile Poisons** adding 20% to their damage and **Improved Poisons** 2% to their chance to land.

**Caveats**

- **Garrote** is on the list, but it only works from stealth: the simulator presses **Vanish** a second into the fight and opens a **Garrote** right after, once a fight (**Vanish** has a 5-minute cooldown; that **Garrote** is under 1% of your damage). Starting the fight in **Stealth** was not simulated.
- There is no **Expose Armor** in the list: in a full raid a warrior keeps Sunder Armor on the boss, and the two do not stack (only the stronger one counts).
- The list ends with **Backstab**, but this build never casts it: **Mutilate** is the builder whenever you have under 5 points. Blizzard built Forever's Assassination around **Mutilate** and **Venom**, and the simulator agrees: our hand-made Seal Fate **Backstab** build (assassination-seal-fate-raid, 28/21/2, under Other builds in the research pages) does 755 DPS against this build's 885 in a full raid.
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

**How this pick was checked:** a full search on 2026-11-10, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 885 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 778; True Pre-BiS 885 (+13.8% over Easy Pre-BiS); True BiS 889 (+14.2% over Easy Pre-BiS).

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
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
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
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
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

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 61.4.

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

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +0.9% DPS on the same fights): Off hand: [Premier Grand Marshal's Dirk](https://www.wowhead.com/forever/item=272843) (Alliance; Horde: [Premier High Warlord's Razor](https://www.wowhead.com/forever/item=272596)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Satyr's Bow](https://www.wowhead.com/forever/item=18323).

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

**Changed in the game since this page's data:**

- Poisons cannot be traded for now (Blizzard, 2026-11-25): make them with your own Poisons skill.

**Notes on the lists:**

- Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update.
- The simulator's own Asn Muti build: 886 (+0.04% against this page's 885), level within the 0.5% the pages use.

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

