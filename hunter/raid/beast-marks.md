# Beast-Marks Hunter — Raid (group)

[Hunter](../README.md) > [Raid (group)](README.md) > Beast-Marks

*Beast Mastery's pet talents with Marksmanship's shot talents (Mortal Shots, Improved Arcane Shot, Careful Aim): a pet build short of 30 Beast Mastery points.* (a hybrid: Beast Mastery/Marksmanship).

**[Beast-Marks — Raid](../research/raid/builds/beast-marks-ml-raid.md)** (27/22/2) — [open the talent tree](https://talentsforever.com/hunter/60/532000150510122-0053050200502-2-12)

**Points with no effect on a boss:** **Endurance Training** (3) is a tier point for **Bestial Swiftness**; **Intimidation** (1; on trash: command your pet to Stun the target for 3 sec on its next successful attack, which also gains 100% increased critical strike chance) is a tier point for **Frenzy**; **Bestial Swiftness** (1) is needed for **Intimidation**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds); it beat the hand-made build (Marksmanship — Summon Hawk), which stays below as the alternative. A model of the beta, to check at launch.

**Other setups of this spec.** The spec's best build for each other setup, in a full raid:

- With a pet: [Beast Mastery / Marksmanship](../research/raid/builds/bm-mm-raid.md) (22/29/0, 922 DPS in a full raid) — [open the talent tree](https://talentsforever.com/hunter/60/53200005041002-005355010150004--12)

## How to play

**Setup, before the pull:** **Call Pet** (your cat) and send it at the boss as the fight starts; it attacks on its own, and the numbers on this page count it out all fight.

**Before the pull:** **Track Beasts**, **Track Demons**, **Track Dragonkin**, **Track Elementals**, **Track Giants**, **Track Humanoids**, **Track Undead**, **Hunter's Mark**, **Aspect of the Hawk**.

**Keep up all fight:** **Aspect of the Hawk**.

**Then press the first one that is ready**, top to bottom:

1. **Hunter's Mark** and **Serpent Sting**: keep them on the target
2. **Summon Hawk** twice, then **Arcane Shot**, in turn, each as it is ready; then from the start again
3. **Aimed Shot**

Between these, **Auto Shot** keeps firing on its own.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Rapid Fire**: a cooldown, use it at the start of the fight and again whenever it is ready (about 1 time a fight)
- Use your trinkets and a potion together with your big cooldowns.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Beast-Marks puts Beast Mastery's pet talents on a Marksmanship shot core and plays the Beast Mastery list exactly, without **Bestial Wrath**: keep **Hunter's Mark** and **Serpent Sting** on the boss, spend the cooldown **Summon Hawk** shares with **Arcane Shot** as hawk, hawk, **Arcane Shot**, and fire **Aimed Shot** whenever it is ready. This is the official simulator's own rotation with hawks (its turret_hawk file; since 2026-11-20, when it beat ours by 2.1% on this build). In a 3-minute raid fight: **Aimed Shot** 23 casts, **Summon Hawk** 20, **Serpent Sting** 12, **Arcane Shot** 10, **Rapid Fire** 1; **Auto Shot** 35% of the damage, the cat's and the hawks' swings 25% (one line in the record), **Aimed Shot** 15%, **Serpent Sting** 12%, the cat's Claw 6%, **Arcane Shot** 3%, the hawks' dives 2.5%. In the same raid it does 964 DPS (964.2), level with the Beast Mastery page's build (964.0).

**Why it works**

- **Hunter's Mark** and **Serpent Sting** come first, each cast only when it is missing from the boss: the mark lasts 2 minutes (2 casts a fight), the sting 15 seconds (12 casts, never refreshed early; 20% stronger with **Improved Stings**). The mark and **Aspect of the Hawk** go up before the pull; **Deadly Aspects** needs the aspect: each **Auto Shot** then has a 10% chance to speed your shots by 30% for 12 seconds.
- **Summon Hawk** and **Arcane Shot** share one cooldown, spent in a fixed order: hawk, hawk, **Arcane Shot**, then again (20 hawks and 10 Arcane Shots a fight, a use about every 6 seconds). A hawk dives for 81 plus 4% of your ranged attack power (rank 4), then attacks for 18 seconds; only 2 can be out, and one every 9 seconds keeps both out nearly all fight.
- **Aimed Shot** whenever it is ready: a 2-second cast on a 6-second cooldown, 23 casts a fight, 10% stronger with 2 points in **Barrage**. **Multi-Shot** shares that cooldown and is switched off for a single target ("Use Multi-Shot").
- From 5 seconds in, every other cooldown as it comes ready: **Rapid Fire** (40% faster attacks for 15 seconds) once, your on-use trinket (the page's sets carry Blackhand's Breadth) and a Major Frenzy Potion. At 27 Beast Mastery points there is no **Bestial Wrath** to time, and **Intimidation** has no line: it only counts toward the points **Frenzy** needs.
- The pet half: **Unleashed Fury** (+15% damage to the cat and the hawks), **Ferocity** (+10% crit to both), **Frenzy** (2 points: a 40% chance of 30% faster attacks for 8 seconds after each pet crit) and **Focused Fire** (+2% to you both while the cat is out). The cat takes a tenth of your attack power and your crit chance, and attacks and uses Claw on its own.

**Caveats**

- Full raid: every raid buff and debuff, the True Pre-BiS list's gear, 3-minute fights. The list has no mana guard: on the simulator's training dummy (your own buffs only), the raid's mana buffs alone (Mana Spring Totem, Mana Tide Totem, Greater Blessing of Wisdom, Judgement of Wisdom) add 18% to this build's damage.
- Keep the cat alive with **Mend Pet**: Forever pets take no stat buffs from players. In the simulator a pet keeps the attack power it took from you when called until it is dismissed (its authors' reading of combat logs), so call it after your buffs are up.
- The pet and the hawks are the simulator's models, unmeasured at 60: since 2026-11-19 a faster pet's swing hits for less, so its damage a second stays the same (fitted to one level-30 combat log), and the hawks' attacks after the dive, which the game files do not describe, are fitted to combat logs.
- Before the pull, turn on the Track for the boss's creature type (**Track Beasts**, Demons, Dragonkin, Elementals, Giants, Humanoids or Undead) and leave it on: **Improved Tracking** adds 2% (2 points here) only while it is up. Against a Mechanical boss no Track counts. The page's numbers are against a Beast, with **Track Beasts** up from the pull.
- Ranks: the list casts the trainer's top ranks, **Serpent Sting** rank 8 and **Aspect of the Hawk** rank 6 (ranks 9 and 7 are class books, not in Forever on the evidence there is; the raids opened on 2026-12-09, after these numbers; their loot is still to be checked for class books). **Hunter's Mark** is rank 4: +90 ranged attack power for every attacker (client 1.60.1.71309; Blizzard's tuning of 2026-12-04 took it from 143).
- Moving: **Auto Shot** and **Aimed Shot** stop while you move; **Arcane Shot**, **Serpent Sting** and **Summon Hawk** are instant. Move right after an **Auto Shot** goes off, as the simulator's walk to its spot does ("Windup close", "Just shot").
- The page's With a pet setup (22/29/0, also with **Summon Hawk**) runs another entry's list: the official turret file with our search's edits of 2026-11-20, which drop the turret file's hawk switch, add a **Summon Hawk** line above 60% mana and put a Major Mana Potion at the end. It plays like this page's list (20 hawks, about 10 Arcane Shots, 23 Aimed Shots a fight) with a second Major Mana Potion.

**When to change it**

- Two or more targets close together: **Multi-Shot** in place of **Aimed Shot** (it hits 3 targets). For a pack, **Volley**: a 6-second channel with no cooldown.
- In the last few seconds, skip the **Serpent Sting** recast: its damage comes over 15 seconds.
- Inside 8 yards your shots and **Auto Shot** stop: step back out. **Summon Hawk** has no minimum range, and the cat keeps attacking meanwhile.
- Short on mana: let **Aimed Shot** go first. In this build's full-raid numbers it does about 1,110 damage for 310 mana, **Arcane Shot** 615 for 190 (30% less since Blizzard's tuning of 2026-12-04), **Serpent Sting** 1,750 for 230.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Beast Mastery | 27 | Deadly Aspects 5, Endurance Training 3 (tier point: needed to reach Bestial Swiftness), Focused Fire 2, Bestial Swiftness 1 (needed for Intimidation), Unleashed Fury 5, Ferocity 5, Summon Hawk 1, Intimidation 1 (tier point: needed to reach Frenzy), Bestial Discipline 2, Frenzy 2 |
| Marksmanship | 22 | Lethal Attacks 5, Improved Stings 3, Careful Aim 5, Improved Arcane Shot 2, Mortal Shots 5, Barrage 2 |
| Survival | 2 | Improved Tracking 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a short check on 2026-11-20 (every one-move and chain-move neighbour raced in a full raid, two rounds; it found +0.99% in 2 moves, above the 0.5% bar: a full search follows) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-08): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 964 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 839; True Pre-BiS 964 (+14.9% over Easy Pre-BiS); True BiS 976 (+16.4% over Easy Pre-BiS).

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
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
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
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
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
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Stratholme Militia Shoulderguard](https://www.wowhead.com/forever/item=18742) | world drop: the auction house, about 100 gold | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) *(otherwise [Infernal Trickster Leggings](https://www.wowhead.com/forever/item=17754), about 1.6% less)* | world drop: the auction house, about 200 gold | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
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

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.0.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.5% less)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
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
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09; otherwise [Raider Gloves](https://www.wowhead.com/forever/item=272099), about as good)* | a raid of 2026-12-09, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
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
*Currency: 75 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.1% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True BiS without PvP rewards** (the set most players can wear now):

This set also differs from True Pre-BiS outside the raid slots, in Shoulders (Shadowcraft Spaulders): the raid items (Neck, Hands) break True Pre-BiS's Beastmaster Armor (2pc), so the set is chosen again around them.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.5% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09; otherwise [Mourning Handguards](https://www.wowhead.com/forever/item=279257), about 0.1% less)* | a raid of 2026-12-09, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) *(otherwise [Wildstalker's Legguards](https://www.wowhead.com/forever/item=273900), about 1.5% less)* | world drop: the auction house, about 200 gold | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) (needs Mithril Tube, Star Ruby, Truesilver Bar x2) |

*Hit: ranged 8.2% (cap 8%).*
*Currency: 75 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl9sFFUX3zMzO3v30K/d3hZYLgUu+wXot2k304H9Pugn7hYjVhMNuijG+MDQzu5Oujt3MzNL6Rv2wZgGo9En/jxoQGwqmMiT4QVjSERf1BjBBx9MHwyaGAmoiX0yd7bbThd98IF4HmbOPX9+vzvnnnsyOEAgBWngMAhHoQoNOAnwCsBbAPMAtCv0KtK7F9i5bkJSKvMxQd6ZhfTPfaiRly8DauT6LKBOzlXT9/6PCfLlLKR/k4azlfSpImrkwqwM+uYyYIJcbGUmyCez0PJef116P5gLn+8DquTVOibI93O96Zv9GEOV/HQss3nw67d75kC9Nt9zBrRL1rdjC6Cccu7AtfmeAyTcJhThqrItv9s0DGMkb+RHjBHTHDaM/G4jb5iGfAybNxTtC4UsKue7cDuuXwSKqcOeNTHFg6rNA8ur2EGGoI7asLnHx/WYZAmMD2rkV9E2m6tmndxdMRs+cuxfgF7sWdK7EA81azXuWW7FXo4Y2efTDawfU9luolNlNMZ01FDJ+6MxuoVtxlSmG7uuQBJV8ougSiq+wkz30y0HneM2Fx6vC6+9T3+UPydqNXsmxwaWUdVFiLE4qgj5WZDpKrkl6CN05+FpcX/2k81a4AyXqiLgZcfzgxzbdB+OKeHIV/2UsTT+K7MOk6bEJeSew9oKnaLFku01bDfgpcBxK1y4vNnggeBB1bNXGPl01anZ/HFetY7bvG65lgzxG5Zn59gu7M32kDhVjsUkMKp5Y8cBusyQUls2o+7Tx9ij+BAdxRwdwv4lvRd7nvVtXmrW68Ll49b0VMQ65k1Yrs3lJyJZVOKojo+PZVsv+iJ74e+C0MFWKjKC+qBGbv3+1Bo9uVyTzwUtsofRpMZfoKczG/6cIQJWYPs7ECJxHQgR7NUtbGfbsG9JT2G3DBlz6vbkKodO5s8D3coGIiGrDdE+dUELpcDyAi7K4Q0pO5VqMMordiCPrj7D/YYI+LQTVEUz4DXhy9O3XD7WDETIlWNDuDU7QBSa+EzXUElprHU/SlUhgjB9EZKYOGLVprjjptXsOWVlRX8A+iaEi1W2IV4TYirkqViOy+3jtjfDPduaCBzh8sCp2zleCkRjud3qM6u72eXzacedbDa44/OJmvDDO+U1XddxK0PccidbQPLjbGuiyn15OY7ZZXnrpq1aSCvcHHsa92X+h3m6G/EuaRccd7B/Y++S3o1dR1osIQV2L+nrMPlE0w9CvAXow84apIDuoKwUWO6kpCgLb82+cyyRiaN6VYtl7fsHFk2yRHhgN9fJbpRzhVw8Cyv6uxF9PqIvRPT3Ivqls2Cyzqah4RQLvKZtbu7sFprEBMbLVs2Xzs5WXZPZ2a0RZ3+0IDQcjiOm2R8dpS2rmTcPri0x/S/bE44ujcY/VhQSZ7JWyLNbid629F1RUkSh8R8TchW/K1/mlsi5UAmg0pYnBLit3IA7yuRLaiyUweIcbMKNuJ6ceQNSS6cgrf8nFsqdwlGSeU1NSj12slzsle9YLFfcdOa0lE8L28uh3CyYt5W0xgvZj5TYPyJBsa09UNl5+YHz7Aufz1woji0bikflr8tpCBex7wpZlXy48UDkD8eAvVCEcTgEz0MVGnACTmh/DABabN5/); True Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl1sFFUU3jMzO3v3UHantwWGS4HLGqBu2s10YBWq2C1GrCYadFGM8YGhne1OujuzmZml9MEEfSIEMdHE8PegQbGpQALRxJAY/HtAYyIJEXwgwdQXNCQS0ERrTMzMdtvpog8+EM/DzLnnnvt9d85fBrsIKKACh27YBWWowT6A/QBvA0wC0LZwVwh2NwE7mSJEEdnLmCCffJRWf+nABPnyDKj7EyiRy98oKJPjZfXOQ5ggX3yYVn9MYYL8fgjUG6Hl5mL1UAEl8v1pwAS5dhYaAJ/dXKxeT6FE/noLUCKHLykokteqKJGzZwLHP99Lq1c6MYYyuW6qh+OZFd3fvZM+AOKFyfRRkE4Z1wanQDho3YILk+mtJLwwFOC8sDq/Qdc0rS+v5fu0Pl3v1bT8Bi2v6Vrw6NUvCtIlgUwLJ9pwDS6ZBorKDtcYHuN+2eS+4Y6afoagjFKvvtHDJZhkCYx3S+Q3p2nW580yuT1n1jzk2DkF7ZiekdsQt9crFe4a9qg569G32aNLWScq2RSRqdAfYzJKKOS9/hhdyVagkklh2zlIokh+daigxOeY6Ra6cpu1x+SOy6uO27yn18+fdyoVcyLHumZRxWmIsTiKCPlXITgukqsOfZSu2zHu3H36qXrFt3qLZcfnJcv1/BxbfheOHsCRy52UMRUXZxZhUg9wCbljsaZCx2ihaLo10/Z50bfsUe7YvF7jvsP9smvOMfLxslUx+RO8bOwxedWwjcDFqxmumWPrsT2bJnEq7I4FwCjmtbVb6SyDIjZsWtWjj7PH8GHajznag50zcjumn/NMXqxXq47Nh4zxsYh10B02bJMHn4hkWoijODQ0mG286Evsxf8KQrsbR5ERlLslcvWPpxfoydmYfOvQAnsEdar9C7qaWfrPDBGwAbalBSHi14IQwZ6/whq2GjtmZAVTgcugVTVH5jlkMnkC6CrWFXGZL4hm1h06UPQN1+dOKeyQkjVa9vv5qOkHqatOcK/m+Hzc8stO3ecVxwuyb9h8sO47IVeO9eCqbBcRaOJrWUJBkVijP4plx/HD49OQxMROozLGLVsVs8eFuRX9CeibEC7m2Xp4xXHGQp5Rw7K5ucd0J7hrGsO+5djct6pmjhd9pzZbbtWJ+dus9/i4ZY/Ua9zy+HDF8cKecuu2bdmjPdywRxpAwceZxnCZe0Fz7DZLQdeNG5WQ1rFz7BncnHkQ83QD4m3SDDiuZfdh+4ycwradDZaQAlMz8iJMPln3/BBvCjqwNQYK0LWUFX3DHgkoSo674N45lsjEUTwvxbLm3QOLJlkiTNiVRUE1BnOFnDwGc/r7EX0yok9F9A8i+qljoLPWoqHhFPPduqmvaK0WmsQExktGxQs2W0t1wcnWao1sdkYDQsPh2KfrndFR2rDqeX3bwhDTB9jGcHRJNP65IJA4C2KFPLuKyE1LxzlBIQKN/5wIVvHbwUtfGckLDQBE2tgJAW4IF+GWMPKKGAulu3AAluMyXEKOvgHKzEFQ5ftjodwa2EUyr4vJQI/tKxXag3cslissP3okkK8G1pRCuTKg3xBUiQ9kPxVi/4v4haZ2T2Xd6XvOszl8PvtuYXDWUNgV/MQcgXAR+2EgK5KPl22N/OtosAkKMATb4QUoQw32wl7p7wEAyuflEA==); True BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl1sFNUX3zMzO3v3UHantwWGS4HL/gP0v2k304FVqGK3GLGaaNBFMcYHhna2O+nuzGZmltIHE/SJEIREE8PXgwbFpoIJRBNDYvDjBY2JJEQwkQRTfUCjkYAmWmNi7mw/tkUffCCeh5lzzz3397tzvjLYQUADHTh0wi4oQw32AewHeA1gHIC2RLuS2N0E7FSKEE1mz2OCfPBeWv+5DRPku8Og70+gQi5/rqFKTpT12/dhgnzyblr/NoUJ8tsh0G8Iy09fa/qhAirkqzOACXLtLDQAPvpxsX49hQr581VAhRy5pKFMXqqiQs6+Ixz/eDOtX2nHGKrkuq0fiWdWdH75evoAyBfG08dAOW1d658A6aBzEy6Mp7eS6MJQgPPS6vwG0zCMnryR7zF6TLPbMPIbjLxhGuLRbV6UlEsSmZROtuAaXDIJFLUdvjU4wsOyzUPLH7bDDEEVlW5zY4BLMMkSGO9UyK/ejNmcM6vk1qzZCJBj+wS0YnpKbUHcXq9UuG+5w/a0R8/mgC5l7ahlU0SlUm+MqaiglA96Y3QlW4FaJoUt5yCJMvnFo5IWn2WmW+jKbc4em3s+r3r+zD2DXv60V6nYYznWMY0qT0KMxVFGyL8I4rhMrnr0Qbpux6h35+nH6pXQ6S6WvZCXHD8Ic2z5HTimgCOX2yljOi7OLMKkKXAJue2wGYWO0ELR9mu2G/Ji6LjD3HN5vcZDj4dl355l5KNlp2LzR3jZ2mPzquVawiWoWb6dY+uxNZsmcSrtjglglPPG2q10mkGTGzajGtCH2UN4P+3FHO3C9im1FdNPBTYv1qtVz+UD1uhIk7XfH7Rcm4tPRDIpxVEeGOjPNl70OfbsvwWhnY2jyAiqnQq5+vvj8/TkdEy+8GiBPYAmNf4BXc8s/XuGJrA+tmUBQpPfAoQm7LkrrGGrsW1K1TAlXPqdqj00x6GS8ZNAV7GOJpe5gpjJukf7iqHlh9wrRR1ScobLYS8ftkORuuoYD2peyEedsOzVQ17xApF9y+X99dCLuHKsC1dlO4hEE5+pCkqawhr9USx7Xhgdn4QkJnZalRHuuLqcPSHNruj3QF+BaDHH1sUrnjcS8QxbjsvtPbY/xn3bGgwdz+WhU7VzvBh6telyq47N3WZ9wEcdd6he407AByteEPWUX3ddxx3u4pY71AASH2dbg2UeiObYbZdE141alYjWc3PsCdycuRfzdAPiLTITcFzL/oetU2oKW3Y2WCIKTE2pizD5aD0II7wJaMOFMdCArqWsGFrukKAoef68e+dYIhNH+bwSy9p3DiyaZIkoYVcWiWoUc4WcOg6z+ltN+niTPtGkv92knz4OJltYNDSaYqFft80VC6uFJjGB8ZJVCcTmwlKdd3JhtTZttjcHhEbDscc025tHacNq5s1t80NM72Ebo9Gl0PjHkkTiTMQKeXYVUWcsbeckjUg0/kNCrOK3xMtc2ZQXKgBk2tiJAG5IF+GmNPSCHIuks3AAluMyXEKOvQza1EHQ1f/HIrnZt4tkDstJocf2lQqt4h2L5QrLjx0V8mnfmlIkV/rMG5Ku8L7sh1LsP5GwMKPdVVl35q7zbI6eT75R6J82FHaJn5ijEC1i3/RlZfL+sq1N/zoGbIICDMB2eAbKUIO9sFf5awDFo+Ut).

**Consumables:** Food: Flank au Poivre (crafted; about 17 silver); Potion: Major Frenzy Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 2 gold); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)). (Prices: on one realm's Alliance auction house, November 2026.) The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Changed in the game since this page's data:**

- Blizzard's hotfixes of 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot and Multi-Shot). No simulator has the change yet; Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists.
- Hunter's Mark is modelled at +60 ranged attack power; the game's rank 4 gives +90 since client 71309. This build reads about 0.7% low (measured once: the page setting with +30 ranged attack power on you, 10,000 fights, seed 1, 964 to 971); the hunter numbers are re-raced next.

**Notes on the lists:**

- True Pre-BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
- True BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
- Easy Pre-BiS: Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).

## Other builds of this spec

- [Marksmanship — Summon Hawk](../research/raid/builds/mm-hawk-raid.md) (22/29/0, 928 DPS in a full raid) — [open the talent tree](https://talentsforever.com/hunter/60/53200005051001-105355000150004--12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-09 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; raid numbers: the official wowsims/forever simulator at 9d41fb0 (client 1.60.1.71309)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

