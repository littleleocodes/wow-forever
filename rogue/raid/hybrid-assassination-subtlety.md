# Assassination-Subtlety Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Assassination-Subtlety

*Subtlety's rotation (Hemorrhage, Ghostly Strike, the openers) with Assassination's Seal Fate, Lethality and poisons (the open raid search).* (a hybrid: Assassination/Subtlety).

**[Assassination/Subtlety hybrid — Raid](../research/raid/builds/hybrid-assassination-subtlety-open-raid.md)** (27/2/22) — [open the talent tree](https://talentsforever.com/rogue/60/1053031120045101-02-2052210313010011-12)

**Points with no effect on a boss:** **Camouflage** (2), **Improved Ambush** (1) and **Setup** (2) are tier points for **Preparation**; **Improved Gouge** (1) is a tier point for **Relentless Strikes**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds). A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Premeditation**.

**Keep up all fight:** **Slice and Dice**.

**Then press the first one that is ready**, top to bottom:

1. **Garrote**: keep it on the target (timing: see below)
2. **Vanish** (timing: see below); no global cooldown, so press it alongside the others
3. **Preparation** when Vanish is on cooldown and Ghostly Strike is on cooldown and Premeditation is on cooldown
4. **Shank** (timing: see below)
5. **Premeditation** when you have 3 or fewer combo points; no global cooldown, so press it alongside the others
6. **Rupture**: keep it on the target, when you have 3 or more combo points (timing: see below)
7. **Eviscerate** when you have 5 combo points
8. **Ghostly Strike** (timing: see below)
9. **Hemorrhage** (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

The Assassination/Subtlety hybrid plays Subtlety's raid list, the official list with our guard on "Vanish - Ambush" (the official list since 2026-11-20, when it ran level with ours on this build in a full raid on that day's simulator, within 0.2% on two seeds; our guard since 2026-11-23, see below), with Assassination's crit and finisher talents in place of Death Mark, which this build does not take. **Hemorrhage** and **Shank** build combo points, **Garrote** and **Rupture** stay on the boss, **Slice and Dice** stays up, and 5 points go into **Eviscerate**. In a 3-minute raid fight: **Hemorrhage** 60 casts, **Shank** 18, **Rupture** and **Eviscerate** 9 each, **Slice and Dice** 8, **Ghostly Strike** 7, **Garrote** 7. The conditions the list names (the lines marked "timing: see below") are explained here.

**Why it works**

