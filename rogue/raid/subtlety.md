# Subtlety Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Subtlety

**✅ Recommended** for raid (the best rogue spec here, or within 3% of it).

**[Subtlety — Raid](../research/raid/builds/subtlety-ml-raid.md)** (12/8/31) — [open the talent tree](https://talentsforever.com/rogue/60/00530301-320003-325230031301001151-12)

**Points with no effect on a boss:** **Camouflage** (3), **Master of Deception** (2) and **Setup** (3) are tier points for **Boot Knife**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds); it beat the hand-made build (Subtlety — Hemorrhage). A model of the beta, to check at launch.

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
6. **Death Mark** when you have 4 or more combo points
7. **Rupture**: keep it on the target, when you have 3 or more combo points (timing: see below)
8. **Ghostly Strike** (timing: see below)
9. **Hemorrhage** (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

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

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Assassination | 12 | Malice 5, Ruthlessness 3, Improved Slice and Dice 3, Blood Splatter 1 |
| Combat | 8 | Coup de Grace 3, Efficient Strikes 2, Precision 3 |
| Subtlety | 31 | Setup 3 (tier point: needed to reach Boot Knife), Master of Deception 2 (tier point: needed to reach Boot Knife), Opportunity 5, Dirty Deeds 2, Camouflage 3 (tier point: needed to reach Boot Knife), Initiative 3, Premeditation 1, Serrated Blades 3, Ghostly Strike 1, Preparation 1, Hemorrhage 1, Boot Knife 5, Death Mark 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-10 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1127 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 1025 | - |
| True Pre-BiS | 1127 | +10.0% over Easy Pre-BiS |
| True BiS | 1129 | +10.2% over Easy Pre-BiS |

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
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about the same as the 2nd<br>quest: The Azure Key | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.4% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.7% less (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Solakar Flamewreath, Blackrock Spire | - |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about 0.4% less<br>quest: Lethtendris's Web | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Unfinished Gordok Business | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Deadliest Catch | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.6% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Stormpike Leather Girdle](https://www.wowhead.com/forever/item=19093) **PvP**, about 0.9% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 2.0% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Gryphon Rider's Leggings](https://www.wowhead.com/forever/item=9652), about 2.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Saving Sharpbeak | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.5% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Albino Crocscale Boots](https://www.wowhead.com/forever/item=17728), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Rotgrip, Maraudon | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.1% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.1% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 1.4% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | [Thrash Blade](https://www.wowhead.com/forever/item=17705), about 3.3% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Corruption of Earth and Seed | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about 0.7% less (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Mirah's Song](https://www.wowhead.com/forever/item=15806), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Kirtonos the Herald | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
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
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815) | Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about the same as the 2nd<br>quest: The Azure Key | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.4% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.7% less (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Solakar Flamewreath, Blackrock Spire | - |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about 0.4% less<br>quest: Lethtendris's Web | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Unfinished Gordok Business | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Deadliest Catch | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.6% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Belt of Shadows](https://www.wowhead.com/forever/item=260196), about the same as the 2nd<br>quest: Vek'zol | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 2.0% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Triprunner Dungarees](https://www.wowhead.com/forever/item=9624), about 2.9% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Rig Wars | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.5% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Albino Crocscale Boots](https://www.wowhead.com/forever/item=17728), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Rotgrip, Maraudon | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.1% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.1% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.8% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 1.3% less<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Thrash Blade](https://www.wowhead.com/forever/item=17705), about 3.3% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Corruption of Earth and Seed | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about 0.7% less (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Mirah's Song](https://www.wowhead.com/forever/item=15806), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Kirtonos the Herald | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.2.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.5% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>quest: The Azure Key | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.6% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 1.6% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | **Alliance:** [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | **Alliance:** [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about 0.9% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | **Alliance:** [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 0.7% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about 0.7% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | **Alliance:** [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.6% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 0.6% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.8% less<br>crafted, Leatherworking | - |
| Legs | **Alliance:** [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 0.9% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 0.9% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.1% less (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.6% less (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.5% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.7% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about 2.1% less<br>Plugger Spazzring, Blackrock Depths, about 26% a run | [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.5% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Alcor's Sunrazor](https://www.wowhead.com/forever/item=14555), about 0.8% less<br>auction house | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Bloodseeker](https://www.wowhead.com/forever/item=19107), about the same as the 2nd<br>quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.8% DPS on the same fights, measured on 2026-11-27 with the simulator of that date): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde only; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100).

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
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.5% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>quest: The Azure Key | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about the same as the 2nd<br>crafted, Leatherworking | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 1.5% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 1.2% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.8% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.1% less (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | [Warbear Woolies](https://www.wowhead.com/forever/item=15065), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.6% less (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.6% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.7% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about 2.1% less<br>Plugger Spazzring, Blackrock Depths, about 26% a run | [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.5% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Alcor's Sunrazor](https://www.wowhead.com/forever/item=14555), about 0.8% less<br>auction house | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 11.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.0. Here it differs from True Pre-BiS outside the raid slots, in Back (Cape of the Black Baron), Ranged/relic (Bloodseeker): the True BiS make chose them with its raid items in the set.

<details>
<summary>The True BiS set</summary>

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
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.2% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.4% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 1.4% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | **Alliance:** [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 1.7% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 1.7% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | **Alliance:** [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.6% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about 0.8% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | **Alliance:** [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 0.6% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about 0.6% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | **Alliance:** [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.5% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 0.5% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.8% less<br>crafted, Leatherworking | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about 0.7% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | **Alliance:** [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=273931), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.5% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about 1.9% less<br>Plugger Spazzring, Blackrock Depths, about 26% a run | **Alliance:** [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing<br>**Horde:** [Glacial Blade](https://www.wowhead.com/forever/item=19099) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Revered), sold by Grunnda Wolfheart | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.4% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Alcor's Sunrazor](https://www.wowhead.com/forever/item=14555), about 0.7% less<br>auction house | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same as the 2nd<br>world drop: the auction house | - |

*Hit: melee 11.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.8% DPS on the same fights, measured on 2026-11-27 with the simulator of that date): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde only; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Bloodseeker](https://www.wowhead.com/forever/item=19107).

**True BiS without PvP rewards** (the set most players can wear now):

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
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.2% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Grimstitch Spaulders](https://www.wowhead.com/forever/item=273930), about 1.7% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.6% less<br>crafted, Leatherworking | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 1.6% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Grimstitch Gloves](https://www.wowhead.com/forever/item=273929), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.8% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about 0.7% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | - |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=273931), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.6% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about 1.9% less<br>Plugger Spazzring, Blackrock Depths, about 26% a run | [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.4% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Alcor's Sunrazor](https://www.wowhead.com/forever/item=14555), about 0.7% less<br>auction house | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same as the 2nd<br>world drop: the auction house | - |

*Hit: melee 11.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*
*2 of the 7 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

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
> - Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update.
> - Honor-rank weapons: the swords the "If you have the honor rank" lines name were measured on 2026-11-27, before client 1.60.1.71309, on which **Hemorrhage** deals 210% weapon damage with a dagger and 145% with any other weapon; the gain is not measured again, and with this page's dagger (Felstriker) it may not hold. Measured again with the next list re-make.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The nine core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one Thistle Tea each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 50% of them.
> The gains were measured on 2026-12-12 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Deadly Poison IV (off hand) | a chance on hit to poison the target (Deadly Poison), 30 min | +6.5% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.2% | 14 |
| Instant Poison VI (main hand) | a chance on hit to deal Nature damage (Instant Poison), 30 min | +3.1% | 8 |
| Thistle Tea | restores energy, once a pull | +1.8% | 20 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +1.7% | 14 |
| Poached Sunscale Salmon | +40 attack power, +40 ranged attack power (Well Fed), 15 min | +1.4% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +1.4% | 34 |
| Dense Sharpening Stone (main hand) | +8 weapon damage, 30 min | +1.3% | 8 |
| Juju Power | +30 Strength, 30 min | +1.2% | 18 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Deadly Poison IV (off hand)**: Rogues make it (Poisons).
  Forever lets a stone or oil and a poison, firestone or scroll sit on one weapon together (the official simulator models both), so each hand carries both.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Instant Poison VI (main hand)**: Rogues make it (Poisons).
- **Thistle Tea**: Cooking.
- **Ground Scorpok Assay**: A Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok). It binds when picked up.
- **Poached Sunscale Salmon**: Cooking.
- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Dense Sharpening Stone (main hand)**: Blacksmithing.
  Dense Weightstone instead, if your main hand weapon is a blunt weapon (mace or staff): it does not fit this set's Felstriker. Not raced.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Major Frenzy Potion | +80 attack power, 30 sec, once a pull | +1.0% | 20 |
| Dense Sharpening Stone (off hand) | +8 weapon damage, 30 min | +0.4% | 8 |
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.3% | 34 |

<details>
<summary>Where they come from</summary>

- **Major Frenzy Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).
- **Dense Sharpening Stone (off hand)**: Blacksmithing.
  Dense Weightstone instead, if your off hand weapon is a blunt weapon (mace or staff): it does not fit this set's Distracting Dagger. Not raced.
- **Dragonbreath Chili**: Cooking.

</details>

### Shopping list for one raid night

- [ ] 8 × Deadly Poison IV
- [ ] 14 × Elixir of the Mongoose
- [ ] 8 × Instant Poison VI
- [ ] 20 × Thistle Tea
- [ ] 14 × Ground Scorpok Assay (turn-in)
- [ ] 26 × Poached Sunscale Salmon
- [ ] 34 × Juju Might (turn-in)
- [ ] 16 × Dense Sharpening Stone
- [ ] 18 × Juju Power (turn-in)
- [ ] 20 × Major Frenzy Potion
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

