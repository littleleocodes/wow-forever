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
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 947 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 803 | - |
| True Pre-BiS | 947 | +18.0% over Easy Pre-BiS |
| True BiS | 953 | +18.7% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.2.

<details>
<summary>The Easy Pre-BiS set</summary>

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
| Wrist | [Spike Crested Bracers](https://www.wowhead.com/forever/item=280061), about 0.6% less<br>Bonesnout the Unbroken, Blackmaw Hold, about 31% a run | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about the same as the 2nd<br>Halycon, Blackrock Spire, about 24% a run | - |
| Hands | [Reiver Claws](https://www.wowhead.com/forever/item=13162), about 0.6% less<br>Overlord Wyrmthalak, Blackrock Spire, about 14% a run | [Fists of Phalanx](https://www.wowhead.com/forever/item=11745), about the same as the 2nd<br>dungeon, Phalanx, Blackrock Depths | - |
| Waist | [Highlander's Chain Girdle](https://www.wowhead.com/forever/item=20043) **PvP**, about 0.1% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Defias Enforcer's Legguards](https://www.wowhead.com/forever/item=276746), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Gryphon Rider's Leggings](https://www.wowhead.com/forever/item=9652), about 1.0% less<br>quest: Saving Sharpbeak | - |
| Feet | [Lavawalker Greaves](https://www.wowhead.com/forever/item=13527), about 1.0% less<br>dungeon, Maleki the Pallid, Stratholme | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Venomvessel Ring](https://www.wowhead.com/forever/item=280015), about 0.6% less<br>Venomridge, The Shaper's Terrace, about 33% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same<br>quest: Blackmaw Reclamation | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Lucky Shovelnose Tuft](https://www.wowhead.com/forever/item=280060), about 1.0% less<br>Bonesnout the Unbroken, Blackmaw Hold, about 33% a run | [Vigilance Charm](https://www.wowhead.com/forever/item=18370), about the same as the 2nd<br>Immol'thar, Dire Maul, about 19% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | [Warblade of Caer Darrow](https://www.wowhead.com/forever/item=13982), about 0.8% less<br>quest: The Lich, Ras Frostwhisper | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583), about 1.6% less<br>Warchief Rend Blackhand, Blackrock Spire, about 16% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.4% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Ogre Toothpick Shooter](https://www.wowhead.com/forever/item=18482), about 0.6% less<br>dungeon, Tribute, Dire Maul | - |

*Hit: melee (main hand) 8% of 8%.*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.0.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098) | General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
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

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +0.5% DPS on the same fights, measured on 2026-12-12 with the simulator of that date): Main hand: [Premier Grand Marshal's Claymore](https://www.wowhead.com/forever/item=272851) in place of [Destiny](https://www.wowhead.com/forever/item=647); Ranged/relic: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841) in place of [Bloodseeker](https://www.wowhead.com/forever/item=19107).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241) | Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098) | General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager | - |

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
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.1% less<br>crafted, Leatherworking | [Omokk's Girth Restrainer](https://www.wowhead.com/forever/item=13959), about the same as the 2nd<br>quest: Maxwell's Mission | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065), about 3.4% less<br>crafted, Leatherworking | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062), about 3.7% less<br>crafted, Leatherworking | - |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033), about 1.1% less<br>world drop: the auction house | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd<br>dungeon, Blackrock Depths | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 1.6% less<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same<br>quest: The Princess's Surprise | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.4% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.1% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | *without the auction house:* Arcanite Champion, about 3.3% less<br>crafted, Blacksmithing | [Blackblade of Shahram](https://www.wowhead.com/forever/item=12592), about the same<br>General Drakkisath, Blackrock Spire, about 1.7% a run | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Truesight Rifle](https://www.wowhead.com/forever/item=280083), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 52% a run | - |

*Hit: melee (main hand) 8% of 8%.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 62.2. Here it differs from True Pre-BiS outside the raid slots, in Waist (Might of the Timbermaw), Finger (Engraved Band): the True BiS make chose them with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044) | crafted, Leatherworking | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Greaves of Glory](https://www.wowhead.com/forever/item=280900) *(a raid reward)* | Corrupted Boots of the Harbinger from Tracker Stillwind (Hyjal Summit; seen in 4 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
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
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403), about the same<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | [Highlander's Plate Girdle](https://www.wowhead.com/forever/item=20041) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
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

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +0.4% DPS on the same fights, measured on 2026-12-14 with the simulator of that date): Main hand: [Premier Grand Marshal's Claymore](https://www.wowhead.com/forever/item=272851) in place of [Destiny](https://www.wowhead.com/forever/item=647); Ranged/relic: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841) in place of [Bloodseeker](https://www.wowhead.com/forever/item=19107).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Waist (Might of the Timbermaw), Finger (Engraved Band), Trinket (Hand of Justice): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=280903) *(a raid reward)* | Corrupted Pauldrons of the Harbinger from Kathris (Hyjal Summit; seen in 25 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Grips of Fading Life](https://www.wowhead.com/forever/item=278239) *(a raid reward)* | Ancient of Decay, Hyjal Summit, about 7.2% a kill | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044) | crafted, Leatherworking | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Greaves of Glory](https://www.wowhead.com/forever/item=280900) *(a raid reward)* | Corrupted Boots of the Harbinger from Tracker Stillwind (Hyjal Summit; seen in 4 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815) | Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) | world drop: the auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 2.4% less<br>world drop: the auction house, rarely listed | [Fury Visor](https://www.wowhead.com/forever/item=20521), about the same as the 2nd<br>quest: Voodoo Feathers | - |
| Neck | *without the raids:* [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 1.3% less<br>quest: In Dreams | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | *without the raids:* [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 0.9% less (loses the Battlegear of Glory 2-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | [Golden Mantle of the Dawn](https://www.wowhead.com/forever/item=19058), about the same as the 2nd (loses the Battlegear of Glory 2-piece bonus)<br>crafted, Leatherworking | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.2% less<br>Baron Rivendare, Stratholme, about 14% a run | [Shroud of Domination](https://www.wowhead.com/forever/item=22337), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.9% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about the same as the 2nd<br>crafted, Leatherworking | - |
| Wrist | [Vambraces of the Sadist](https://www.wowhead.com/forever/item=13400), about 1.1% less<br>Timmy the Cruel, Stratholme, about 16% a run | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 1.4% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | *without the raids:* [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.2% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about the same as the 2nd<br>crafted, Leatherworking | Essence of Earth x4 |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403), about the same<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | [Omokk's Girth Restrainer](https://www.wowhead.com/forever/item=13959), about 0.3% less<br>quest: Maxwell's Mission | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065), about 3.2% less<br>crafted, Leatherworking | [Azerothium Legplates](https://www.wowhead.com/forever/item=279265), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Feet | *without the raids:* [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033), about 0.6% less (loses the Battlegear of Glory 2-piece bonus)<br>world drop: the auction house | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd (loses the Battlegear of Glory 2-piece bonus)<br>dungeon, Blackrock Depths | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same<br>quest: The Princess's Surprise | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | *without the raids:* [Magni's Will](https://www.wowhead.com/forever/item=12548), about 1.5% less<br>quest: The Princess's Surprise | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.5% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without the auction house:* Blackblade of Shahram, about 3.5% less<br>General Drakkisath, Blackrock Spire, about 1.7% a run | [Warblade of Caer Darrow](https://www.wowhead.com/forever/item=13982), about 1.6% less<br>quest: The Lich, Ras Frostwhisper | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same<br>world drop: the auction house | [Truesight Rifle](https://www.wowhead.com/forever/item=280083), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 52% a run | - |

*Hit: melee (main hand) 7% of 8%.*
*Set bonuses on: Battlegear of Glory (2pc).*
*Currency: 75 Tarnished Undermine Reals.*
*1 of the 5 sets here is a close call: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEVktsG1UU9Z2P/XydupOXoDivfF4NKo5Thzczdn5FilMRCdhQgQQom2QST2JDYpsZRyS7JuqiqioSQCAlVGqgrQgRHzWgFCqE+CxokbpgQQSIBYpYdIMUCRYIIQXN2E6rNqtKae/CvnO/5505Hg/eT0CDGHBIwDDkoQzHAU4CLAOsANAGPyt52W5gC1GiaMCKGCIfLENsM4JB8ul07J0symQ7h0FyJh/76wjK5J8JDJKTduxSEBXy3huACrl6BjBIztnVrvnJ2OksKuTiKUCZnBjx3I+9sj+39mOQnM/HNpoxgAp5cx7iDyf+OAvH/h4+BdJcYQkiXwydsz60fu0/ewFWQTpd2IK5wlHiI4UsXJYeEKYpTEM3ddMw9Iwh9FQmIzJCGEII44qkbErvNyDFEFNRJotN8RCqKKd0l4ZZNfbN4I770yD9GeioO1XM2c7Q+JTl5IZ0Q6R7uftyoezyV/OFCZtbxRk+MF0uuTbvdyZLDh8tlWd4weWlIq/kbV6xnHG7whNTZbfi2NYk7+rqFiN6ekw/zAeeTwkj09nGXsExmkOT6ngg2UpkGv0WIqgmVHJtkEqa6sFB0JHGNYyu1VJfveClMBVvxzb2KLasQTNG+XbdoF7QsAZhlGtXLFQfWzul9vZzFBlhQVS0H18H2snS2M7asDG5nyhUejrgdaBsChebk5QE/RAiwaCh6x0Z14NGVobpgwQYu7VLr+Uv7aMm032Yt1QYwkWa1GpzCQZR0dPCZQpKMUa7WGY3MMbtYPS0D8YT3W/LQDPM3G2bucs2U7j+4b+8cEdts5/dcdsnQMet8sRQqVzhhjA6U7pImXovH81bxXE7x0sOt3I5O8dHZnwlOaWKVSmUity1LWc0zxOubXPLmXRTI1alMmGnHKuQS9WrUtWqjpfcUrGNPYGP0148xB5BXCIhlLXtdo3V/dnDN/y5gsZQS0Y92pyAhxUlPVO7H2/tgtjo2hvESTxIH8JIPIwhw9PY+qAPq3rrfFidVXGtD9YFTC6uAG1ijaj+IEkEPMoTKll/F3YKXvvvGdrA0M8oZOMy0H7Whzp9zJ+tUnkTAvUf2wHWWt9YJyIt6qMRCYeESn5ZBlq5nRRh7A0pYU/HCZlc66En7qJ6qkTINxGR8Vgi2830KQJsAI/QHv/JpdLIKuyQW9N8R8ZFlowRleIqhFDlUbKw70bOm0i+WwDq3j1xVZ93329qtIXdhw1xRLIG3okWm2r/DDH5unQFtqTcrBzwrTm7KkUwjCEiJ0D8C/F5OezFA8fHso3edyDQkW1dWvTsat/BMd82+ozrUkzhfcmvpcA9sUq27u2pHfpoz/f0+J/Pns/21wLZYe91ZRH8i8DvfUmZfN5y9Ka3GgHdkIUn4Ri8CHkowzRMK/8PAPmEseM=)
- True Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEVl1oW2UYznt+ki9vuuzsa6Wn3/z5FmWm6VLPT9K/CU2HBfXGoaDSm/a0OW2ibRLPSbG9W6vgENGJrNBeuMoc1qKT1VF1iPgHTtlgIo5NFEf1Yhe7mOiVKJVzktONrVeDzvciec/7+3zPeXJy8E4CCqjAIQlDUIAKHAA4CLAIsARAG/ys4GW7gC3EiaQAm8IwuTSsrsUwTD6cUi+EUSI/nFEwQt48p6h/7sUI+frkdvW3OIbJQVv9Je4FzijqC00okTfOeYV/HAevP0LevbJN/TWOEvl3DlAky6MokRPHASVycQ4wTF6S1StxDKFEjh6GxL3J34/A/r+GXgZhtrgAsU8Gj1rvWT/1HTkGyyC8UrwKs8V9xMcMOTgl3KWZpmYauqmbhqFnDU1PZ7NaVtMMTdOM04K0JrzTgBQjTEaRzDcmIiijmNZdGmW12BcDG+6PA/QC0BF3spS3ncGxScvJD+qGlunh7rPFisufLxTHbW6Vpnn/VKXs2rzPmSg7fKRcmeZFl5dLvFqwedVyxuwqT05W3KpjWxO8s7NLG9Yzo/oe3v9kWjOyHa3sORyleTSpjjtTLUSk8S8hhnJSJmcHqKDIHhwEHWlCwfhKPfXZU14K04k2bGX3Y/MKNGGcrwcGQUHDCkRRrF+xSDC2fkpl7gmKjLAwSsr3rwPtYBlsY624I7WdSFR4NOR1oGhqLjalKAn7IUSCYUPX27OuB40sDdG7CTB2Y5dez3+0jZpM92HeUGFoLtKUUp9LMIySntFcJqGgMtrJspuBMW4Go2d8MJ4yf14EmmXmZtvMTbaZmusf/tNjt9Q2c/KW2z4AOmZVxgfLlSo3NKMjrWtpU+/hIwWrNGbnednhVj5v5/nwtK8kp1y1qsVyibu25YwUeNK1bW45E2562KpWx+20YxXz6aAqXatqf8Ytl1rZQ/gg7cHd7D7EBRJBUVlvU1jgz+y55s8WFYZKKu7R5oQ8rCjo2fr9OLwJYqNzaxCncBe9B2OJKEYMT2OrAz6s2q3zYXXUxLU6EAiYnFgC2sh2oPydIBDwKE/KZPUt2Ch49Z/HaANDPyOR86eA9rFe1OkD/myZimsQCn5sO1lLsDEgIqMFoxEJh6RMLi4Crd5MimZsDSlRT8dJkZztpi/eRvXUiBCvIyLrsUTWm+gjBFg/7qXd/pNLprFl2CC3rvn2rIsspRKZ4jJEUOZxcmjbtZw3kXx1CKh7+8RVe959s6bQZnYHNiQQyQp4J5pvrP8zqOJl4TRcFfIzYsi3ptyyEMMoRoiYBO1vSLwmRr146MBobof3HQq151oW5j37tnfXqG/ne43Lgirx3tTnQuh/sWou8LbUdr+/5Xu6/c/H38711QO5Ie/FZR78i9Cl3pRIPm7ed937jQZdkIOHYT88DQWowBRMSf8NANI5tk4=)
- True BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEVltoHFUY3n8uu2f/pNvJSaTTUy+nq9TNphvnsptbhWyKAfXFoqCSl2SSnWRXk911ZoOJT00ULCK2ii0kiI3UYghaaShRi4iXglVaUMTSimKJeeiDYESfvBCZ2Z20tHkqpP4Ps2f+63e++Xbm4O0EFFCBQwIGIA9l2A9wAGAOYB6A1vtRwYt2AHsjRiQF2HMYJpcH1d8aMUJWDoJ6MYwS+e6cghHy5jeK+scejJAzp7aqv8QwTA7Y6k8xz3FOUZ9vQomsvA4YIb+fgGqDM681qD/HUCJ/r25Fifx7BFAil/zryROAYfKirP4awxBK5NhhiN+dWDkK+/4ceAmE6cIs1H3Uf8x61/qh5+hxWADh5cIqTBf2Eh81ZOG0cIdmmppp6KZuGoaeMTQ9lcloGU0zNE0zzgrSsvBOPVKMMBlFMtMYj6CMYkp3aZRVfZ/1rS+/76MXgQ6548Wc7fSPjFtOrl83tHQXd58ulF3+bL4wanOrOMl7J8ol1+Y9zljJ4UOl8iQvuLxU5JW8zSuWM2JXeGK87FYc2xrj7e0d2qCeHtZ3897HU5qRaWtmz+AwzaFJddyR3E5EGvsc6lBOyOR8HxUU2YODoCONKxhbrIU+ecILYSregs3sXty2CE0Y42uBQZBQvwhRFGt3LBK0re1SOfIYRUZYGCXl21eBtrE0trBmbEhuJRIVHg55FSiamotNSUrCvguRYNjQ9daM60Ej8wP0TgKMXV+l1+IfbKEm032Y12UYmos0qdT6EgyjpKc1l0koqIy2s8xGYIwbwehpH4wnzR/ngGaYudE0c4Nppub6m//4+E2VTZ266bL3gY5Y5dH+UrnCDc1oS+laytS7+FDeKo7YOV5yuJXL2Tk+OOkrySlVrEqhVOSubTlDeZ5wbZtbzpibGrQqlVE75ViFXCrISlWzWp9yS8Vm9gDeT7twF7sHcZZEUFTWWhQWrKd2X11PFxSGSjLm0eaEPKwo6Jna8zi8AWKjfXMQJ3EnvQvr4lGMGJ7Glvp8WNVH58Nqq4prqS8QMDk5D7SRNaD8tSAQ8ChPyGTpLVhPeOWfR2g9Qz8ikQungfawbtTpfX5vmYrLEAr+bDvY9mBiQERaC1ojEg4JmVyaA1q5kRTN2BxSop6OEyI530lfuIXqqRIhXkNExmOJrDXRhwiwXtxDO/03l0zrFmCd3JrmWzMusqRKZIoLEEGZx8ihLVdjXkfyxSGg7q0TV/V99+WyQrex27A+jkgWwdvRTGPty6CKV4SzsCrkpsSQb03ZBaEOoxghYgK0vyB+UIx6/tD+4WyD9xsKtWa3z8549lX3zmHfLnQbVwRV4t3JT4XQ/2KVbLDaVNv13qbP6fSvj76d7ak5sgPe0WUG/JvQ5e6kSD7ctveaE44GHZCFB2EfPAl5KMMETEj/DQAVPLd8)

</details>

> **Notes on the lists**
>
> - Easy Pre-BiS: Waist: Highlander's Plate Girdle (PvP: Arathi Basin, Honored), or Omokk's Girth Restrainer without PvP, the same within 0.2%.
> - True Pre-BiS: Destiny (the auction house) with Crusader, or Arcanite Champion, about 3.0% less.
> - True BiS: Destiny (the auction house) with Crusader, or Blackblade of Shahram, about 2.7% less. Blackblade of Shahram's haste reaches only the wielder since 2026-11-25; you keep it either way, so this gap does not move.
> - The simulator's own Arms build: 948 (+0.13% against this page's 947), level within the 0.5% the pages use.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 45% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.4% | 14 |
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
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Gordok Green Grog added: about 0 / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 1 Elixir of the Mongoose, 4 Smoked Desert Dumplings, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 R.O.I.D.S., 4 Rumsey Rum Black Label, 2 Dense Sharpening Stone (main hand).
  - Per boss pull: 1 Mighty Rage Potion.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Smoked Desert Dumplings, Dragonbreath Chili, Juju Power, Juju Might, R.O.I.D.S., Rumsey Rum Black Label.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A sharpening stone or weightstone is counted as kept through a death (the same item enchant as an oil; not checked in game).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Arms — Raid](../research/raid/builds/arms-ml-raid.md) (33/13/5, 941 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/30303213132215211-0505003-203-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

