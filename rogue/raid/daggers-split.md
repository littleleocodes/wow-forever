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

**How this pick was checked:** a full search on 2026-11-10 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 996 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 900 | - |
| True Pre-BiS | 996 | +10.6% over Easy Pre-BiS |
| True BiS | 1009 | +12.1% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.5.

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
| Main hand | [Tooth of the Matriarch](https://www.wowhead.com/forever/item=280021) | Direhorn Matriarch, The Shaper's Terrace, about 34% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020) | Thunderhoof, The Shaper's Terrace, about 32% a run | - |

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
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 1.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Defias Enforcer's Legguards](https://www.wowhead.com/forever/item=276746), about 2.0% less (loses the Shadowcraft Armor 5-piece bonus)<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Albino Crocscale Boots](https://www.wowhead.com/forever/item=17728), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Rotgrip, Maraudon | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same<br>General Drakkisath, Blackrock Spire, about 22% a run | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.8% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.5% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Darrowspike](https://www.wowhead.com/forever/item=13984), about the same as the 2nd<br>quest: The Lich, Ras Frostwhisper | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.5% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Darrowspike](https://www.wowhead.com/forever/item=13984), about 0.8% less<br>quest: The Lich, Ras Frostwhisper | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Bloodseeker](https://www.wowhead.com/forever/item=19107), about the same as the 2nd<br>quest: Korrak the Bloodrager | - |

*Hit: melee 8.8% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.7.

<details>
<summary>The True Pre-BiS set</summary>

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
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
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
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.9% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 2.2% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 1.0% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.8% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.1% less (loses the Devilsaur Armor 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd (loses the Devilsaur Armor 2-piece bonus)<br>world drop: the auction house | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.8% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.1% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Electrified Dagger](https://www.wowhead.com/forever/item=19100) **PvP**, about 2.0% less<br>battleground (Stormpike Guard, Revered), sold by Gaelden Hammersmith | [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.3% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about 0.1% less<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 12.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-12-12 with the simulator of that date): Main hand: [Premier Grand Marshal's Dirk](https://www.wowhead.com/forever/item=272843) in place of [Felstriker](https://www.wowhead.com/forever/item=12590); Off hand: [Premier Grand Marshal's Dirk](https://www.wowhead.com/forever/item=272843) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841) in place of [Satyr's Bow](https://www.wowhead.com/forever/item=18323).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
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
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.4% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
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

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 62.5. Here it differs from True Pre-BiS outside the raid slots, in Shoulders (Stormshroud Shoulders), Wrist (Forest Stalker's Bracers), Hands (Stormshroud Gloves), Legs (Stormshroud Pants): the raid items (Head, Neck, Back, Feet, Finger, Ranged/relic) break True Pre-BiS's Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc), so the set is chosen again around them.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Grimstitch Mask](https://www.wowhead.com/forever/item=280877) *(a raid reward)* | Corrupted Helm of the Sentinel from Onyxia (Onyxia's Lair; 60%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Seed of Unreason](https://www.wowhead.com/forever/item=278271) *(a raid reward)* | Ancient of Decay, Hyjal Summit, about 10% a kill | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) *(True Pre-BiS's Darkmantle Spaulders wins only with the Darkmantle Armor 4-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | - |
| Back | [Phantom Commander Cloak](https://www.wowhead.com/forever/item=278259) *(a raid reward)* | Vaelorian, Hyjal Summit, about 2.9% a kill | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** *(True Pre-BiS's Darkmantle Bracers wins only with the Darkmantle Armor 4-piece bonus; True BiS doesn't keep it)* | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) *(True Pre-BiS's Devilsaur Gauntlets wins only with the Devilsaur Armor 2-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) *(True Pre-BiS's Devilsaur Leggings wins only with the Devilsaur Armor 2-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Stillwater Striders](https://www.wowhead.com/forever/item=278930) *(a raid reward)* | Well of Sorrow, The Barrow Deeps, about 12% a kill | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Crystalstring Hornbow](https://www.wowhead.com/forever/item=278666) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 14% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.1% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.5% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.3% less<br>quest: In Dreams | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.5% less (loses the Stormshroud Armor 3-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 1.8% less (loses the Stormshroud Armor 3-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | *without the raids:* [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.1% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.5% less<br>auction house | - |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 0.9% less (loses the Stormshroud Armor 3-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.0% less<br>crafted, Leatherworking | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about 0.7% less (loses the Stormshroud Armor 3-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.0% less (loses the Stormshroud Armor 3-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | *without the raids:* [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about 2.4% less<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | *without the raids:* [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.7% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Heartseeker](https://www.wowhead.com/forever/item=12783), about 1.7% less<br>crafted, Blacksmithing | [Electrified Dagger](https://www.wowhead.com/forever/item=19100) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Revered), sold by Gaelden Hammersmith | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.4% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | *without the raids:* [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 10.6% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Stormshroud Armor (2pc), Stormshroud Armor (3pc).*
*Currency: 100 Tarnished Undermine Reals.*

</details>

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Shoulders (Stormshroud Shoulders), Hands (Stormshroud Gloves), Legs (Stormshroud Pants): the raid items (Head, Neck, Back, Wrist, Feet, Finger, Finger, Ranged/relic) break True Pre-BiS's Darkmantle Armor (2pc), Devilsaur Armor (2pc), Darkmantle Armor (4pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Grimstitch Mask](https://www.wowhead.com/forever/item=280877) *(a raid reward)* | Corrupted Helm of the Sentinel from Onyxia (Onyxia's Lair; 60%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Seed of Unreason](https://www.wowhead.com/forever/item=278271) *(a raid reward)* | Ancient of Decay, Hyjal Summit, about 10% a kill | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) *(True Pre-BiS's Darkmantle Spaulders wins only with the Darkmantle Armor 4-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | - |
| Back | [Phantom Commander Cloak](https://www.wowhead.com/forever/item=278259) *(a raid reward)* | Vaelorian, Hyjal Summit, about 2.9% a kill | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of the Abyss](https://www.wowhead.com/forever/item=278435) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 9 of 48 kills | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) *(True Pre-BiS's Devilsaur Gauntlets wins only with the Devilsaur Armor 2-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) *(True Pre-BiS's Devilsaur Leggings wins only with the Devilsaur Armor 2-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Stillwater Striders](https://www.wowhead.com/forever/item=278930) *(a raid reward)* | Well of Sorrow, The Barrow Deeps, about 12% a kill | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Finger | [Gloomrunner's Ring](https://www.wowhead.com/forever/item=278426) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 10% a kill | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Crystalstring Hornbow](https://www.wowhead.com/forever/item=278666) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 14% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.1% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.5% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.3% less<br>quest: In Dreams | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.3% less (loses the Stormshroud Armor 3-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | *without the raids:* [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.5% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 0.7% less<br>crafted, Leatherworking | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about 1.3% less<br>dungeon, Solakar Flamewreath, Blackrock Spire | - |
| Wrist | *without the raids:* [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.1% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 2.5% less<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.9% less (loses the Stormshroud Armor 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.0% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about 0.7% less (loses the Stormshroud Armor 3-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.0% less (loses the Stormshroud Armor 3-piece bonus)<br>world drop: the auction house | - |
| Feet | *without the raids:* [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about 2.4% less<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | *without the raids:* [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | *without the raids:* [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.7% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Heartseeker](https://www.wowhead.com/forever/item=12783), about 1.7% less<br>crafted, Blacksmithing | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about the same as the 2nd<br>Plugger Spazzring, Blackrock Depths, about 26% a run | Righteous Orb x2 |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.4% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | *without the raids:* [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 11.1% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Stormshroud Armor (2pc), Stormshroud Armor (3pc).*
*Currency: 100 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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)
- True Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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)
- True BiS: [full raid](https://wowsims.com/forever/rogue/dps/#eJzUOGtsHNXVe2bHu9fHxl5fv8bXSbjehMTZfOvsztohieGLXwkYp2AINNsfFRl7x96N1zPuzBgIoshAqRCU0lBEFEut0mBBmpaoWCTQSAUqaKCVqrb5gYoUqTSASCukRglNpW0iVzOedSb2ek2rRKXzY3fuPeee1z3PwWUEQiABh2bYBWkYgwmAJwAOABwCoOUOVLChG4H9LkKEkMgeAQySl5+tkj4uwyCZuRSSngiin5wcxyA5fykknW/HIHn71UrpowoMksf2g3TG3vnhiyB9twNF8tTvQxggfxifPf/sY1XSnypQJD+aCaFILj0PKJJXjti/HzwPGCBHBqTPbEJ/fAakb9WgSJ58pCrc2vxZNnaxvf/zXcnPdz0J/jcPVT4LwsX2SSA/v/cF5afKqc7DIHwn8zP4cOvrsH/bWXjzUGUXcdSBDjgu8FisLRFLxOOyHJfb4rFENBFrTcQSsVhMjsXjCfk9QTwt/KoZqzDIStBPjmbDARRRiCaQulufauEglqA/Kpu4DjnW5gIUQzssxbB4r8Z3WKqStdIsiCXNIvnndS5y3KRRts5FvsdU+dYHxnRT5Z3GqG6chiqs/IqS0Swlo7kQOsB24U56D7JcoB5r7SNfVbSMmeZDusF7lFFlWMW6XKAaq2xY5+jAuJnmd4ypmmrg9bnAMmTd44ahahbv1zOaZfKsaprcSisab3MUeTxJTfYNTNMhZGFpUVrF+C/FB8vCpRiUbW6TSYfpZJIeB/Ya4E+AHoIr4EgjIRKgwoM+Rs753b1rJtllwju0Hr5NyWZ57+hoRlM1C0ORCluQzT7mXH7cdG5TIL+soD8G9iLgJNB9sFDex5NfKlmXs0akNIQV4XLEg5Dfd+7hLxpdzVYhYxKWhxHJSdHePZpFMg2zb7bu5NQBoDHWgvW0FslBF4KlJ0UXKFcjySPOhQwNsQrEabDzw4VWCTb76DLGTkM91m7VVGN4D+/X9WxGG+bdaXVwxKQPs4fQYGN4M213I6RL1y3ep2WGVN6n6fdrzpWI1P8o+GwmCAl3x/YWR/GNMVxPo9gQri9OwnPAEfzp799Je9kt+P/0pvkYbTGvFnhduCyv+b5z273LUwfAloocG6EqG8Tt9La8sY6NoETrPHhYehDyrx6ITdCF2K8etgUsfGyE3sQ240ra5GGzxGmb6tzpVSyMUqSOBCg57J5nBAMoxls2jebR6Tq21nXNWzR9VOVbxw11ROFRviOtj2dTvFsxLQd56tx2x5mWMTbPmVxJjmYlYCIKEqO/BfYbwLeA/gLwIfYg3kBXzjd7vA0rw9dh2WlCMNAM5JMj/Rin6/Ommjq3ff4Jua3Azgq6rMAukW0ab/y9H29m7Q7cf4VXzeYUNzlH+Xb9ft4zbihWRtewbBrIrLqSc9+hi+20kTUs9E23TlDOVmANpW6MXkZoZa4Q9DCwlwB/AHQSHPPNKX3me3deXsxMANawhXQSnvz5VBIbww1YnwvUIN2WGU5bvHNAH7e4pfOtWgrXhtfgDblAGPOVJ8r7DfU+OzveYaVVg2/L2DlUNcwrrf+PmTtsZuSpJH0B2AHA54DuBVyTC6zCcKfFdYN3qVn9fm6npu5sZmzMDuy704ZqpvVsClfkAo3Y0Dmg36c6KE4q9sCvktBu1rvQSp8G9iTgBNCHHXuBx17FM+mCdD6V/LetNush+/IeQv6s0b8JdLcylr1XH7O4HJM3ROPxaGzTZj6YVrRhNWUbUEml1BQf2MOttMoN3XLcjZuqYgymebOpqnxQHx1QrGhKGR5WDTNqKJlUNI8YnUVs2W3q2lo2IeAFoOcBXwX2CmB1pCrvMk6EJ1pubMMmev0C27Ri2UnRvnI/OftRH95KtxVwt7pIDREpOe4kjQuOG6OwwSxq1ihdt4BS/Or76SdH+h2LTyXpbpbGe+nXl66rK1kTBsMl6M/5fa78PRnD2sN7VDVlumWjNlJNRBrc7TYxjsqtpsPrhE53snuwj/ZiVS5QgeV2L9KlDI6YljKA1eEqrJyGchTJzARQIVQiwZIy2SZ10N8V2DsCHhfoa4LXtY7svVOCQtyWVPYEsLeh6E11005cGWkiJU7GbJgW6ghQNxYutOajYm+yKJFwmC8Z8zwXWI6NvRrvsUPA4PoQdxuDbsXJH267VDgNz6aeeTWpc9DK3KfawXS7bvG7VCW1x7mivUn6ksCmBNwn0OeEpa30LrB3iluph3bhqkjYtRKbFuqvsFLpOb99hXYM/Y+YaS7o6acC+1jADwT6voC14er/yM2ulgFnJopT+fIYENeyNU6WCMzLEhvN2db7NLGLE5AT+lx0jxeoCRuvWU0IuqEg+SM3Lxw0I6zZvdY5O3g6vNke3SHwxs7I3Yu18O1sk0tk8WZRrsMaI9/FzDVlm2Ly8oXzMy3FIJYMKVlTlRuu9EEvaPnCYdoLblpk5KJOLbSMcVVeUWCy9JLgWN1vZHS+I5sZVLmipXhPZlD1YrQUiwc6v8Vsk3sLuDNtpXLh6iqbKOUCtQWlkNdg9TzWGZPH6PzaHpP7ioQJbWH/V6BCL871pi/S+NGC2sRMeX3RiKTzvOPGNnl1oT6Buq39bS7eBlNWFwlkas9jhT+8YJytx1C4AsunodTxcLtMY2OkgYi0/Lhnz+4v0R/fYMq3F4sTGqMthdrOxdOM/LWlOx3aRhOLaVCM9De/SPpyWhjPMGvPV95JZ3bQnZ0ubVgzXe1dNkTqieiZI0sPBl2Q/BgUywZUpYNenh6afazXO0geG8mPtMdGJHA4lhTk6HyR8TtOMQeWdy78FEC7WWe+cywh3947N2qJ3oXfuxC8C7AX8vUFukXqJnuBPKqdEd6Ds0LqEb/PeWo6/goiCugLP+MvtTd8E0MdVfa/z9fS0TC5335+vaVpyHne3yKfESSRb4m8Jfj+K4/VkX+7ps/ql685n03O711THZ3uRscu+2v3fnAWvg+3RPzk9fouz0fxGGyEDrgV+iEJaRiDB+AB8V8DAAtUYWM=)

</details>

> **Notes on the lists**
>
> - Easy Pre-BiS: Waist: Highlander's Leather Girdle (PvP: Arathi Basin, Honored), or Mugger's Belt without PvP, about 0.3% less.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The nine core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one Thistle Tea each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 50% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Deadly Poison IV (off hand) | a chance on hit to poison the target (Deadly Poison), 30 min | +10.9% | 8 |
| Instant Poison VI (main hand) | a chance on hit to deal Nature damage (Instant Poison), 30 min | +8.4% | 8 |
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
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.4% | 34 |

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

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Assassination — Seal Fate daggers](../research/raid/builds/assassination-seal-fate-raid.md) (28/21/2, 849 DPS in a full raid) — [open the talent tree](https://talentsforever.com/rogue/60/0053231022151003-305313000001221-002-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