- **Eviscerate** is your finisher: at 5 combo points, or at 3 or more in the last 6 seconds ("Fight About to End"), and only while **Rupture** has 3 seconds or more left, so **Serrated Blades**' stronger **Rupture** never drops for it. **Relentless Strikes** gives each finisher a 20% chance per point to restore 25 energy, and **Ruthlessness** a 60% chance to add a combo point back.
- **Rupture** goes on whenever it is off and you have 3 or more points, but not in the last 6 seconds, where it would outlast the boss; "Expose - Prevent Other Finishers" matters only with the Expose Armor switch on (it is off: see below). **Serrated Blades** adds 30% to it and lets your attacks ignore 9% of armor, **Hemorrhage** adds 40% to **Rupture** and **Garrote** for 15 seconds, and **Blood Splatter** gives **Rupture** 6 more seconds.
- **Slice and Dice** goes back up the moment it drops, with any points you have, after a missing **Rupture** and not in the last 6 seconds; **Improved Slice and Dice** makes it last 45% longer. "SnD Fall Imminent" never holds here: it needs the list's "Prio Slice and Dice" switch, which is off.
- **Ghostly Strike** lets your next **Garrote** within 7 seconds skip stealth, so **Garrote** stays up all fight: the strike when **Garrote** has 4 seconds or less left (or is off), then **Garrote** as soon as it is off, both below 5 combo points ("Current Points less than 5"). "Dirty Deeds Known": with **Dirty Deeds**, **Garrote** costs 20 less energy and works from the front, so the strike goes from any side. **Blood Splatter** makes **Garrote** last 9 seconds longer, **Initiative** adds a second combo point to it and **Opportunity** 20% damage. It also goes right after a fresh **Garrote** (21 seconds or more left) while **Hemorrhage**'s debuff has 2 seconds or more on the boss: its 20-second cooldown is back before that **Garrote** runs out.
- **Hemorrhage** is the builder (30 energy with **Efficient Strikes**; 145% weapon damage with the sets' swords, 210% with a dagger), below 5 points; **Lethality** adds 20% to its critical damage and **Seal Fate** gives each of its crits a 33% chance to add a second point. The list holds it ("Hemo+Ghostly - Check for Timers") while **Garrote** has under 8 seconds left (or is off), which keeps the energy for **Ghostly Strike** and the next **Garrote**; while the strike's buff is on you, so the **Garrote** goes first; and while the strike is ready with **Garrote** at 21 seconds or more, so the strike goes first. At 75 energy or more it goes anyway ("In Danger of Energy Capping").
- **Shank** (5 energy, gives back 25, an off-hand strike that cannot miss) goes whenever it is ready and you have 80 energy or less. This build takes no Boot Knife ("Boot Knife Known" is false), so it adds no extra points; with **Venom** each **Shank** raises your poison damage by 30% and your chance to apply them by 20% for 6 seconds.
- **Premeditation** adds 2 points before the pull, then on its 2-minute cooldown at 3 or fewer points. **Vanish** puts **Garrote** back on from stealth: from the first second, when **Garrote** is off and you have its energy below 5 points ("Vanish - Garrote"; "Use Vanish for Damage" is a switch the list keeps on), once or twice a fight. The official list's other branch, "Vanish - Ambush" (3 points or fewer, while **Garrote** lasts until **Ghostly Strike** is ready), is for an **Ambush** from stealth, which needs a dagger: our guard keeps it off for this set's sword ("Use Backstab", the list's dagger switch, is off), where it took both of a fight's Vanishes for nothing (0.4% of the damage). **Preparation** goes once **Vanish**, **Ghostly Strike** and **Premeditation** are all on cooldown, at 85 energy or less, and finishes your other rogue cooldowns, so they come back at once. Thistle Tea, an item, goes at 15 energy or less below 3 points.

**Caveats**

- The **Garrote** after **Vanish** needs stealth, and damage you take breaks it: if something hits you right after **Vanish**, the next **Ghostly Strike** opens the **Garrote** instead.
- Almost all of this works from the front: **Hemorrhage**, **Ghostly Strike**, **Shank**, **Eviscerate**, **Rupture**, and **Garrote** with **Dirty Deeds**. **Ambush** and **Backstab** need a dagger and you behind the target; the list casts neither (switches it keeps off).
- The numbers are a full raid: every raid buff and debuff, Sunder Armor and Expose Armor on the boss from others, a shaman's Windfury Totem in your group, Instant Poison on the main hand and Deadly Poison on the off hand. **Improved Poisons** makes them land more often; **Malice** adds 5% crit to your attacks and poisons. The build has no **Vile Poisons** since the re-pin of 2026-12-08: Blizzard's rogue tuning of 2026-12-04 grew the poisons, and with Vile Poisons the Subtlety strikes this hybrid is judged by fell to 58.8% of its damage, below the rule's floor of 60% even with its one point of tolerance (59.0% passes), so that point holds **Improved Gouge**, a tier point for **Relentless Strikes** and **Venom**: 59.1% on both seeds, inside the tolerance. That one point was moved by hand on 2026-12-08; the rest of the build is the full search's winner of 2026-11-10, and no search has run on the changed build since.
- **Setup**, **Camouflage** and **Improved Ambush** are tier points on the way to **Preparation**: nothing in a raid fight uses them.
- No cleave: on adds, stay on the kill target, and do not **Rupture** a target that dies within a few seconds.

**When to change it**

- Without Sunder Armor or another rogue's Expose Armor on the boss (a small group, a dungeon), keep **Expose Armor** up yourself. The list's switch for it ("Use Expose Armor") is off here; on, it puts **Expose Armor** first at 5 points whenever it is missing or has 16 seconds or less left, and holds the other finishers until it is back.
- The simulator starts every fight out of stealth ("Start In Stealth" is off). In the game you can start in **Stealth** and open with **Garrote** at the pull; the list's switch for that opener was not simulated.
- If you pull threat, **Feint** lowers it by a large amount.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Assassination | 27 | Improved Gouge 1 (tier point: needed to reach Relentless Strikes), Malice 5, Ruthlessness 3, Improved Slice and Dice 3, Vigor 1, Blood Splatter 1, Lethality 2, Improved Poisons 4, Relentless Strikes 5, Venom 1, Seal Fate 1 |
| Combat | 2 | Efficient Strikes 2 |
| Subtlety | 22 | Setup 2 (tier point: needed to reach Preparation), Opportunity 5, Dirty Deeds 2, Camouflage 2 (tier point: needed to reach Preparation), Improved Ambush 1 (tier point: needed to reach Preparation), Initiative 3, Premeditation 1, Serrated Blades 3, Ghostly Strike 1, Preparation 1, Hemorrhage 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-10 (under that date's simulator and rotation), then a point moved by hand on 2026-12-08 (the build's notes say why); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1061 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 975 | - |
| True Pre-BiS | 1061 | +8.9% over Easy Pre-BiS |
| True BiS | 1103 | +13.1% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.3.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404) | The Unforgiven, Stratholme, about 19% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.4% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about the same as the 2nd<br>quest: The Azure Key | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same<br>quest: Falrin's Vendetta | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.7% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 1.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Wyrmhide Spaulders](https://www.wowhead.com/forever/item=12082), about 1.8% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: A Taste of Flame | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about 2.2% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Solakar Flamewreath, Blackrock Spire | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about 0.5% less<br>quest: Lethtendris's Web | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about the same as the 2nd<br>The Beast, Blackrock Spire, about 21% a run | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 1.8% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Unfinished Gordok Business | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Deadliest Catch | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Stormpike Leather Girdle](https://www.wowhead.com/forever/item=19093) **PvP**, about 1.0% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 1.0% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Defias Enforcer's Legguards](https://www.wowhead.com/forever/item=276746), about 1.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.2% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Pads of the Dread Wolf](https://www.wowhead.com/forever/item=13210), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Halycon, Blackrock Spire | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.4% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.4% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 1.0% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Thrash Blade](https://www.wowhead.com/forever/item=17705), about 3.1% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Corruption of Earth and Seed | [Lord General's Sword](https://www.wowhead.com/forever/item=11817), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>dungeon, General Angerforge, Blackrock Depths | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Mirah's Song](https://www.wowhead.com/forever/item=15806), about 0.9% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Kirtonos the Herald | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 6.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.6.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) *(effect not simulated)* | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.5% less (loses the Darkmantle Armor 6-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same as the 2nd (loses the Darkmantle Armor 6-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 0.6% less (loses the Darkmantle Armor 6-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 1.0% less (loses the Darkmantle Armor 6-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.4% less (loses the Darkmantle Armor 6-piece bonus)<br>crafted, Leatherworking | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 1.4% less (loses the Darkmantle Armor 6-piece bonus)<br>crafted, Leatherworking | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.8% less (loses the Darkmantle Armor 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 6-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.9% less (loses the Darkmantle Armor 6-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about the same as the 2nd (loses the Darkmantle Armor 6-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | Essence of Earth x4 |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 1.2% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same<br>world drop: the auction house | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062), about the same as the 2nd<br>crafted, Leatherworking | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 1.6% less (loses the Darkmantle Armor 6-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Darkmantle Armor 6-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.5% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.8% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less<br>The Razza, Feralas, about 3.3% a kill | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940), about 1.2% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | Righteous Orb x2 |
| Off hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about 0.3% less<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Talon of Tor'Rel](https://www.wowhead.com/forever/item=280012), about the same as the 2nd<br>Tor'Rel, The Shaper's Terrace, about 33% a run | Righteous Orb x2 |
| Ranged/relic | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about 0.3% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 7.8% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Darkmantle Armor (4pc), Darkmantle Armor (6pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Set bonus not simulated: Darkmantle Armor (5 pieces): an effect the simulator does not play*
*Currency: 175 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.7% DPS on the same fights, measured on 2026-12-12 with the simulator of that date): Main hand: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693) in place of [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728); Off hand: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859) in place of [Dragon's Call](https://www.wowhead.com/forever/item=10847).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) *(effect not simulated)* | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 1.2% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 1.4% less<br>crafted, Leatherworking | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 2.0% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.0% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 1.3% less (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.9% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 1.3% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 1.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 1.6% less (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.8% less<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.5% less<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.8% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less<br>The Razza, Feralas, about 3.3% a kill | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | Righteous Orb x2 |
| Off hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about 0.3% less<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Talon of Tor'Rel](https://www.wowhead.com/forever/item=280012), about the same as the 2nd<br>Tor'Rel, The Shaper's Terrace, about 33% a run | Righteous Orb x2 |
| Ranged/relic | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about 0.3% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 63.6. Here it differs from True Pre-BiS outside the raid slots, in Chest (Dawn Armor), Wrist (Forest Stalker's Bracers), Hands (Theramore Gloves): the raid items (Head, Neck, Shoulders, Back, Legs, Feet, Finger, Main hand, Off hand, Ranged/relic) break True Pre-BiS's Darkmantle Armor (2pc), Darkmantle Armor (4pc), Darkmantle Armor (6pc), so the set is chosen again around them.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Grimstitch Mask](https://www.wowhead.com/forever/item=280877) *(a raid reward)* | Corrupted Helm of the Sentinel from Onyxia (Onyxia's Lair; 60%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Seed of Unreason](https://www.wowhead.com/forever/item=278271) *(a raid reward)* | Ancient of Decay, Hyjal Summit, about 10% a kill | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Grimstitch Spaulders](https://www.wowhead.com/forever/item=280876) *(a raid reward)* | Corrupted Pauldrons of the Sentinel from Kathris (Hyjal Summit; seen in 20 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Phantom Commander Cloak](https://www.wowhead.com/forever/item=278259) *(a raid reward)* | Vaelorian, Hyjal Summit, about 2.9% a kill | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) *(True Pre-BiS's Darkmantle Tunic wins only with the Darkmantle Armor 6-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** *(True Pre-BiS's Darkmantle Bracers wins only with the Darkmantle Armor 6-piece bonus; True BiS doesn't keep it)* | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP** *(True Pre-BiS's Darkmantle Grips wins only with the Darkmantle Armor 6-piece bonus; True BiS doesn't keep it)* | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928) *(a raid reward)* | crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=280878) *(a raid reward)* | Corrupted Boots of the Sentinel from Tracker Stillwind (Hyjal Summit; seen in 3 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Rumination](https://www.wowhead.com/forever/item=278218) *(a raid reward)* | Vaelorian, Hyjal Summit, about 8.8% a kill | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Sacred Glade Talwar](https://www.wowhead.com/forever/item=278447) *(a raid reward)* | Mave Whisperwind, Hyjal Summit, seen in 1 of 5 kills | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Crystalstring Hornbow](https://www.wowhead.com/forever/item=278666) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 14% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 1.8% less (loses the Grimstitch Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.3% less (loses the Grimstitch Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.5% less<br>quest: In Dreams | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 0.4% less (loses the Grimstitch Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 0.7% less (loses the Grimstitch Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | *without the raids:* [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.9% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.8% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.0% less<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 1.7% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063), about 2.0% less<br>crafted, Leatherworking | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 1.7% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | *without the raids:* [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less (loses the Grimstitch Armor 4-piece bonus)<br>world drop: the auction house | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.6% less (loses the Grimstitch Armor 4-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | *without the raids:* [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less (loses the Grimstitch Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Grimstitch Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | *without the raids:* [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the raids:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 0.9% less<br>Lord Kazzak, Blasted Lands (a world boss), about 4.3% a kill by Classic's counts | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Off hand | *without the raids:* [Talon of Tor'Rel](https://www.wowhead.com/forever/item=280012), about 0.4% less<br>Tor'Rel, The Shaper's Terrace, about 33% a run | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | *without the raids:* [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 10.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Grimstitch Armor (2pc), Grimstitch Armor (3pc), Grimstitch Armor (4pc).*
*Currency: 100 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +0.9% DPS on the same fights, measured on 2026-12-13 with the simulator of that date): Main hand: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693) in place of [Rumination](https://www.wowhead.com/forever/item=278218); Off hand: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859) in place of [Sacred Glade Talwar](https://www.wowhead.com/forever/item=278447).

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Grimstitch Mask](https://www.wowhead.com/forever/item=280877) *(a raid reward)* | Corrupted Helm of the Sentinel from Onyxia (Onyxia's Lair; 60%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Seed of Unreason](https://www.wowhead.com/forever/item=278271) *(a raid reward)* | Ancient of Decay, Hyjal Summit, about 10% a kill | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Grimstitch Spaulders](https://www.wowhead.com/forever/item=280876) *(a raid reward)* | Corrupted Pauldrons of the Sentinel from Kathris (Hyjal Summit; seen in 20 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Phantom Commander Cloak](https://www.wowhead.com/forever/item=278259) *(a raid reward)* | Vaelorian, Hyjal Summit, about 2.9% a kill | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of the Abyss](https://www.wowhead.com/forever/item=278435) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 9 of 48 kills | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Stillwater Striders](https://www.wowhead.com/forever/item=278930) *(a raid reward)* | Well of Sorrow, The Barrow Deeps, about 12% a kill | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Finger | [Gloomrunner's Ring](https://www.wowhead.com/forever/item=278426) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 10% a kill | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Rumination](https://www.wowhead.com/forever/item=278218) *(a raid reward)* | Vaelorian, Hyjal Summit, about 8.8% a kill | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Sacred Glade Talwar](https://www.wowhead.com/forever/item=278447) *(a raid reward)* | Mave Whisperwind, Hyjal Summit, seen in 1 of 5 kills | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Crystalstring Hornbow](https://www.wowhead.com/forever/item=278666) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 14% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 1.8% less (loses the Grimstitch Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.3% less (loses the Grimstitch Armor 2-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.5% less<br>quest: In Dreams | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 0.7% less (loses the Grimstitch Armor 2-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708), about the same as the 2nd (loses the Grimstitch Armor 2-piece bonus)<br>Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | *without the raids:* [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.9% less<br>crafted, Leatherworking | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 1.5% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | *without the raids:* [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.8% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.0% less<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 1.7% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 2.1% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.9% less<br>crafted, Leatherworking | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.6% less (loses the Devilsaur Armor 2-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | *without the raids:* [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | *without the raids:* [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | *without the raids:* [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the raids:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 0.9% less<br>Lord Kazzak, Blasted Lands (a world boss), about 4.3% a kill by Classic's counts | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Off hand | *without the raids:* [Talon of Tor'Rel](https://www.wowhead.com/forever/item=280012), about 0.4% less<br>Tor'Rel, The Shaper's Terrace, about 33% a run | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | *without the raids:* [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 10.1% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Grimstitch Armor (2pc), Devilsaur Armor (2pc).*
*Currency: 100 Tarnished Undermine Reals.*
*Effects not simulated (the item counts for its stats only): Teebu's Blazing Longsword. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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)
- True Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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)
- True BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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)

