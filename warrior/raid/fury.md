# Fury Warrior — Raid (group)

[Warrior](../README.md) > [Raid (group)](README.md) > Fury

**✅ Recommended** for raid (the best warrior spec here, or within 3% of it).

**[Fury — Dual-wield](../research/raid/builds/fury-dual-wield-open-raid.md)** (17/32/2) — [open the talent tree](https://talentsforever.com/warrior/60/32303013002-250530005122100231-2-12)

**Points with no effect on a boss:** **Booming Voice** (2; on trash: increases the area of effect of your Shouts by 50% and reduces the Rage cost by of your Shouts and Howls by 25%) is a tier point for **Dual Wield Specialization**; **Deflection** (2) is a tier point for **Anger Management**; **Improved Rend** (3) is needed for **Deep Wounds**; **Improved Tactical Mastery** (3) is needed for **Anger Management**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds). A model of the beta, to check at launch.

**Other setups of this spec.** This build is the Dual-wield setup. The spec's best build for each other setup, in a full raid:

- Two-handed: [Fury — Raid](../research/raid/builds/fury-open-raid.md) (20/31/0, 970 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/32303013032-050530310122120231--12)

## How to play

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

## Why this rotation

Fury in a raid fights in **Berserker Stance** with a two-handed weapon: **Bloodthirst** and **Whirlwind** on cooldown, **Execute** in the gaps below 20%, **Hamstring** in every other gap and **Heroic Strike** only at 90 rage or more. **Death Wish** waits for the last 45 seconds and **Recklessness** for the target's last 20%.

**Why it works**

