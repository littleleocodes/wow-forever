# Arms Warrior — Raid (group)

[Warrior](../README.md) > [Raid (group)](README.md) > Arms

**[Arms — Battle Stance](../research/raid/builds/arms-battle-raid.md)** (32/19/0) — [open the talent tree](https://talentsforever.com/warrior/60/03303213132215201-55050020002--12)

**Points with no effect on a boss:** **Booming Voice** (5; on trash: increases the area of effect of your Shouts by 50% and reduces the Rage cost of your Shouts and Howls by 25%) is a tier point for **Improved Execute**; **Deflection** (3) is a tier point for **Improved Overpower**; **Improved Tactical Mastery** (3) is needed for **Anger Management**; **Sweeping Strikes** (1; on trash: your next 5 melee attacks strike an additional nearby opponent) is needed for **Mortal Strike**; **Blood Craze** (2): no more useful legal talent was found for its points.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull, then keep up all fight:** **Battle Stance**.

**Then press the first one that is ready**, top to bottom:

1. **Overpower** when it lights up (after the target dodges)
2. **Slam**
3. **Rend**: keep it on the target
4. **Mortal Strike**
5. **Execute** when the target is below 20% health
6. **Spearing Strike**
7. **Hamstring**
8. **Bloodrage** when you have less than 45 rage; no global cooldown, so press it alongside the others

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Arms in a raid stays in **Battle Stance** and lives off **Overpower**. Keep **Rend** on the boss so **Bloodthrill** keeps lighting up **Overpower**, use **Slam** and **Mortal Strike** on cooldown, let **Execute** take the leftover rage below 20%, and fill every gap with **Hamstring**.

**Why it works**

- **Overpower** is at the top: 5 rage for a full weapon hit with 50% more crit chance (**Improved Overpower**), and it stays lit for only 5 to 6 seconds. Most of yours come from **Bloodthrill**, not from dodges: each main-hand hit on a target with your **Rend** has a 20% chance to light it up. The simulator measured 2% more damage with **Overpower** first.
- **Slam** comes next. With both ranks of **Improved Slam** it is a 1-second cast (1.5 base) on a 10-second cooldown (15 base) that no longer delays your swing, so it costs only 15 rage and a short global cooldown; the simulator measured it best right under **Overpower**.
- **Rend** goes before **Mortal Strike** because **Bloodthrill** only works while it ticks: without it, **Overpower** lights up on dodges alone. It lasts 21 seconds, about 9 casts a fight; the list skips it in the last 6 seconds of the fight (0.3% in the simulator).
- **Execute** stays below **Mortal Strike** even under 20%. It spends all your rage (600 damage plus 15 per extra rage point), so the rotation uses **Overpower**, **Slam**, **Rend** and **Mortal Strike** whenever they are ready and lets **Execute** take what is left; the simulator measured 1.3% more damage than with **Execute** at the top.
- **Spearing Strike** (15 rage, 20-second cooldown) deals 75% of your weapon damage (the client 1.60.1.71309 tooltip; 40% before), and twice that only against Giants and Dragonkin, which most bosses are not: about 2% of your damage in a full raid, so it sits under your main attacks and above the filler.
- **Hamstring**, not **Bloodrage**, is your real filler. For 10 rage it is another main-hand hit that can light up **Overpower** through **Bloodthrill** and, in a raid, trigger a shaman's Windfury Totem; the simulator measured about 1% more damage casting it freely than only above 80 rage. **Bloodrage** is a 1-minute rage cooldown for when you run short: the rotation uses it only under 45 rage, 2 or 3 times a fight, which the simulator measured 0.6% better than under 90.

**Caveats**

- This list is for a full raid. With fewer buffs you will not have the rage for free **Hamstring** casts: the simulator's rotation for a warrior alone on a training dummy never casts it and stacks **Sunder Armor** instead.
- Several targets: **Whirlwind** needs **Berserker Stance**, so this list never uses it. With a second target in reach, press **Sweeping Strikes** (30 rage, 30-second cooldown: your next 5 melee attacks also hit a second target), and above 40 rage use **Cleave** in place of **Hamstring**.
- Never use **Mocking Blow** on a boss: it forces the boss to attack you for 6 seconds (the line the simulator's list kept for it never fired and was removed on 2026-11-20).
- Stand behind the boss: from the front it can parry and block, and a swing that does not land gives you no rage.
- Don't press **Sunder Armor** in a raid: the tank keeps the stack up, and in Forever, Expose Armor removes **Sunder Armor** and stops it stacking (combat logs on client 71139), so with a rogue's Expose Armor up no stack lands at all.

**When to change it**

- If nobody in your group has **Battle Shout** up, cast it before the pull and again every 3 minutes: the list leaves it out because the simulator's raid already had one.
- If the boss has no **Sunder Armor** and no Expose Armor, put one **Sunder Armor** on it. That is the full list's only **Sunder Armor** line; it never fired because the simulator's raid already carries the tank's 5 stacks.
- Against Giants and Dragonkin, **Spearing Strike** deals an extra 75% of weapon damage (twice as much), so press it right after **Mortal Strike**. The simulator's boss is neither, so that order is untested.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arms | 32 | Deflection 3 (tier point: needed to reach Improved Overpower), Improved Rend 3, Improved Overpower 2, Improved Tactical Mastery 3 (needed for Anger Management), Anger Management 1, Deep Wounds 3, Impale 2, Spearing Strike 1, Two-Handed Weapon Specialization 3, Bloodthrill 2, Sweeping Strikes 1 (needed for Mortal Strike), Weaponmaster 5, Improved Slam 2, Mortal Strike 1 |
| Fury | 19 | Booming Voice 5 (tier point: needed to reach Improved Execute), Cruelty 5, Unbridled Wrath 5, Improved Execute 2, Blood Craze 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 949 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 800 | - |
| True Pre-BiS | 949 | +18.7% over Easy Pre-BiS |
| True BiS | 955 | +19.4% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.2.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521) | quest: Voodoo Feathers | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) *(worth 0.02% for this spec in the simulator: an optional purchase)* |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927) | Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944) | Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Lesser Strength](https://www.wowhead.com/forever/spell=13536) |
| Hands | [Death Grips](https://www.wowhead.com/forever/item=18722) | Magistrate Barthilas, Stratholme, about 15% a run | - |
| Waist | [Highlander's Plate Girdle](https://www.wowhead.com/forever/item=20041) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963) | The Beast, Blackrock Spire, about 17% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967) | Kirtonos the Herald, Scholomance, about 18% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) | quest: The Princess's Surprise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Demonshear](https://www.wowhead.com/forever/item=13348) | Grand Crusader Dathrohan, Stratholme, about 18% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.5% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Helm of the Executioner](https://www.wowhead.com/forever/item=22411), about 1.1% less<br>Baron Rivendare, Stratholme, about 18% a run | - |
| Neck | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about 0.8% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about the same as the 2nd<br>dungeon, Pyroguard Emberseer, Blackrock Spire | - |
| Shoulders | [Hermit's Pauldron](https://www.wowhead.com/forever/item=275737), about 0.4% less<br>quest: Work Well Done | [Lightforge Spaulders](https://www.wowhead.com/forever/item=16729), about 0.8% less<br>The Beast, Blackrock Spire, about 19% a run | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.3% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadewood Cloak](https://www.wowhead.com/forever/item=18328), about the same as the 2nd<br>dungeon, Alzzin the Wildshaper, Dire Maul | Essence of Fire |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Deathdealer Breastplate](https://www.wowhead.com/forever/item=11926), about 0.8% less<br>dungeon, Chest of The Seven, Blackrock Depths | - |
| Wrist | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about 0.6% less<br>Halycon, Blackrock Spire, about 24% a run | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about the same as the 2nd<br>The Beast, Blackrock Spire, about 21% a run | - |
| Hands | [Reiver Claws](https://www.wowhead.com/forever/item=13162), about 0.6% less<br>Overlord Wyrmthalak, Blackrock Spire, about 14% a run | [Fists of Phalanx](https://www.wowhead.com/forever/item=11745), about the same as the 2nd<br>dungeon, Phalanx, Blackrock Depths | - |
| Waist | [Highlander's Chain Girdle](https://www.wowhead.com/forever/item=20043) **PvP**, about 0.1% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Gryphon Rider's Leggings](https://www.wowhead.com/forever/item=9652), about 1.0% less<br>quest: Saving Sharpbeak | [Centurion Legplates](https://www.wowhead.com/forever/item=10740), about the same as the 2nd<br>quest: Rise, Obsidion! | - |
| Feet | [Lavawalker Greaves](https://www.wowhead.com/forever/item=13527), about 1.0% less<br>dungeon, Maleki the Pallid, Stratholme | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.7% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same<br>quest: Blackmaw Reclamation | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Vigilance Charm](https://www.wowhead.com/forever/item=18370), about 1.1% less<br>Immol'thar, Dire Maul, about 19% a run | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about the same as the 2nd<br>dungeon, Cannon Master Willey, Stratholme | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Thunderbrew's Boot Flask](https://www.wowhead.com/forever/item=744), about the same as the 2nd<br>quest: Sweet Amber | - |
| Main hand | [Warblade of Caer Darrow](https://www.wowhead.com/forever/item=13982), about 0.8% less<br>quest: The Lich, Ras Frostwhisper | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583), about 1.6% less<br>Warchief Rend Blackhand, Blackrock Spire, about 16% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.4% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Ogre Toothpick Shooter](https://www.wowhead.com/forever/item=18482), about 0.6% less<br>dungeon, Tribute, Dire Maul | - |

*Hit: melee (main hand) 8% of 8%.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521) | quest: Voodoo Feathers | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) *(worth 0.02% for this spec in the simulator: an optional purchase)* |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927) | Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944) | Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Lesser Strength](https://www.wowhead.com/forever/spell=13536) |
| Hands | [Death Grips](https://www.wowhead.com/forever/item=18722) | Magistrate Barthilas, Stratholme, about 15% a run | - |
| Waist | [Defiler's Plate Girdle](https://www.wowhead.com/forever/item=20204) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963) | The Beast, Blackrock Spire, about 17% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967) | Kirtonos the Herald, Scholomance, about 18% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815) | Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Demonshear](https://www.wowhead.com/forever/item=13348) | Grand Crusader Dathrohan, Stratholme, about 18% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.5% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Helm of the Executioner](https://www.wowhead.com/forever/item=22411), about 1.1% less<br>Baron Rivendare, Stratholme, about 18% a run | - |
| Neck | [Conqueror's Medallion](https://www.wowhead.com/forever/item=12059), about 0.8% less<br>quest: Operation: Death to Angerforge | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Hermit's Pauldron](https://www.wowhead.com/forever/item=275737), about 0.4% less<br>quest: Work Well Done | [Lightforge Spaulders](https://www.wowhead.com/forever/item=16729), about 0.8% less<br>The Beast, Blackrock Spire, about 19% a run | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.3% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadewood Cloak](https://www.wowhead.com/forever/item=18328), about the same as the 2nd<br>dungeon, Alzzin the Wildshaper, Dire Maul | Essence of Fire |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Deathdealer Breastplate](https://www.wowhead.com/forever/item=11926), about 0.8% less<br>dungeon, Chest of The Seven, Blackrock Depths | - |
| Wrist | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about 0.6% less<br>Halycon, Blackrock Spire, about 24% a run | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about the same as the 2nd<br>The Beast, Blackrock Spire, about 21% a run | - |
| Hands | [Reiver Claws](https://www.wowhead.com/forever/item=13162), about 0.6% less<br>Overlord Wyrmthalak, Blackrock Spire, about 14% a run | [Fists of Phalanx](https://www.wowhead.com/forever/item=11745), about the same as the 2nd<br>dungeon, Phalanx, Blackrock Depths | - |
| Waist | [Defiler's Chain Girdle](https://www.wowhead.com/forever/item=20150) **PvP**, about 0.1% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498), about 1.1% less<br>Goraluk Anvilcrack, Blackrock Spire, about 24% a run | [Beaststalker's Pants](https://www.wowhead.com/forever/item=16678), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 9.8% a run | - |
| Feet | [Lavawalker Greaves](https://www.wowhead.com/forever/item=13527), about 1.0% less<br>dungeon, Maleki the Pallid, Stratholme | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.7% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Vigilance Charm](https://www.wowhead.com/forever/item=18370), about 1.1% less<br>Immol'thar, Dire Maul, about 19% a run | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about the same as the 2nd<br>dungeon, Cannon Master Willey, Stratholme | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Guardian Talisman](https://www.wowhead.com/forever/item=1490), about the same as the 2nd<br>quest: The Temple of Atal'Hakkar | - |
| Main hand | [Warblade of Caer Darrow](https://www.wowhead.com/forever/item=13982), about 0.8% less<br>quest: The Lich, Ras Frostwhisper | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583), about 1.6% less<br>Warchief Rend Blackhand, Blackrock Spire, about 16% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.4% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Ogre Toothpick Shooter](https://www.wowhead.com/forever/item=18482), about 0.6% less<br>dungeon, Tribute, Dire Maul | - |

*Hit: melee (main hand) 8% of 8%.*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.0.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098) | General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521), about 2.6% less<br>quest: Voodoo Feathers | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about the same as the 2nd<br>world drop: the auction house, rarely listed | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.7% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Theramore Epaulets](https://www.wowhead.com/forever/item=271956) **PvP**, about the same<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Plate Spaulders](https://www.wowhead.com/forever/item=20057) **PvP**, about 0.4% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.2% less<br>Baron Rivendare, Stratholme, about 14% a run | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.8% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 1.3% less<br>crafted, Leatherworking | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 1.1% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Hands | [Gauntlets of Heroism](https://www.wowhead.com/forever/item=226861), about 0.2% less<br>Tier 0.5 chain, sold by Deliana | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about the same as the 2nd<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.1% less<br>crafted, Leatherworking | [Highlander's Plate Girdle](https://www.wowhead.com/forever/item=20041) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP**, about 1.7% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Sentinel's Plate Legguards](https://www.wowhead.com/forever/item=22672) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033), about 1.1% less<br>world drop: the auction house | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd<br>dungeon, Blackrock Depths | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 1.6% less<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same<br>quest: The Princess's Surprise | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.4% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.1% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* Arcanite Champion, about 3.3% less<br>crafted, Blacksmithing | [Blackblade of Shahram](https://www.wowhead.com/forever/item=12592), about the same<br>General Drakkisath, Blackrock Spire, about 1.7% a run | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Truesight Rifle](https://www.wowhead.com/forever/item=280083), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 52% a run | - |

*Hit: melee (main hand) 8% of 8%.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098) | General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: The Legend of Korrak | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521), about 2.6% less<br>quest: Voodoo Feathers | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about the same as the 2nd<br>world drop: the auction house, rarely listed | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.7% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Darkspear Epaulets](https://www.wowhead.com/forever/item=272106) **PvP**, about the same<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Defiler's Lamellar Spaulders](https://www.wowhead.com/forever/item=20184) **PvP**, about 0.4% less<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.2% less<br>Baron Rivendare, Stratholme, about 14% a run | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.8% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 1.3% less<br>crafted, Leatherworking | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 1.1% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Hands | [Gauntlets of Heroism](https://www.wowhead.com/forever/item=226861), about 0.2% less<br>Tier 0.5 chain, sold by Mokvar | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about the same as the 2nd<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.1% less<br>crafted, Leatherworking | [Defiler's Plate Girdle](https://www.wowhead.com/forever/item=20204) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP**, about 1.7% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Outrider's Plate Legguards](https://www.wowhead.com/forever/item=22651) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033), about 1.1% less<br>world drop: the auction house | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd<br>dungeon, Blackrock Depths | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 1.6% less<br>quest: Blackmaw Reclamation | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same<br>quest: Blackmaw Reclamation | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.4% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.1% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* Arcanite Champion, about 3.3% less<br>crafted, Blacksmithing | [Blackblade of Shahram](https://www.wowhead.com/forever/item=12592), about the same<br>General Drakkisath, Blackrock Spire, about 1.7% a run | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Truesight Rifle](https://www.wowhead.com/forever/item=280083), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 52% a run | - |

*Hit: melee (main hand) 8% of 8%.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +0.5% DPS on the same fights, measured on 2026-12-01 with the simulator of that date): Main hand: [Premier High Warlord's Greatsword](https://www.wowhead.com/forever/item=272604) (Horde only; Alliance: [Premier Grand Marshal's Claymore](https://www.wowhead.com/forever/item=272851)) in place of [Destiny](https://www.wowhead.com/forever/item=647); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Bloodseeker](https://www.wowhead.com/forever/item=19107).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241) | Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098) | General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521), about 2.6% less<br>quest: Voodoo Feathers | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about the same as the 2nd<br>world drop: the auction house, rarely listed | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.7% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Golden Mantle of the Dawn](https://www.wowhead.com/forever/item=19058), about 1.2% less<br>crafted, Leatherworking | [Wildhammer Soldier's Spaulders](https://www.wowhead.com/forever/item=284105), about the same as the 2nd<br>world drop: the auction house, rarely listed | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.2% less<br>Baron Rivendare, Stratholme, about 14% a run | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about the same as the 2nd<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.8% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 1.3% less<br>crafted, Leatherworking | - |
| Wrist | [Vambraces of the Sadist](https://www.wowhead.com/forever/item=13400), about 1.3% less<br>Timmy the Cruel, Stratholme, about 16% a run | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.5% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063), about the same as the 2nd<br>crafted, Leatherworking | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.1% less<br>crafted, Leatherworking | [Omokk's Girth Restrainer](https://www.wowhead.com/forever/item=13959), about the same as the 2nd<br>quest: Maxwell's Mission (Alliance) or Warlord's Command (Horde) | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065), about 3.4% less<br>crafted, Leatherworking | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062), about 3.7% less<br>crafted, Leatherworking | - |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033), about 1.1% less<br>world drop: the auction house | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd<br>dungeon, Blackrock Depths | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 1.6% less<br>quest: Blackmaw Reclamation | **Alliance:** [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Myrmidon's Signet](https://www.wowhead.com/forever/item=2246), about 1.9% less<br>auction house | - |
| Finger | **Alliance:** [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same<br>quest: The Princess's Surprise<br>**Horde:** [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same<br>quest: Blackmaw Reclamation | **Alliance:** [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation<br>**Horde:** [Myrmidon's Signet](https://www.wowhead.com/forever/item=2246), about 0.3% less<br>auction house | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.4% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.1% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* Arcanite Champion, about 3.3% less<br>crafted, Blacksmithing | [Blackblade of Shahram](https://www.wowhead.com/forever/item=12592), about the same<br>General Drakkisath, Blackrock Spire, about 1.7% a run | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Truesight Rifle](https://www.wowhead.com/forever/item=280083), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 52% a run | - |

*Hit: melee (main hand) 8% of 8%.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.9.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

This set differs from True Pre-BiS outside the raid slots, in Waist (Might of the Timbermaw), Finger (Engraved Band): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044) | crafted, Leatherworking | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Greaves of Glory](https://www.wowhead.com/forever/item=273947) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 2.4% less<br>world drop: the auction house, rarely listed | [Fury Visor](https://www.wowhead.com/forever/item=20521), about the same as the 2nd<br>quest: Voodoo Feathers | - |
| Neck | *without the raids:* [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 1.3% less<br>quest: In Dreams | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Theramore Epaulets](https://www.wowhead.com/forever/item=271956) **PvP**, about the same<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Plate Spaulders](https://www.wowhead.com/forever/item=20057) **PvP**, about 0.5% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.2% less<br>Baron Rivendare, Stratholme, about 14% a run | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.9% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about the same as the 2nd<br>crafted, Leatherworking | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.8% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.2% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about the same as the 2nd<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | Essence of Earth x4 |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Highlander's Plate Girdle](https://www.wowhead.com/forever/item=20041) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Sentinel's Plate Legguards](https://www.wowhead.com/forever/item=22672) **PvP**, about 1.7% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | *without the raids:* [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033), about 0.6% less<br>world drop: the auction house | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd<br>dungeon, Blackrock Depths | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same<br>quest: The Princess's Surprise | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about 1.5% less<br>quest: The Princess's Surprise | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* Blackblade of Shahram, about 3.5% less<br>General Drakkisath, Blackrock Spire, about 1.7% a run | [Warblade of Caer Darrow](https://www.wowhead.com/forever/item=13982), about 1.6% less<br>quest: The Lich, Ras Frostwhisper | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Truesight Rifle](https://www.wowhead.com/forever/item=280083), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 52% a run | - |

*Hit: melee (main hand) 8% of 8%.*
*Currency: 75 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

This set differs from True Pre-BiS outside the raid slots, in Waist (Might of the Timbermaw), Finger (Engraved Band): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044) | crafted, Leatherworking | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Greaves of Glory](https://www.wowhead.com/forever/item=273947) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: The Legend of Korrak | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 2.4% less<br>world drop: the auction house, rarely listed | [Fury Visor](https://www.wowhead.com/forever/item=20521), about the same as the 2nd<br>quest: Voodoo Feathers | - |
| Neck | *without the raids:* [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 1.3% less<br>quest: In Dreams | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Darkspear Epaulets](https://www.wowhead.com/forever/item=272106) **PvP**, about the same<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Defiler's Lamellar Spaulders](https://www.wowhead.com/forever/item=20184) **PvP**, about 0.5% less<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.2% less<br>Baron Rivendare, Stratholme, about 14% a run | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.9% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about the same as the 2nd<br>crafted, Leatherworking | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.8% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.2% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about the same as the 2nd<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | Essence of Earth x4 |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Defiler's Plate Girdle](https://www.wowhead.com/forever/item=20204) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Outrider's Plate Legguards](https://www.wowhead.com/forever/item=22651) **PvP**, about 1.7% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | *without the raids:* [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033), about 0.6% less<br>world drop: the auction house | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd<br>dungeon, Blackrock Depths | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 1.7% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* Blackblade of Shahram, about 3.5% less<br>General Drakkisath, Blackrock Spire, about 1.7% a run | [Warblade of Caer Darrow](https://www.wowhead.com/forever/item=13982), about 1.6% less<br>quest: The Lich, Ras Frostwhisper | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Truesight Rifle](https://www.wowhead.com/forever/item=280083), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 52% a run | - |

*Hit: melee (main hand) 8% of 8%.*
*Currency: 75 Tarnished Undermine Reals.*

</details>

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +0.5% DPS on the same fights, measured on 2026-12-01 with the simulator of that date): Main hand: [Premier High Warlord's Greatsword](https://www.wowhead.com/forever/item=272604) (Horde only; Alliance: [Premier Grand Marshal's Claymore](https://www.wowhead.com/forever/item=272851)) in place of [Destiny](https://www.wowhead.com/forever/item=647); Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Bloodseeker](https://www.wowhead.com/forever/item=19107).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Hands (Bloodmail Gauntlets), Waist (Bloodmail Belt), Feet (Bloodmail Boots), Finger (Magni's Will): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run; Lord Alexei Barov (2.3%) and Lady Illucia Barov (1.0%) drop it too | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614) | Lord Alexei Barov, Scholomance, about 2.9% a run; Doctor Theolen Krastinov (1.9%) drops it too | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) | Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.1%) drops it too | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) (Alliance; Horde: [Engraved Band](https://www.wowhead.com/forever/item=260219)) | quest: The Princess's Surprise | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 2.4% less<br>world drop: the auction house, rarely listed | [Fury Visor](https://www.wowhead.com/forever/item=20521), about the same as the 2nd<br>quest: Voodoo Feathers | - |
| Neck | *without the raids:* [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 1.3% less<br>quest: In Dreams | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | *without the raids:* [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 0.9% less<br>Warder Stilgiss, Blackrock Depths, about 27% a run | [Golden Mantle of the Dawn](https://www.wowhead.com/forever/item=19058), about the same as the 2nd<br>crafted, Leatherworking | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.2% less<br>Baron Rivendare, Stratholme, about 14% a run | [Shroud of Domination](https://www.wowhead.com/forever/item=22337), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.9% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about the same as the 2nd<br>crafted, Leatherworking | - |
| Wrist | [Vambraces of the Sadist](https://www.wowhead.com/forever/item=13400), about 1.1% less<br>Timmy the Cruel, Stratholme, about 16% a run | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.4% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.2% less (loses the Bloodmail Regalia 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about the same as the 2nd (loses the Bloodmail Regalia 3-piece bonus)<br>crafted, Leatherworking | Essence of Earth x4 |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403), about the same (loses the Bloodmail Regalia 3-piece bonus)<br>Pix Xizzix, for Tarnished Undermine Reals | [Omokk's Girth Restrainer](https://www.wowhead.com/forever/item=13959), about 0.3% less (loses the Bloodmail Regalia 3-piece bonus)<br>quest: Maxwell's Mission (Alliance) or Warlord's Command (Horde) | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065), about 3.2% less<br>crafted, Leatherworking | [Azerothium Legplates](https://www.wowhead.com/forever/item=279265), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033), about 0.6% less (loses the Bloodmail Regalia 3-piece bonus)<br>world drop: the auction house | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd (loses the Bloodmail Regalia 3-piece bonus)<br>dungeon, Blackrock Depths | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.1% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Myrmidon's Signet](https://www.wowhead.com/forever/item=2246), about 0.3% less<br>auction house | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 1.7% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Myrmidon's Signet](https://www.wowhead.com/forever/item=2246), about 2.0% less<br>auction house | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* Blackblade of Shahram, about 3.5% less<br>General Drakkisath, Blackrock Spire, about 1.7% a run | [Warblade of Caer Darrow](https://www.wowhead.com/forever/item=13982), about 1.6% less<br>quest: The Lich, Ras Frostwhisper | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Truesight Rifle](https://www.wowhead.com/forever/item=280083), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 52% a run | - |

*Hit: melee (main hand) 9% of 8%.*
*Set bonuses on: Bloodmail Regalia (2pc), Bloodmail Regalia (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEVktsG1UU9Z2P/XydupOXoDivfF4NKo5Thzczdn5FilMRCdhQgQQom2QST2JDYpsZRyS7JuqiqioSQCAlVGqgrQgRHzWgFCqE+CxokbpgQQSIBYpYdIMUCRYIIQXN2E6rNqtKae/CvnO/5505Hg/eT0CDGHBIwDDkoQzHAU4CLAOsANAGPyt52W5gC1GiaMCKGCIfLENsM4JB8ul07J0symQ7h0FyJh/76wjK5J8JDJKTduxSEBXy3huACrl6BjBIztnVrvnJ2OksKuTiKUCZnBjx3I+9sj+39mOQnM/HNpoxgAp5cx7iDyf+OAvH/h4+BdJcYQkiXwydsz60fu0/ewFWQTpd2IK5wlHiI4UsXJYeEKYpTEM3ddMw9Iwh9FQmIzJCGEII44qkbErvNyDFEFNRJotN8RCqKKd0l4ZZNfbN4I770yD9GeioO1XM2c7Q+JTl5IZ0Q6R7uftyoezyV/OFCZtbxRk+MF0uuTbvdyZLDh8tlWd4weWlIq/kbV6xnHG7whNTZbfi2NYk7+rqFiN6ekw/zAeeTwkj09nGXsExmkOT6ngg2UpkGv0WIqgmVHJtkEqa6sFB0JHGNYyu1VJfveClMBVvxzb2KLasQTNG+XbdoF7QsAZhlGtXLFQfWzul9vZzFBlhQVS0H18H2snS2M7asDG5nyhUejrgdaBsChebk5QE/RAiwaCh6x0Z14NGVobpgwQYu7VLr+Uv7aMm032Yt1QYwkWa1GpzCQZR0dPCZQpKMUa7WGY3MMbtYPS0D8YT3W/LQDPM3G2bucs2U7j+4b+8cEdts5/dcdsnQMet8sRQqVzhhjA6U7pImXovH81bxXE7x0sOt3I5O8dHZnwlOaWKVSmUity1LWc0zxOubXPLmXRTI1alMmGnHKuQS9WrUtWqjpfcUrGNPYGP0148xB5BXCIhlLXtdo3V/dnDN/y5gsZQS0Y92pyAhxUlPVO7H2/tgtjo2hvESTxIH8JIPIwhw9PY+qAPq3rrfFidVXGtD9YFTC6uAG1ijaj+IEkEPMoTKll/F3YKXvvvGdrA0M8oZOMy0H7Whzp9zJ+tUnkTAvUf2wHWWt9YJyIt6qMRCYeESn5ZBlq5nRRh7A0pYU/HCZlc66En7qJ6qkTINxGR8Vgi2830KQJsAI/QHv/JpdLIKuyQW9N8R8ZFlowRleIqhFDlUbKw70bOm0i+WwDq3j1xVZ93329qtIXdhw1xRLIG3okWm2r/DDH5unQFtqTcrBzwrTm7KkUwjCEiJ0D8C/F5OezFA8fHso3edyDQkW1dWvTsat/BMd82+ozrUkzhfcmvpcA9sUq27u2pHfpoz/f0+J/Pns/21wLZYe91ZRH8i8DvfUmZfN5y9Ka3GgHdkIUn4Ri8CHkowzRMK/8PAPmEseM=)
- True Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEVl1oW2UYznt+ki9vuuzsa6Wn3/z5FmWm6VLPT9K/CU2HBfXGoaDSm/a0OW2ibRLPSbG9W6vgENGJrNBeuMoc1qKT1VF1iPgHTtlgIo5NFEf1Yhe7mOiVKJVzktONrVeDzvciec/7+3zPeXJy8E4CCqjAIQlDUIAKHAA4CLAIsARAG/ys4GW7gC3EiaQAm8IwuTSsrsUwTD6cUi+EUSI/nFEwQt48p6h/7sUI+frkdvW3OIbJQVv9Je4FzijqC00okTfOeYV/HAevP0LevbJN/TWOEvl3DlAky6MokYtzgBI5cRwwTF6S1StxDKFEjh6GxL3J34/A/r+GXgZhtrgAsU8Gj1rvWT/1HTkGyyC8UrwKs8V9xMcMOTgl3KWZpmYauqmbhqFnDU1PZ7NaVtMMTdOM04K0JrzTgBQjTEaRzDcmIiijmNZdGmW12BcDG+6PA/QC0BF3spS3ncGxScvJD+qGlunh7rPFisufLxTHbW6Vpnn/VKXs2rzPmSg7fKRcmeZFl5dLvFqwedVyxuwqT05W3KpjWxO8s7NLG9Yzo/oe3v9kWjOyHa3sORyleTSpjjtTLUSk8S8hhnJSJmcHqKDIHhwEHWlCwfhKPfXZU14K04k2bGX3Y/MKNGGcrwcGQUHDCkRRrF+xSDC2fkpl7gmKjLAwSsr3rwPtYBlsY624I7WdSFR4NOR1oGhqLjalKAn7IUSCYUPX27OuB40sDdG7CTB2Y5dez3+0jZpM92HeUGFoLtKUUp9LMIySntFcJqGgMtrJspuBMW4Go2d8MJ4yf14EmmXmZtvMTbaZmusf/tNjt9Q2c/KW2z4AOmZVxgfLlSo3NKMjrWtpU+/hIwWrNGbnednhVj5v5/nwtK8kp1y1qsVyibu25YwUeNK1bW45E2562KpWx+20YxXz6aAqXatqf8Ytl1rZQ/gg7cHd7D7EBRJBUVlvU1jgz+y55s8WFYZKKu7R5oQ8rCjo2fr9OLwJYqNzaxCncBe9B2OJKEYMT2OrAz6s2q3zYXXUxLU6EAiYnFgC2sh2oPydIBDwKE/KZPUt2Ch49Z/HaANDPyOR86eA9rFe1OkD/myZimsQCn5sO1lLsDEgIqMFoxEJh6RMLi4Crd5MimZsDSlRT8dJkZztpi/eRvXUiBCvIyLrsUTWm+gjBFg/7qXd/pNLprFl2CC3rvn2rIsspRKZ4jJEUOZxcmjbtZw3kXx1CKh7+8RVe959s6bQZnYHNiQQyQp4J5pvrP8zqOJl4TRcFfIzYsi3ptyyEMMoRoiYBO1vSLwmRr146MBobof3HQq151oW5j37tnfXqG/ne43Lgirx3tTnQuh/sWou8LbUdr+/5Xu6/c/H38711QO5Ie/FZR78i9Cl3pRIPm7ed937jQZdkIOHYT88DQWowBRMSf8NANKZtk4=)
- True BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEVltoHNUb328uu2e/TTeTk/zJ5PSvnq5SN5tunMtubhWyKQbUF4uCSl6SSXaSXU1215kNJj41UbCI2Aq2kCg2UoshaKWhRC0i3sAqLShiaaViiXnogw8RffJCZGZ309LmqZD6Pcye+a6/85vfzhz8PwEFVOAQhyHIQQkOABwEWABYBKB1flTwol3A3ogSSQH2HAbJlWF1NYIhsnYI1ItBlMj35xQMkTe/VdTf92KIfHm6Xv0likFy0FZ/inqOc4r6fBNKZO01wBD57SRUGrx+WVF/jqJE/lqvR4n8cxRQIpf866mTgEHyoqz+GsUASuT4EYjdHV87Bvv/GHoJhNn8PEQ+GjxuvWv92HfsBCyB8HJ+HWbz+4iPGjJwRrhDM03NNHRTNw1DTxuankyntbSmGZqmGWcFaVV4pw4phpiMIplrjIVQRjGpuzTMKr7PBjaXPwzQi0BH3MlC1nYGxyYtJzuoG1qqh7tP50sufzaXH7e5VZjm/VOlomvzPmei6PCRYmma511eLPByzuZlyxmzyzw+WXLLjm1N8M7OLm1YT43qe3j/40nNSHe0smdwlGbRpDruTLQQkUY/hwjKcZmcH6CCIntwEHSkMQWjy9XQJ094IUzG2rCV3YvNy9CEUb5RM6gl1C1DGMXqHQvV2lZ3qRx9jCIjLIiS8t2rQDtYCttYKzYk6olEhYcDXgWKpuZiU4KSoO9CJBg0dL097XrQyOIQvZMAYzdW6dX4BzuoyXQf5g0ZhuYiTSjVvgSDKOkpzWUSCiqjnSy9FRjjZjB6ygfjSfPyAtA0M7eaZm4xzdRcf/Mfn7ilspnTt1z2PtAxqzQ+WCyVuaEZHUldS5p6Dx/JWYUxO8uLDreyWTvLh6d9JTnFslXOFwvctS1nJMfjrm1zy5lwk8NWuTxuJx0rn03WspKVrPan3GKhlT2A99Me3M3uQZwnIRSVjTaF1dYze66tZ/MKQyUR9WhzAh5WFPR09Xkc2QKx0bk9iBO4i96FkVgYQ4ansZUBH1bl0fmwOiriWhmoCZicWgTayBpQ/kYQCHiUx2Wy8hZsJrzy9yO0jqEfkciFM0D7WC/q9D6/t0zFVQjU/mw7WUttYo2IlFZrjUg4xGVyaQFo+WZSNGN7SAl7Oo6L5Hw3feE2qqdChHgdEWmPJbLRRB8iwPpxL+3231wyjSzBJrlVzbenXWQJlcgUlyCEMo+SwzuuxbyO5IvDQN3bJ67K++6rVYU2s/9hXQyRLIO3o7nG6pdBFa8KZ2FdyM6IAd+aMktCBMMYImIctD8hdkgMe/7AgdFMg/cbCLRnWubnPPu6d9eobxd6jauCKvHexKdC4D+xcqa22lbb/d62z+n2r4++nemrOjJD3tFlDvybwJXehEg+bN533QlHgy7IwIOwH56EHJRgCqakfwcAucS3cg==)

</details>

> **Notes on the lists**
>
> - True BiS: Destiny (on the auction house) with Crusader, or Blackblade of Shahram, about 3.5% less. Blackblade of Shahram's haste reaches only the wielder since 2026-11-25; you keep it either way, so this gap does not move.
> - True Pre-BiS: Destiny (on the auction house) with Crusader, or Arcanite Champion, about 3.3% less.
> - The simulator's own Arms build: 952 (+0.32% against this page's 949), level within the 0.5% the pages use.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 45% of them.
> The gains were measured on 2026-12-12 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.5% | 14 |
| Mighty Rage Potion | +60 Strength and rage, 20 sec, once a pull | +2.6% | 20 |
| Juju Power | +30 Strength, 30 min | +1.9% | 18 |
| R.O.I.D.S. | +25 Strength, 1 hour | +1.6% | 14 |
| Smoked Desert Dumplings | +20 Strength (Well Fed), 15 min | +1.2% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +1.1% | 34 |
| Dense Sharpening Stone (main hand) | +8 weapon damage, 30 min | +1.1% | 8 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Mighty Rage Potion**: Alchemy.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.
- **R.O.I.D.S.**: A Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages). It binds when picked up.
- **Smoked Desert Dumplings**: Cooked; the recipe is a quest reward in Silithus (Kitchen Assistance).
- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Dense Sharpening Stone (main hand)**: Blacksmithing.
  Dense Weightstone instead, if your main hand weapon is a blunt weapon (mace or staff): it does not fit this set's Destiny. Not raced.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.3% | 34 |

<details>
<summary>Where they come from</summary>

- **Dragonbreath Chili**: Cooking.

</details>

### Health

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Rumsey Rum Black Label | +15 Stamina, 15 min | health (not in the damage model) | 26 |

The damage model does not count health, so these read about 0. They are in this page's set for survival; they are optional.

<details>
<summary>Where they come from</summary>

- **Rumsey Rum Black Label**: Fished; the auction house.

</details>

### Shopping list for one raid night

- [ ] 14 × Elixir of the Mongoose
- [ ] 20 × Mighty Rage Potion
- [ ] 18 × Juju Power (turn-in)
- [ ] 14 × R.O.I.D.S. (turn-in)
- [ ] 26 × Smoked Desert Dumplings
- [ ] 34 × Juju Might (turn-in)
- [ ] 8 × Dense Sharpening Stone

Optional (marginal or about 0 in the model):

- [ ] 34 × Dragonbreath Chili
- [ ] 26 × Rumsey Rum Black Label

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.
The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).


</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-12: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Gordok Green Grog added: about 0 / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 1 Elixir of the Mongoose, 4 Smoked Desert Dumplings, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 R.O.I.D.S., 4 Rumsey Rum Black Label, 2 Dense Sharpening Stone (main hand).
  - Per boss pull: 1 Mighty Rage Potion.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Smoked Desert Dumplings, Dragonbreath Chili, Juju Power, Juju Might, R.O.I.D.S., Rumsey Rum Black Label.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Arms — Raid](../research/raid/builds/arms-ml-raid.md) (33/13/5, 943 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/30303213132215211-0505003-203-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

