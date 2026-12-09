# Beast Mastery Hunter — Raid (group)

[Hunter](../README.md) > [Raid (group)](README.md) > Beast Mastery

**[Beast Mastery — Raid](../research/raid/builds/beast-mastery-ml-raid.md)** (31/20/0) — [open the talent tree](https://talentsforever.com/hunter/60/5320001505101251-00530502005--12)

**Points with no effect on a boss:** **Endurance Training** (3) is a tier point for **Bestial Swiftness**; **Bestial Swiftness** (1) is needed for **Intimidation**; **Intimidation** (1; on trash: command your pet to Stun the target for 3 sec on its next successful attack, which also gains 100% increased critical strike chance) is needed for **Bestial Wrath**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

**Setup, before the pull:** **Call Pet** (your cat) and send it at the boss as the fight starts; it attacks on its own, and the numbers on this page count it out all fight.

**Before the pull:** **Track Beasts**, **Track Demons**, **Track Dragonkin**, **Track Elementals**, **Track Giants**, **Track Humanoids**, **Track Undead**, **Hunter's Mark**, **Aspect of the Hawk**.

**Keep up all fight:** **Aspect of the Hawk**.

**Talents with no line below:** **Intimidation**: taken because Bestial Wrath requires it.

**Then press the first one that is ready**, top to bottom:

1. **Hunter's Mark** and **Serpent Sting**: keep them on the target
2. **Summon Hawk** twice, then **Arcane Shot**, in turn, each as it is ready; then from the start again
3. **Aimed Shot**

Between these, **Auto Shot** keeps firing on its own.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Bestial Wrath**: a cooldown, use it at the start of the fight and again whenever it is ready (about 2 times a fight)
- **Rapid Fire**: a cooldown, use it at the start of the fight and again whenever it is ready (about 1 time a fight)
- Use your trinkets and a potion together with your big cooldowns.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Beast Mastery in a raid shoots from range with its cat out: keep **Hunter's Mark** and **Serpent Sting** on the boss, spend the cooldown **Summon Hawk** shares with **Arcane Shot** as hawk, hawk, **Arcane Shot**, fire **Aimed Shot** whenever it is ready, and use **Bestial Wrath** and **Rapid Fire** as they come up. This is the official simulator's own rotation with hawks (its turret_hawk file; since 2026-11-20, when it beat ours by 2.1% on this build). In a 3-minute raid fight: **Aimed Shot** 23 casts, **Summon Hawk** 20, **Serpent Sting** 12, **Arcane Shot** 10, **Bestial Wrath** 2, **Rapid Fire** 1; **Auto Shot** 34% of the damage, the cat's and the hawks' swings 28% (one line in the record), **Aimed Shot** 13%, **Serpent Sting** 12%, the cat's Claw 6%, **Arcane Shot** 3%, the hawks' dives 2.5%. 964 DPS in a full raid.

**Why it works**

- **Hunter's Mark** and **Serpent Sting** come first, each cast only when it is missing from the boss: the mark lasts 2 minutes (2 casts a fight), the sting 15 seconds (12 casts, never refreshed early; 20% stronger with **Improved Stings**). The mark and **Aspect of the Hawk** go up before the pull; **Deadly Aspects** needs the aspect: each **Auto Shot** then has a 10% chance to speed your shots by 30% for 12 seconds.
- **Summon Hawk** and **Arcane Shot** share one cooldown, spent in a fixed order: hawk, hawk, **Arcane Shot**, then again (20 hawks and 10 Arcane Shots a fight, a use about every 6 seconds). A hawk dives for 81 plus 4% of your ranged attack power (rank 4), then attacks for 18 seconds; only 2 can be out, and one every 9 seconds keeps both out nearly all fight. **Unleashed Fury** and **Ferocity** work on the hawks as well as the cat.
- **Aimed Shot** whenever it is ready: a 2-second cast on a 6-second cooldown, 23 casts a fight. **Multi-Shot** shares that cooldown and is switched off for a single target (the rotation's "Use Multi-Shot").
- From 5 seconds in, the rotation uses every other cooldown as it comes ready: **Bestial Wrath** (+50% pet damage for 18 seconds) about 5 seconds in and 2 minutes later, **Rapid Fire** (40% faster attacks for 15 seconds) once, your on-use trinket (the page's sets carry Blackhand's Breadth) and a Major Frenzy Potion. **Intimidation** has no line: the build takes it only because **Bestial Wrath** requires it.
- The cat takes a tenth of your attack power and your crit chance. **Ferocity** (+10% crit), **Frenzy** (30% faster attacks for 8 seconds after each crit), **Unleashed Fury** (+15% damage) and **Bestial Wrath** build on that, and **Focused Fire** adds 2% to you both while it is out. It attacks and uses Claw on its own; keep it on the boss.

**Caveats**

- Full raid: every raid buff and debuff, the True Pre-BiS list's gear, 3-minute fights. The list has no mana guard: on the simulator's training dummy (your own buffs only), the raid's mana buffs alone (Mana Spring Totem, Mana Tide Totem, Greater Blessing of Wisdom, Judgement of Wisdom) add 18% to this build's damage.
- Keep the cat alive with **Mend Pet**: Forever pets take no stat buffs from players, and a dead cat takes **Bestial Wrath** and **Focused Fire** with it. In the simulator a pet keeps the attack power it took from you when called until it is dismissed (its authors' reading of combat logs), so call it after your buffs are up.
- The pet and the hawks are the simulator's models, unmeasured at 60: since 2026-11-19 a faster pet's swing hits for less, so its damage a second stays the same (fitted to one level-30 combat log), and the hawks' attacks after the dive, which the game files do not describe, are fitted to combat logs.
- Ranks: the list casts the trainer's top ranks, **Serpent Sting** rank 8 and **Aspect of the Hawk** rank 6 (ranks 9 and 7 are class books, not in Forever on the evidence there is; the raids opened on 2026-12-09, after these numbers; their loot is still to be checked for class books). **Hunter's Mark** is rank 4: +90 ranged attack power for every attacker (client 1.60.1.71309; Blizzard's tuning of 2026-12-04 took it from 143).
- Moving: **Auto Shot** and **Aimed Shot** stop while you move; **Arcane Shot**, **Serpent Sting** and **Summon Hawk** are instant. Move right after an **Auto Shot** goes off, as the simulator's walk to its spot does ("Windup close", "Just shot").

**When to change it**

- Two or more targets close together: **Multi-Shot** in place of **Aimed Shot** (it hits 3 targets). For a pack, **Volley**: a 6-second channel with no cooldown.
- In the last few seconds, skip the **Serpent Sting** recast: its damage comes over 15 seconds.
- Inside 8 yards your shots and **Auto Shot** stop: step back out. **Summon Hawk** has no minimum range.
- Short on mana: let **Aimed Shot** go first. In this build's full-raid numbers it does about 990 damage for 310 mana, **Arcane Shot** 600 for 190 (30% less since Blizzard's tuning of 2026-12-04), **Serpent Sting** 1,690 for 230.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Beast Mastery | 31 | Deadly Aspects 5, Endurance Training 3 (tier point: needed to reach Bestial Swiftness), Focused Fire 2, Bestial Swiftness 1 (needed for Intimidation), Unleashed Fury 5, Ferocity 5, Summon Hawk 1, Intimidation 1 (needed for Bestial Wrath), Bestial Discipline 2, Frenzy 5, Bestial Wrath 1 |
| Marksmanship | 20 | Lethal Attacks 5, Improved Stings 3, Careful Aim 5, Improved Arcane Shot 2, Mortal Shots 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-10-16 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-08): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 964 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 849; True Pre-BiS 964 (+13.5% over Easy Pre-BiS); True BiS 971 (+14.3% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.5.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421) | quest: The Treasure of the Shen'dralar | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686) | Rattlegore, Scholomance, about 11% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Superior Intellect](https://www.wowhead.com/forever/item=249538) |
| Hands | [Gauntlets of Accuracy](https://www.wowhead.com/forever/item=18349) | Illyanna Ravenoak, Dire Maul, about 23% a run | - |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Infernal Trickster Leggings](https://www.wowhead.com/forever/item=17754) | Lord Vyletongue, Maraudon, about 25% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967) | Kirtonos the Herald, Scholomance, about 18% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910) | quest: Mapping the Way Forward | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: ranged 7.6% (cap 8%).*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421) | quest: The Treasure of the Shen'dralar | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686) | Rattlegore, Scholomance, about 11% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Superior Intellect](https://www.wowhead.com/forever/item=249538) |
| Hands | [Gauntlets of Accuracy](https://www.wowhead.com/forever/item=18349) | Illyanna Ravenoak, Dire Maul, about 23% a run | - |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Infernal Trickster Leggings](https://www.wowhead.com/forever/item=17754) | Lord Vyletongue, Maraudon, about 25% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967) | Kirtonos the Herald, Scholomance, about 18% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Flameslash Crescent](https://www.wowhead.com/forever/item=280056) | Impaan the Imprisoner, Blackmaw Hold, about 31% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: ranged 7.5% (cap 8%).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.2.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686) | Rattlegore, Scholomance, about 11% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) *(otherwise [Infernal Trickster Leggings](https://www.wowhead.com/forever/item=17754), about 1.7% less)* | world drop: the auction house, about 200 gold | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.4.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.6% less)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.6% less)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True BiS without PvP rewards** (the set most players can wear now):

This set also differs from True Pre-BiS outside the raid slots, in Shoulders (Shadowcraft Spaulders), Back (Cape of the Black Baron): the raid items (Neck, Hands) break True Pre-BiS's Beastmaster Armor (3pc), so the set is chosen again around them.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.6% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09; otherwise [Mourning Handguards](https://www.wowhead.com/forever/item=279257), about as good)* | a raid of 2026-12-09, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) *(otherwise [Wildstalker's Legguards](https://www.wowhead.com/forever/item=273900), about 1.5% less)* | world drop: the auction house, about 200 gold | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 7.2% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVk9sG0UX99tdr8ev+RJnkrbuNO039ae2+azU2mxraAPFThElIIEKLhQhDt0ma3sVe8faXTfNrXBCUVEKXOifA6gIotAiUS6olyKEROECEqJFiAPKARWkiqqlSOSA0KzjZOPCgUPFO3jevD+/3/jNm6fFAQIpSAOHQTgMVWjAcYCXAd4EmAOgXaFXkd7dwN7oJiSlMg8T5M4spH/pQ5V8eAw18sergDo5W03ffgATZOEkpH8DTJDPZiF9oxs1cmEWUCPfXpDG72bCTJ3M1tMniqiRD2ak89OTgCp5pS4N78u4H2d601f7MYYquXEks3Hwm7d6ZkC9PNdzGrTz1vej86CccG7C5bmefSQ8JRThkjKQ32kahjGcN/LDxrCZH95hGPmdRt4wDSN/RdG+UsiCcq4Lt+DaBaCYOuhZ45M8qNo8sLyKHWQI6qjtMHf5uBaTLIHxQY3cEW2zuWLWya1ls+Ejx/556MWeRb0L8UCzVuOe5VbspYjhPT5dx/oxle0mOlVGYkxHDZW8PxKjm9hGTGW6sesiJFElvwqqpOLLzHQv3bTfOWpz4fG68Nrn9Ef4s6JWs6dzbGAJVV2AGIujipB/CWS6Sq4J+jDddnBK3J39RLMWODtKVRHwsuP5QY5tuAvHlHDk637KWBr/k1mDSVPiEnLbYW2FTtJiyfYathvwUuC4FS5c3mzwQPCg6tnLjHyq6tRs/hivWkdtXrdcS4b4Dcuzc2w79mZ7SJwqR2ISGNW8sXUfXWJIqS2bUffpo+wRfJCOYI4OYf+i3os9z/g2LzXrdeHyMWtqMmId9cYt1+byLyJZUOKojo2NZlsLfYE9/09B6GArFRlBfVAj135/cpWeXKrJl4IW2UNoUuNv0NOZdX/NEAErsL0dCJG4DoQI9soRtrD/Yt+insJuGTLq1O2JFQ6dzJ0DupkNREJWGqJ964IWSoHlBVyUwxdSdirVYIRX7EBeXX2a+w0R8CknqIpmwGvCl7dvuXy0GYiQK8eGcHN2gCg08YWuoZLSWOt9lKpCBGH6AiQxcciqTXLHTavZs8ryjv4E9HUINytsQ7wmxGTIU7Ecl9tHbW+ae7Y1HjjC5YFTt3O8FIjGUrvVp1dOs93nU4470Wxwx+fjNeGHb8pruq7jVoa45U60gOSfs63xKvfl4zhil+Wrm7JqIa1wc+wp3JO5H/N0J+It0i44bmX/w95FvRu7DrVYQgrsXtTXYPLxph+EePPQh501SAHdSlkpsNwJSVEW3qpz51giE0f1khbL2ncPLJpkifDCrq6R3SjnCnnnDCzr70b0uYg+H9Hfi+jnz4DJOpuGhlMs8Jq2ubGzW2gSExgvWzVfOjtbdVVmZ7dGnP3RgtBwOA6bZn90lLasZt7cv7rE9D62KxxdGo1/oigkzmStkGc3E71t6buopIhC4z8n5C5+Sy7mpsi9UAmg0pYnBLiuXIGbysSLaiyUweIMbMD1uJacfg1Siycgrf8/FsrNwmGSmVWTUo8dLxd75RqL5YobTp+S8nlhSzmUqwXzupLWeCH7sRL7VyQotrV7Ktsu3HOePeHv028XR5cMxcPys+UUhJvYD4WsSj5avy/ydWPAbijCGByA56AKDTgGx7Q/BwDr5d8t); True Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl1sFNUX3zMzO3P30O5ObwsMl8L/sv8A/W/KZjqwf6GK3WLEaqJBF8UYHxja2e6kuzObmVlKXwz6RAhqoonhwxgNqE0FEogmhsTgZ4LGRBIi+ECCqS9oSCSgD9aYmJntx3TRBx+I52Hvuefe+/udPV8Z7CagggYcemA3VKAO+wEOALwJMAlA26JTITzdDOxEmhBVZM+hQj76IKP93IkK+fw0aAcUlMilr1VUyBsXVe32vaiQz97PaD+kUSFf3GjXrkeWG+3aS0WUyHenABVy9Qw0ET650a5dS6NE/ngNUCKHL6ookTOnAUXyYg0V8vvbGe1yFyZQJtcs7XAyu7Ln27cyB0E8P5k5CtJJ8+rgFAiH7JtwfjKzjUQeQxHOCd2FjYau630FvdCn9xmFvg26XtioF3RD1wsXBOmiQKaF4224BpdOA0V1p2cOj/GgYvHA9EatIEtQRmmDscnHpZhiCiZ7JPKrO2c2FswyuTVv1n3k2DUFHZiZkdsQdzSqVe6Zzqg1e6Nvi0+XsS5Uc2kiU6E/wWSUUCj4/Qm6iq1ENZvGtrOQQpH84lJBTc4z06101XZ7r8Vdj9dcb85Pv58/5Var1kSedc+iitOQYEkUEQovQPhcJFdc+gBdt3PcvfP1o41qYG8oVdyAl23PD/JsxR04RghHLnVRxjRszy7BlBHiEnLbZnMKHaPFkuXVLSfgpcB2Rrnr8EadBy4PKp41z8jHK3bV4g/zirnX4jXTMcMrft30rDxbjx25DElSYU8iBEaxoK/dRmcZVLFp02s+fYg9iPfRfszTXuyakTsw86Rv8VKjVnMdPmSOj8Wsg96w6Vg8/ItIpoUkikNDg7nmQp9lz/xTENrTfIqMoNwjkSu/PbZIT83G5BuXFtn9aFD9b9C17LK/ZoiBDbCtLQixey0IMewFF9aw/2DnjKxiOrwyaNeskQUOmUweB7qadceuLBTEXNZdOlAKTC/gbjnqkLI9Wgn6+agVhKmrTXC/7gZ83A4qbiPgVdcPs286fLARuBFXnvXi6lw3EajylSyhoEqs2R+liusG0fNpSKGyy6yOcdvRxNzrwvyO/gj0VYg2C2y9vOq6YxHPqGk73NpreRPcs8zhwHYdHtg1K89LgVufLbfaxII3630+bjsjjTq3fT5cdf2op7yG49jOaC83nZEmUPjnLHO4wv2wOfZY5bDrxs1qROs6efY4bsnegwW6EfEWmQs4rmX/xY4ZOY1tu5osEQWmZ+QlmHqk4QcR3hR0YmsMVKBrKSsFpjMSUpRdb5HfeaZkkyiekxI5686BRVNMiRJ2eUlYjeFcIe8cg3n93Zg+GdOnYvp7Mf3kMTBYa9HQaIoFXsMyVrZWC02hgsmyWfXDw9ZSXfSytVpjh13xgNBoOPYZRld8lDatRsHYvjjE9P9sUzS6JJr8VBBIkoWxQp5bTeQ5S+dZQSUCTf6khLvkrXAxVsXyQkMAkTZPIoDrwgW4KYw8LyYi6SkehBW4HJeSo6+AOnMINPl/iUhuDuwm2ZfFVKgn9peLHeGaSOSLK44eCeXLgTXlSC4PGNcFTeIDuY+FxL8iQXFOu6uy7tRd59kS/T5xojg4ayjuDj9hjkC0SXw/kBPJh8u3xb50dNgMRRiCHfA0VKAO+2Cf9OcAoIXlMQ==); True BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl1sFNUX3zMzO3P30O5ObwsMl8L/sv8A/W/KZjqwf6GK3WLEaqJBF8UYHxja2e6kuzObmVlKXwz6RAhKoonhwxgNqE0FE4gmhsTgR0zQmEhCBB9IMNUHNCQS0AdrTMzM9mO66IMPxPOw99xzz/397p6vDHYTUEEDDj2wGypQh/0ABwDeAJgEoG3RqRCebgZ2Mk2IKrLnUCEffZDRfu5EhfxwGLQDCkrk0lcqKuT1i6p2+15UyGfvZ7Tv06iQz2+0a9cjy4127aUiSuTb04AKuXoGmgif3GjXrqVRIn+8CiiRIxdVFMmLNZTImfdCx9/fymiXuzCBMrlmaUeS2ZU937yZOQji+cnMMZBOmVcHp0A4ZN+E85OZbSR6MRThnNBd2Gjout5X0At9ep9R6Nug64WNekE3dL1wQZAuCmRaONGGa3DpNFBUd3rm8BgPKhYPTG/UCrIEZZQ2GJt8XIoppmCyRyK/unNmY8Esk1vzZt1Hjl1T0IGZGbkNcUejWuWe6Yxasx59W3y6jHWhmksTmQr9CSajhELB70/QVWwlqtk0tp2FFIrkF5cKanKemW6lq7bbey3uerzmenPv9Pv5U261ak3kWfcsqjgNCZZEEaHwAoTXRXLFpQ/QdTvH3TtvP9qoBvaGUsUNeNn2/CDPVtyBY4Rw5FIXZUzD9uwSTBkhLiG3bTan0DFaLFle3XICXgpsZ5S7Dm/UeeDyoOJZ84x8vGJXLf4wr5h7LV4zHTN08eumZ+XZeuzIZUiSCnsSITCKBX3tNjrLoIpNm17z6UPsQbyP9mOe9mLXjNyBmSd9i5catZrr8CFzfCxmHfSGTcfi4V9EMi0kURwaGsw1F/ose+afgtCe5lVkBOUeiVz57bFFemo2Jl+7tMjuR4Pqf4OuZZf9NUMMbIBtbUGI+bUgxLAXnrCG/Qc7Z2QV06HLoF2zRhY4ZDJ5Auhq1h1zWSiIuay7dKAUmF7A3XLUIWV7tBL081ErCFNXm+B+3Q34uB1U3EbAq64fZt90+GAjcCOuPOvF1bluIlDlS1lCQZVYsz9KFdcNouvTkEJll1kd47ajibnXhPkd/RHoKxBtFth6edV1xyKeUdN2uLXX8ia4Z5nDge06PLBrVp6XArc+W261iYXXrPf5uO2MNOrc9vlw1fWjnvIajmM7o73cdEaaQOGfs8zhCvfD5thjlcOuGzerEa3r5NnjuCV7DxboRsRbZC7guJb9Fztm5DS27WqyRBSYnpGXYOqRhh9EeFPQia0xUIGupawUmM5ISFF2vUXvzjMlm0TxnJTIWXcOLJpiSpSwy0vCagznCnn7OMzr78T0yZg+FdPfjemnjoPBWouGRlMs8BqWsbK1WmgKFUyWzaofHraW6qKbrdUaO+yKB4RGw7HPMLrio7RpNQrG9sUhpv9nm6LRJdHkp4JAkiyMFfLcaiLPWTrPCioRaPInJdwlb4WLsSqWFxoCiLR5EgFcFy7ATWHkeTERSU/xIKzA5biUHHsZ1JlDoMn/S0Ryc2A3yR4WU6Ge2F8udoRrIpEvrjh2NJQvBtaUI7k8YFwXNIkP5D4WEv+KBMU57a7KutN3nWdL9PvEyeLgrKG4O/yEOQrRJvHdQE4kHy7fFvvS0WEzFGEIdsDTUIE67IN90p8DAKh55TI=).

**Consumables:** Food: Flank au Poivre (crafted; about 17 silver); Potion: Major Frenzy Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 2 gold); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)). (Prices: on one realm's Alliance auction house, November 2026.) The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Changed in the game since this page's data:**

- Blizzard's hotfixes of 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot and Multi-Shot). No simulator has the change yet; Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists.
- Hunter's Mark is modelled at +60 ranged attack power; the game's rank 4 gives +90 since client 71309. This build reads about 0.7% low (measured once: the page setting with +30 ranged attack power on you, 10,000 fights, seed 1, 964 to 970); the hunter numbers are re-raced next.

**Notes on the lists:**

- True Pre-BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
- True BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
- Easy Pre-BiS: Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).

---
*Generated by `_reference/data/render_modes.py` on 2026-12-09 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; raid numbers: the official wowsims/forever simulator at 9d41fb0 (client 1.60.1.71309)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

