# Beast-Marks Hunter — Raid (group)

[Hunter](../README.md) > [Raid (group)](README.md) > Beast-Marks

*Beast Mastery's pet talents with Marksmanship's shot talents (Mortal Shots, Improved Arcane Shot, Careful Aim): a pet build short of 30 Beast Mastery points.* (a hybrid: Beast Mastery/Marksmanship).

**[Beast-Marks — Raid](../research/raid/builds/beast-marks-ml-raid.md)** (27/22/2) — [open the talent tree](https://talentsforever.com/hunter/60/532000150510122-0053050200502-2-12)

**Points with no effect on a boss:** **Endurance Training** (3) is a tier point for **Bestial Swiftness**; **Intimidation** (1; on trash: command your pet to Stun the target for 3 sec on its next successful attack, which also gains 100% increased critical strike chance) is a tier point for **Frenzy**; **Bestial Swiftness** (1) is needed for **Intimidation**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds); it beat the hand-made build (Marksmanship — Summon Hawk), which stays below as the alternative. A model of the beta, to check at launch.

**Other setups of this spec.** The spec's best build for each other setup, in a full raid:

- With a pet: [Beast Mastery / Marksmanship](../research/raid/builds/bm-mm-raid.md) (22/29/0, 946 DPS in a full raid) — [open the talent tree](https://talentsforever.com/hunter/60/53200005041002-005355010150004--12)

## How to play

**Before the pull:** **Hunter's Mark**, **Aspect of the Hawk**.

**Keep up all fight:** **Aspect of the Hawk**.

**Then press the first one that is ready**, top to bottom:

1. **Hunter's Mark** and **Serpent Sting**: keep them on the target
2. **Aimed Shot**

Between these, **Auto Shot** keeps firing on its own.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Summon Hawk**: part of the rotation (about 20 times a fight)
- **Arcane Shot**: part of the rotation (about 10 times a fight)
- **Rapid Fire**: a cooldown, use it at the start of the fight and again whenever it is ready (about 1 time a fight)
- Use your trinkets and a potion together with your big cooldowns.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Beast-Marks puts Beast Mastery's pet talents on a Marksmanship shot core and plays the Beast Mastery list exactly, without **Bestial Wrath**: keep **Hunter's Mark** and **Serpent Sting** on the boss, spend the cooldown **Summon Hawk** shares with **Arcane Shot** as hawk, hawk, **Arcane Shot**, and fire **Aimed Shot** whenever it is ready. This is the official simulator's own rotation with hawks (its turret_hawk file; since 2026-11-20, when it beat ours by 2.1% on this build). In a 3-minute raid fight: **Aimed Shot** 23 casts, **Summon Hawk** 20, **Serpent Sting** 12, **Arcane Shot** 10, **Rapid Fire** 1; **Auto Shot** 32% of the damage, the cat's and the hawks' swings 28% (one line in the record), **Aimed Shot** 15%, **Serpent Sting** 12%, the cat's Claw 5%, **Arcane Shot** 5%, the hawks' dives 3%. In the same raid it does 975 DPS (974.8), level with the Beast Mastery page's build (974.6).

**Why it works**

- **Hunter's Mark** and **Serpent Sting** come first, each cast only when it is missing from the boss: the mark lasts 2 minutes (2 casts a fight), the sting 15 seconds (12 casts, never refreshed early; 20% stronger with **Improved Stings**). The mark and **Aspect of the Hawk** go up before the pull; **Deadly Aspects** needs the aspect: each **Auto Shot** then has a 10% chance to speed your shots by 30% for 12 seconds.
- **Summon Hawk** and **Arcane Shot** share one cooldown, spent in a fixed order: hawk, hawk, **Arcane Shot**, then again (20 hawks and 10 Arcane Shots a fight, a use about every 6 seconds). A hawk dives for 108 plus 5% of your ranged attack power, then attacks for 18 seconds; only 2 can be out, and one every 9 seconds keeps both out nearly all fight.
- **Aimed Shot** whenever it is ready: a 2-second cast on a 6-second cooldown, 23 casts a fight, 10% stronger with 2 points in **Barrage**. **Multi-Shot** shares that cooldown and is switched off for a single target ("Use Multi-Shot").
- From 5 seconds in, every other cooldown as it comes ready: **Rapid Fire** (40% faster attacks for 15 seconds) once, your on-use trinket (the page's sets carry Blackhand's Breadth) and a Major Frenzy Potion. At 27 Beast Mastery points there is no **Bestial Wrath** to time, and **Intimidation** has no line: it only counts toward the points **Frenzy** needs.
- The pet half: **Unleashed Fury** (+15% damage to the cat and the hawks), **Ferocity** (+10% crit to both), **Frenzy** (2 points: a 40% chance of 30% faster attacks for 8 seconds after each pet crit) and **Focused Fire** (+2% to you both while the cat is out). The cat takes a tenth of your attack power and your crit chance, and attacks and uses Claw on its own.

**Caveats**

- Full raid: every raid buff and debuff, the True Pre-BiS list's gear, 3-minute fights. The list has no mana guard: on the simulator's training dummy (your own buffs only), the raid's mana buffs alone (Mana Spring Totem, Mana Tide Totem, Greater Blessing of Wisdom, Judgement of Wisdom) add 18% to this build's damage.
- Keep the cat alive with **Mend Pet**: Forever pets take no stat buffs from players. In the simulator a pet keeps the attack power it took from you when called until it is dismissed (its authors' reading of combat logs), so call it after your buffs are up.
- The pet and the hawks are the simulator's models, unmeasured at 60: since 2026-11-19 a faster pet's swing hits for less, so its damage a second stays the same (fitted to one level-30 combat log), and the hawks' attacks after the dive, which the game files do not describe, are fitted to combat logs.
- Track the boss's creature type: **Improved Tracking** (2 points here) adds 2% only against the tracked type; the simulator's boss is an Elemental.
- Ranks: the list casts the trainer's top ranks, **Serpent Sting** rank 8 and **Aspect of the Hawk** rank 6 (ranks 9 and 7 are class books, not in Forever on the evidence there is; checked again when the raids open on 2026-12-09). For **Hunter's Mark** the simulator uses rank 3's +98 ranged attack power, as the client data it reads lists rank 4 lower; the beta tooltip (build 70753) reads rank 4 +143. Cast whichever rank your tooltip shows higher.
- Moving: **Auto Shot** and **Aimed Shot** stop while you move; **Arcane Shot**, **Serpent Sting** and **Summon Hawk** are instant. Move right after an **Auto Shot** goes off, as the simulator's walk to its spot does ("Windup close", "Just shot").
- The page's With a pet setup (22/29/0, also with **Summon Hawk**) runs another entry's list: the official turret file with our search's edits of 2026-11-20, which drop the turret file's hawk switch, add a **Summon Hawk** line above 60% mana and put a Major Mana Potion at the end. It plays like this page's list (20 hawks, 9 Arcane Shots, 23 Aimed Shots a fight) with a second Major Mana Potion: 946 DPS there.

**When to change it**

- Two or more targets close together: **Multi-Shot** in place of **Aimed Shot** (it hits 3 targets). For a pack, **Volley**: a 6-second channel with no cooldown.
- In the last few seconds, skip the **Serpent Sting** recast: its damage comes over 15 seconds.
- Inside 8 yards your shots and **Auto Shot** stop: step back out. **Summon Hawk** has no minimum range, and the cat keeps attacking meanwhile.
- Short on mana: let **Aimed Shot** go first. In this build's full-raid numbers it does about 1,160 damage for 310 mana, **Arcane Shot** 830 for 190, **Serpent Sting** 1,640 for 230.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Beast Mastery | 27 | Deadly Aspects 5, Endurance Training 3 (tier point: needed to reach Bestial Swiftness), Focused Fire 2, Bestial Swiftness 1 (needed for Intimidation), Unleashed Fury 5, Ferocity 5, Summon Hawk 1, Intimidation 1 (tier point: needed to reach Frenzy), Bestial Discipline 2, Frenzy 2 |
| Marksmanship | 22 | Lethal Attacks 5, Improved Stings 3, Careful Aim 5, Improved Arcane Shot 2, Mortal Shots 5, Barrage 2 |
| Survival | 2 | Improved Tracking 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a short check on 2026-11-20 (every one-move and chain-move neighbour raced in a full raid, two rounds; it found +0.99% in 2 moves, above the 0.5% bar: a full search follows), under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 975 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 857; True Pre-BiS 975 (+13.8% over Easy Pre-BiS); True BiS 984 (+14.9% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.7.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Beaststalker's Cap](https://www.wowhead.com/forever/item=16677) | Darkmaster Gandling, Scholomance, about 9.8% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150) | quest: Falrin's Vendetta | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211) | Halycon, Blackrock Spire, about 24% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Beaststalker's Gloves](https://www.wowhead.com/forever/item=16676) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Beaststalker's Pants](https://www.wowhead.com/forever/item=16678) | Baron Rivendare, Stratholme, about 9.8% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Main hand | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910) | quest: Mapping the Way Forward | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: ranged 7.9% (cap 8%).*
*Set bonuses on: Shadowcraft Armor (2pc), Beaststalker Armor (2pc), Beaststalker Armor (3pc), Shadowcraft Armor (3pc).*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Beaststalker's Cap](https://www.wowhead.com/forever/item=16677) | Darkmaster Gandling, Scholomance, about 9.8% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150) | quest: Falrin's Vendetta | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211) | Halycon, Blackrock Spire, about 24% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Beaststalker's Gloves](https://www.wowhead.com/forever/item=16676) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Beaststalker's Pants](https://www.wowhead.com/forever/item=16678) | Baron Rivendare, Stratholme, about 9.8% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Main hand | [Flameslash Crescent](https://www.wowhead.com/forever/item=280056) | Impaan the Imprisoner, Blackmaw Hold, about 31% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Hit: ranged 7.8% (cap 8%).*
*Set bonuses on: Shadowcraft Armor (2pc), Beaststalker Armor (2pc), Beaststalker Armor (3pc), Shadowcraft Armor (3pc).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.6.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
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
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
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
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Stratholme Militia Shoulderguard](https://www.wowhead.com/forever/item=18742) | world drop: the auction house, about 100 gold | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) *(otherwise [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673), about as good)* | world drop: the auction house, about 200 gold | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.0.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.5% less)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09; otherwise [Theramore Gloves](https://www.wowhead.com/forever/item=271948), about as good)* | a raid of 2026-12-09, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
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
*Currency: 75 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.5% less)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09; otherwise [Theramore Gloves](https://www.wowhead.com/forever/item=271948), about as good)* | a raid of 2026-12-09, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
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
*Currency: 75 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.1% DPS on the same fights): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True BiS without PvP rewards** (the set most players can wear now):

