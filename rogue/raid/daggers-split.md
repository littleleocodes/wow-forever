# Daggers (split) Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Daggers (split)

*Daggers with points split between Assassination and Combat.* (a hybrid: Assassination/Combat).

**[Daggers — Raid](../research/raid/builds/daggers-split-open-raid.md)** (29/22/0) — [open the talent tree](https://talentsforever.com/rogue/60/0053031122125103-304303000201132--12)

**Points with no effect on a boss:** **Lightning Reflexes** (4) is a tier point for **Puncturing Wounds**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Assassination — Seal Fate daggers), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Keep up all fight:** **Slice and Dice**.

**Then press the first one that is ready**, top to bottom:

1. **Garrote**: keep it on the target (timing: see below)
2. **Vanish** when Garrote is not on the target (timing: see below); no global cooldown, so press it alongside the others
3. **Shank** (timing: see below)
4. **Cold Blood** right before your finisher; no global cooldown, so press it alongside the others
5. **Eviscerate** (timing: see below)
6. **Backstab**

**Backstab** is your filler: cast it whenever nothing above is ready.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Daggers (split) plays Combat's dagger list with Assassination's finishing talents: **Backstab** builds combo points, often two at a time, **Slice and Dice** stays up, and 4 or more points go into **Eviscerate**. **Shank** goes on cooldown for energy and **Venom**, and **Cold Blood** goes before a 5-point **Eviscerate** once a fight.

**Why it works**

