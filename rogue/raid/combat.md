# Combat Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Combat

**[Combat — Venom, swords](../research/raid/builds/combat-venom-preset-raid.md)** (21/30/0) — [open the talent tree](https://talentsforever.com/rogue/60/00530320241001-320013220201232115--12)

**Points with no effect on a boss:** **Deflection** (1) and **Endurance** (2) are tier points for **Flawless Execution**; **Improved Sprint** (2) is a tier point for **Endurance**.

> 🔬 Derived build: the community simulator's own preset talents (Combat Venom), raced against this project's builds in a full raid, where they came out ahead. A model of the beta, to check at launch.

**Other setups of this spec.** This build is the Swords setup. The spec's best build for each other setup, in a full raid:

- Daggers: [Combat — daggers](../research/raid/builds/combat-ml-raid.md) (21/30/0, 983 DPS in a full raid) — [open the talent tree](https://talentsforever.com/rogue/60/00530311230201-305313000001222125--12)

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Blade Flurry**.

**Keep up all fight:** **Slice and Dice**.

**Then press the first one that is ready**, top to bottom:

1. **Garrote**: keep it on the target (timing: see below)
2. **Vanish** (timing: see below); no global cooldown, so press it alongside the others
3. **Shank** (timing: see below)
4. **Cold Blood** right before your finisher; no global cooldown, so press it alongside the others
5. **Eviscerate** when you have 5 combo points
6. **Sinister Strike** (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Combat in a raid is a sword rotation run on energy: **Sinister Strike** builds combo points, **Slice and Dice** stays up, and the points go into **Eviscerate**. **Shank** goes on cooldown, **Blade Flurry** before the pull and again when it is back, **Cold Blood** before one **Eviscerate**. Instant Poison on the main hand, Deadly Poison IV on the off hand. 1037 DPS in a full raid. With daggers, see the daggers line below (**Backstab** from behind).

**Why it works**

- **Slice and Dice** comes first: 30% more attack speed, and white hits (with Windfury Totem's extra swings) are about 42% of this build's damage in a full raid. Put it back up the moment it drops, even with 1 combo point: it lasts 9 seconds at 1 point and 21 at 5, and **Improved Slice and Dice** makes that 45% longer. The list never refreshes it early: while it is up, your points go into **Eviscerate**.
- **Eviscerate** spends your points while **Slice and Dice** is up: about 11 a fight and 12% of the damage. **Ruthlessness** adds a point after 60% of your finishers. **Flawless Execution** cuts its cost from 35 to 20 energy, and **Coup de Grace** and **Aggression** add 20% and 30% to its damage.
- **Shank** costs 5 energy and gives back 25; **Flash of Steel** adds 15 more and takes its cooldown from 10 to 8 seconds. Press it whenever it is ready: about 23 times in a 3-minute fight. Each one also starts **Venom**: 30% more poison damage and a 20% better chance to apply poisons for 6 seconds, so it is up most of the fight.
- Your poisons deal about 17% of the damage: **Vile Poisons** (4 points) adds 16% to them, and **Malice** adds 5% crit to them and to your attacks. **Blade Flurry** (20% more attack speed for 15 seconds, 2-minute cooldown) goes 3 seconds before the pull and again when it comes back: twice in a 3-minute fight.
- **Sinister Strike** is your builder and your filler (about 62 a fight), with **Shank** on cooldown between.

**Caveats**

- **Sinister Strike** works from any side of the boss. With a dagger in your main hand, play the daggers line (its own lists, **Backstab** from behind).
- **Garrote** is on the list, but it only works from stealth: the simulator presses **Vanish** a second into the fight and opens a **Garrote** right after, once a fight (**Vanish** has a 5-minute cooldown). Starting the fight in **Stealth** was not simulated.
- While **Blade Flurry** is up, your attacks also strike a second nearby target: with adds, it is your cleave.

**When to change it**

- In the last 6 seconds, skip **Slice and Dice** and put any combo points, even 1, into **Eviscerate**: a buff that outlives the boss does nothing.
- If no warrior keeps Sunder Armor on the target (a small group or a dungeon), keep **Expose Armor** up at 5 points. The simulator's list has a switch for it, off in a raid; an earlier search on the training dummy, where nothing else lowers armor, measured about 10% from it.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Assassination | 21 | Malice 5, Ruthlessness 3, Improved Slice and Dice 3, Vigor 2, Lethality 2, Vile Poisons 4, Cold Blood 1, Venom 1 |
| Combat | 30 | Coup de Grace 3, Efficient Strikes 2, Deflection 1 (tier point: needed to reach Flawless Execution), Precision 3, Improved Sprint 2 (tier point: needed to reach Endurance), Endurance 2 (tier point: needed to reach Flawless Execution), Composure 2, Flawless Execution 1, Weapon Expertise 2, Aggression 3, Dual Wield Specialization 2, Blade Flurry 1, Hack and Slash 1, Flash of Steel 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1037 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 937 | - |
| True Pre-BiS | 1037 | +10.7% over Easy Pre-BiS |
| True BiS | 1037 | +10.7% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.7.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Shadowcraft Cap](https://www.wowhead.com/forever/item=16707) | Darkmaster Gandling, Scholomance, about 10% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) *(worth 0.02% for this spec in the simulator: an optional purchase)* |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963) | The Beast, Blackrock Spire, about 17% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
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
| Head | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about 1.7% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: The Azure Key | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.1% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about 0.6% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.0% less (loses the Shadowcraft Armor 5-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 2.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.6% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about 2.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Solakar Flamewreath, Blackrock Spire | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about 0.5% less<br>quest: Lethtendris's Web | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 2.1% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Unfinished Gordok Business | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Deadliest Catch | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.6% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Stormpike Leather Girdle](https://www.wowhead.com/forever/item=19093) **PvP**, about 0.9% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709), about 1.1% less<br>Baron Rivendare, Stratholme, about 9.2% a run | [Gryphon Rider's Leggings](https://www.wowhead.com/forever/item=9652), about the same as the 2nd<br>quest: Saving Sharpbeak | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Pads of the Dread Wolf](https://www.wowhead.com/forever/item=13210), about 2.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Halycon, Blackrock Spire | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.2% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.2% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 1.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | [Thrash Blade](https://www.wowhead.com/forever/item=17705), about 3.2% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Corruption of Earth and Seed | [Lord General's Sword](https://www.wowhead.com/forever/item=11817), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>dungeon, General Angerforge, Blackrock Depths | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.7% less (loses the Dal'Rend's Arms 2-piece bonus)<br>Baron Rivendare, Stratholme, about 8.6% a run | [Distracting Dagger](https://www.wowhead.com/forever/item=18392), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 18% a run | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 8.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Shadowcraft Cap](https://www.wowhead.com/forever/item=16707) | Darkmaster Gandling, Scholomance, about 10% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) *(worth 0.02% for this spec in the simulator: an optional purchase)* |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963) | The Beast, Blackrock Spire, about 17% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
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
| Head | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about 1.7% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: The Azure Key | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.1% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about 0.6% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.0% less (loses the Shadowcraft Armor 5-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 2.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.6% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about 2.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Solakar Flamewreath, Blackrock Spire | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about 0.5% less<br>quest: Lethtendris's Web | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 2.1% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Unfinished Gordok Business | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Deadliest Catch | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.6% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Belt of Shadows](https://www.wowhead.com/forever/item=260196), about the same as the 2nd<br>quest: Vek'zol | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709), about 1.1% less<br>Baron Rivendare, Stratholme, about 9.2% a run | [Triprunner Dungarees](https://www.wowhead.com/forever/item=9624), about 1.5% less<br>quest: Rig Wars | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Pads of the Dread Wolf](https://www.wowhead.com/forever/item=13210), about 2.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Halycon, Blackrock Spire | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.2% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.2% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.8% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 1.1% less<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Thrash Blade](https://www.wowhead.com/forever/item=17705), about 3.2% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Corruption of Earth and Seed | [Lord General's Sword](https://www.wowhead.com/forever/item=11817), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>dungeon, General Angerforge, Blackrock Depths | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.7% less (loses the Dal'Rend's Arms 2-piece bonus)<br>Baron Rivendare, Stratholme, about 8.6% a run | [Distracting Dagger](https://www.wowhead.com/forever/item=18392), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 18% a run | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 8.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc), Dal'Rend's Arms (2pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.4.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.4% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | **Alliance:** [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | **Alliance:** [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | **Alliance:** [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Waist | **Alliance:** [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.8% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 0.8% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Darkmantle Belt](https://www.wowhead.com/forever/item=226832), about 1.1% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Legs | **Alliance:** [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 0.5% less<br>The Razza, Feralas, about 3.3% a kill | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940), about 1.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | Righteous Orb x2 |
| Off hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about 0.3% less<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Persuader](https://www.wowhead.com/forever/item=22384), about 0.8% less<br>crafted, Blacksmithing | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.1% DPS on the same fights, measured on 2026-12-01 with the simulator of that date): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde only; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.4% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 2.5% less (loses the Darkmantle Armor 4-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 1.6% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.9% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 1.4% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.2% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.3% less (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | [Warbear Woolies](https://www.wowhead.com/forever/item=15065), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.6% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 0.5% less<br>The Razza, Feralas, about 3.3% a kill | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940), about 1.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | Righteous Orb x2 |
| Off hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about 0.3% less<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Persuader](https://www.wowhead.com/forever/item=22384), about 0.8% less<br>crafted, Blacksmithing | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.4.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.1% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.4% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | **Alliance:** [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | **Alliance:** [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Grimstitch Gloves](https://www.wowhead.com/forever/item=273929), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | **Alliance:** [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.8% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 0.8% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Darkmantle Belt](https://www.wowhead.com/forever/item=226832), about 1.1% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about 0.7% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | **Alliance:** [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=273931), about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 0.5% less<br>Lord Kazzak, Blasted Lands (a world boss), about 4.3% a kill by Classic's counts | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about 0.9% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about 0.7% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Greenhammer](https://www.wowhead.com/forever/item=279261), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.1% DPS on the same fights, measured on 2026-12-01 with the simulator of that date): Main hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728); Off hand: [Premier High Warlord's Quickblade](https://www.wowhead.com/forever/item=272684) (Horde only; Alliance: [Premier Grand Marshal's Swiftblade](https://www.wowhead.com/forever/item=272859)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100).

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.1% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.4% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Grimstitch Spaulders](https://www.wowhead.com/forever/item=273930), about 1.9% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 1.6% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.9% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Grimstitch Gloves](https://www.wowhead.com/forever/item=273929), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.2% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about 0.7% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.3% less (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | - |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=273931), about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.7% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.6% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* [Sword of Zeal](https://www.wowhead.com/forever/item=6622), about 0.5% less<br>Lord Kazzak, Blasted Lands (a world boss), about 4.3% a kill by Classic's counts | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about 0.9% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about 0.7% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Greenhammer](https://www.wowhead.com/forever/item=279261), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same as the 2nd<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 250 Tarnished Undermine Reals.*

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
> - With daggers: Combat — daggers (21/30/0, Backstab from behind) in its own dagger lists, 983 (-5.3% against Combat — Venom, swords, 1037).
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
| Deadly Poison IV (off hand) | a chance on hit to poison the target (Deadly Poison), 30 min | +11.5% | 8 |
| Instant Poison VI (main hand) | a chance on hit to deal Nature damage (Instant Poison), 30 min | +7.3% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.2% | 14 |
| Thistle Tea | restores energy, once a pull | +1.8% | 20 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +1.6% | 14 |
| Poached Sunscale Salmon | +40 attack power, +40 ranged attack power (Well Fed), 15 min | +1.4% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +1.4% | 34 |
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
| Major Frenzy Potion | +80 attack power, 30 sec, once a pull | +1.0% | 20 |
| Dense Sharpening Stone (main hand) | +8 weapon damage, 30 min | +0.9% | 8 |
| Dense Sharpening Stone (off hand) | +8 weapon damage, 30 min | +0.6% | 8 |
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.4% | 34 |

<details>
<summary>Where they come from</summary>

- **Major Frenzy Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).
- **Dense Sharpening Stone (main hand)**: Blacksmithing.
  Dense Weightstone instead, if your main hand weapon is a blunt weapon (mace or staff): it does not fit this set's Teebu's Blazing Longsword. Not raced.
- **Dense Sharpening Stone (off hand)**: Blacksmithing.
  Dense Weightstone instead, if your off hand weapon is a blunt weapon (mace or staff): it does not fit this set's Felstriker. Not raced.
- **Dragonbreath Chili**: Cooking.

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

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Combat (optimized, swords)](../research/raid/builds/opt-combat-swords-raid-raid-dps.md) (21/30/0, 918 DPS in a full raid) — [open the talent tree](https://talentsforever.com/rogue/60/0053032020051-32503300000123215--12)
- [Combat Swords](../research/raid/builds/combat-swords-raid.md) (21/30/0, 902 DPS in a full raid) — [open the talent tree](https://talentsforever.com/rogue/60/2053232020101-32503300000123215--12)
- [Combat Daggers](../research/raid/builds/combat-daggers-raid.md) (21/30/0, 861 DPS in a full raid) — [open the talent tree](https://talentsforever.com/rogue/60/2053232020101-30532300000123215--12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

