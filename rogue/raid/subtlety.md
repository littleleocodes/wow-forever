# Subtlety Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Subtlety

**✅ Recommended** for raid (the best rogue spec here, or within 3% of it).

**[Subtlety — Raid](../research/raid/builds/subtlety-ml-raid.md)** (12/8/31) — [open the talent tree](https://talentsforever.com/rogue/60/00530301-320003-325230031301001151-12)

**Points with no effect on a boss:** **Camouflage** (3), **Master of Deception** (2) and **Setup** (3) are tier points for **Boot Knife**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds); it beat the hand-made build (Subtlety — Hemorrhage). A model of the beta, to check at launch.

## How to play

**Before the pull:** **Premeditation**.

**Keep up all fight:** **Slice and Dice**.

**Then press the first one that is ready**, top to bottom:

1. **Garrote**: keep it on the target (timing: see below)
2. **Vanish** (timing: see below); no global cooldown, so press it alongside the others
3. **Preparation** when Vanish is on cooldown and Ghostly Strike is on cooldown and Premeditation is on cooldown and Cold Blood is on cooldown and Blade Flurry is on cooldown
4. **Shank** (timing: see below)
5. **Premeditation** when you have 3 or fewer combo points; no global cooldown, so press it alongside the others
6. **Death Mark** when you have 4 or more combo points
7. **Rupture**: keep it on the target, when you have 3 or more combo points (timing: see below)
8. **Ghostly Strike** (timing: see below)
9. **Hemorrhage** (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Subtlety in a raid is a **Death Mark** rotation: **Hemorrhage** and **Shank** build combo points, **Garrote** and **Rupture** stay on the boss, **Slice and Dice** stays up, and 4 or more points go into **Death Mark**, which stores part of your damage and deals it a second time. The list never casts **Eviscerate**. It is the official list with our guard on "Vanish - Ambush" (the official simulator's list since 2026-11-20, when it ran 0.2-0.4% ahead of ours on this build; our guard since 2026-11-23, see below); the conditions it names (the lines marked "timing: see below") are explained here. In a 3-minute raid fight: **Hemorrhage** 37 casts, **Shank** 18, **Death Mark** 15, **Slice and Dice** 9, **Rupture** 8, **Ghostly Strike** 7, **Garrote** 7; white swings 31% of the damage, **Death Mark** 22%, **Garrote**, **Rupture** and **Hemorrhage** 9-10% each.

**Why it works**

- **Death Mark** is your finisher: 25 energy, a 10-second cooldown, at 4 or more combo points whenever it is ready. For 6 seconds it stores a portion of the damage your attacks deal the target per combo point, **Garrote** and **Rupture** damage at twice the rate, then deals what it stored, up to a maximum your attack power and crit chance raise; **Coup de Grace** adds 20% to its damage and storage rate. At 5 points, with it on cooldown and **Rupture** and **Slice and Dice** up, the list waits for it (its **Eviscerate** line is for builds without the talent).
- **Ghostly Strike** lets your next **Garrote** within 7 seconds skip stealth, so **Garrote** stays up all fight: the strike when **Garrote** has 4 seconds or less left (or is off), then **Garrote** as soon as it is off, both below 5 combo points ("Current Points less than 5"). "Dirty Deeds Known": with **Dirty Deeds**, **Garrote** works from the front, so the strike goes from any side. **Blood Splatter** makes **Garrote** last 27 seconds, longer than the strike's 20-second cooldown; **Dirty Deeds** takes 20 energy off it, **Initiative** adds a second combo point and **Opportunity** 20% damage. It also goes right after a fresh **Garrote** (21 seconds or more left) while **Hemorrhage**'s debuff has 2 seconds or more on the boss: its 20-second cooldown is back before that **Garrote** runs out.
- **Rupture** goes on whenever it is off and you have 3 or more points, but not in the last 6 seconds ("Fight About to End"), where it would outlast the boss; "Expose - Prevent Other Finishers" matters only with the Expose Armor switch on (it is off: see below). **Serrated Blades** adds 30% to it and lets your attacks ignore 9% of armor, **Hemorrhage** adds 15% to **Rupture** and **Garrote** for 15 seconds, and **Blood Splatter** gives **Rupture** 6 more seconds.
- **Slice and Dice** (30% attack speed, 45% longer with **Improved Slice and Dice**) goes back up as soon as it drops, with any points you have, after **Death Mark** and a missing **Rupture**, and not in the last 6 seconds. While it is up, the list lets the simulator use your trinket.
- **Hemorrhage** is the builder (30 energy with **Efficient Strikes**; 100% weapon damage with the simulated set's sword, 145% with a dagger), below 5 points. The list holds it ("Hemo+Ghostly - Check for Timers") while **Garrote** has under 8 seconds left (or is off), which keeps the 70 energy for **Ghostly Strike** (40) and the next **Garrote** (30); while the strike's buff is on you, so the **Garrote** goes first; and while the strike is ready with **Garrote** at 21 seconds or more, so the strike goes first. At 75 energy or more it goes anyway ("In Danger of Energy Capping"). **Shank** costs 5 energy, gives back 25 and, with 5 points in **Boot Knife**, adds 2 combo points ("Boot Knife Known"): whenever it is ready, at 3 or fewer points and 80 energy or less.
- **Premeditation** adds 2 points before the pull, then on its 2-minute cooldown at 3 or fewer points (its Forever tooltip asks for no stealth). **Vanish** puts **Garrote** back on from stealth: from the first second, when **Garrote** is off and you have its energy below 5 points ("Vanish - Garrote"; "Use Vanish for Damage" is a switch the list keeps on), once or twice a fight. The official list's other branch, "Vanish - Ambush" (3 points or fewer, while **Garrote** lasts until **Ghostly Strike** is ready), is for an **Ambush** from stealth, which needs a dagger; the official list also asks for the Improved Ambush talent, which this build does not take: our guard keeps it off for this set's sword ("Use Backstab", the list's dagger switch, is off), where it took both of a fight's Vanishes for nothing (0.6% of the damage). "SnD Fall Imminent" never holds: it needs the list's "Prio Slice and Dice" switch, which is off. **Preparation** goes once **Vanish**, **Ghostly Strike** and **Premeditation** are all on cooldown, at 85 energy or less, and finishes your other rogue cooldowns, so they come back at once. Thistle Tea, an item, goes once at 25 energy or less, below 3 points, while **Death Mark** is on the boss.

**Caveats**

- The **Garrote** after **Vanish** needs stealth, and damage you take breaks it: if something hits you right after **Vanish**, the next **Ghostly Strike** opens the **Garrote** instead.
- Almost all of this works from the front: **Hemorrhage**, **Ghostly Strike**, **Shank**, **Death Mark**, **Rupture**, and **Garrote** with **Dirty Deeds**. **Ambush** and **Backstab** need a dagger and you behind the target; the list casts neither (switches it keeps off).
- The numbers are a full raid: every raid buff and debuff, Sunder Armor and Expose Armor on the boss from others, a shaman's Windfury Totem in your group (8% of your damage), Instant Poison on the main hand and Deadly Poison on the off hand (3% each).
- Subtlety has no cleave: on adds, stay on the kill target, and do not **Rupture** a target that dies within a few seconds.

**When to change it**

- Without Sunder Armor or another rogue's Expose Armor on the boss (a small group, a dungeon), keep **Expose Armor** up yourself. The list's switch for it ("Use Expose Armor") is off here; on, it puts **Expose Armor** first at 5 points whenever it is missing or has 16 seconds or less left, and holds **Rupture** and **Slice and Dice** until it is back. An earlier training-dummy search, on the rotation used before 2026-11-20, measured about 2.5% from it.
- The simulator starts every fight out of stealth ("Start In Stealth" is off). In the game you can start in **Stealth** and open with **Garrote** at the pull; the list's switch for that opener was not simulated.
- If you pull threat, **Feint** (20 energy, 10-second cooldown) lowers it by a large amount.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Assassination | 12 | Malice 5, Ruthlessness 3, Improved Slice and Dice 3, Blood Splatter 1 |
| Combat | 8 | Coup de Grace 3, Efficient Strikes 2, Precision 3 |
| Subtlety | 31 | Setup 3 (tier point: needed to reach Boot Knife), Master of Deception 2 (tier point: needed to reach Boot Knife), Opportunity 5, Dirty Deeds 2, Camouflage 3 (tier point: needed to reach Boot Knife), Initiative 3, Premeditation 1, Serrated Blades 3, Ghostly Strike 1, Preparation 1, Hemorrhage 1, Boot Knife 5, Death Mark 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-10, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 892 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 806; True Pre-BiS 892 (+10.8% over Easy Pre-BiS); True BiS 892 (+10.8% over Easy Pre-BiS).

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
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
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
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.2.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100) | world drop: the auction house, about 55 gold | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 250 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.8% DPS on the same fights): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100).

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
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or quest: The Legend of Korrak (Horde) | - |

*Hit: melee 11.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.0. Here it also differs from True Pre-BiS outside the raid slots, in Back (Cape of the Black Baron), Ranged/relic (Bloodseeker): the True BiS make chose them with its raid items in the set.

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
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or quest: The Legend of Korrak (Horde) | - |

*Hit: melee 11.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.8% DPS on the same fights): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Bloodseeker](https://www.wowhead.com/forever/item=19107).

**True BiS without PvP rewards** (the set most players can wear now):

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
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or quest: The Legend of Korrak (Horde) | - |

*Hit: melee 11.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

*2 of them are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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); True Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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); True BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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).

**Consumables:** Food: Poached Sunscale Salmon (made by cooks; about 6 silver); Potion: Major Frenzy Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 2 gold); Conjured: Thistle Tea (made by cooks; about 9 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)); Dragonbreath Chili; Main hand: Instant Poison VI and Dense Sharpening Stone (made by blacksmiths; about 6 silver); Off hand: Deadly Poison IV and Dense Sharpening Stone (made by blacksmiths; about 6 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food; Make your poisons with your own Poisons skill: they cannot be traded for now (Blizzard, 2026-11-25).

**Changed in the game since this page's data:**

- Poisons cannot be traded for now (Blizzard, 2026-11-25): make them with your own Poisons skill.

**Notes on the lists:**

- Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update.
- The simulator's own Subtlety Hemo build: 894 (+0.22% against this page's 892), level within the 0.5% the pages use.

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

