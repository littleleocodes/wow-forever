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
3. **Preparation** when Vanish is on cooldown and Ghostly Strike is on cooldown and Premeditation is on cooldown
4. **Shank** (timing: see below)
5. **Premeditation** when you have 3 or fewer combo points; no global cooldown, so press it alongside the others
6. **Death Mark** when you have 4 or more combo points
7. **Rupture**: keep it on the target, when you have 3 or more combo points (timing: see below)
8. **Ghostly Strike** (timing: see below)
9. **Hemorrhage** (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Subtlety in a raid is a **Death Mark** rotation: **Hemorrhage** and **Shank** build combo points, **Garrote** and **Rupture** stay on the boss, **Slice and Dice** stays up, and 4 or more points go into **Death Mark**, which stores part of your damage and deals it a second time. The list never casts **Eviscerate**. It is the official list with our guard on "Vanish - Ambush" (the official simulator's list since 2026-11-20, when it ran 0.2-0.4% ahead of ours on this build; our guard since 2026-11-23, see below); the conditions it names (the lines marked "timing: see below") are explained here. In a 3-minute raid fight: **Hemorrhage** 46 casts, **Shank** 18, **Death Mark** 15, **Rupture** 8, **Slice and Dice** 8, **Ghostly Strike** 7, **Garrote** 7; white swings 23% of the damage (29% with Windfury Totem's extra swings), **Death Mark** 23%, **Hemorrhage** 13%, **Garrote** and **Rupture** 10% each.

**Why it works**

- **Death Mark** is your finisher: 25 energy, a 10-second cooldown, at 4 or more combo points whenever it is ready. For 6 seconds it stores a portion of the damage your attacks deal the target per combo point, **Garrote** and **Rupture** damage at twice the rate, then deals what it stored, up to a maximum your attack power and crit chance raise; **Coup de Grace** adds 20% to its damage and storage rate. At 5 points, with it on cooldown and **Rupture** and **Slice and Dice** up, the list waits for it (its **Eviscerate** line is for builds without the talent).
- **Ghostly Strike** lets your next **Garrote** within 7 seconds skip stealth, so **Garrote** stays up all fight: the strike when **Garrote** has 4 seconds or less left (or is off), then **Garrote** as soon as it is off, both below 5 combo points ("Current Points less than 5"). "Dirty Deeds Known": with **Dirty Deeds**, **Garrote** works from the front, so the strike goes from any side. **Blood Splatter** makes **Garrote** last 27 seconds, longer than the strike's 20-second cooldown; **Dirty Deeds** takes 20 energy off it, **Initiative** adds a second combo point and **Opportunity** 20% damage. It also goes right after a fresh **Garrote** (21 seconds or more left) while **Hemorrhage**'s debuff has 2 seconds or more on the boss: its 20-second cooldown is back before that **Garrote** runs out.
- **Rupture** goes on whenever it is off and you have 3 or more points, but not in the last 6 seconds ("Fight About to End"), where it would outlast the boss; "Expose - Prevent Other Finishers" matters only with the Expose Armor switch on (it is off: see below). **Serrated Blades** adds 30% to it and lets your attacks ignore 9% of armor, **Hemorrhage** adds 40% to **Rupture** and **Garrote** for 15 seconds, and **Blood Splatter** gives **Rupture** 6 more seconds.
- **Slice and Dice** (30% attack speed, 45% longer with **Improved Slice and Dice**) goes back up as soon as it drops, with any points you have, after **Death Mark** and a missing **Rupture**, and not in the last 6 seconds. While it is up, the list lets the simulator use your trinket.
- **Hemorrhage** is the builder (30 energy with **Efficient Strikes**; 210% weapon damage with a dagger in your main hand, as in the True Pre-BiS and True BiS sets (Felstriker), 145% with the Easy Pre-BiS set's sword), below 5 points. The list holds it ("Hemo+Ghostly - Check for Timers") while **Garrote** has under 8 seconds left (or is off), which keeps the 70 energy for **Ghostly Strike** (40) and the next **Garrote** (30); while the strike's buff is on you, so the **Garrote** goes first; and while the strike is ready with **Garrote** at 21 seconds or more, so the strike goes first. At 75 energy or more it goes anyway ("In Danger of Energy Capping"). **Shank** costs 5 energy, gives back 25 and, with 5 points in **Boot Knife**, adds 2 combo points ("Boot Knife Known"): whenever it is ready, at 3 or fewer points and 80 energy or less.
- **Premeditation** adds 2 points before the pull, then on its 2-minute cooldown at 3 or fewer points (its Forever tooltip asks for no stealth). **Vanish** puts **Garrote** back on from stealth: from the first second, when **Garrote** is off and you have its energy below 5 points ("Vanish - Garrote"; "Use Vanish for Damage" is a switch the list keeps on), once or twice a fight. The official list's other branch, "Vanish - Ambush" (3 points or fewer, while **Garrote** lasts until **Ghostly Strike** is ready), is for an **Ambush** from stealth, which needs a dagger; the official list also asks for the Improved Ambush talent, which this build does not take, and our guard ties it to the list's dagger switch ("Use Backstab", off), so it never fires: before the guard, in the sword set of 2026-11-23, it took both of a fight's Vanishes for nothing (0.6% of the damage). "SnD Fall Imminent" never holds: it needs the list's "Prio Slice and Dice" switch, which is off. **Preparation** goes once **Vanish**, **Ghostly Strike** and **Premeditation** are all on cooldown, at 85 energy or less, and finishes your other rogue cooldowns, so they come back at once. Thistle Tea, an item, goes once at 25 energy or less, below 3 points, while **Death Mark** is on the boss.

**Caveats**

- The **Garrote** after **Vanish** needs stealth, and damage you take breaks it: if something hits you right after **Vanish**, the next **Ghostly Strike** opens the **Garrote** instead.
- Almost all of this works from the front: **Hemorrhage**, **Ghostly Strike**, **Shank**, **Death Mark**, **Rupture**, and **Garrote** with **Dirty Deeds**. **Ambush** and **Backstab** need a dagger and you behind the target; the list casts neither (switches it keeps off).
- The numbers are a full raid: every raid buff and debuff, Sunder Armor and Expose Armor on the boss from others, a shaman's Windfury Totem in your group (6% of your damage), Instant Poison on the main hand and Deadly Poison on the off hand (Instant 3%, Deadly 6% of your damage).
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

**How this pick was checked:** a full search on 2026-11-10 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-08): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1127 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 1025; True Pre-BiS 1127 (+10.0% over Easy Pre-BiS); True BiS 1129 (+10.2% over Easy Pre-BiS).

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
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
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
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815) | Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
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

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.8% DPS on the same fights, measured on 2026-11-27 with the simulator of that date): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde only; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100).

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

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.0. Here it also differs from True Pre-BiS outside the raid slots, in Back (Cape of the Black Baron), Ranged/relic (Bloodseeker): the True BiS make chose them with its raid items in the set.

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

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.8% DPS on the same fights, measured on 2026-11-27 with the simulator of that date): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde only; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Bloodseeker](https://www.wowhead.com/forever/item=19107).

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

*2 of the 7 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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); True Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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); True BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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).

**Consumables:** Food: Poached Sunscale Salmon (made by cooks; about 6 silver); Potion: Major Frenzy Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 2 gold); Conjured: Thistle Tea (made by cooks; about 9 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)); Dragonbreath Chili; Main hand: Instant Poison VI and Dense Sharpening Stone (made by blacksmiths; about 6 silver); Off hand: Deadly Poison IV and Dense Sharpening Stone (made by blacksmiths; about 6 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food; Make your poisons with your own Poisons skill: they cannot be traded for now (Blizzard, 2026-11-25).

**Notes on the lists:**

- Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update.
- Honor-rank weapons: the swords the "If you have the honor rank" lines name were measured on 2026-11-27, before client 1.60.1.71309, on which **Hemorrhage** deals 210% weapon damage with a dagger and 145% with any other weapon; the gain is not measured again, and with this page's dagger (Felstriker) it may not hold. Measured again with the next list re-make.

---
*Generated by `_reference/data/render_modes.py` on 2026-12-09 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; raid numbers: the official wowsims/forever simulator at 9d41fb0 (client 1.60.1.71309)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