- **Bloodthirst** (30 rage, 6-second cooldown) and **Whirlwind** (25 rage, 8-second cooldown with **Improved Whirlwind**) are your main attacks: press **Bloodthirst** the moment it is ready, and **Whirlwind** whenever **Bloodthirst** is more than 1.5 seconds away. **Whirlwind** needs **Berserker Stance**, the stance this list never leaves.
- Below 20%, **Execute** still comes after **Bloodthirst** and **Whirlwind**. It spends all your rage (600 damage plus 15 per extra rage point; 10 rage to cast with **Improved Execute**), so it takes the global cooldowns between them. A full raid gives you the rage for this order; the simulator's rotation for a warrior alone on a training dummy, short of rage, puts **Execute** first.
- **Death Wish** (+20% physical damage for 30 seconds, 3-minute cooldown) waits until 45 seconds are left and **Recklessness** (+100% crit chance for 15 seconds) until the target is below 20%, so both cover the execute phase; **Reckless Swings** (your next 4 melee attacks give 5 more rage) joins them in the last 34 seconds. Crits give double rage in Forever, so the **Recklessness** window also feeds bigger **Execute** hits. The simulator measured 0.7% more damage with **Death Wish** at 45 seconds than at 30, and in fights longer than about 3.5 minutes it presses it at the pull as well.
- **Hamstring** (10 rage) is your filler: cast it whenever nothing else is ready, about 32 times a fight. It is a cheap extra main-hand hit that can trigger on-hit effects such as a shaman's Windfury Totem; the simulator measured 6.8% more damage casting it freely than only above 80 rage with **Bloodthirst** and **Whirlwind** more than 1.5 seconds away.
- **Heroic Strike** is a rage dump, not a filler: queue it only at 90 rage or more, and not below 20%, where **Execute** wants every point. It replaces a white swing, and white swings are your steady rage (each gives rage in proportion to your weapon's speed, double on a crit), so an early one starves **Bloodthirst** and **Whirlwind**. The simulator measured 5.3% more damage after dropping its default line at 40 rage, and 0.2% more after adding this one at 90.
- **Bloodrage** (1-minute cooldown) goes whenever you are under 90 rage, about twice a fight.

**Caveats**

- The page's numbers assume a **Recklessness** in every fight and two Mighty Rage Potions (one at the pull, one when its cooldown is back). **Recklessness** has a 30-minute cooldown, so you will not have it on every boss: the simulator measured 13% more damage with it than without.
- With several targets, **Whirlwind** hits up to 4 of them, and above 40 rage the full list adds **Cleave**.
- The simulator ignores threat. **Heroic Strike** causes a high amount of threat, so it is the first thing to stop if you pull aggro. **Death Wish** and **Recklessness** also make you take 5% and 20% more damage.
- Stand behind the boss: from the front it can parry and block, and a swing that does not land gives you no rage.
- Don't press **Sunder Armor** in a raid: the tank keeps the stack up, and in Forever, Expose Armor removes **Sunder Armor** and stops it stacking (combat logs on client 71139), so with a rogue's Expose Armor up no stack lands at all.

**When to change it**

- Alone or in a small group (fewer buffs, less rage), put **Execute** first below 20%, stack **Sunder Armor** to 5 yourself and use **Hamstring** only above 80 rage. That is the simulator's two-handed rotation for a warrior alone on a training dummy, where stacking **Sunder Armor** to 5 was worth 5.8%.
- If nobody in your group has **Battle Shout** up, keep it up yourself (3 minutes), and put one **Sunder Armor** on a boss that has none: the list leaves both out because the simulator's raid already had them.
- Before a boss's fear, press **Berserker Rage** (30-second cooldown, 10 seconds of fear immunity); **Death Wish** and **Recklessness** also make you immune. The simulator's boss never fears, so the list leaves it out.
- With a weapon in each hand (the page's dual-wield option), the simulator's dual-wield raid rotation differs: **Reckless Swings** on cooldown, **Heroic Strike** from 67.5 rage on a single target, **Hamstring** only when **Bloodthirst** is more than a second away and **Whirlwind** more than 2 seconds, **Recklessness** with **Death Wish** in the last 45 seconds, and no **Bloodthirst** in the last 30 seconds. **Whirlwind** hits with both weapons there.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arms | 17 | Improved Heroic Strike 3, Deflection 2 (tier point: needed to reach Anger Management), Improved Rend 3 (needed for Deep Wounds), Improved Tactical Mastery 3 (needed for Anger Management), Anger Management 1, Deep Wounds 3, Impale 2 |
| Fury | 32 | Cruelty 5, Unbridled Wrath 5, Furious Precision 3, Dual Wield Specialization 5, Reckless Swings 1, Improved Execute 2, Improved Berserker Rage 2, Death Wish 1, Improved Whirlwind 2, Flurry 3, Bloodthirst 1, Booming Voice 2 (tier point: needed to reach Dual Wield Specialization) |
| Protection | 2 | Improved Bloodrage 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-08, then a point moved by hand on 2026-11-23 (the build's notes say why), under the simulator and rotation of that date; none yet in the current setup (since 2026-12-08): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 993 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 823; True Pre-BiS 993 (+20.6% over Easy Pre-BiS); True BiS 998 (+21.2% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.3.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521) | quest: Voodoo Feathers | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927) | Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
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
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Strength](https://www.wowhead.com/forever/item=19444) (needs Essence of Earth x2; Thorium Brotherhood, Friendly) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Strength](https://www.wowhead.com/forever/item=19444) (needs Essence of Earth x2; Thorium Brotherhood, Friendly) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Set bonuses on: Dal'Rend's Arms (2pc).*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Fury Visor](https://www.wowhead.com/forever/item=20521) | quest: Voodoo Feathers | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927) | Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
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
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Strength](https://www.wowhead.com/forever/item=19444) (needs Essence of Earth x2; Thorium Brotherhood, Friendly) |
| Off hand | [Dal'Rend's Tribal Guardian](https://www.wowhead.com/forever/item=12939) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Weapon - Strength](https://www.wowhead.com/forever/item=19444) (needs Essence of Earth x2; Thorium Brotherhood, Friendly) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Set bonuses on: Dal'Rend's Arms (2pc).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.1.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.7% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684) | Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee (main hand) 8.9% of 27%; melee (off hand) 18.9% of 27%.*
*Currency: 250 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.7% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684) | Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee (main hand) 8.9% of 27%; melee (off hand) 18.9% of 27%.*
*Currency: 250 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.2% DPS on the same fights): Main hand: [Premier High Warlord's Cleaver](https://www.wowhead.com/forever/item=272592) (Horde only; Alliance: [Premier Grand Marshal's Handaxe](https://www.wowhead.com/forever/item=272839)) in place of [Ironfoe](https://www.wowhead.com/forever/item=11684); Off hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde only; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Persuader](https://www.wowhead.com/forever/item=22384).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Spaulders of Containment](https://www.wowhead.com/forever/item=287022) | world drop: the auction house, about 40 gold | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614) | Lord Alexei Barov, Scholomance, about 2.9% a run | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) | Lord Alexei Barov, Scholomance, about 2.6% a run | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) (Alliance; Horde: [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408)) | quest: The Princess's Surprise | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684) | Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Set bonuses on: Bloodmail Regalia (2pc), Bloodmail Regalia (3pc).*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.1.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

This set also differs from True Pre-BiS outside the raid slots, in Back (Cape of the Black Baron), Finger (Magni's Will), Main hand (Persuader), Ranged/relic (Bloodseeker): the True BiS make chose them with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09; otherwise [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955), about 0.6% less)* | a raid of 2026-12-09, Blacksmithing | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.6% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) | quest: The Princess's Surprise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259) *(a raid reward, from 2026-12-09; otherwise [Greenhammer](https://www.wowhead.com/forever/item=279261), about 0.4% less)* | a raid of 2026-12-09, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Currency: 100 Tarnished Undermine Reals.*

**Horde**

This set also differs from True Pre-BiS outside the raid slots, in Main hand (Persuader), Ranged/relic (Bloodseeker): the True BiS make chose them with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09; otherwise [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955), about 0.6% less)* | a raid of 2026-12-09, Blacksmithing | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.6% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259) *(a raid reward, from 2026-12-09; otherwise [Greenhammer](https://www.wowhead.com/forever/item=279261), about 0.4% less)* | a raid of 2026-12-09, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: The Legend of Korrak | - |

*Hit: melee (main hand) 10% of 27%; melee (off hand) 20% of 27%.*
*Currency: 250 Tarnished Undermine Reals.*

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True BiS without PvP rewards** (the set most players can wear now):

This set also differs from True Pre-BiS outside the raid slots, in Hands (Timbermaw Brawlers), Waist (Valiant's Waistguard), Feet (Furbolg Berserker's Boots), Main hand (Persuader), Ranged/relic (Bloodseeker): the raid items (Neck, Shoulders, Off hand) break True Pre-BiS's Bloodmail Regalia (2pc), Bloodmail Regalia (3pc), so the set is chosen again around them.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.7% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09; otherwise [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955), about 0.6% less)* | a raid of 2026-12-09, Blacksmithing | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.6% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) (Alliance; Horde: [Don Julio's Band](https://www.wowhead.com/forever/item=19325)) | quest: The Princess's Surprise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259) *(a raid reward, from 2026-12-09; otherwise [Greenhammer](https://www.wowhead.com/forever/item=279261), about 0.4% less)* | a raid of 2026-12-09, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or quest: The Legend of Korrak (Horde) | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Currency: 100 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV11sFNUX3zMzO3v3FMpyKXR7C//cf0NwuzD1zuxOvzDplojxI0bURAgvZdudsqvQXWe2oU18gOoDASIoxshKQv0gwSoaihElSowaAyY8+ELU+GCKD7yYkPhijEnNvexSWXgwpKz3YebMnHvn/j7OnMngagIxiAOHBOyAPJRgL8B+gGmAUwB0icpqMtsL7OwqYsSA+Rgh701DfK4JdXJ2AnUyn0OTHM/Hf9+IOvljF5pkvxc/Z6JB3n4V0CCXjgOa5HxBLjHJ4d3xQxk0yJkDMvfNEXk886E8/nZ9GZrkkBd/sQVNclCdDXL0MHR0xr4tJH49AVuuDm+7OnwAtKlCBZo+G3on+0H2p8ETJ2EGtEOF6zBV2EQUZsjAeY2nnJRICTslhGM5rnBTQgjXdhxbCCdlW85FzZjTvmihLwEdyZZ2DRVLZe4Ip9uybUv09vORfHZsp5fjRZ9nczkvx4cneTnvcb9YzpYLxTEeeFl/JM8Tgefx0XF/0srtsfxsIWfVZlg3ZnQ9GxTHOtkaXJ5cRkyqPRpiEQyjnhIBI2gmDHLlPNAfgI4E42M5zx/aOZ71c0O2I9L9PHiuUAr4nnxhl8ezY5N880SpGHh80N9d9PlIsTTJCwEvjilk5ay/0yvzxHgpKPtedjfv6ekVw3Z61N7ANz9jCcft7mTP4yjNYYra2J5sIzpt/gqaMJwIk8vbqRYLszDqCDbSjhg2z1ZTF7bKFFod67GT3Yets9CCzXy+NqA2YcksRFGvXkmSNx4bZRH52NjrT1NkhJloxL5/BeibtwkvLOEsvvBpXM86lfjGgvhpN8CWJK36gUjQdGy7yw0kUnJqB/0fAcbqV9nV/Lml9I07oe9bfPS2krwOR0oESJOxKnqCJhp2WgTMQC3OaA9z70TZEbdRttOKsnxbf54G6rLUv91NFq808vOTd7Vs38d3vaxYr7ttifTi667qlBw9+iR9/w5Op+zF3/FBfID24zq2FrFCIqjH5tfHWC3et2EhnirEGMaSzdIjPyRxoma7VfNfaMxLtbLetrQb9IdoqTEvRVTuyZvJkaV0BVuO4e80jYCslUSYfPIW1NoMOXNqIX75ryfoQWiMOmuxLdlKwrRpBm52eAkINREsQB9kA2jT+5WVYarPQajWfdtZm7prLhicFjWaiIRDIkx+nAZ6ukEfr4dwI+3DNcn2elKqc9pdtuMGGE+uImGKM1BjeAO5oygndHK5j07V4xV9lnMP8LarFqIr+VTDcpwuV6pL5lvoIwTYZkVIfgLrCKnZsisiS8br6NzMSWLk6yNAj0NjCt7FBF2nSgJuKZRqo6yx7O7pclkUIxwShHy0nU41qDxuk7u7Z0HuC9CYjr0VH6ePqR4qnTNpdAakTbJKo5VINcTVSUbMW1zFSqQWY9MckbUN5LVpuGlyK1uJSzoQySzICqqsUMwqK+L6Ne0iXNdy+/SQGi2ZGa0JoxghegLEn9BxWI/K+6G9o5nl8hwKdWXaKsfkuDTw/1E1rgw417S4wQeSX2qh/2SUM7Xono51p+/5Pn3q+NS7mcHqjcwO+UdzDNRF6JeBpE4+bd30jx8fAb2QgYdhC2yDPJRgAiaMvwcAXKnqKg==); True Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV11sFNUX3zMzu3v3FJbpbaHTW/jn/huC24Wpd2Z3+oVJt0SMHzGiJkLwoWy7W7oK3XVmG9rEByg+GDWKwRBYjdQICamCoRIVosQgMWggwZgQMBoJ+ECiiRjfjAZzh11WFh4MKet92D0z5869v49zz2RwMQEdDOAQgw0wCgXYCvAiwDTAAQA6z88qMtsD7MQiounAtgKGyMUh49cmDJEPJ4zzIdTIt6d1DJO3z+rG7ysxTE4eWWBcjmKYbN8Dxg8yOHlaN7Y3o0Z2npUzfzsEcoEwOXqi0fgxihr5axegRnaf1VEjhw/J+MIuudO+p41f5AJXD4EMVPLzUHuH/mUu9tNeWHN5aN3loZdAmcqVoOHo4Lvp99PfDezdDzOgvJK7ClO5VcSnACk4pvCEnRAJYSWEsE3bEU5CCOFYtm0JYScs0z6laJeUz5rpC0CH04VNg/lCkdvC7jItyxQ9fXx4ND22MZvheZenM5lshg9N8uJolrv5YrqYy49xL5t2h0d5zMtm+ci4O2lmtphuOpcxKzPM6zM6n/HyYx1sCTbGF5AQVR4OsDAGUU0IjxEMxTRy7hjQ80CHvfGxTNYd3DiedjODli2Sfdx7Nlfw+JbR3KYsT49N8tUThbyX5QPu5rzLh/OFSZ7zeH7MR1ZMuxuzRR4bL3hFN5vezLu7e8SQlRyxVvDVT5nCdro62HM4QjOYoBa2xVuJSqMnoAGDsSA5s54qepAFUUWwkLbrGJ0tp46vlSk025djB7sHW2ahGaP8WmVAZcK8WYigWr6SJK8vG2Fhuay+60mKjLAQavo3rwN98xbhhSnsuRc+ictZhy++VhU/6XjYHKdlPxAJhmzL6nQ8iZQc2ED/R4Cx2qescv7j+XT37dD3zj16y5e8BkdCeEjjehk9wRBqVlJ4TEPFYLSbObejbItbKFtJn7I8099PA3VY4t/uJotXGvnp/jt6bNuRO34sX6u7ZYrk3Ovu1ynZufNx+t5tnE5Yc7/j/Xgf7cNlbCliiYRR1a8t11kl3raiGk/ldIZ6PCo9cgMSJyqWUzb/+focqoW1tiUdry9AC/U5FBG5J4+SHfNpE2vE4NeKQkDWSixIPnoHKm2GHD5QjV/98zH6MtRHnaXYGm8hQdowAzc6vASEivCq0AdYP1r0Xt/KIFUvQaDSfdtYq383VDU4KSo0EQmHWJBcmAZ6sE4vrwdwJe3FJfG2WlJ+57Q6Ldvx0IgvIkGKM1BheB257VOOqeRML52qxSt6Tfsu4G3zW4jqy+c3LNvudKS65FozfYgAW+0Tkq/AGkL+bNkVkcWNGjo3cpIY+WIH0LegPgXvYIwu80sCbiqUcqOssOzq7nRYBMMcYoR8sJ5O1ak8bpG7q7sq93GoT8dei4/SR/weKp0L0cgMSJtklUZK4XKIi+OMhG5yFUvhSowNl4isbSBvTMMNk1vYQpzXjkhmQVZQqclnVmoy1CvKKbiqZLapAX80p2aUBoxgmKgxEH9A+2tqRN4PbB1JNcr/QKAz1VraI8dX/f8f8ce5fvuKYmi8P/65EvhPRjFVie7qWHbwru/T6/8+sS81UL6R2iA/cPaAfxG42B9XySctq/7xHSSgB1LwIKyBdTAKBZiACe3vAQC6KfG/); True BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV19sU1UY73fvbXv6Dcrd2WB3Z2COC8GucOe5t737h8k6IsY/MaImQngZ3drRKqy1twss8YENTIwawaBEKgkzSEKmYFiIClFigBg0kugLAcVIgAceTMT4ZjSYc9dSKTwYMup5aL97v3PP+f35zndzcTEBHQzgEIENkIE8bAN4DWAK4BAAnedlFZntAXZ6EdF0YBOAAXJ5yPitCYPk2k4wLgRQI6VLOgbIvozxx0oMkjPHFhhXwxgk2/eC8bMMznynG9ubUSO7v9cxSH4/ArMLHD/VaPwSRo38vQdQJTuGUCNHjwBq5OIewCC5cQSMX+UCP73aKAONHHgX2jv0r7ORa/thzdWhdVeHXgdlMluChuODB5IfJ38c2H8QpkF5M3sDJrOriMcBEnBC4TE7JmLCiglhm7YjnJgQwrFs2xLCjlmmfVbRrihfNtMdQIeT+U2DuXyR28LuMi3LFD19fDiTHN2YTvFcgSdTqXSKD43zYibNC7lispjNjXI3nSwMZ3jETaf5yFhh3ExtMQvJbMqszDBnZ3S+6OZGO9gSbIwuIAGqPOljQfSjGhMuIxiIaOT8CaAXgA67Y6OpdGFw41iykBq0bBHv4+5L2bzLt2Sym9I8OTrOV2/N59w0HyhszhX4cC4/zrMuz416yIrJwsZ0kUfG8m6xkE5u5t3dPWLIio9YK/jqF0xhO10d7GUcoSmMUQvboq1EpeFT0ID+iJ+cW08V3c/8qCJYSNt1DM+UUyfXyhSa7cuxgz2ELTPQjGF+szKgMmHeDIRQLV9JkrPLhlhQLqvveZ4iIyyAmv7D20Dfv0N4YQp77oWP43LW4YmvVcWPOy42R2nZD0SCAduyOh1XIiWHNtAHCDBW+5RVzn82n753N/S9c4/e8iSvwRETLtKoXkZPMICaFRcu01AxGO1mzt0o2+IOylbcoyzP9KUpoA6L/dfdZPFKI784eE+PTRy758dytbpbpojPve5enZLdu5+lH93F6Zg19zs+io/QPlzGliKWSBBV/eZynVXiiRXVeDKrM9SjYelRwSdxomI5ZfNfqc+hWlhrW9xx+3w0X59DEZJ78jDZNZ82sUb0f6soBGStRPzk0w+g0mbI0UPV+K2/nqFvQH3UWYqt0Rbipw3TcKvDS0CoCLcKfYD1o0Uf9qz0U/UK+Crdt421encDVYPjokITkXCI+MnFKaCH6/TyegxX0l5cEm2rJeV1TqvTsh0Xjegi4qc4DRWGs8htj3JEJed66WQtXtFr2vcBb5vXQlRPPq9h2XanI9UlN5vpEwTYao+QfAXWEPJmy66ILGrU0LmVk8TI6V1A90F9Ct7BCF3mlQTcVijlRllh2dXd6bAQBjlECPlkPZ2sU3ncIXdXd1Xuk1Cfjr0Wn6ZPeT1UOhegoWmQNskqDZWC5RAXRxkJ3OYqloKVGBuuEFnbQN6Zglsmt7CFOK8dkcyArKBSk8es1GSo15WzcENJTag+bzQnppUGDGGQqBEQf0L7TjUk7/u2jSQa5b/P15loLe2V45v+B0e8cb7fvq4YGu+PfqX4/pdRTFSi+zqWHb7v+/R6v899mBgo30hskF84e8G78F3uj6rk85ZV//oQEtADCXgc1sA6yEAetsJW7Z8BAPgg8TQ=).

**Consumables:** Flask: Flask of the Titans (made by alchemists (recipe from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix); about 20 gold); Food: Smoked Desert Dumplings (cooked; the recipe is a quest reward in Silithus (Kitchen Assistance); about 22 silver); Potion: Mighty Rage Potion (made by alchemists; about 84 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), R.O.I.D.S. (a Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages)), Rumsey Rum Black Label (fished; the auction house; about 3 silver); Dragonbreath Chili; Main hand: Dense Weightstone (made by blacksmiths; about 6 silver); Off hand: Dense Weightstone (made by blacksmiths; about 6 silver). (Prices: on one realm's Alliance auction house, November 2026.) Bear Bruscitti or Smoked Desert Dumplings (the same food); Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food. Not in Forever today: Elemental Sharpening Stone (+0.5% / +0.5%).

**Notes on the lists:**

- With a two-handed weapon: Fury — two-hander (20/31/0) in its own two-hander lists, 970 (-2.3% against dual-wield's 993).

## Other builds of this spec

- [Fury (optimized, dual-wield)](../research/raid/builds/opt-fury-dw-raid-raid-dps.md) (17/34/0, 969 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013002-050530305022120231--12)
- [Fury (optimized, two-handed)](../research/raid/builds/opt-arms-2h-raid-raid-dps.md) (20/31/0, 961 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013032-250500303022120231--12)
- [Fury — Two-Handed](../research/raid/builds/arms-2h-raid.md) (19/31/1, 948 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013031-552500300020120231-001-12)
- [Fury — Dual Wield](../research/raid/builds/fury-dw-raid.md) (13/36/2, 929 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/22303012-550530305021100231-002-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-09 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; raid numbers: the official wowsims/forever simulator at 9d41fb0 (client 1.60.1.71309)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The lists are made again after the raids open on 2026-12-09.*