This set also differs from True Pre-BiS outside the raid slots, in Shoulders (Shadowcraft Spaulders): the raid items (Neck, Hands) break True Pre-BiS's Beastmaster Armor (2pc), so the set is chosen again around them.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.5% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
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

*Hit: ranged 8.2% (cap 8%).*
*Currency: 75 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVU1sG0UU9ptdr8evIXEmbutO03RqVDBWYm02GJrwY7sSECGBChYqQhyyTdbeVeydyLsm7a3kACgKEoJTQw9UFBRFBImeql4qoUoULoAQhQOHKgcESIgoBSR8QrvOj2PBgUPFO8zP9977vjezMzs4SCEBKRCQgSmwYQ7OA7wB8B7ACgDrCb0k8J4AfmkfpQmFexijHyxA6rcBVOlra4AqvbEAqNGLdurOIxijXy9A6s8AeLeaWiqiSi8vBEHfrwHG6IftzBj9bAHa3htvBd5PFsP2Y0CFvlnHGP1xsT91K4kRVOivZ9KHM99e6lsE5fpK3zKoH5k/lFaBLDkbcH2l7yQNy4QiXCNH82OGruujeT0/qo8axoiu58f0vG7oQTNi3CTqV4Suk5U47sc4j2E0o9I/ZJqihuqIYXg7sEY3d2DdQ4HJVejHvpbWg3iqWauJhulWra2I0XGPHeBJTGR7qcbIRIRrqCLJexMRdoQfxkS6F3uuQBwV+rtkJBHdUWacp/Ce9D6MGwFE6R2Hbw/YU/wJfJRNYI4NY7Kl9WPfC54lys16Xbpi0pyf7UBLjWnTtUTZlj7SdRJFZXKylG137GX+0n8lYZl2KnKKWkal3/317J5xfKvMLyUr8sfRYPq/sKfSB/5ZoYOswB/rYuiI62Lo4N4t4Rg/igMtLYG9QUjJqVszuxoaXXkf2BAf7Ah5plnznZEwJIoK/SbJJCuUfbPhC1kRvm2JilO1/QlRtXzhS1E/J7w56Yt5x7dl0xc16TluVZiuKDV9GWrl+DAOZQcpYbEvNBVJQuXt41K2pfTD9HWIY+y0WZsVjptSshfJzoz9DOwdCCe7asOiJuVsqFM1HVdYr1iNc6JhmdO+I13hO3UrJ8q+nBPztlOzgrSdau73xLzjzjTnhOOJ6Zr0LCEbotF0XcetDgvTnWkTBYuzzGlbeLb0xRmrIhuWmDdroax0c/w5HE8/jHk2hrhJtzccj/N7sb+l9WLP6bZKKIG9LW0fxp9uen7ItwoD2L0HCWDHGS/7pjsTSFRkY0/dOR5LR1G5pkYM3v01WXjb/EbTMg53f0YWxxhGK2bNC5zdZ2hPZvcx6nAmOytl4SUeNYxk55Vvo0beeHLv2tlD/MHwB6Cy6KeE0CgPFoEiO0S1bWTgCklQwqK/xIJZdDPojCMdG8YCAoW1PSHBT+QmbJCZV5VIaJniIhzCg7ifLr8NidYSpLQHIqFtFKZo+nUlHowj5yvF/qCPRHLFQ8sXAvu8cKwS2q2CcZukVFHIXiWR/8X84vbortp9a3dNZzxsn79cLG0Bxang3bwA4SRyu5BV6NWDJzueVx1OQBEm4RS8CDbMwVk4S/4eANa6hhg=); True Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVV2IG1UUzpmZzNycbpPZu2k7vf27jVRj2A2zU6Pt+pOkoC6CUg1SER867k6SocncJTNx2wehPllK7YOCtKUPigrLagstCqUgxZ+HKoKFYvWh0LK+VCm4bBU0IshM9icb9MGH4nmYe893zvm+c+/cO4ObCehgAIcs7Ic6TMFhgCMA7wDMANCBKCqF0V3APlxDiC6zV1Ejn36SMn4ZQo18eRaMIxoq5Oo3OqrkdN248zBq5IuPU8aPSdTI78fBuBUht9cax0uokB/OAGrk+jnoEnx2e61xI4kK+ettQIWcuKKjTN5ookLOnQ0T//wgZVxLYwxVcsMxTsQzm7LfvZs6CvKlmdQpUD6yr5dnQTrmzsOlmdQeEjUMJbgobSvstEzTHC2YhVFz1LJGTLOw0yyYlhk+RqzLknJFInPSTALXYYJpGM8q5DeRIaiiMmJZ/jKskoVl2PSRY3oWBjHVUQcQ97YbDd6yvZqzmDG626frWRr1XJKoVBqLMRUVlAr+WIxuYZtQzyRx4DwkUCa/Cirp8WVlypiBazNrMGGFECF3XLY0oU+yx/EROoZ5OozpjjqIqed9h1fazabw+Lg9faAHLbcmbM/hlboIkMxJcZTHx8u57kBfYi/+VxKa7ZYiI6hmFfL9H8+smicW2/xW0BJ7DC1q/gu7kVn/zwo9ZEX2aB9DT14fQw/3Sgvb2TYc6qg6JsOUstt0Jlc0VDLzHtCtbHNPytPtRuCORClxlMnVNBW0WAnsVsBFlQd1h1fdWj0Y4zUn4IHgzUPcnxIBn3aDumgHvCF816tx2+PldiAirTwbxq25zUSi2teqgpKusO5xqdSFCKLyOUigts9uHOCuZ8i509KyR38C+hZEzoraMG8IcSDSqdmux51XnNYh3nLsicAVHg/cppPnlUBM8em623DCsuVu7vP5tOtNtqe46/OJhvAdLlq81fY816sNc9ub7BKFi3PsiTr36yLgLztV0XL4tN2IZIWXZ8/i7sxDWKA7ERfI0objDnYPDnbUJA7s66pEEpjsqGsw8VTbDyK+WRjC/j3Qge6grBLY3mQoURWtVX3nmZaJo3xRiVms/23S6LYFrbZjbep/jTSBGsardsMPg/1naFVl/zHqCaZ7O6XRJR61rHTvle+iVsF6YvXa6YPsgegDoND455JE4ixcBPLcVqIuIUPnJZ1INP6zFnrxhXCwtvRsGA0JZNqNRAS3pMswL02+Jsciy5aOwkbcgOvIqTdB7xwDQ70/Ftl8cT/JvC4nwnnscLU0GI6xWL608dTJ0L4qbq9Gdq1o3ZQMhRdzF6TY/2JBaWl2V+3eM3dNZ3f0fO79UnkRKO0P/6AnIXJiN4s5mVzYsKfnR2vCLijBOOyFF6AOU3AQDkp/DwBZj4yp); True BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVV2IG9UXz5mZzNycbpPZu2k7vf26zZ/+jWE3zE6NtutHkoK6CEo1SEV86Lg7SYYmc5fMxG0fhPpkKbWCgrSlD4oKy2qFFoVSkKK+VBEsFKtgoWX1oYrislXQiCAz2Y9s0Acfiudh7j2/c87vd+6de2dwMwEdDOCQhf1Qhyk4DHAE4HWAGQA6EEWlMLoL2DtrCNFl9jxq5MMPUsbPQ6iR714G44iGCrnyuY4qOV03bt2LGvnk/ZTxbRI18ttxMG6GyE/f6MbxEirk6zOAGrl2FroEH/241rieRIX8+RqgQk5c1lEmLzVRIWffCxP/eDtlXE1jDFVy3TFOxDObsl++kToK8sWZ1ClQ3rWvlWdBOubOw8WZ1B4SNQwluCBtK+y0TNMcLZiFUXPUskZMs7DTLJiWGT5GrEuSclkic9JMAtdhgmkYzyrkV5EhqKIyYln+MqyShWXY9JFjehYGMdVRBxD3thsN3rK9mrOYMbrbp+tZGvVckqhUGosxFRWUCv5YjG5hm1DPJHHgHCRQJr8IKunxZWXKmIFrM2swYYUQIbdctjShD7MH8T46hnk6jOmOOoipJ32HV9rNpvD4uD19oActtyZsz+GVugiQzElxlMfHy7nuQJ9hT/9bEprtliIjqGYV8tXvj62aJxbb/ELQEnsALWr+A7uRWf/3Cj1kRXZ/H0NPXh9DD/dKC9vZNhzqqDomw5Sy23QmVzRUMvMm0K1sc0/Ko+1G4I5EKXGUyZU0FbRYCexWwEWVB3WHV91aPRjjNSfggeDNQ9yfEgGfdoO6aAe8IXzXq3Hb4+V2ICKtPBvGrbnNRKLaZ6qCkq6w7nGp1IUIovI5SKC2z24c4K5nyLnT0rJHvwf6KkTOitowbwhxINKp2a7Hneec1iHecuyJwBUeD9ymk+eVQEzx6brbcMKy5W7u8Pm06022p7jr84mG8B0uWrzV9jzXqw1z25vsEoWLc+yJOvfrIuDPOlXRcvi03YhkhZdnj+PuzD1YoDsRF8jShuMO9j8c7KhJHNjXVYkkMNlR12DikbYfRHyzMIT9e6AD3UFZJbC9yVCiKlqr+s4zLRNH+YISs1j/26TRbQtabcfa1P8aaQI1jFfthh8G+8/Qqsr+Y9QTTPd2SqNLPGpZ6d4r30WtgvXQ6rXTu9ld0QdAofGPJYnEWbgI5LmtRF1Chs5JOpFo/Act9OIL4WBt6dkwGhLItBuJCG5Kl2BemnxBjkWWLR2FjbgB15FTr4DeOQaGemcssvnifpJ5UU6E89jhamkwHGOxfGnjqZOhfVrcXo3satG6IRkKL+bOS7H/xILS0uy22v/P3Dad3dHzibdK5UWgtD/8g56EyIndKOZkcn7Dnp4frQm7oATjsBeegjpMwUE4KP01ACh0jMY=).

**Consumables:** Food: Flank au Poivre (crafted; about 17 silver); Potion: Major Frenzy Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 2 gold); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)). (Prices: on one realm's Alliance auction house, November 2026.) The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Changed in the game since this page's data:**

- This simulator build plays pets without melee crits, as the game did until Blizzard's fix of 2026-11-25, so the pet's share (29% of this build's damage here) reads low.
- Blizzard fixed Summoned Hawks' crit chance on 2026-11-25 (about 5% too low before): this build may read slightly low here.

**Notes on the lists:**

- True Pre-BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
- True BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
- Easy Pre-BiS: Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).

## Other builds of this spec

- [Marksmanship — Summon Hawk](../research/raid/builds/mm-hawk-raid.md) (22/29/0, 954 DPS in a full raid) — [open the talent tree](https://talentsforever.com/hunter/60/53200005051001-105355000150004--12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