</details>

> **Notes on the lists**
>
> - Easy Pre-BiS: Waist: Highlander's Leather Girdle (PvP: Arathi Basin, Honored), or Cloudrunner Girdle without PvP, about 0.6% less.
> - The simulator's own Hemo Seal Fate build: 1063 (+0.17% against this page's 1061), level within the 0.5% the pages use.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The eight core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one Thistle Tea each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 50% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Deadly Poison IV (off hand) | a chance on hit to poison the target (Deadly Poison), 30 min | +8.1% | 8 |
| Instant Poison VI (main hand) | a chance on hit to deal Nature damage (Instant Poison), 30 min | +6.5% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.4% | 14 |
| Thistle Tea | restores energy, once a pull | +1.9% | 20 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +1.7% | 14 |
| Poached Sunscale Salmon | +40 attack power, +40 ranged attack power (Well Fed), 15 min | +1.3% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +1.3% | 34 |
| Juju Power | +30 Strength, 30 min | +1.1% | 18 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Deadly Poison IV (off hand)**: Rogues make it (Poisons).
  Forever lets a stone or oil and a poison, firestone or scroll sit on one weapon together (the official simulator models both), so each hand carries both.
- **Instant Poison VI (main hand)**: Rogues make it (Poisons).
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Thistle Tea**: Cooking.
- **Ground Scorpok Assay**: A Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok). It binds when picked up.
- **Poached Sunscale Salmon**: Cooking.
- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Major Frenzy Potion | +80 attack power, 30 sec, once a pull | +0.9% | 20 |
| Dense Sharpening Stone (main hand) | +8 weapon damage, 30 min | +0.8% | 8 |

