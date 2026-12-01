# Fury Warrior — Raid (group)

[Warrior](../README.md) > [Raid (group)](README.md) > Fury

**✅ Recommended** for raid (the best warrior spec here, or within 3% of it).

**[Fury — Dual-wield](../research/raid/builds/fury-dual-wield-open-raid.md)** (17/32/2) — [open the talent tree](https://talentsforever.com/warrior/60/32303013002-250530005122100231-2-12)

**Points with no effect on a boss:** **Booming Voice** (2; on trash: increases the area of effect of your Shouts by 50% and reduces their Rage cost by 25%) is a tier point for **Dual Wield Specialization**; **Deflection** (2) is a tier point for **Anger Management**; **Improved Rend** (3) is needed for **Deep Wounds**; **Improved Tactical Mastery** (3) is needed for **Anger Management**.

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
- **Hamstring** (10 rage) is your filler: cast it whenever nothing else is ready, about 56 times a fight. It is a cheap extra main-hand hit that can trigger on-hit effects such as a shaman's Windfury Totem; the simulator measured 6.8% more damage casting it freely than only above 80 rage with **Bloodthirst** and **Whirlwind** more than 1.5 seconds away.
- **Heroic Strike** is a rage dump, not a filler: queue it only at 90 rage or more, and not below 20%, where **Execute** wants every point. It replaces a white swing, and white swings are your steady rage (each gives rage in proportion to your weapon's speed, double on a crit), so an early one starves **Bloodthirst** and **Whirlwind**. The simulator measured 5.3% more damage after dropping its default line at 40 rage, and 0.2% more after adding this one at 90.
- **Bloodrage** (1-minute cooldown) goes whenever you are under 90 rage, about twice a fight.

**Caveats**

- The page's numbers assume a **Recklessness** in every fight and two Mighty Rage Potions (one at the pull, one when its cooldown is back). **Recklessness** has a 30-minute cooldown, so you will not have it on every boss: the simulator measured 13% more damage with it than without.
- With several targets, **Whirlwind** hits up to 4 of them, and above 40 rage the full list adds **Cleave**.
- The simulator ignores threat. **Heroic Strike** causes a high amount of threat, so it is the first thing to stop if you pull aggro. **Death Wish** and **Recklessness** also make you take 5% and 20% more damage.
- Stand behind the boss: from the front it can parry and block, and a swing that does not land gives you no rage.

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

**How this pick was checked:** a full search on 2026-11-08, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 996 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 827; True Pre-BiS 996 (+20.4% over Easy Pre-BiS); True BiS 1002 (+21.2% over Easy Pre-BiS).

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
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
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
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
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
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.7% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684) | Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: melee (main hand) 8.9% of 27%; melee (off hand) 18.9% of 27%.*
*Currency: 250 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +2.2% DPS on the same fights): Main hand: [Premier High Warlord's Cleaver](https://www.wowhead.com/forever/item=272592) (Horde; Alliance: [Premier Grand Marshal's Handaxe](https://www.wowhead.com/forever/item=272839)) in place of [Ironfoe](https://www.wowhead.com/forever/item=11684); Off hand: [Premier High Warlord's Blade](https://www.wowhead.com/forever/item=272452) (Horde; Alliance: [Premier Grand Marshal's Longsword](https://www.wowhead.com/forever/item=272693)) in place of [Persuader](https://www.wowhead.com/forever/item=22384).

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
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation, Blackmaw Hold | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Ironfoe](https://www.wowhead.com/forever/item=11684) | Emperor Dagran Thaurissan, Blackrock Depths, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Set bonuses on: Bloodmail Regalia (2pc), Bloodmail Regalia (3pc).*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.1.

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
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Battleboots of Heroism](https://www.wowhead.com/forever/item=226857), about 0.6% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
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
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation, Blackmaw Hold | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548) (Alliance; Horde: [Don Julio's Band](https://www.wowhead.com/forever/item=19325)) | quest: The Princess's Surprise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [Ironwood Blade](https://www.wowhead.com/forever/item=279259) *(a raid reward, from 2026-12-09; otherwise [Greenhammer](https://www.wowhead.com/forever/item=279261), about 0.4% less)* | a raid of 2026-12-09, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or quest: The Legend of Korrak (Horde) | - |

*Hit: melee (main hand) 8% of 27%; melee (off hand) 18% of 27%.*
*Currency: 100 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV19oHNUX3jMzO3v2bJtOb9JfNzftjzGUuJm6653ZnfyrmE1R8Q9i1YeWvjSb7MZdqdmwGzEFH5ooWNpgoxGxa6BRW4jRKqlia5A+qEgr9MGXguJDSX3wRQj4IiJE7nQ3azd5kJKs9+HOmXvO5X7f+c49w9AuBAPCYEIE+iELI3Ac4ATALMAcANvieRXp7QJe2oGaAbxAAfxwFsJLIVLxszFScSVNOs5kw7/vIxX/OEo6nsiEL+mk4ftvAml4bQZIx8Wc3KLj6RfCk0nScOGk9H07JeeFT+T82/I20nEyE36liXQ85T01nD4Nre3Gd7nIL2fhwK2BQ7cGToIykStB6MsjH6Q+Tv3Ud/Y8zIMymVuGidx+9DBDEhYVM+7ERVzYcSGcqOMKNy6EcG3HsYVw4nbUuapoS8q5RvYqsMHUyNEj+ZFR0xFOR9S2o6KrxxzMpoafy6TNfMFMpdOZtDlwzBzNZsxCfjQ1mssPm8VMqjCYNSPFTMYcerFwLJp+KVpI5dLRSkT0dkTs+WJ+uJ3vpu3WNtSZ8riPB8hPalwUOZIe0fDGIrAkf5DizKYWqxlV1vA1hMgf8eP1w0wx/NxPKoFNrNWghotl15WDnitQiQvygIwz3n6WEUeuk2b88Aawd9fwE1HhbDy/BO3l7R5Hrcox4RapyWJl2kRIumPbMbcokeJcP/s/Aue1u+yy/9JW9s566Ls3Hr1N7fzeWhxxUSRmGWX0SDppdkIUuUZKmLNO7q5H2RFrKNsJj7K8FD/PAnN5/N+eJmtECvnV+bvaNv75XW/L1+bdjorExufdq1Ocnn6afbSO0nF74098iB5gPdTG9xCVMECqsbLX4BV7/L6qPZEzOBlWg9So4JM4SbHdsvgv1+dS7aiVLeEWe3xspD6XIijPNBtwaitr5NvJ/72iIMhaifjxi/eg0mZwYa5qv/7XU+wU1Cc7e6jZ2ol+FpqH1UYqAZEiilXofbyXbHa/J6WfqUvgq7TTFt7srepVgROiQpMITYj48cdZYBfq9I14hPaxbtpttdSS8jqnHbMdt0hh63/oZzQPFYa3kTse5YiK17vZRC1e0R11NgFvi9dCVC99XsNynJgrs4srTewxBP6wR0h+02oIedGyKxK3wjV0Vn2SGH4zBWwG6lPwLkVYm1cScEehlBtlhWVHZ8zlQQqYEEH89DCbqFN5rEl3R2c13VegPh37ID3JnvB6qFROZ8F5kDLJKg2WAmWTdlkc9TtUpVKgYlNoCWVtA741C6si7+Q7aEsrEV4EWUGlRo9ZqTGs/qpchWUlPa76vNGUnFdCFKQAqhEQf0Lra2pQrvuODyW3y6fPF0s2l87Ica33niFv3Oh1biphzey1Liu+/2SMJivWpo62C5t2Trc3P3Mu2VdeSPbLH4Yz4L34bvZaKl7euf8f/xUCuiAJj8IBOARZGIExGFP+HgBNuLhE); True Pre-BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV11oHFUU3jMzu3P2pN1OblI7uWllDKVupu56Z3anbVox26LiD2LVh5b60G66W7Mi3bAbMQUfklRQVKQSCc0qNmIKMdpIa9G2SB9qkSotRIRiRTEkPggKRnwTpXKnu1m7yYOUZL0Pydl7zp3zfec79wxDaxEMMMGCKOyDbuiBfoCXAUYBxgHYCt+rSO8W4O+vRs0A3g8Uwuku87cmCuHHfea3IdLwm8sG6fjOlGH+sY10vHh6lTkbIR0Pj4D5gzQuXjbMw82k4dCUjPx9EuQDdDx7odH8MUIa/j0MpOHRKYM0PDkp7WvDMtPYU+av8gFzkyANFX/pams3vshFfzoGO2e7ds92vQLKYK4EDWf3vpf+MP3d9mPHYQKU13JzMJjbgT4FSME5xUq4CZEQTkIIN+Z6wksIITzHdR0h3IQTcy8p2owy1sReBLY/3fPs3nxPr+UKd1PMcWJiy1Zrf3f64NPZjJUvWOlMJpuxug5Zvd1Zq5DvTffm8getYjZd2N9tRYvZrHXgucKhWOb5WCGdy8QqEbEbEfFnivmD7XwdNdqrMMSUhwNcpyCpCVHkSKGohlfPAUvxeynBHGq1W1BlkQvQQMFoEK/sYYoR5EFSCRxibQZFTpVd53f5Lr0SF+a6jDOGn2TEkYdIM75+A9hbC/iJmHCXnl+SNvJ2n6NW5Zj0itRsszJtIqSQ6zhxryiR4vg+djsC57WnnLL/05Xs6GLoO5YevUPt/M5aHAlRJGYbZfRIIdKcpChyjRSTs83cW4yyKxZQdpI+ZXl1vh8F5vHEf80me0QK+dnxWzo2cPqWj+Vr6+7ERHLp6+73KQ4NPc4+WETphLP0Ge+je9hW2sDXE5VQJ9W4vtHgFXvgrqo9mDM4GXZEalQISJykOF5Z/Bfqc6lW18qW9IpbA6ynPpciLHNaETyykjXxRgp+pSgIsleiQfzkXaiMGTw5XrVf/+sx9irUpzrrqcVeg0HWMAHzg1QCIkUUq9C3805y2N2+lEGmzkCgMk5beYu/G6oKnBQVmkRoQTSI10aBnajTO+IB2sY6aJ3dWkvKn5xO3HG9Ipn2bRhkNAEVhjeQuz7lqIpXOthgLV7REXOXAW+rP0JUv3z+wHLduCeri9eb2UMI/H6fkHyn1RDyo+VUJG6bNXTmfZIYfn4E2NtQn4b3KMo2+C0BNzVKeVBWWG7aHPd4mHQLoogf7WGDdWqPBeXetLla7vNQn4m9ix5lj/gzVCoXYuEJkDLJLg2X9LJJa22OoZtUpZJesalhBmVvA745CvMir+GraUUbEZ4C2UGlJp9ZqclUf1YuwZySGVAD/mpOTSgNFCYd1SiIP6HtJTUs9wP9B1KN8n8gEE+1lEbk+rLzjgP+utrpTiumZnXaZ5TA/7J6UxVrWdeGE8uWp8P/+8RYant5I7VPfj+MgP8jMN1pq3hmzY5/fWYI2AIpeBB2wm7ohh7ogz7lnwEA5LK/2Q==); True BiS: [full raid](https://wowsims.com/forever/warrior/dps/#eJzEV19sU1UY73fvbe/Xb1DuzobcnYG5LgS7i63n3vYCA+MKUeOfGFEfILxAR4utMXRpZ4TEBzYwGjWKQRdXSZgBkqXKDIQoEMMDEoNGEn0hohiXjQcfTJzxzWgw565dpduDIVs9D9vX851zz+/3/b7zu7m0EsEAEyyIwi7IQT8cAHgNYBRgDIAt8bOKzG4AXlmOmgF8ECiEE33mb22k4823wfw+RBqWbxgUwqM5849NpOPls8vMqQjpeHAEzJ9kcPkbwzzYThoe+dYgHX8fh5kHnL/Uav4cIQ3/HgZS8VAfaXh6HEjD68NAOk6Pg/mrfMCPr7TKQMPj70FXt/FlPnrzGGyd6ts+1fc6KEP5MrSc33k8/XH6h83HTkIFlDfz0zCU34I+B0jBBcVKuAmREE5CCDfmesJLCCE8x3UdIdyEE3OvKNqkcqKNHQK2O93/ws5C/4DlCnddzHFiYsNGa3cuvfe5bMYqFK10JpPNWH37rYFc1ioWBtID+cJeq5RNF3fnrGgpm7X2vFjcH8u8FCum85lYbUVsZkX8+VJhbzdfRa32Mgwx5fEA1ylIakKUOFIoquG1C8BS/EFKMIc67Q5UWeQStFAwGsSrO5hiBHmQVAKHWJdBkTPV1MVtfkqvrQtzXa4zhp9lxJGHSDO+ewfYB3P4iZhwF55fktbybp+jVueY9ErUbrMqbSKkkOs4ca8kkeLYLnY3AueNu5xq/rOl7P350PcsPHqHuvm9jTgSokTMNqrokUKkOUlR4hopJmfruTcfZVfMoewkfcry6twYBebxxH89TfaIFPLzk3e0bfDsHW8rNNbdiYnkwtfd71M8cuRp9tE8SiechT/xIXqAbaQ1fDVRGXVSjVtrDV6LB++rx0N5g5NhR6RGxYDESYrjVcV/uTmXanmjbEmvtDHA+ptzKcLyTCuCh5eyNt5Kwa8VBUH2SjSIn34INZvB02P1+K2/nmJvQHOqs5o67BUYZC0VmDVSCYgUUapD38x7yWH3+1IGmToJgZqddvIOfzZUFzgpajSJ0IJoEK+PAjvVpHfEI7SJ9dAqu7ORlO+cTtxxvRKZ9l0YZFSBGsMZ5K5POari1R421IhX9MTcRcDb6VuI6pfPNyzXjXuyunirnT2GwB/2Ccl3WgMhf7V0ReK22UBnNieJ4ReHgR2F5jS8R1G2xm8JuK1RqkZZY7lufdzjYdItiCJ+soMNNak95pR73fp6uS9Ccxx7Gz3JnvA9VCoXYuEKSJlkl4bLejWklTbH0G2qUlmvxdQyibK3Ad8dhVmRV/DltKSLCM+A7KBym8+s3GaqvyhXYFrJDKoBf7SnKkoLhUlHNQriT+h6VQ3L+cCBPalW+T8QiKc6yiNyfNV7zx5/XOt1JxRTs3rtc0rgfxkDqVq0qGPNqUU7p8f/+8yJ1ObqRGqX/IAYAf9HYKLXVvHcii3/+s4QsAFS8Chshe2Qg37YB/uUfwYAegm/Tg==).

**Consumables:** Flask: Flask of the Titans (made by alchemists (recipe from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix); about 20 gold); Food: Smoked Desert Dumplings (cooked; the recipe is a quest reward in Silithus (Kitchen Assistance); about 22 silver); Potion: Mighty Rage Potion (made by alchemists; about 84 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), R.O.I.D.S. (a Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages)), Rumsey Rum Black Label (fished; the auction house; about 3 silver); Dragonbreath Chili; Main hand: Dense Weightstone (made by blacksmiths; about 6 silver); Off hand: Dense Weightstone (made by blacksmiths; about 6 silver). (Prices: on one realm's Alliance auction house, November 2026.) Bear Bruscitti or Smoked Desert Dumplings (the same food); Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food. Not in Forever today: Elemental Sharpening Stone (+0.5% / +0.5%).

**Notes on the lists:**

- With a two-handed weapon: Fury — two-hander (20/31/0) in its own two-hander lists, 970 (-2.6% against dual-wield's 996).

## Other builds of this spec

- [Fury (optimized, dual-wield)](../research/raid/builds/opt-fury-dw-raid-raid-dps.md) (17/34/0, 973 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013002-050530305022120231--12)
- [Fury (optimized, two-handed)](../research/raid/builds/opt-arms-2h-raid-raid-dps.md) (20/31/0, 961 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013032-250500303022120231--12)
- [Fury — Two-Handed](../research/raid/builds/arms-2h-raid.md) (19/31/1, 949 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/05303013031-552500300020120231-001-12)
- [Fury — Dual Wield](../research/raid/builds/fury-dw-raid.md) (13/36/2, 933 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warrior/60/22303012-550530305021100231-002-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

