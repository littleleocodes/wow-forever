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

**How this pick was checked:** a full search on 2026-11-10 (under that date's simulator and rotation), then a point moved by hand on 2026-12-08 (the build's notes say why); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1061 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 971 | - |
| True Pre-BiS | 1061 | +9.2% over Easy Pre-BiS |
| True BiS | 1068 | +10.0% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.3.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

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
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 1.0% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Gryphon Rider's Leggings](https://www.wowhead.com/forever/item=9652), about 2.1% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Saving Sharpbeak | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.2% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Pads of the Dread Wolf](https://www.wowhead.com/forever/item=13210), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Halycon, Blackrock Spire | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.4% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.4% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 1.0% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | [Thrash Blade](https://www.wowhead.com/forever/item=17705), about 3.1% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Corruption of Earth and Seed | [Lord General's Sword](https://www.wowhead.com/forever/item=11817), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>dungeon, General Angerforge, Blackrock Depths | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Mirah's Song](https://www.wowhead.com/forever/item=15806), about 0.9% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Kirtonos the Herald | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about 0.6% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 6.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404) | The Unforgiven, Stratholme, about 19% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815) | Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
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
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Belt of Shadows](https://www.wowhead.com/forever/item=260196), about the same as the 2nd<br>quest: Vek'zol | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 1.0% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Triprunner Dungarees](https://www.wowhead.com/forever/item=9624), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Rig Wars | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.2% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Pads of the Dread Wolf](https://www.wowhead.com/forever/item=13210), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Halycon, Blackrock Spire | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.4% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.4% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.7% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Thrash Blade](https://www.wowhead.com/forever/item=17705), about 3.1% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Corruption of Earth and Seed | [Lord General's Sword](https://www.wowhead.com/forever/item=11817), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>dungeon, General Angerforge, Blackrock Depths | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Mirah's Song](https://www.wowhead.com/forever/item=15806), about 0.9% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Kirtonos the Herald | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about 0.6% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 6.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.6.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.5% less (loses the Darkmantle Armor 6-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same as the 2nd (loses the Darkmantle Armor 6-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 0.6% less (loses the Darkmantle Armor 6-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 1.0% less (loses the Darkmantle Armor 6-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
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

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Mokvar | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Mokvar | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.5% less (loses the Darkmantle Armor 6-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same as the 2nd (loses the Darkmantle Armor 6-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 0.6% less (loses the Darkmantle Armor 6-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 1.0% less (loses the Darkmantle Armor 6-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.4% less (loses the Darkmantle Armor 6-piece bonus)<br>crafted, Leatherworking | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 1.4% less (loses the Darkmantle Armor 6-piece bonus)<br>crafted, Leatherworking | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.8% less (loses the Darkmantle Armor 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 6-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.9% less (loses the Darkmantle Armor 6-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about the same as the 2nd (loses the Darkmantle Armor 6-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | Essence of Earth x4 |
| Waist | [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 1.2% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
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

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.2% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde only; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Dragon's Call](https://www.wowhead.com/forever/item=10847).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 1.2% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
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

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.5.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

This set differs from True Pre-BiS outside the raid slots, in Shoulders (Theramore Pauldrons), Chest (Dawn Armor), Ranged/relic (Riphook): the raid items (Neck, Legs) break True Pre-BiS's Darkmantle Armor (6pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928) *(a raid reward, from 2026-12-09)* | crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.5% less<br>quest: In Dreams | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 0.4% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 0.7% less<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.9% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 1.6% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 1.7% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | *without the raids:* [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less<br>world drop: the auction house | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.6% less<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less<br>Lord Kazzak, Blasted Lands (a world boss), about 4.3% a kill by Classic's counts | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Off hand | [Talon of Tor'Rel](https://www.wowhead.com/forever/item=280012), about 0.4% less<br>Tor'Rel, The Shaper's Terrace, about 33% a run | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 8.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

This set differs from True Pre-BiS outside the raid slots, in Shoulders (Darkspear Pauldrons), Chest (Dawn Armor), Ranged/relic (Riphook): the raid items (Neck, Legs) break True Pre-BiS's Darkmantle Armor (6pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Mokvar | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928) *(a raid reward, from 2026-12-09)* | crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.5% less<br>quest: In Dreams | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 0.4% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 0.7% less<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.9% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Mokvar | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about 1.6% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 1.7% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | *without the raids:* [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less<br>world drop: the auction house | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.6% less<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 1.0% less<br>Lord Kazzak, Blasted Lands (a world boss), about 4.3% a kill by Classic's counts | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Off hand | [Talon of Tor'Rel](https://www.wowhead.com/forever/item=280012), about 0.4% less<br>Tor'Rel, The Shaper's Terrace, about 33% a run | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 8.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.2% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde only; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Dragon's Call](https://www.wowhead.com/forever/item=10847); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Riphook](https://www.wowhead.com/forever/item=12653).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Ranged/relic (Precisely Calibrated Boomstick): the True BiS make chose it with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Dragon's Call](https://www.wowhead.com/forever/item=10847) | Shade of Eranikus, The Temple of Atal'Hakkar, about 1.7% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.5% less<br>quest: In Dreams | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 0.7% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.9% less<br>crafted, Leatherworking | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 1.5% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 1.7% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 2.1% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.9% less<br>crafted, Leatherworking | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.6% less (loses the Devilsaur Armor 2-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.6% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 1.0% less<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.8% less<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 0.9% less<br>Lord Kazzak, Blasted Lands (a world boss), about 4.3% a kill by Classic's counts | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Off hand | [Talon of Tor'Rel](https://www.wowhead.com/forever/item=280012), about 0.4% less<br>Tor'Rel, The Shaper's Terrace, about 33% a run | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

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
> - These lists were made for this build's earlier version (Vile Poisons in place of Improved Gouge, changed on 2026-12-08); this build is measured in them as shown.
> - The simulator's own Hemo Seal Fate build: 1063 (+0.17% against this page's 1061), level within the 0.5% the pages use.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The eight core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one Thistle Tea each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 50% of them.
> The gains were measured on 2026-12-12 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Deadly Poison IV (off hand) | a chance on hit to poison the target (Deadly Poison), 30 min | +8.1% | 8 |
| Instant Poison VI (main hand) | a chance on hit to deal Nature damage (Instant Poison), 30 min | +6.4% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.3% | 14 |
| Thistle Tea | restores energy, once a pull | +1.8% | 20 |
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
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.2% | 34 |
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
- **The gains.** Measured 2026-12-12: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 1 Elixir of the Mongoose, 4 Poached Sunscale Salmon, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 Ground Scorpok Assay, 2 Dense Sharpening Stone (main hand), 2 Dense Sharpening Stone (off hand), 2 Instant Poison VI (main hand), 2 Deadly Poison IV (off hand).
  - Per boss pull: 1 each of Major Frenzy Potion, Thistle Tea.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Poached Sunscale Salmon, Dragonbreath Chili, Juju Power, Juju Might, Ground Scorpok Assay.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

