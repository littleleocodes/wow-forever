# Beast Mastery Hunter — Raid (group)

[Hunter](../README.md) > [Raid (group)](README.md) > Beast Mastery

**[Beast Mastery — Raid](../research/raid/builds/beast-mastery-ml-raid.md)** (31/20/0) — [open the talent tree](https://talentsforever.com/hunter/60/5320001505101251-00530502005--12)

**Points with no effect on a boss:** **Endurance Training** (3) is a tier point for **Bestial Swiftness**; **Bestial Swiftness** (1) is needed for **Intimidation**; **Intimidation** (1; on trash: command your pet to Stun the target for 3 sec on its next successful attack, which also gains 100% increased critical strike chance) is needed for **Bestial Wrath**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

**Before the pull:** **Hunter's Mark**, **Aspect of the Hawk**.

**Keep up all fight:** **Aspect of the Hawk**.

**Talents with no line below:** **Intimidation**: taken because Bestial Wrath requires it.

**Then press the first one that is ready**, top to bottom:

1. **Hunter's Mark** and **Serpent Sting**: keep them on the target
2. **Aimed Shot**

Between these, **Auto Shot** keeps firing on its own.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Summon Hawk**: part of the rotation (about 20 times a fight)
- **Arcane Shot**: part of the rotation (about 10 times a fight)
- **Bestial Wrath**: a cooldown, use it at the start of the fight and again whenever it is ready (about 2 times a fight)
- **Track Beasts**: about 1 time a fight
- **Rapid Fire**: a cooldown, use it at the start of the fight and again whenever it is ready (about 1 time a fight)
- Use your trinkets and a potion together with your big cooldowns.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Beast Mastery in a raid shoots from range with its cat out: keep **Hunter's Mark** and **Serpent Sting** on the boss, spend the cooldown **Summon Hawk** shares with **Arcane Shot** as hawk, hawk, **Arcane Shot**, fire **Aimed Shot** whenever it is ready, and use **Bestial Wrath** and **Rapid Fire** as they come up. This is the official simulator's own rotation with hawks (its turret_hawk file; since 2026-11-20, when it beat ours by 2.1% on this build). In a 3-minute raid fight: **Aimed Shot** 23 casts, **Summon Hawk** 20, **Serpent Sting** 12, **Arcane Shot** 10, **Bestial Wrath** 2, **Rapid Fire** 1; **Auto Shot** 31% of the damage, the cat's and the hawks' swings 30% (one line in the record), **Aimed Shot** 14%, **Serpent Sting** 11%, the cat's Claw 5%, **Arcane Shot** 5%, the hawks' dives 3%.

**Why it works**

- **Hunter's Mark** and **Serpent Sting** come first, each cast only when it is missing from the boss: the mark lasts 2 minutes (2 casts a fight), the sting 15 seconds (12 casts, never refreshed early; 20% stronger with **Improved Stings**). The mark and **Aspect of the Hawk** go up before the pull; **Deadly Aspects** needs the aspect: each **Auto Shot** then has a 10% chance to speed your shots by 30% for 12 seconds.
- **Summon Hawk** and **Arcane Shot** share one cooldown, spent in a fixed order: hawk, hawk, **Arcane Shot**, then again (20 hawks and 10 Arcane Shots a fight, a use about every 6 seconds). A hawk dives for 108 plus 5% of your ranged attack power, then attacks for 18 seconds; only 2 can be out, and one every 9 seconds keeps both out nearly all fight. **Unleashed Fury** and **Ferocity** work on the hawks as well as the cat.
- **Aimed Shot** whenever it is ready: a 2-second cast on a 6-second cooldown, 23 casts a fight. **Multi-Shot** shares that cooldown and is switched off for a single target (the rotation's "Use Multi-Shot").
- From 5 seconds in, the rotation uses every other cooldown as it comes ready: **Bestial Wrath** (+50% pet damage for 18 seconds) about 5 seconds in and 2 minutes later, **Rapid Fire** (40% faster attacks for 15 seconds) once, your on-use trinket (the page's sets carry Blackhand's Breadth) and a Major Frenzy Potion. **Intimidation** has no line: the build takes it only because **Bestial Wrath** requires it.
- The cat takes a tenth of your attack power and your crit chance. **Ferocity** (+10% crit), **Frenzy** (30% faster attacks for 8 seconds after each crit), **Unleashed Fury** (+15% damage) and **Bestial Wrath** build on that, and **Focused Fire** adds 2% to you both while it is out. It attacks and uses Claw on its own; keep it on the boss.

**Caveats**

- Full raid: every raid buff and debuff, the True Pre-BiS list's gear, 3-minute fights. The list has no mana guard: on the simulator's training dummy (your own buffs only), the raid's mana buffs alone (Mana Spring Totem, Mana Tide Totem, Greater Blessing of Wisdom, Judgement of Wisdom) add 18% to this build's damage.
- Keep the cat alive with **Mend Pet**: Forever pets take no stat buffs from players, and a dead cat takes **Bestial Wrath** and **Focused Fire** with it. In the simulator a pet keeps the attack power it took from you when called until it is dismissed (its authors' reading of combat logs), so call it after your buffs are up.
- The pet and the hawks are the simulator's models, unmeasured at 60: since 2026-11-19 a faster pet's swing hits for less, so its damage a second stays the same (fitted to one level-30 combat log), and the hawks' attacks after the dive, which the game files do not describe, are fitted to combat logs.
- Ranks: the list casts the trainer's top ranks, **Serpent Sting** rank 8 and **Aspect of the Hawk** rank 6 (ranks 9 and 7 are class books, not in Forever on the evidence there is; checked again when the raids open on 2026-12-09). For **Hunter's Mark** the simulator uses rank 3's +98 ranged attack power, as the client data it reads lists rank 4 lower; the beta tooltip (build 70753) reads rank 4 +143. Cast whichever rank your tooltip shows higher.
- Moving: **Auto Shot** and **Aimed Shot** stop while you move; **Arcane Shot**, **Serpent Sting** and **Summon Hawk** are instant. Move right after an **Auto Shot** goes off, as the simulator's walk to its spot does ("Windup close", "Just shot").

**When to change it**

- Two or more targets close together: **Multi-Shot** in place of **Aimed Shot** (it hits 3 targets). For a pack, **Volley**: a 6-second channel with no cooldown.
- In the last few seconds, skip the **Serpent Sting** recast: its damage comes over 15 seconds.
- Inside 8 yards your shots and **Auto Shot** stop: step back out. **Summon Hawk** has no minimum range.
- Short on mana: let **Aimed Shot** go first. In this build's full-raid numbers it does about 1,030 damage for 310 mana, **Arcane Shot** 810 for 190, **Serpent Sting** 1,600 for 230.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Beast Mastery | 31 | Deadly Aspects 5, Endurance Training 3 (tier point: needed to reach Bestial Swiftness), Focused Fire 2, Bestial Swiftness 1 (needed for Intimidation), Unleashed Fury 5, Ferocity 5, Summon Hawk 1, Intimidation 1 (needed for Bestial Wrath), Bestial Discipline 2, Frenzy 5, Bestial Wrath 1 |
| Marksmanship | 20 | Lethal Attacks 5, Improved Stings 3, Careful Aim 5, Improved Arcane Shot 2, Mortal Shots 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-10-16, under the simulator and rotation of that date; none yet in the current setup (since 2026-12-04): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1053 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 928; True Pre-BiS 1053 (+13.6% over Easy Pre-BiS); True BiS 1060 (+14.3% over Easy Pre-BiS).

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
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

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
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) *(otherwise [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673), about as good)* | world drop: the auction house, about 200 gold | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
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

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.4.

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
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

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
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09; otherwise [Theramore Gloves](https://www.wowhead.com/forever/item=271948), about as good)* | a raid of 2026-12-09, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) *(otherwise [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673), about as good)* | world drop: the auction house, about 200 gold | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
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

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVU1sG8UX99tdr8ev+TvOxG2307T/qVHBWKm13tbQhg/blYAICVQwqAhx6DZZ26vYO9HumrS3ckNRUQqc+nEAgWgUWiTKBfVShJAoXEBCBIQ4oBxQQaqIUoqEDwjtOh8bAwcOFe/gffN7b36/57dvZnGEQBo04JCDY9CEaTgF8DLAGwDzAHQgjEpB9CCwiwOEpGXmYoLcngPtl2GUyQcnUCF/vAqokgtN7dYDmCBLZ0D7DTBBPp0D7WYKFXJ5DlAh314OwO9mw50qmWtrpyuokPdng+AnZwBl8ko7AN4L8n6cHdIWMxhDmdw8nt2Z+/rNwVmQr80PngPlkvl9dQGk0/YyXJsfPEzCKqECV6WR0n5D1/ViSS8V9aJRKu7T9dJ+vaQbul66LilfSmRJuoK4B7cuAcX0M645McX9psV9021Yfpagiso+44CHWzHJEhjPKeS2WIONDVglK+uw7iHHzAIM4WBXHUA80mm1uGs6DWs1o3jIo9tYBtP5FFGpNBZjKioolbyxGN3FdmI6m8KBK5BEmfwqqJSOrytTxjT8X3YLJo0AIuSWzdYc+hh7BB+kY1igo5jpqkM4+Kxn8Vqn3RYOHzdnpiJo1Z0wHYvXmsJHsiTFUR4fr+Z7D/oCe/7fktBcbysygmpOId/8/uQmP7la5heCVtjDaFD9H9i17La/V4iQldlDfQyRvD6GCPdGCXvY/3G4q6YxFaRU7bY1uaGhkvm3gO5mI5GUJzot394XpsRRJl9lqKDlmm+6Phf1cGDqdqPpj/GG5XNf8PZJ7k0Ln8/YflN0fN4Snu00uOnwascXoVaBjeLu/AiRaOJzVUEprbDeuNSaQvjh9iVIYuKo2ZritqPJ+QvS+or+BPR1CBcbaqO8JcRUqNMwbYdbL1ruSe5a5oRvC4f7dtsq8JovpvlM025Zwbb1au7x+IztTHamue3xiZbwLC5c7nYcx3Yao9x0JntEwZ+zzIkm95rC58etunAtPmO2QlnhFNhTeCh7P5bofsQVstZw3MvuwqGumsKBoz2VUAJTXXULJh/veH7ItwDD2N+DNNC9lNV805kMJOrC3VR3gSWycZSvKrG89dfzS5MsEb6wxS3BNAbHjLxzHtb9ixF/PuIvRPx3I/6l82Cw/qGh4aH23Y5l7OyfFprEBMbrZssLgv2jumln/7RGgploQ2h4VxQNIxO9WXqoUTIe3dxieh87EN4zCo1/LEkkzoJeIc/vJuoaMnxFShOJxn9OBKv4SvAwdkXeCw0IZNqLhAQ3pOuwLE2+JMdCy1VmYQdux63k3GuQ7p4GTb03Ftpy+RjJzsnJwI+dqleGgmcsVqjsOHc2sM/Ke+qhLZaNG5Km8HL+Iyn2n5hfWfPuqN19+Y7rHAp/n367Ul0FKseCr/hZCBexH8p5mXy4/XDkY6/DQajAOByB56AJ03ACTih/DgDEI6Hn); True Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVV1oHFUU3jMzO3P3NNmd3Gzb6W1ab1eqcUnDZNrVNv7spqAGQalGqYgPHZPZ3SGbuWFm1rQvUt9KqQoK0h8Rxb8Q20KrghSk/kIVwUKx+lCoxJcqBUurD64IMrNNMln1wYfiedg59zvnft/ZM+fewT4COhjAoR92QR2mYS/APoDXAGYBaFcclaLoVmDvdRGiy+wZ1MhHH+SMX3pRI58fB2Ofhgo597WOGnn1rG5cuxM18tn7OePHLGrki8vdxqUYudxtPF9BhXx/DFAjF05Am+GTy93GxSwq5M+XARVy8KyOCjlxHFAmz02hRv54K2ecz2MKVXLRMQ6mC2v7v309tx/k07O5w6ActS+MzIF0wL0Cp2dz20lcMVTglNRX2myZpjlUMktD5pBVGtpkmqXNZsm0TLN0RlLOSmReOom4AVfOA0X9Ud8en+Rh3eGh7decsEBQRWWTtSXAlZhhGqb7FfKbWICtJVglVxdhM0CO+TnowVxL7ULc0Ww0uG97Ned6xtC2gK5iedSLWaJSaTjFVFRQKgXDKbqOrUW9kMWuk5BBmfwqqKSnF5UpYwZ2F1ZgxoogQq65bMGh97N78S46jIN0APMttQdzjwUOH2tOTQmPj9ozkwl0xB+3PYeP1UWIZF5Kozw6OlJsP+iT7In/SkL721uREVT7FfLd7w8t8zPXy/xG0Aq7By1q/gu7UVj1zwoJsjK7u4MhkdfBkOBeKmEDuwl7W6qO2ShlxJ1yJpY0VDL7BtD1rC+R8mCzEbqb4pQ0yuRcngpaHgttP+SiGg9M1a3Vw2Fec0IeCj61hwfTIuQzblgXzZA3ROB6NW57fKQZilhrkA3g+mIfkaj2laqgpCusPS5jdSHCePs8ZFDbaTcmuesZcvEVaXFFfwL6EsSLJbUB3hBiMtap2a7Hnacdfw/3HXs8dIXHQ3fKGeRjoZjmM3W34UTbFqu5NeAzrjfRnOZuwMcbInC48Lnf9DzXqw1w25toE0V/zrHH6zyoi5A/5VSF7/AZuxHLCm+QPYzbCndgiW5GvEoWGo4b2c3Y01Kz2LWzrRJLYLalrsDMA80gjPnmoBc7e6AD3UjZWGh7E5FEVfjL6h5kWiGN8iklVXT+fn5phmnxCzu/IprG6JiRt4/Aov9Owp9N+HMJ/92Ef/QIWKxzaGh8qEO/6VhrO6eFZlDDdNVuBFGwc1SX7eyc1kQwn2wIje+KIcvKJ2+WNmqVrPuWt5jezrbE94xC059KEkmzqFfIi+uJuoD0npR0ItH0z1q0Sl+NHta6xHuhEYFM25GY4JJ0Bq5IE8/Kqdj6K/thDa7GleTwi6C3DoCh3paK7Up5Fym8IGciP7W3WumJnqnUYGXN4UORfVneUI3tfNm6JBkKLxc/llL/i4WVBe+G2i3HbrjOtvj3kTcrI9eByq7oi34I4kXqh3JRJh+u3p748JuwFSowCjvgcajDNOyG3cpfAwDPQafr); True BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVV1oHFUU3jMzO3P3NNmd3Gzb6W1ab1eqcUnDZNrVNv7spqAGQalGqYgPHZPZ3SGbuWFm1rQvUt9KqRYUpD8iin8htkKrghSk/iBUESwUqw+FSvShSsHS6oMrgsxsk0xWffCheB52zv3Oud939sy5d7CPgA4GcOiHXVCHadgLsA/gVYBZANoVR6UouhXYe12E6DJ7BjXy0Qc545de1MiPB8HYp6FCzn2lo0ZeOasb1+5EjXz2fs74IYsa+fxyt3EpRi53G89XUCHfHQfUyIUT0Gb45HK3cTGLCvnzJUCFHDqro0yem0KFnHg3SvzjzZxxPo8pVMlFxziULqzt/+a13H6QT8/mjoByzL4wMgfSAfcKnJ7NbSdxxVCBU1JfabNlmuZQySwNmUNWaWiTaZY2myXTMs3SGUk5K5F56STiBlw5DxT1R317fJKHdYeHtl9zwgJBFZVN1pYAV2KGaZjuV8hvYgG2lmCVXF2EzQA55uegB3MttQtxR7PR4L7t1ZzrGUPbArqK5VEvZolKpeEUU1FBqRQMp+g6thb1Qha7TkIGZfKroJKeXlSmjBnYXViBGSuCCLnmsgWH3s/uxbvoMA7SAcy31B7MPRY4fKw5NSU8PmrPTCbQEX/c9hw+VhchknkpjfLo6Eix/aBPsif+Kwntb29FRlDtV8i3vz+0zM9cL/NrQSvsHrSo+S/sRmHVPyskyMrs7g6GRF4HQ4J7qYQN7Cbsbak6ZqOUEXfKmVjSUMns60DXs75EyoPNRuhuilPSKJNzeSpoeSy0/ZCLajwwVbdWD4d5zQl5KPjUHh5Mi5DPuGFdNEPeEIHr1bjt8ZFmKGKtQTaA64t9RKLal6qCkq6w9riM1YUI4+3zkEFtp92Y5K5nyMWXpcUV/QnoixAvltQGeEOIyVinZrsed552/D3cd+zx0BUeD90pZ5CPhWKaz9TdhhNtW6zm1oDPuN5Ec5q7AR9viMDhwud+0/NcrzbAbW+iTRT9Occer/OgLkL+lFMVvsNn7EYsK7xB9jBuK9yBJboZ8SpZaDhuZDdjT0vNYtfOtkosgdmWugIzDzSDMOabg17s7IEOdCNlY6HtTUQSVeEvq3uQaYU0yqeUVNH5+/mlGabFL+z8imgao2NG3joKi/7bCX824c8l/HcS/rGjYLHOoaHxoQ79pmOt7ZwWmkEN01W7EUTBzlFdtrNzWhPBfLIhNL4rhiwrn7xZ2qhVsu5b3mJ6O9sS3zMKTX8qSSTNol4hL64n6gLSe1LSiUTTP2vRKn01eljrEu+FRgQybUdigkvSGbgiTTwrp2Lrr+yHNbgaV5IjL4DeOgCGelsqtivlXaRwUM5EfmpvtdITPVOpwcqaI4cj+6K8oRrb+bJ1STIUXi5+LKX+FwsrC94NtVuO33CdbfHvI29URq4DlV3RF/0wxIvU9+WiTD5cvT3x4TdhK1RgFHbA41CHadgNu5W/BgDWRKfs).

**Consumables:** Food: Flank au Poivre (crafted; about 17 silver); Potion: Major Frenzy Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 2 gold); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)). (Prices: on one realm's Alliance auction house, November 2026.) The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Notes on the lists:**

- True Pre-BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
- True BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
- Easy Pre-BiS: Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).

---
*Generated by `_reference/data/render_modes.py` on 2026-12-04 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71139; raid numbers: the official wowsims/forever simulator at 496baf7 (client 1.60.1.71139)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 496baf7f1 with game client data 1.60.1.71139 (2026-12-04); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (496baf7). The lists are made again after the raids open on 2026-12-09.*