- **Slice and Dice** stays up all fight: 30% more attack speed (white hits are 33% of your damage in a full raid, 40% with Windfury Totem's extra swings), 45% longer with **Improved Slice and Dice**. Put it back up the moment it drops, even with 1 combo point; the list never refreshes it early.
- **Eviscerate** goes at 4 or more points, or at 3 when **Slice and Dice** has 6 seconds or less left, because a **Backstab** often brings two points. **Seal Fate** adds one to every crit, and **Puncturing Wounds** gives **Backstab** 30% more crit chance and a 45% chance to add a point anyway, so from 4 the second point would be lost at the cap of 5. **Ruthlessness** adds a point after 60% of your finishers.
- **Flawless Execution** cuts **Eviscerate** from 35 to 20 energy and **Relentless Strikes** gives each combo point a 20% chance to restore 25 energy, so a 5-point **Eviscerate** always pays for itself. In the removal runs of 2026-11-10 (before client 1.60.1.71309) **Puncturing Wounds** was this build's most valuable talent (13% of its damage), then **Relentless Strikes** (9%) and **Seal Fate** (7%).
- **Cold Blood** spends no combo points: the list presses it at 5 points with the energy for **Eviscerate**, so its sure critical strike lands on that **Eviscerate**. Its 3-minute cooldown makes that once a fight.
- **Shank** goes on its 10-second cooldown at 80 energy or less: 5 energy, 25 back, and with **Venom** 30% more poison damage and a 20% better chance to apply poisons for 6 seconds (removing **Venom** cost 6% in those runs). Poisons are 18% of your damage: **Instant Poison** on the main hand, **Deadly Poison** on the off hand, with **Vile Poisons** and **Improved Poisons**; **Dual Wield Specialization** adds 100% to your off-hand damage.
- **Backstab** is your builder and filler: 60 energy, from behind the target, with a dagger in your main hand; about 38 a fight and 18% of your damage. **Malice** and **Lethality** make its crits more frequent and bigger.

**Caveats**

- **Backstab** needs you behind the boss with a dagger in your main hand. When you have to stand in front, build with **Sinister Strike** until you are behind it again.
- **Garrote** only works from stealth: the simulator presses **Vanish** a second into the fight and opens a **Garrote** right after, once a fight. **Blood Splatter** makes that **Garrote** last 9 seconds longer; the list casts no **Rupture** while you have **Flawless Execution**.
- There is no **Expose Armor** in the list: in a full raid a warrior keeps Sunder Armor on the boss, and the two do not stack. Poisons go on a weapon together with a sharpening stone (Forever lets them stack), so use both.

**When to change it**

- In the last 6 seconds, start no **Slice and Dice**: put any combo points, even 1, into **Eviscerate**.
- If no warrior keeps Sunder Armor on the target (a small group or a dungeon), keep **Expose Armor** up at 5 points; the simulator's list has a switch for it, off in a raid.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Assassination | 29 | Malice 5, Ruthlessness 3, Improved Slice and Dice 3, Vigor 1, Blood Splatter 1, Lethality 2, Vile Poisons 2, Cold Blood 1, Improved Poisons 2, Relentless Strikes 5, Venom 1, Seal Fate 3 |
| Combat | 22 | Coup de Grace 3, Lightning Reflexes 4 (tier point: needed to reach Puncturing Wounds), Puncturing Wounds 3, Precision 3, Composure 2, Flawless Execution 1, Weapon Expertise 1, Aggression 3, Dual Wield Specialization 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-10 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 996 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 894 | - |
| True Pre-BiS | 996 | +11.4% over Easy Pre-BiS |
| True BiS | 998 | +11.7% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.8.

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
| Main hand | [Barman Shanker](https://www.wowhead.com/forever/item=12791) | Plugger Spazzring, Blackrock Depths, about 26% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about 0.4% less<br>quest: The Azure Key | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.2% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about 0.7% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.1% less (loses the Shadowcraft Armor 5-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.2% less (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Solakar Flamewreath, Blackrock Spire | - |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about 0.4% less<br>quest: Lethtendris's Web | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 1.9% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Unfinished Gordok Business | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Deadliest Catch | - |
| Waist | [Mugger's Belt](https://www.wowhead.com/forever/item=18505), about 0.4% less<br>dungeon, Captain Kromcrush, Dire Maul | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about the same as the 2nd<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 1.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Gryphon Rider's Leggings](https://www.wowhead.com/forever/item=9652), about 2.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Saving Sharpbeak | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Albino Crocscale Boots](https://www.wowhead.com/forever/item=17728), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Rotgrip, Maraudon | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.9% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.5% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Darrowspike](https://www.wowhead.com/forever/item=13984), about the same as the 2nd<br>quest: The Lich, Ras Frostwhisper | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.5% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Darrowspike](https://www.wowhead.com/forever/item=13984), about 0.8% less<br>quest: The Lich, Ras Frostwhisper | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Bloodseeker](https://www.wowhead.com/forever/item=19107), about the same as the 2nd<br>quest: Korrak the Bloodrager | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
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
| Main hand | [Barman Shanker](https://www.wowhead.com/forever/item=12791) | Plugger Spazzring, Blackrock Depths, about 26% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about 0.4% less<br>quest: The Azure Key | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.2% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about 0.7% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.1% less (loses the Shadowcraft Armor 5-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.2% less (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Solakar Flamewreath, Blackrock Spire | - |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about 0.4% less<br>quest: Lethtendris's Web | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 1.9% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Unfinished Gordok Business | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Deadliest Catch | - |
| Waist | [Mugger's Belt](https://www.wowhead.com/forever/item=18505), about 0.4% less<br>dungeon, Captain Kromcrush, Dire Maul | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about the same as the 2nd<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 1.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Triprunner Dungarees](https://www.wowhead.com/forever/item=9624), about 2.5% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Rig Wars | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Albino Crocscale Boots](https://www.wowhead.com/forever/item=17728), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Rotgrip, Maraudon | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 1.1% less<br>quest: Job Opening: Guard Captain of Revantusk Village | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.7% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.5% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Darrowspike](https://www.wowhead.com/forever/item=13984), about the same as the 2nd<br>quest: The Lich, Ras Frostwhisper | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.5% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Darrowspike](https://www.wowhead.com/forever/item=13984), about 0.8% less<br>quest: The Lich, Ras Frostwhisper | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Bloodseeker](https://www.wowhead.com/forever/item=19107), about the same as the 2nd<br>quest: The Legend of Korrak | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.7.

<details>
<summary>The True Pre-BiS set</summary>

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
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.6% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about 2.8% less (loses the Darkmantle Armor 4-piece bonus)<br>quest: The Azure Key | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.9% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 1.9% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | **Alliance:** [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | **Alliance:** [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 2.2% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | **Alliance:** [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | **Alliance:** [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.8% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 0.8% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | **Alliance:** [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.1% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 1.1% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.8% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.1% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | **Alliance:** [Electrified Dagger](https://www.wowhead.com/forever/item=19100) **PvP**, about 2.0% less<br>battleground (Stormpike Guard, Revered), sold by Gaelden Hammersmith<br>**Horde:** [Glacial Blade](https://www.wowhead.com/forever/item=19099) **PvP**, about 2.0% less<br>battleground (Frostwolf Clan, Revered), sold by Grunnda Wolfheart | [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.3% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about 0.1% less<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +0.6% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Main hand: [Premier High Warlord's Razor](https://www.wowhead.com/forever/item=272596) (Horde only; Alliance: [Premier Grand Marshal's Dirk](https://www.wowhead.com/forever/item=272843)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Satyr's Bow](https://www.wowhead.com/forever/item=18323).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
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
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.6% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about 2.8% less (loses the Darkmantle Armor 4-piece bonus)<br>quest: The Azure Key | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.6% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.4% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 1.7% less<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.7% less (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 1.1% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 1.4% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.0% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.1% less (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 1.4% less (loses the Devilsaur Armor 2-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.8% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.6% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.1% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Heartseeker](https://www.wowhead.com/forever/item=12783), about 2.0% less<br>crafted, Blacksmithing | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about 2.2% less<br>Plugger Spazzring, Blackrock Depths, about 26% a run | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.3% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about 0.1% less<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.8.

<details>
<summary>The True BiS set</summary>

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
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.1% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.5% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.3% less<br>quest: In Dreams | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 1.5% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Grimstitch Spaulders](https://www.wowhead.com/forever/item=273930), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | **Alliance:** [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 2.0% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | **Alliance:** [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 0.9% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about 0.9% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | **Alliance:** [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 0.7% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.0% less<br>crafted, Leatherworking | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about 0.7% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | **Alliance:** [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=273931), about 2.2% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.7% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | **Alliance:** [Heartseeker](https://www.wowhead.com/forever/item=12783), about 1.7% less<br>crafted, Blacksmithing<br>**Horde:** [Glacial Blade](https://www.wowhead.com/forever/item=19099) **PvP**, about 1.7% less<br>battleground (Frostwolf Clan, Revered), sold by Grunnda Wolfheart | **Alliance:** [Electrified Dagger](https://www.wowhead.com/forever/item=19100) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Revered), sold by Gaelden Hammersmith<br>**Horde:** [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.4% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 13.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Main hand: [Premier High Warlord's Razor](https://www.wowhead.com/forever/item=272596) (Horde only; Alliance: keep [Felstriker](https://www.wowhead.com/forever/item=12590)) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Off hand: [Premier Grand Marshal's Dirk](https://www.wowhead.com/forever/item=272843) (Alliance only; Horde: no rank item for this slot, so [Heartseeker](https://www.wowhead.com/forever/item=12783)) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Satyr's Bow](https://www.wowhead.com/forever/item=18323).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Finger (Painweaver Band): the True BiS make chose it with its raid items in the set.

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
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098) | General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.1% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.5% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.3% less<br>quest: In Dreams | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Grimstitch Spaulders](https://www.wowhead.com/forever/item=273930), about 1.8% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about 1.3% less<br>dungeon, Solakar Flamewreath, Blackrock Spire | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.1% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.5% less (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.9% less (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Grimstitch Gloves](https://www.wowhead.com/forever/item=273929), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.0% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about 0.7% less (loses the Devilsaur Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | - |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=273931), about 2.2% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.7% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Heartseeker](https://www.wowhead.com/forever/item=12783), about 1.7% less<br>crafted, Blacksmithing | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about the same as the 2nd<br>Plugger Spazzring, Blackrock Depths, about 26% a run | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.4% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*
*1 of the 7 sets here is a close call: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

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
| Deadly Poison IV (off hand) | a chance on hit to poison the target (Deadly Poison), 30 min | +10.8% | 8 |
| Instant Poison VI (main hand) | a chance on hit to deal Nature damage (Instant Poison), 30 min | +8.3% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.2% | 14 |
| Thistle Tea | restores energy, once a pull | +1.9% | 20 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +1.5% | 14 |
| Poached Sunscale Salmon | +40 attack power, +40 ranged attack power (Well Fed), 15 min | +1.2% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +1.2% | 34 |
| Dense Sharpening Stone (main hand) | +8 weapon damage, 30 min | +1.1% | 8 |
| Juju Power | +30 Strength, 30 min | +1.0% | 18 |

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
- **Dense Sharpening Stone (main hand)**: Blacksmithing.
  Dense Weightstone instead, if your main hand weapon is a blunt weapon (mace or staff): it does not fit this set's Felstriker. Not raced.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Major Frenzy Potion | +80 attack power, 30 sec, once a pull | +0.9% | 20 |
| Dense Sharpening Stone (off hand) | +8 weapon damage, 30 min | +0.7% | 8 |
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
- [ ] 8 × Instant Poison VI
- [ ] 14 × Elixir of the Mongoose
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

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Assassination — Seal Fate daggers](../research/raid/builds/assassination-seal-fate-raid.md) (28/21/2, 849 DPS in a full raid) — [open the talent tree](https://talentsforever.com/rogue/60/0053231022151003-305313000001221-002-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

