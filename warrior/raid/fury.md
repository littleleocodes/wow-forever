# Fury Warrior — Raid (group)

[Warrior](../README.md) > [Raid (group)](README.md) > Fury

**✅ Recommended** for raid (the best warrior spec here, or within 3% of it).

**[Fury — Dual-wield](../research/raid/builds/fury-dual-wield-open-raid.md)** (17/32/2) — [open the talent tree](https://talentsforever.com/warrior/60/32303013002-250530005122100231-2-12)

**Points with no effect on a boss:** **Booming Voice** (2; on trash: increases the area of effect of your Shouts by 20% and reduces the Rage cost of your Shouts and Howls by 10%) is a tier point for **Dual Wield Specialization**; **Deflection** (2) is a tier point for **Anger Management**; **Improved Rend** (3) is needed for **Deep Wounds**; **Improved Tactical Mastery** (3) is needed for **Anger Management**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds). A model of the beta, to check at launch.

**Other setups of this spec.** This build is the Dual-wield setup. The spec's best build for each other setup, in a full raid:

- Two-handed: [Fury — Raid](../research/raid/builds/fury-open-raid.md) (20/31/0, 970 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/32303013032-050530310122120231--12)

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Setup, before the pull:** **Berserker Stance**: the simulator starts the fight in it, and the rotation below assumes it.

**Then press the first one that is ready**, top to bottom:

1. **Bloodthirst** until the last 30 seconds of the fight
2. **Death Wish**: a big cooldown, save it for the last 45 seconds of the fight
3. **Reckless Swings**
4. **Whirlwind**
5. **Execute** when the target is below 20% health
6. **Hamstring** when **Bloodthirst** is more than 1.1 seconds from ready and **Whirlwind** is more than 2 seconds from ready
7. **Bloodrage** when you have less than 23 rage; no global cooldown, so press it alongside the others
8. **Heroic Strike** when you have 68+ rage; no global cooldown, so press it alongside the others

Between these, your white swings do the rest.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Berserker Rage**: a cooldown, use it whenever it is ready (about 3 times a fight)
- **Recklessness**: once a fight, in the last 45 seconds of the fight
- Use your trinkets and a potion together with your big cooldowns.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Fury in a raid fights in **Berserker Stance** with a weapon in each hand: **Bloodthirst** on cooldown, **Whirlwind** whenever **Bloodthirst** is not ready, **Reckless Swings** on cooldown, **Execute** below 20%, **Hamstring** in the gaps and **Heroic Strike** at 68 rage or more. **Death Wish** and **Recklessness** wait for the last 45 seconds.

**Why it works**

- **Bloodthirst** (30 rage, 6-second cooldown) comes first until the last 30 seconds; **Whirlwind** (25 rage, 8-second cooldown with **Improved Whirlwind**) whenever **Bloodthirst** is not ready, and it hits with both weapons. **Whirlwind** needs **Berserker Stance**, the stance this list never leaves. In a fight the simulator plays, that is about 25 **Bloodthirst** and 21 **Whirlwind** a fight.
- **Reckless Swings** (15-second cooldown: your next 4 melee attacks give 5 more rage) goes on cooldown, about 12 times a fight. With two weapons you swing often enough to use all four charges inside its 8 seconds.
- Below 20%, **Execute** (about 17 a fight) still comes after **Bloodthirst** and **Whirlwind**. It spends all your rage, so it takes the global cooldowns between them; **Improved Execute** makes it 5 rage cheaper.
- **Hamstring** (10 rage) is the filler when **Bloodthirst** is more than a second from ready and **Whirlwind** more than 2 seconds, about 32 a fight: a cheap extra main-hand hit that can trigger on-hit effects.
- **Heroic Strike** at 68 rage or more on a single target, about 32 a fight: it replaces a main-hand white swing, so below that line it would cost the rage **Bloodthirst** and **Whirlwind** need. Dual-wield swings give rage often enough for this lower line than a two-hander's.
- **Bloodrage** below 23 rage, and below 68 rage once that line is passed (about 3 a fight); **Berserker Rage** when **Bloodthirst** and **Whirlwind** are both a global cooldown away, about 3 a fight: with **Improved Berserker Rage** it gives 10 rage at once.
- **Death Wish** (+20% physical damage for 30 seconds) and **Recklessness** wait for the last 45 seconds, so both cover the execute phase; in a fight longer than about 3.5 minutes the list presses **Death Wish** at the pull as well.

**Caveats**

- The page's numbers assume a **Recklessness** in every fight and two potions (one at the pull, one in the last 30 seconds). **Recklessness** has a 30-minute cooldown, so you will not have it on every boss.
- With several targets, **Whirlwind** hits up to 4 of them, and above 40 rage the full list adds **Cleave**.
- The simulator ignores threat. **Heroic Strike** causes a high amount of threat, so it is the first thing to stop if you pull aggro. **Death Wish** and **Recklessness** also make you take 5% and 20% more damage.
- Stand behind the boss: from the front it can parry and block, and a swing that does not land gives you no rage.
- Don't press **Sunder Armor** in a raid: the tank keeps the stack up, and in Forever, Expose Armor removes **Sunder Armor** and stops it stacking (combat logs on client 71139), so with a rogue's Expose Armor up no stack lands at all.

