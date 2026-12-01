# Assassination-Subtlety Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Assassination-Subtlety

*Subtlety's rotation (Hemorrhage, Ghostly Strike, the openers) with Assassination's Seal Fate, Lethality and poisons (the open raid search).* (a hybrid: Assassination/Subtlety).

**✅ Recommended** for raid (the best rogue spec here, or within 3% of it).

**[Assassination/Subtlety hybrid — Raid](../research/raid/builds/hybrid-assassination-subtlety-open-raid.md)** (27/2/22) — [open the talent tree](https://talentsforever.com/rogue/60/0053031121045101-02-2052210313010011-12)

**Points with no effect on a boss:** **Camouflage** (2), **Improved Ambush** (1) and **Setup** (2) are tier points for **Preparation**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds). A model of the beta, to check at launch.

## How to play

**Before the pull:** **Premeditation**.

**Keep up all fight:** **Slice and Dice**.

**Then press the first one that is ready**, top to bottom:

1. **Garrote**: keep it on the target (timing: see below)
2. **Vanish** (timing: see below); no global cooldown, so press it alongside the others
3. **Preparation** when Vanish is on cooldown and Ghostly Strike is on cooldown and Premeditation is on cooldown and Cold Blood is on cooldown and Blade Flurry is on cooldown
4. **Shank** (timing: see below)
5. **Premeditation** when you have 3 or fewer combo points; no global cooldown, so press it alongside the others
6. **Rupture**: keep it on the target, when you have 3 or more combo points (timing: see below)
7. **Eviscerate** when you have 5 combo points
8. **Ghostly Strike** (timing: see below)
9. **Hemorrhage** (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

The Assassination/Subtlety hybrid plays Subtlety's raid list, the official list with our guard on "Vanish - Ambush" (the official list since 2026-11-20, when it ran level with ours on this build in a full raid: 823.6 / 823.1 against 821.7 / 822.4 on two seeds; our guard since 2026-11-23, see below), with Assassination's crit and finisher talents in place of Death Mark, which this build does not take. **Hemorrhage** and **Shank** build combo points, **Garrote** and **Rupture** stay on the boss, **Slice and Dice** stays up, and 5 points go into **Eviscerate**. In a 3-minute raid fight: **Hemorrhage** 57 casts, **Shank** 18, **Rupture** and **Eviscerate** 9 each, **Slice and Dice** 8, **Ghostly Strike** 7, **Garrote** 7. The conditions the list names (the lines marked "timing: see below") are explained here.

**Why it works**

- **Eviscerate** is your finisher: at 5 combo points, or at 3 or more in the last 6 seconds ("Fight About to End"), and only while **Rupture** has 3 seconds or more left, so **Serrated Blades**' stronger **Rupture** never drops for it. **Relentless Strikes** gives each finisher a 20% chance per point to restore 25 energy, and **Ruthlessness** a 60% chance to add a combo point back.
- **Rupture** goes on whenever it is off and you have 3 or more points, but not in the last 6 seconds, where it would outlast the boss; "Expose - Prevent Other Finishers" matters only with the Expose Armor switch on (it is off: see below). **Serrated Blades** adds 30% to it and lets your attacks ignore 9% of armor, **Hemorrhage** adds 15% to **Rupture** and **Garrote** for 15 seconds, and **Blood Splatter** gives **Rupture** 6 more seconds.
- **Slice and Dice** goes back up the moment it drops, with any points you have, after a missing **Rupture** and not in the last 6 seconds; **Improved Slice and Dice** makes it last 45% longer. "SnD Fall Imminent" never holds here: it needs the list's "Prio Slice and Dice" switch, which is off.
- **Ghostly Strike** lets your next **Garrote** within 7 seconds skip stealth, so **Garrote** stays up all fight: the strike when **Garrote** has 4 seconds or less left (or is off), then **Garrote** as soon as it is off, both below 5 combo points ("Current Points less than 5"). "Dirty Deeds Known": with **Dirty Deeds**, **Garrote** costs 20 less energy and works from the front, so the strike goes from any side. **Blood Splatter** makes **Garrote** last 9 seconds longer, **Initiative** adds a second combo point to it and **Opportunity** 20% damage. It also goes right after a fresh **Garrote** (21 seconds or more left) while **Hemorrhage**'s debuff has 2 seconds or more on the boss: its 20-second cooldown is back before that **Garrote** runs out.
- **Hemorrhage** is the builder (30 energy with **Efficient Strikes**; 100% weapon damage with the simulated set's sword, 145% with a dagger), below 5 points; **Lethality** adds 20% to its critical damage and **Seal Fate** gives each of its crits a 33% chance to add a second point. The list holds it ("Hemo+Ghostly - Check for Timers") while **Garrote** has under 8 seconds left (or is off), which keeps the energy for **Ghostly Strike** and the next **Garrote**; while the strike's buff is on you, so the **Garrote** goes first; and while the strike is ready with **Garrote** at 21 seconds or more, so the strike goes first. At 75 energy or more it goes anyway ("In Danger of Energy Capping").
- **Shank** (5 energy, gives back 25, an off-hand strike that cannot miss) goes whenever it is ready and you have 80 energy or less. This build takes no Boot Knife ("Boot Knife Known" is false), so it adds no extra points; with **Venom** each **Shank** raises your poison damage by 30% and your chance to apply them by 20% for 6 seconds.
- **Premeditation** adds 2 points before the pull, then on its 2-minute cooldown at 3 or fewer points. **Vanish** puts **Garrote** back on from stealth: from the first second, when **Garrote** is off and you have its energy below 5 points ("Vanish - Garrote"; "Use Vanish for Damage" is a switch the list keeps on), once or twice a fight. The official list's other branch, "Vanish - Ambush" (3 points or fewer, while **Garrote** lasts until **Ghostly Strike** is ready), is for an **Ambush** from stealth, which needs a dagger: our guard keeps it off for this set's sword ("Use Backstab", the list's dagger switch, is off), where it took both of a fight's Vanishes for nothing (0.4% of the damage). **Preparation** goes once **Vanish**, **Ghostly Strike** and **Premeditation** are all on cooldown, at 85 energy or less, and finishes your other rogue cooldowns, so they come back at once. Thistle Tea, an item, goes at 15 energy or less below 3 points.

**Caveats**

- The **Garrote** after **Vanish** needs stealth, and damage you take breaks it: if something hits you right after **Vanish**, the next **Ghostly Strike** opens the **Garrote** instead.
- Almost all of this works from the front: **Hemorrhage**, **Ghostly Strike**, **Shank**, **Eviscerate**, **Rupture**, and **Garrote** with **Dirty Deeds**. **Ambush** and **Backstab** need a dagger and you behind the target; the list casts neither (switches it keeps off).
- The numbers are a full raid: every raid buff and debuff, Sunder Armor and Expose Armor on the boss from others, a shaman's Windfury Totem in your group, Instant Poison on the main hand and Deadly Poison on the off hand. **Improved Poisons** makes them land more often and **Vile Poisons** hit harder; **Malice** adds 5% crit to your attacks and poisons.
- **Setup**, **Camouflage** and **Improved Ambush** are tier points on the way to **Preparation**: nothing in a raid fight uses them.
- No cleave: on adds, stay on the kill target, and do not **Rupture** a target that dies within a few seconds.

**When to change it**

- Without Sunder Armor or another rogue's Expose Armor on the boss (a small group, a dungeon), keep **Expose Armor** up yourself. The list's switch for it ("Use Expose Armor") is off here; on, it puts **Expose Armor** first at 5 points whenever it is missing or has 16 seconds or less left, and holds the other finishers until it is back.
- The simulator starts every fight out of stealth ("Start In Stealth" is off). In the game you can start in **Stealth** and open with **Garrote** at the pull; the list's switch for that opener was not simulated.
- If you pull threat, **Feint** lowers it by a large amount.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Assassination | 27 | Malice 5, Ruthlessness 3, Improved Slice and Dice 3, Vigor 1, Blood Splatter 1, Lethality 2, Vile Poisons 1, Improved Poisons 4, Relentless Strikes 5, Venom 1, Seal Fate 1 |
| Combat | 2 | Efficient Strikes 2 |
| Subtlety | 22 | Setup 2 (tier point: needed to reach Preparation), Opportunity 5, Dirty Deeds 2, Camouflage 2 (tier point: needed to reach Preparation), Improved Ambush 1 (tier point: needed to reach Preparation), Initiative 3, Premeditation 1, Serrated Blades 3, Ghostly Strike 1, Preparation 1, Hemorrhage 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-10, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 871 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 792; True Pre-BiS 871 (+10.1% over Easy Pre-BiS); True BiS 878 (+11.0% over Easy Pre-BiS).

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
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 6.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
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
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 6.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.6.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP** | battleground (Warsong Outriders, Exalted), sold by Illiyana Moonblaze | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) *(otherwise [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less)* | world drop: the auction house, asking about 5,000 gold (rarely sold) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 7.8% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Darkmantle Armor (4pc), Darkmantle Armor (6pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Set bonus not simulated: Darkmantle Armor (5 pieces): an effect the simulator does not play*
*Currency: 175 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Mokvar | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Mokvar | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) *(otherwise [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less)* | world drop: the auction house, asking about 5,000 gold (rarely sold) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 7.8% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Darkmantle Armor (4pc), Darkmantle Armor (6pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Set bonus not simulated: Darkmantle Armor (5 pieces): an effect the simulator does not play*
*Currency: 175 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.2% DPS on the same fights): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Dragon's Call](https://www.wowhead.com/forever/item=10847).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) *(otherwise [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less)* | world drop: the auction house, asking about 5,000 gold (rarely sold) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 61.5.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

This set also differs from True Pre-BiS outside the raid slots, in Shoulders (Theramore Pauldrons), Chest (Dawn Armor), Ranged/relic (Riphook): the raid items (Neck, Legs) break True Pre-BiS's Darkmantle Armor (6pc), so the set is chosen again around them.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.3% less)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928) *(a raid reward, from 2026-12-09; otherwise [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.5% less)* | a raid of 2026-12-09, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) *(otherwise [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less)* | world drop: the auction house, asking about 5,000 gold (rarely sold) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 8.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

**Horde**

This set also differs from True Pre-BiS outside the raid slots, in Shoulders (Darkspear Pauldrons), Chest (Dawn Armor), Ranged/relic (Riphook): the raid items (Neck, Legs) break True Pre-BiS's Darkmantle Armor (6pc), so the set is chosen again around them.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Mokvar | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.3% less)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928) *(a raid reward, from 2026-12-09; otherwise [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.5% less)* | a raid of 2026-12-09, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) *(otherwise [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less)* | world drop: the auction house, asking about 5,000 gold (rarely sold) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 8.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.2% DPS on the same fights): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Dragon's Call](https://www.wowhead.com/forever/item=10847); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Riphook](https://www.wowhead.com/forever/item=12653).

**True BiS without PvP rewards** (the set most players can wear now):

This set also differs from True Pre-BiS outside the raid slots, in Ranged/relic (Precisely Calibrated Boomstick): the True BiS make chose it with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.3% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) *(otherwise [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 0.9% less)* | world drop: the auction house, asking about 5,000 gold (rarely sold) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100) | world drop: the auction house, about 55 gold | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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); True Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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); True BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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).

**Consumables:** Food: Poached Sunscale Salmon (made by cooks; about 6 silver); Potion: Major Frenzy Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 2 gold); Conjured: Thistle Tea (made by cooks; about 9 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)); Dragonbreath Chili; Main hand: Instant Poison VI and Dense Sharpening Stone (made by blacksmiths; about 6 silver); Off hand: Deadly Poison IV and Dense Sharpening Stone (made by blacksmiths; about 6 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food; Make your poisons with your own Poisons skill: they cannot be traded for now (Blizzard, 2026-11-25).

**Changed in the game since this page's data:**

- Poisons cannot be traded for now (Blizzard, 2026-11-25): make them with your own Poisons skill.

**Notes on the lists:**

- The simulator's own Hemo Seal Fate build: 873 (+0.24% against this page's 871), level within the 0.5% the pages use.

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