<details>
<summary>Where they come from</summary>

- **Major Frenzy Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).
- **Dense Sharpening Stone (main hand)**: Blacksmithing.
  Dense Weightstone instead, if your main hand weapon is a blunt weapon (mace or staff): it does not fit this set's Teebu's Blazing Longsword. Not raced.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.3% | 34 |
| Dense Sharpening Stone (off hand) | +8 weapon damage, 30 min | +0.2% | 8 |

<details>
<summary>Where they come from</summary>

- **Dragonbreath Chili**: Cooking.
- **Dense Sharpening Stone (off hand)**: Blacksmithing.
  Dense Weightstone instead, if your off hand weapon is a blunt weapon (mace or staff): it does not fit this set's Dragon's Call. Not raced.

</details>

### Shopping list for one raid night

- [ ] 8 × Deadly Poison IV
- [ ] 8 × Instant Poison VI
- [ ] 14 × Elixir of the Mongoose
- [ ] 20 × Thistle Tea
- [ ] 14 × Ground Scorpok Assay (turn-in)
- [ ] 26 × Poached Sunscale Salmon
- [ ] 34 × Juju Might (turn-in)
- [ ] 18 × Juju Power (turn-in)
- [ ] 20 × Major Frenzy Potion
- [ ] 16 × Dense Sharpening Stone

Optional (marginal or about 0 in the model):

- [ ] 34 × Dragonbreath Chili

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |
| Flash Powder | Vanish |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.

The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).

</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 1 Elixir of the Mongoose, 4 Poached Sunscale Salmon, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 Ground Scorpok Assay, 2 Dense Sharpening Stone (main hand), 2 Dense Sharpening Stone (off hand), 2 Instant Poison VI (main hand), 2 Deadly Poison IV (off hand).
  - Per boss pull: 1 each of Major Frenzy Potion, Thistle Tea.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Poached Sunscale Salmon, Dragonbreath Chili, Juju Power, Juju Might, Ground Scorpok Assay.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A sharpening stone or weightstone is counted as kept through a death (the same item enchant as an oil; not checked in game). A poison is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