**When to change it**

- Alone or in a small group (fewer buffs, less rage), put **Execute** first below 20%, stack **Sunder Armor** to 5 yourself and raise **Heroic Strike**'s line: with less rage coming in, an early one starves **Bloodthirst** and **Whirlwind**.
- If nobody in your group has **Battle Shout** up, keep it up yourself (3 minutes), and put one **Sunder Armor** on a boss that has none: the list leaves both out because the simulator's raid already had them.
- Before a boss's fear, press **Berserker Rage** (30-second cooldown, 10 seconds of fear immunity) then rather than for its rage; **Death Wish** also makes you immune. The simulator's boss never fears.
- With a two-handed weapon (Fury's two-handed setup at the top of this page, 970 against this build's 993), the simulator's two-handed rotation differs: **Heroic Strike** only at 90 rage or more and **Hamstring** in every gap; this page's list is the dual-wield one.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arms | 17 | Improved Heroic Strike 3, Deflection 2 (tier point: needed to reach Anger Management), Improved Rend 3 (needed for Deep Wounds), Improved Tactical Mastery 3 (needed for Anger Management), Anger Management 1, Deep Wounds 3, Impale 2 |
| Fury | 32 | Cruelty 5, Unbridled Wrath 5, Furious Precision 3, Dual Wield Specialization 5, Reckless Swings 1, Improved Execute 2, Improved Berserker Rage 2, Death Wish 1, Improved Whirlwind 2, Flurry 3, Bloodthirst 1, Booming Voice 2 (tier point: needed to reach Dual Wield Specialization) |
| Protection | 2 | Improved Bloodrage 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-08 (under that date's simulator and rotation), then a point moved by hand on 2026-11-23 (the build's notes say why); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 993 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 823 | - |
| True Pre-BiS | 993 | +20.6% over Easy Pre-BiS |
| True BiS | 998 | +21.2% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.3.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521) | quest: Voodoo Feathers | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927) | Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944) | Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Lesser Strength](https://www.wowhead.com/forever/spell=13536) |
| Hands | [Death Grips](https://www.wowhead.com/forever/item=18722) | Magistrate Barthilas, Stratholme, about 15% a run | - |
| Waist | [Highlander's Plate Girdle](https://www.wowhead.com/forever/item=20041) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498) | Goraluk Anvilcrack, Blackrock Spire, about 24% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967) | Kirtonos the Herald, Scholomance, about 18% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Strength](https://www.wowhead.com/forever/item=19444) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Strength](https://www.wowhead.com/forever/item=19444) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.5% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 0.8% less<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.6% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about 0.8% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Hermit's Pauldron](https://www.wowhead.com/forever/item=275737), about 0.2% less<br>quest: Work Well Done | [Wyrmhide Spaulders](https://www.wowhead.com/forever/item=12082), about the same as the 2nd<br>quest: A Taste of Flame | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.3% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | Essence of Fire |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Deathdealer Breastplate](https://www.wowhead.com/forever/item=11926), about 0.9% less<br>dungeon, Chest of The Seven, Blackrock Depths | - |
| Wrist | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about 0.7% less<br>The Beast, Blackrock Spire, about 21% a run | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about the same as the 2nd<br>Halycon, Blackrock Spire, about 24% a run | - |
| Hands | [Reiver Claws](https://www.wowhead.com/forever/item=13162), about 0.4% less<br>Overlord Wyrmthalak, Blackrock Spire, about 14% a run | [Gauntlets of Accuracy](https://www.wowhead.com/forever/item=18349), about the same as the 2nd<br>Illyanna Ravenoak, Dire Maul, about 23% a run | - |
| Waist | [Highlander's Chain Girdle](https://www.wowhead.com/forever/item=20043) **PvP**, about 0.1% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Leggings of the Ursa](https://www.wowhead.com/forever/item=21316), about 0.8% less<br>quest: Deadwood of the North | [Legplates of Valor](https://www.wowhead.com/forever/item=16732), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 9.3% a run | - |
| Feet | [Lavawalker Greaves](https://www.wowhead.com/forever/item=13527), about 1.0% less<br>dungeon, Maleki the Pallid, Stratholme | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.5% less<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about 0.4% less<br>quest: The Princess's Surprise | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.4% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | [Crystal-Infused Cleaver](https://www.wowhead.com/forever/item=279908), about 4.3% less (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: Mapping the Way Forward | [Willey's Back Scratcher](https://www.wowhead.com/forever/item=22404), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>Cannon Master Willey, Stratholme, about 18% a run | Essence of Earth x2; Thorium Brotherhood, Friendly |
| Off hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about 0.4% less (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Argent Avenger](https://www.wowhead.com/forever/item=13246), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: The Argent Hold | Essence of Earth x2; Thorium Brotherhood, Friendly |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.4% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about 1.0% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Set bonuses on: Dal'Rend's Arms (2pc).*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521) | quest: Voodoo Feathers | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927) | Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944) | Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Lesser Strength](https://www.wowhead.com/forever/spell=13536) |
| Hands | [Death Grips](https://www.wowhead.com/forever/item=18722) | Magistrate Barthilas, Stratholme, about 15% a run | - |
| Waist | [Defiler's Plate Girdle](https://www.wowhead.com/forever/item=20204) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498) | Goraluk Anvilcrack, Blackrock Spire, about 24% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967) | Kirtonos the Herald, Scholomance, about 18% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815) | Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Strength](https://www.wowhead.com/forever/item=19444) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Strength](https://www.wowhead.com/forever/item=19444) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.5% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 0.8% less<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.6% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about 0.8% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Hermit's Pauldron](https://www.wowhead.com/forever/item=275737), about 0.2% less<br>quest: Work Well Done | [Wyrmhide Spaulders](https://www.wowhead.com/forever/item=12082), about the same as the 2nd<br>quest: A Taste of Flame | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.3% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | Essence of Fire |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Deathdealer Breastplate](https://www.wowhead.com/forever/item=11926), about 0.9% less<br>dungeon, Chest of The Seven, Blackrock Depths | - |
| Wrist | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about 0.7% less<br>The Beast, Blackrock Spire, about 21% a run | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about the same as the 2nd<br>Halycon, Blackrock Spire, about 24% a run | - |
| Hands | [Reiver Claws](https://www.wowhead.com/forever/item=13162), about 0.4% less<br>Overlord Wyrmthalak, Blackrock Spire, about 14% a run | [Gauntlets of Accuracy](https://www.wowhead.com/forever/item=18349), about the same as the 2nd<br>Illyanna Ravenoak, Dire Maul, about 23% a run | - |
| Waist | [Defiler's Chain Girdle](https://www.wowhead.com/forever/item=20150) **PvP**, about 0.1% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Leggings of the Ursa](https://www.wowhead.com/forever/item=21316), about 0.8% less<br>quest: Deadwood of the North | [Legplates of Valor](https://www.wowhead.com/forever/item=16732), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 9.3% a run | - |
| Feet | [Lavawalker Greaves](https://www.wowhead.com/forever/item=13527), about 1.0% less<br>dungeon, Maleki the Pallid, Stratholme | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.5% less<br>quest: Blackmaw Reclamation | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about 0.5% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Willey's Back Scratcher](https://www.wowhead.com/forever/item=22404), about 4.5% less (loses the Dal'Rend's Arms 2-piece bonus)<br>Cannon Master Willey, Stratholme, about 18% a run | [Bonechill Hammer](https://www.wowhead.com/forever/item=14487), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>dungeon, Ras Frostwhisper, Scholomance | Essence of Earth x2; Thorium Brotherhood, Friendly |
| Off hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about 0.4% less (loses the Dal'Rend's Arms 2-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Argent Avenger](https://www.wowhead.com/forever/item=13246), about the same as the 2nd (loses the Dal'Rend's Arms 2-piece bonus)<br>quest: The Argent Hold | Essence of Earth x2; Thorium Brotherhood, Friendly |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.4% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Riphook](https://www.wowhead.com/forever/item=12653), about 1.0% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Set bonuses on: Dal'Rend's Arms (2pc).*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.1.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684) | Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521), about 1.6% less<br>quest: Voodoo Feathers | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 1.9% less<br>world drop: the auction house, rarely listed | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Theramore Epaulets](https://www.wowhead.com/forever/item=271956) **PvP**, about the same<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Spaulders of Containment](https://www.wowhead.com/forever/item=287022), about the same as the 2nd<br>world drop: the auction house | - |
| Back | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about 0.4% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 14% a run | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.6% less<br>crafted, Leatherworking | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about the same as the 2nd<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | - |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about 0.1% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 18% a run | - |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 0.2% less<br>crafted, Leatherworking | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about the same as the 2nd<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same<br>crafted, Leatherworking | [Highlander's Plate Girdle](https://www.wowhead.com/forever/item=20041) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Sentinel's Plate Legguards](https://www.wowhead.com/forever/item=22672) **PvP**, about 1.2% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP**, about 1.6% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | *without the auction house:* [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616), about 1.1% less<br>Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.1%) drops it too | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.6% less<br>quest: Blackmaw Reclamation | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728), about 0.2% less<br>world drop: the auction house | [Krol Blade](https://www.wowhead.com/forever/item=2244), about 1.2% less<br>auction house | Righteous Orb x2 |
| Off hand | [Protector's Sword](https://www.wowhead.com/forever/item=19554) **PvP**, about 0.9% less<br>battleground (Silverwing Sentinels, Revered), sold by Illiyana Moonblaze | [Cinderedge Crescent](https://www.wowhead.com/forever/item=280029), about the same as the 2nd<br>Cinder, The Shaper's Terrace, about 49% a run | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about 0.1% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee (main hand) 8.9% of 27%; melee (off hand) 18.9% of 27%.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684) | Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521), about 1.6% less<br>quest: Voodoo Feathers | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 1.9% less<br>world drop: the auction house, rarely listed | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Darkspear Epaulets](https://www.wowhead.com/forever/item=272106) **PvP**, about the same<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Spaulders of Containment](https://www.wowhead.com/forever/item=287022), about the same as the 2nd<br>world drop: the auction house | - |
| Back | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about 0.4% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 14% a run | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.6% less<br>crafted, Leatherworking | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about the same as the 2nd<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | - |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about 0.1% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 18% a run | - |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 0.2% less<br>crafted, Leatherworking | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about the same as the 2nd<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same<br>crafted, Leatherworking | [Defiler's Plate Girdle](https://www.wowhead.com/forever/item=20204) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Outrider's Plate Legguards](https://www.wowhead.com/forever/item=22651) **PvP**, about 1.2% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP**, about 1.6% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | *without the auction house:* [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.5% less<br>Tier 0.5 chain, sold by Mokvar | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616), about 1.1% less<br>Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.1%) drops it too | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.6% less<br>quest: Blackmaw Reclamation | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728), about 0.2% less<br>world drop: the auction house | [Krol Blade](https://www.wowhead.com/forever/item=2244), about 1.2% less<br>auction house | Righteous Orb x2 |
| Off hand | [Frostbite](https://www.wowhead.com/forever/item=19103) **PvP**, about 0.6% less<br>battleground (Frostwolf Clan, Revered), sold by Grunnda Wolfheart | [Legionnaire's Sword](https://www.wowhead.com/forever/item=19550) **PvP**, about 0.9% less<br>battleground (Warsong Outriders, Revered), sold by Kelm Hargunth | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about 0.1% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee (main hand) 8.9% of 27%; melee (off hand) 18.9% of 27%.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.2% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Main hand: [Premier High Warlord's Cleaver](https://www.wowhead.com/forever/item=272592) (Horde only; Alliance: [Premier Grand Marshal's Handaxe](https://www.wowhead.com/forever/item=272839)) in place of [Ironfoe](https://www.wowhead.com/forever/item=11684); Off hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Persuader](https://www.wowhead.com/forever/item=22384).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Spaulders of Containment](https://www.wowhead.com/forever/item=287022) | world drop: the auction house | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run; Lord Alexei Barov (2.3%) and Lady Illucia Barov (1.0%) drop it too | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614) | Lord Alexei Barov, Scholomance, about 2.9% a run; Doctor Theolen Krastinov (1.9%) drops it too | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) | Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.1%) drops it too | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) (Alliance; Horde: [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408)) | quest: The Princess's Surprise | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684) | Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521), about 1.6% less<br>quest: Voodoo Feathers | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 1.9% less<br>world drop: the auction house, rarely listed | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 0.5% less<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Hermit's Pauldron](https://www.wowhead.com/forever/item=275737), about the same as the 2nd<br>quest: Work Well Done | - |
| Back | [Shroud of Domination](https://www.wowhead.com/forever/item=22337), about 0.5% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Pale Moon Cloak](https://www.wowhead.com/forever/item=18734), about the same as the 2nd<br>dungeon, Maleki the Pallid, Stratholme | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.6% less<br>crafted, Leatherworking | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about the same as the 2nd<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | - |
| Wrist | [Vambraces of the Sadist](https://www.wowhead.com/forever/item=13400), about 0.3% less<br>Timmy the Cruel, Stratholme, about 16% a run | [Spike Crested Bracers](https://www.wowhead.com/forever/item=280061), about the same as the 2nd<br>Bonesnout the Unbroken, Blackmaw Hold, about 31% a run | - |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 0.2% less (loses the Bloodmail Regalia 3-piece bonus)<br>crafted, Leatherworking | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Bloodmail Regalia 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same (loses the Bloodmail Regalia 3-piece bonus)<br>crafted, Leatherworking | [Omokk's Girth Restrainer](https://www.wowhead.com/forever/item=13959), about the same as the 2nd (loses the Bloodmail Regalia 3-piece bonus)<br>quest: Maxwell's Mission (Alliance) or Warlord's Command (Horde) | - |
| Legs | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498), about 2.1% less<br>Goraluk Anvilcrack, Blackrock Spire, about 24% a run | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 2.4% less<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about 1.3% less (loses the Bloodmail Regalia 3-piece bonus)<br>Kirtonos the Herald, Scholomance, about 18% a run | [Scalegut Treaders](https://www.wowhead.com/forever/item=275618), about the same as the 2nd (loses the Bloodmail Regalia 3-piece bonus)<br>crafted, Leatherworking | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.7% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728), about 0.2% less<br>world drop: the auction house | [Krol Blade](https://www.wowhead.com/forever/item=2244), about 1.2% less<br>auction house | Righteous Orb x2 |
| Off hand | [Cinderedge Crescent](https://www.wowhead.com/forever/item=280029), about 1.1% less<br>Cinder, The Shaper's Terrace, about 49% a run | [Felstriker](https://www.wowhead.com/forever/item=12590), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | Righteous Orb x2 |
| Ranged/relic | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about 0.1% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | [Bloodseeker](https://www.wowhead.com/forever/item=19107), about the same as the 2nd<br>quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Set bonuses on: Bloodmail Regalia (2pc), Bloodmail Regalia (3pc).*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.1.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

This set differs from True Pre-BiS outside the raid slots, in Back (Cape of the Black Baron), Finger (Magni's Will), Main hand (Persuader), Ranged/relic (Bloodseeker): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) | quest: The Princess's Surprise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 2.1% less<br>world drop: the auction house, rarely listed | [Fury Visor](https://www.wowhead.com/forever/item=20521), about the same as the 2nd<br>quest: Voodoo Feathers | - |
| Neck | *without the raids:* [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | *without the raids:* [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 0.8% less<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Theramore Epaulets](https://www.wowhead.com/forever/item=271956) **PvP**, about the same as the 2nd<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about 0.1% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.6% less<br>crafted, Leatherworking | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about the same as the 2nd<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | - |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Hands | [Gauntlets of Heroism](https://www.wowhead.com/forever/item=226861), about 0.2% less<br>Tier 0.5 chain, sold by Deliana | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about the same as the 2nd<br>crafted, Leatherworking | Essence of Earth x4 |
| Waist | [Highlander's Plate Girdle](https://www.wowhead.com/forever/item=20041) **PvP**, about the same<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | [Sentinel's Plate Legguards](https://www.wowhead.com/forever/item=22672) **PvP**, about 1.4% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | *without the auction house:* [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.6% less<br>Tier 0.5 chain, sold by Deliana | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about 1.0% less<br>Kirtonos the Herald, Scholomance, about 18% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.7% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684), about 1.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728), about the same as the 2nd<br>world drop: the auction house | Righteous Orb x2 |
| Off hand | *without the raids:* [Greenhammer](https://www.wowhead.com/forever/item=279261), about 0.7% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Protector's Sword](https://www.wowhead.com/forever/item=19554) **PvP**, about 1.4% less<br>battleground (Silverwing Sentinels, Revered), sold by Illiyana Moonblaze | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same as the 2nd<br>world drop: the auction house | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Currency: 100 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

This set differs from True Pre-BiS outside the raid slots, in Main hand (Persuader), Ranged/relic (Bloodseeker): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: The Legend of Korrak | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 2.1% less<br>world drop: the auction house, rarely listed | [Fury Visor](https://www.wowhead.com/forever/item=20521), about the same as the 2nd<br>quest: Voodoo Feathers | - |
| Neck | *without the raids:* [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | *without the raids:* [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 0.8% less<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Darkspear Epaulets](https://www.wowhead.com/forever/item=272106) **PvP**, about the same as the 2nd<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about 0.1% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about the same as the 2nd<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.6% less<br>crafted, Leatherworking | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about the same as the 2nd<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | - |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Hands | [Gauntlets of Heroism](https://www.wowhead.com/forever/item=226861), about 0.2% less<br>Tier 0.5 chain, sold by Mokvar | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about the same as the 2nd<br>crafted, Leatherworking | Essence of Earth x4 |
| Waist | [Defiler's Plate Girdle](https://www.wowhead.com/forever/item=20204) **PvP**, about the same<br>battleground (The Defilers, Honored), The Defilers reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | [Outrider's Plate Legguards](https://www.wowhead.com/forever/item=22651) **PvP**, about 1.4% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | *without the auction house:* [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.6% less<br>Tier 0.5 chain, sold by Mokvar | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about 1.0% less<br>Kirtonos the Herald, Scholomance, about 18% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.8% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same<br>quest: Blackmaw Reclamation | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684), about 1.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728), about the same as the 2nd<br>world drop: the auction house | Righteous Orb x2 |
| Off hand | *without the raids:* [Greenhammer](https://www.wowhead.com/forever/item=279261), about 0.7% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Frostbite](https://www.wowhead.com/forever/item=19103) **PvP**, about 1.1% less<br>battleground (Frostwolf Clan, Revered), sold by Grunnda Wolfheart | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same as the 2nd<br>world drop: the auction house | - |

*Hit: melee (main hand) 10% of 27%; melee (off hand) 20% of 27%.*
*Currency: 250 Tarnished Undermine Reals.*

</details>

</details>

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Hands (Timbermaw Brawlers), Waist (Valiant's Waistguard), Feet (Furbolg Berserker's Boots), Main hand (Persuader), Ranged/relic (Bloodseeker): the raid items (Neck, Shoulders, Off hand) break True Pre-BiS's Bloodmail Regalia (2pc), Bloodmail Regalia (3pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) (Alliance; Horde: [Don Julio's Band](https://www.wowhead.com/forever/item=19325)) | quest: The Princess's Surprise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Scarlet Executioner's Guise](https://www.wowhead.com/forever/item=284086), about 2.1% less<br>world drop: the auction house, rarely listed | [Fury Visor](https://www.wowhead.com/forever/item=20521), about the same as the 2nd<br>quest: Voodoo Feathers | - |
| Neck | *without the raids:* [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | *without the raids:* [Pauldrons of Glory](https://www.wowhead.com/forever/item=273950), about 0.9% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about the same as the 2nd<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.6% less<br>crafted, Leatherworking | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about the same as the 2nd<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | - |
| Wrist | [Vambraces of the Sadist](https://www.wowhead.com/forever/item=13400), about 0.2% less<br>Timmy the Cruel, Stratholme, about 16% a run | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 0.5% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.2% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Death Grips](https://www.wowhead.com/forever/item=18722), about the same as the 2nd<br>Magistrate Barthilas, Stratholme, about 15% a run | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same<br>crafted, Leatherworking | [Omokk's Girth Restrainer](https://www.wowhead.com/forever/item=13959), about 0.3% less<br>quest: Maxwell's Mission (Alliance) or Warlord's Command (Horde) | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 2.6% less<br>The Beast, Blackrock Spire, about 17% a run | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd<br>world drop: the auction house | - |
| Feet | *without the auction house:* [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about 1.0% less<br>Kirtonos the Herald, Scholomance, about 18% a run | [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about the same as the 2nd<br>dungeon, Blackrock Depths | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.7% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about the same<br>Pix Xizzix, for Tarnished Undermine Reals | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684), about 1.2% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Teebu's Blazing Longsword](https://www.wowhead.com/forever/item=1728), about the same as the 2nd<br>world drop: the auction house | Righteous Orb x2 |
| Off hand | *without the raids:* [Greenhammer](https://www.wowhead.com/forever/item=279261), about 0.7% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Cinderedge Crescent](https://www.wowhead.com/forever/item=280029), about 1.5% less<br>Cinder, The Shaper's Terrace, about 49% a run | Righteous Orb x2 |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about the same as the 2nd<br>world drop: the auction house | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Currency: 100 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV11sFNUX3zMzO3v3FMpyKXR7C//cf0NwuzD1zuxOvzDplojxI0bURAgvZdudsqvQXWe2oU18gOoDASIoxshKQv0gwSoaihElSowaAyY8+ELU+GCKD7yYkPhijEnNvexSWXgwpKz3YebMnHvn/j7OnMngagIxiAOHBOyAPJRgL8B+gGmAUwB0icpqMtsL7OwqYsSA+Rgh701DfK4JdXJ2AnUyn0OTHM/Hf9+IOvljF5pkvxc/Z6JB3n4V0CCXjgOa5HxBLjHJ4d3xQxk0yJkDMvfNEXk886E8/nZ9GZrkkBd/sQVNclCdDXL0MHR0xr4tJH49AVuuDm+7OnwAtKlCBZo+G3on+0H2p8ETJ2EGtEOF6zBV2EQUZsjAeY2nnJRICTslhGM5rnBTQgjXdhxbCCdlW85FzZjTvmihLwEdyZZ2DRVLZe4Ip9uybUv09vORfHZsp5fjRZ9nczkvx4cneTnvcb9YzpYLxTEeeFl/JM8Tgefx0XF/0srtsfxsIWfVZlg3ZnQ9GxTHOtkaXJ5cRkyqPRpiEQyjnhIBI2gmDHLlPNAfgI4E42M5zx/aOZ71c0O2I9L9PHiuUAr4nnxhl8ezY5N880SpGHh80N9d9PlIsTTJCwEvjilk5ay/0yvzxHgpKPtedjfv6ekVw3Z61N7ANz9jCcft7mTP4yjNYYra2J5sIzpt/gqaMJwIk8vbqRYLszDqCDbSjhg2z1ZTF7bKFFod67GT3Yets9CCzXy+NqA2YcksRFGvXkmSNx4bZRH52NjrT1NkhJloxL5/BeibtwkvLOEsvvBpXM86lfjGgvhpN8CWJK36gUjQdGy7yw0kUnJqB/0fAcbqV9nV/Lml9I07oe9bfPS2krwOR0oESJOxKnqCJhp2WgTMQC3OaA9z70TZEbdRttOKsnxbf54G6rLUv91NFq808vOTd7Vs38d3vaxYr7ttifTi667qlBw9+iR9/w5Op+zF3/FBfID24zq2FrFCIqjH5tfHWC3et2EhnirEGMaSzdIjPyRxoma7VfNfaMxLtbLetrQb9IdoqTEvRVTuyZvJkaV0BVuO4e80jYCslUSYfPIW1NoMOXNqIX75ryfoQWiMOmuxLdlKwrRpBm52eAkINREsQB9kA2jT+5WVYarPQajWfdtZm7prLhicFjWaiIRDIkx+nAZ6ukEfr4dwI+3DNcn2elKqc9pdtuMGGE+uImGKM1BjeAO5oygndHK5j07V4xV9lnMP8LarFqIr+VTDcpwuV6pL5lvoIwTYZkVIfgLrCKnZsisiS8br6NzMSWLk6yNAj0NjCt7FBF2nSgJuKZRqo6yx7O7pclkUIxwShHy0nU41qDxuk7u7Z0HuC9CYjr0VH6ePqR4qnTNpdAakTbJKo5VINcTVSUbMW1zFSqQWY9MckbUN5LVpuGlyK1uJSzoQySzICqqsUMwqK+L6Ne0iXNdy+/SQGi2ZGa0JoxghegLEn9BxWI/K+6G9o5nl8hwKdWXaKsfkuDTw/1E1rgw417S4wQeSX2qh/2SUM7Xono51p+/5Pn3q+NS7mcHqjcwO+UdzDNRF6JeBpE4+bd30jx8fAb2QgYdhC2yDPJRgAiaMvwcAXKnqKg==)
- True Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV11sFNUX3zMzu3v3FJbpbaHTW/jn/huC24Wpd2Z3+oVJt0SMHzGiJkLwoWy7W7oK3XVmG9rEByg+GDWKwRBYjdQICamCoRIVosQgMWggwZgQMBoJ+ECiiRjfjAZzh11WFh4MKet92D0z5869v49zz2RwMQEdDOAQgw0wCgXYCvAiwDTAAQA6z88qMtsD7MQiounAtgKGyMUh49cmDJEPJ4zzIdTIt6d1DJO3z+rG7ysxTE4eWWBcjmKYbN8Dxg8yOHlaN7Y3o0Z2npUzfzsEcoEwOXqi0fgxihr5axegRnaf1VEjhw/J+MIuudO+p41f5AJXD4EMVPLzUHuH/mUu9tNeWHN5aN3loZdAmcqVoOHo4Lvp99PfDezdDzOgvJK7ClO5VcSnACk4pvCEnRAJYSWEsE3bEU5CCOFYtm0JYScs0z6laJeUz5rpC0CH04VNg/lCkdvC7jItyxQ9fXx4ND22MZvheZenM5lshg9N8uJolrv5YrqYy49xL5t2h0d5zMtm+ci4O2lmtphuOpcxKzPM6zM6n/HyYx1sCTbGF5AQVR4OsDAGUU0IjxEMxTRy7hjQ80CHvfGxTNYd3DiedjODli2Sfdx7Nlfw+JbR3KYsT49N8tUThbyX5QPu5rzLh/OFSZ7zeH7MR1ZMuxuzRR4bL3hFN5vezLu7e8SQlRyxVvDVT5nCdro62HM4QjOYoBa2xVuJSqMnoAGDsSA5s54qepAFUUWwkLbrGJ0tp46vlSk025djB7sHW2ahGaP8WmVAZcK8WYigWr6SJK8vG2Fhuay+60mKjLAQavo3rwN98xbhhSnsuRc+ictZhy++VhU/6XjYHKdlPxAJhmzL6nQ8iZQc2ED/R4Cx2qescv7j+XT37dD3zj16y5e8BkdCeEjjehk9wRBqVlJ4TEPFYLSbObejbItbKFtJn7I8099PA3VY4t/uJotXGvnp/jt6bNuRO34sX6u7ZYrk3Ovu1ynZufNx+t5tnE5Yc7/j/Xgf7cNlbCliiYRR1a8t11kl3raiGk/ldIZ6PCo9cgMSJyqWUzb/+focqoW1tiUdry9AC/U5FBG5J4+SHfNpE2vE4NeKQkDWSixIPnoHKm2GHD5QjV/98zH6MtRHnaXYGm8hQdowAzc6vASEivCq0AdYP1r0Xt/KIFUvQaDSfdtYq383VDU4KSo0EQmHWJBcmAZ6sE4vrwdwJe3FJfG2WlJ+57Q6Ldvx0IgvIkGKM1BheB257VOOqeRML52qxSt6Tfsu4G3zW4jqy+c3LNvudKS65FozfYgAW+0Tkq/AGkL+bNkVkcWNGjo3cpIY+WIH0LegPgXvYIwu80sCbiqUcqOssOzq7nRYBMMcYoR8sJ5O1ak8bpG7q7sq93GoT8dei4/SR/weKp0L0cgMSJtklUZK4XKIi+OMhG5yFUvhSowNl4isbSBvTMMNk1vYQpzXjkhmQVZQqclnVmoy1CvKKbiqZLapAX80p2aUBoxgmKgxEH9A+2tqRN4PbB1JNcr/QKAz1VraI8dX/f8f8ce5fvuKYmi8P/65EvhPRjFVie7qWHbwru/T6/8+sS81UL6R2iA/cPaAfxG42B9XySctq/7xHSSgB1LwIKyBdTAKBZiACe3vAQC6KfG/)
- True BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV19sU1UY73fvbXv6Dcrd2WB3Z2COC8GucOe5t737h8k6IsY/MaImQngZ3drRKqy1twss8YENTIwawaBEKgkzSEKmYFiIClFigBg0kugLAcVIgAceTMT4ZjSYc9dSKTwYMup5aL97v3PP+f35zndzcTEBHQzgEIENkIE8bAN4DWAK4BAAnedlFZntAXZ6EdF0YBOAAXJ5yPitCYPk2k4wLgRQI6VLOgbIvozxx0oMkjPHFhhXwxgk2/eC8bMMznynG9ubUSO7v9cxSH4/ArMLHD/VaPwSRo38vQdQJTuGUCNHjwBq5OIewCC5cQSMX+UCP73aKAONHHgX2jv0r7ORa/thzdWhdVeHXgdlMluChuODB5IfJ38c2H8QpkF5M3sDJrOriMcBEnBC4TE7JmLCiglhm7YjnJgQwrFs2xLCjlmmfVbRrihfNtMdQIeT+U2DuXyR28LuMi3LFD19fDiTHN2YTvFcgSdTqXSKD43zYibNC7lispjNjXI3nSwMZ3jETaf5yFhh3ExtMQvJbMqszDBnZ3S+6OZGO9gSbIwuIAGqPOljQfSjGhMuIxiIaOT8CaAXgA67Y6OpdGFw41iykBq0bBHv4+5L2bzLt2Sym9I8OTrOV2/N59w0HyhszhX4cC4/zrMuz416yIrJwsZ0kUfG8m6xkE5u5t3dPWLIio9YK/jqF0xhO10d7GUcoSmMUQvboq1EpeFT0ID+iJ+cW08V3c/8qCJYSNt1DM+UUyfXyhSa7cuxgz2ELTPQjGF+szKgMmHeDIRQLV9JkrPLhlhQLqvveZ4iIyyAmv7D20Dfv0N4YQp77oWP43LW4YmvVcWPOy42R2nZD0SCAduyOh1XIiWHNtAHCDBW+5RVzn82n753N/S9c4/e8iSvwRETLtKoXkZPMICaFRcu01AxGO1mzt0o2+IOylbcoyzP9KUpoA6L/dfdZPFKI784eE+PTRy758dytbpbpojPve5enZLdu5+lH93F6Zg19zs+io/QPlzGliKWSBBV/eZynVXiiRXVeDKrM9SjYelRwSdxomI5ZfNfqc+hWlhrW9xx+3w0X59DEZJ78jDZNZ82sUb0f6soBGStRPzk0w+g0mbI0UPV+K2/nqFvQH3UWYqt0Rbipw3TcKvDS0CoCLcKfYD1o0Uf9qz0U/UK+Crdt421encDVYPjokITkXCI+MnFKaCH6/TyegxX0l5cEm2rJeV1TqvTsh0Xjegi4qc4DRWGs8htj3JEJed66WQtXtFr2vcBb5vXQlRPPq9h2XanI9UlN5vpEwTYao+QfAXWEPJmy66ILGrU0LmVk8TI6V1A90F9Ct7BCF3mlQTcVijlRllh2dXd6bAQBjlECPlkPZ2sU3ncIXdXd1Xuk1Cfjr0Wn6ZPeT1UOhegoWmQNskqDZWC5RAXRxkJ3OYqloKVGBuuEFnbQN6Zglsmt7CFOK8dkcyArKBSk8es1GSo15WzcENJTag+bzQnppUGDGGQqBEQf0L7TjUk7/u2jSQa5b/P15loLe2V45v+B0e8cb7fvq4YGu+PfqX4/pdRTFSi+zqWHb7v+/R6v899mBgo30hskF84e8G78F3uj6rk85ZV//oQEtADCXgc1sA6yEAetsJW7Z8BAPgg8TQ=)

</details>

> **Notes on the lists**
>
> - With a two-handed weapon: Fury — two-hander (20/31/0) in its own two-hander lists, 970 (-2.3% against dual-wield's 993).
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
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.8% | 14 |
| Mighty Rage Potion | +60 Strength and rage, 20 sec, once a pull | +3.1% | 20 |
| Juju Power | +30 Strength, 30 min | +2.2% | 18 |
| R.O.I.D.S. | +25 Strength, 1 hour | +1.8% | 14 |
| Smoked Desert Dumplings | +20 Strength (Well Fed), 15 min | +1.4% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +1.3% | 34 |
| Dense Weightstone (main hand) | +8 weapon damage, 30 min | +1.0% | 8 |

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
- **Dense Weightstone (main hand)**: Blacksmithing.
  Dense Sharpening Stone instead, if your main hand weapon is a blade (sword, axe, dagger or polearm): it does not fit this set's Ironfoe. Not raced.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Dense Weightstone (off hand) | +8 weapon damage, 30 min | +0.4% | 8 |

<details>
<summary>Where they come from</summary>

- **Dense Weightstone (off hand)**: Blacksmithing.
  Dense Sharpening Stone instead, if your off hand weapon is a blade (sword, axe, dagger or polearm): it does not fit this set's Persuader. Not raced.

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
| Flask of the Titans | +1,200 health, 2 hours | health (not in the damage model) | 2 |
| Rumsey Rum Black Label | +15 Stamina, 15 min | health (not in the damage model) | 26 |

The damage model does not count health, so these read about 0. They are in this page's set for survival; they are optional.

<details>
<summary>Where they come from</summary>

- **Flask of the Titans**: Alchemy. The recipe drops from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix sells it.
- **Rumsey Rum Black Label**: Fished; the auction house.

</details>

### Shopping list for one raid night

- [ ] 14 × Elixir of the Mongoose
- [ ] 20 × Mighty Rage Potion
- [ ] 18 × Juju Power (turn-in)
- [ ] 14 × R.O.I.D.S. (turn-in)
- [ ] 26 × Smoked Desert Dumplings
- [ ] 34 × Juju Might (turn-in)
- [ ] 16 × Dense Weightstone

Optional (marginal or about 0 in the model):

- [ ] 34 × Dragonbreath Chili
- [ ] 2 × Flask of the Titans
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
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of the Titans, 1 Elixir of the Mongoose, 4 Smoked Desert Dumplings, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 R.O.I.D.S., 4 Rumsey Rum Black Label, 2 Dense Weightstone (main hand), 2 Dense Weightstone (off hand).
  - Per boss pull: 1 Mighty Rage Potion.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Smoked Desert Dumplings, Dragonbreath Chili, Juju Power, Juju Might, R.O.I.D.S., Rumsey Rum Black Label.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Fury (optimized, dual-wield)](../research/raid/builds/opt-fury-dw-raid-raid-dps.md) (17/34/0, 969 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013002-050530305022120231--12)
- [Fury (optimized, two-handed)](../research/raid/builds/opt-arms-2h-raid-raid-dps.md) (20/31/0, 961 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013032-250500303022120231--12)
- [Fury — Two-Handed](../research/raid/builds/arms-2h-raid.md) (19/31/1, 948 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013031-552500300020120231-001-12)
- [Fury — Dual Wield](../research/raid/builds/fury-dw-raid.md) (13/36/2, 929 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/22303012-550530305021100231-002-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

