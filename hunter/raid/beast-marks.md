# Beast-Marks Hunter — Raid (group)

[Hunter](../README.md) > [Raid (group)](README.md) > Beast-Marks

*Beast Mastery's pet talents with Marksmanship's shot talents (Mortal Shots, Improved Arcane Shot, Careful Aim): a pet build short of 30 Beast Mastery points.* (a hybrid: Beast Mastery/Marksmanship).

**✅ Recommended** for raid (the best hunter spec here, or within 3% of it).

**[Beast-Marks — Raid](../research/raid/builds/beast-marks-ml-raid.md)** (27/22/2) — [open the talent tree](https://talentsforever.com/hunter/60/532000150510122-0053050200502-2-12)

**Points with no effect on a boss:** **Endurance Training** (3) is a tier point for **Bestial Swiftness**; **Intimidation** (1; on trash: command your pet to Stun the target for 3 sec on its next successful attack, which also gains 100% increased critical strike chance) is a tier point for **Frenzy**; **Bestial Swiftness** (1) is needed for **Intimidation**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds); it beat the hand-made build (Marksmanship — Summon Hawk), which stays below as the alternative. A model of the beta, to check at launch.

**Other setups of this spec.** The spec's best build for each other setup, in a full raid:

- With a pet: [Beast Mastery / Marksmanship](../research/raid/builds/bm-mm-raid.md) (22/29/0, 932 DPS in a full raid) — [open the talent tree](https://talentsforever.com/hunter/60/53200005041002-005355010150004--12)

## How to play

<details open>
<summary>The rotation, step by step</summary>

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

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Beast-Marks puts Beast Mastery's pet talents on a Marksmanship shot core and plays the Beast Mastery list exactly, without **Bestial Wrath**: keep **Hunter's Mark** and **Serpent Sting** on the boss, spend the cooldown **Summon Hawk** shares with **Arcane Shot** as hawk, hawk, **Arcane Shot**, and fire **Aimed Shot** whenever it is ready. This is the official simulator's own rotation with hawks (its turret_hawk file; since 2026-11-20, when it beat ours by 2.1% on this build). In a 3-minute raid fight: **Aimed Shot** 23 casts, **Summon Hawk** 20, **Serpent Sting** 12, **Arcane Shot** 10, **Rapid Fire** 1; **Auto Shot** 35% of the damage, the cat's and the hawks' swings 25% (one line in the record), **Aimed Shot** 15%, **Serpent Sting** 12%, the cat's Claw 6%, **Arcane Shot** 3%, the hawks' dives 2.5%. In the same raid it does 975 DPS (975.5), level with the Beast Mastery page's build (975.8).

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

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Beast Mastery | 27 | Deadly Aspects 5, Endurance Training 3 (tier point: needed to reach Bestial Swiftness), Focused Fire 2, Bestial Swiftness 1 (needed for Intimidation), Unleashed Fury 5, Ferocity 5, Summon Hawk 1, Intimidation 1 (tier point: needed to reach Frenzy), Bestial Discipline 2, Frenzy 2 |
| Marksmanship | 22 | Lethal Attacks 5, Improved Stings 3, Careful Aim 5, Improved Arcane Shot 2, Mortal Shots 5, Barrage 2 |
| Survival | 2 | Improved Tracking 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a short check on 2026-11-20 (every one-move and chain-move neighbour raced in a full raid, two rounds; it found +0.99% in 2 moves, above the 0.5% bar: a full search follows) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 975 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 849 | - |
| True Pre-BiS | 975 | +14.9% over Easy Pre-BiS |
| True BiS | 988 | +16.3% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.7.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Beaststalker's Cap](https://www.wowhead.com/forever/item=16677) | Darkmaster Gandling, Scholomance, about 9.8% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150) | quest: Falrin's Vendetta | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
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
| Main hand | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910) | quest: Mapping the Way Forward | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 0.1% less (loses the Beaststalker Armor 3-piece bonus)<br>quest: The Treasure of the Shen'dralar | [Crown of Tyranny](https://www.wowhead.com/forever/item=13359), about 0.8% less (loses the Beaststalker Armor 3-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same<br>quest: In Dreams | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | - |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686), about 0.9% less (loses the Shadowcraft Armor 3-piece bonus)<br>Rattlegore, Scholomance, about 11% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about the same as the 2nd (loses the Shadowcraft Armor 3-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Back | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about 0.5% less<br>dungeon, General Drakkisath, Blackrock Spire | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | Essence of Fire |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530), about 0.9% less (loses the Shadowcraft Armor 3-piece bonus)<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Ghansurok Hide Tunic](https://www.wowhead.com/forever/item=275708), about 1.4% less (loses the Shadowcraft Armor 3-piece bonus)<br>quest: Bait the Beast | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 0.2% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Satyrhide Armbands](https://www.wowhead.com/forever/item=270125), about the same as the 2nd<br>quest: Lethtendris's Web | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 0.3% less (loses the Beaststalker Armor 3-piece bonus)<br>quest: Unfinished Gordok Business | [Gauntlets of Deftness](https://www.wowhead.com/forever/item=22410), about the same as the 2nd (loses the Beaststalker Armor 3-piece bonus)<br>dungeon, Baron Rivendare, Stratholme | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.3% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Warpwood Binding](https://www.wowhead.com/forever/item=18393), about 0.7% less<br>Tendris Warpwood, Dire Maul, about 25% a run | - |
| Legs | [Leggings of Destruction](https://www.wowhead.com/forever/item=18524), about 0.8% less (loses the Beaststalker Armor 3-piece bonus)<br>King Gordok, Dire Maul, about 26% a run | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709), about 1.2% less (loses the Beaststalker Armor 3-piece bonus)<br>Baron Rivendare, Stratholme, about 9.2% a run | - |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about 0.7% less (loses the Shadowcraft Armor 3-piece bonus)<br>Kirtonos the Herald, Scholomance, about 18% a run | [Fleetfoot Greaves](https://www.wowhead.com/forever/item=11627), about 1.0% less (loses the Shadowcraft Armor 3-piece bonus)<br>dungeon, Houndmaster Grebmar, Blackrock Depths | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about 0.4% less<br>quest: Blackmaw Reclamation | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about 0.2% less<br>quest: Blackmaw Reclamation | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.6% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18473), about the same as the 2nd<br>quest: The Greatest Race of Hunters | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18473), about the same as the 2nd<br>quest: The Greatest Race of Hunters | - |
| Main hand | [Barbarous Blade](https://www.wowhead.com/forever/item=18520), about 1.3% less<br>King Gordok, Dire Maul, about 21% a run | [Peacemaker](https://www.wowhead.com/forever/item=18725), about the same as the 2nd<br>dungeon, Magistrate Barthilas, Stratholme | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Stoneshatter](https://www.wowhead.com/forever/item=18388), about 0.2% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Houndmaster's Bow](https://www.wowhead.com/forever/item=11628), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 27% a run | - |

*Hit: ranged 7.9% (cap 8%).*
*Set bonuses on: Shadowcraft Armor (2pc), Beaststalker Armor (2pc), Beaststalker Armor (3pc), Shadowcraft Armor (3pc).*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Beaststalker's Cap](https://www.wowhead.com/forever/item=16677) | Darkmaster Gandling, Scholomance, about 9.8% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150) | quest: Falrin's Vendetta | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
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
| Main hand | [Flameslash Crescent](https://www.wowhead.com/forever/item=280056) | Impaan the Imprisoner, Blackmaw Hold, about 31% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 0.1% less (loses the Beaststalker Armor 3-piece bonus)<br>quest: The Treasure of the Shen'dralar | [Crown of Tyranny](https://www.wowhead.com/forever/item=13359), about 0.8% less (loses the Beaststalker Armor 3-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same<br>quest: In Dreams | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | - |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686), about 0.9% less (loses the Shadowcraft Armor 3-piece bonus)<br>Rattlegore, Scholomance, about 11% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about the same as the 2nd (loses the Shadowcraft Armor 3-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Back | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about 0.5% less<br>dungeon, General Drakkisath, Blackrock Spire | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | Essence of Fire |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530), about 0.9% less (loses the Shadowcraft Armor 3-piece bonus)<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Ghansurok Hide Tunic](https://www.wowhead.com/forever/item=275708), about 1.4% less (loses the Shadowcraft Armor 3-piece bonus)<br>quest: Bait the Beast | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 0.2% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Satyrhide Armbands](https://www.wowhead.com/forever/item=270125), about the same as the 2nd<br>quest: Lethtendris's Web | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 0.3% less (loses the Beaststalker Armor 3-piece bonus)<br>quest: Unfinished Gordok Business | [Gauntlets of Deftness](https://www.wowhead.com/forever/item=22410), about the same as the 2nd (loses the Beaststalker Armor 3-piece bonus)<br>dungeon, Baron Rivendare, Stratholme | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.3% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Warpwood Binding](https://www.wowhead.com/forever/item=18393), about 0.7% less<br>Tendris Warpwood, Dire Maul, about 25% a run | - |
| Legs | [Leggings of Destruction](https://www.wowhead.com/forever/item=18524), about 0.8% less (loses the Beaststalker Armor 3-piece bonus)<br>King Gordok, Dire Maul, about 26% a run | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709), about 1.2% less (loses the Beaststalker Armor 3-piece bonus)<br>Baron Rivendare, Stratholme, about 9.2% a run | - |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about 0.7% less (loses the Shadowcraft Armor 3-piece bonus)<br>Kirtonos the Herald, Scholomance, about 18% a run | [Fleetfoot Greaves](https://www.wowhead.com/forever/item=11627), about 1.0% less (loses the Shadowcraft Armor 3-piece bonus)<br>dungeon, Houndmaster Grebmar, Blackrock Depths | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about 0.4% less<br>quest: Blackmaw Reclamation | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about 0.2% less<br>quest: Blackmaw Reclamation | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.6% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18473), about the same as the 2nd<br>quest: The Greatest Race of Hunters | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18473), about the same as the 2nd<br>quest: The Greatest Race of Hunters | - |
| Main hand | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about the same<br>quest: The Dark Crystal | [Barbarous Blade](https://www.wowhead.com/forever/item=18520), about 1.3% less<br>King Gordok, Dire Maul, about 21% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Stoneshatter](https://www.wowhead.com/forever/item=18388), about 0.2% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Houndmaster's Bow](https://www.wowhead.com/forever/item=11628), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 27% a run | - |

*Hit: ranged 7.8% (cap 8%).*
*Set bonuses on: Shadowcraft Armor (2pc), Beaststalker Armor (2pc), Beaststalker Armor (3pc), Shadowcraft Armor (3pc).*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.6.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 1.0% less<br>quest: The Treasure of the Shen'dralar | [Beastmaster's Cap](https://www.wowhead.com/forever/item=226887), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.1% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Epaulets](https://www.wowhead.com/forever/item=271956) **PvP**, about the same<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about 0.4% less<br>crafted, Leatherworking | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Beastmaster's Tunic](https://www.wowhead.com/forever/item=226886), about 1.5% less<br>Tier 0.5 chain, sold by Deliana | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about the same<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about the same (loses the Beastmaster Armor 2-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about the same as the 2nd (loses the Beastmaster Armor 2-piece bonus)<br>quest: Unfinished Gordok Business | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.3% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.1% less<br>world drop: the auction house | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.8% less (loses the Beastmaster Armor 2-piece bonus)<br>crafted, Leatherworking | [Beaststalker's Boots](https://www.wowhead.com/forever/item=16675), about the same as the 2nd (loses the Beastmaster Armor 2-piece bonus)<br>Nerub'enkan, Stratholme, about 17% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: Mapping the Way Forward | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.2% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 0.9% less<br>auction house | [Riphook](https://www.wowhead.com/forever/item=12653), about 1.3% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 1.0% less<br>quest: The Treasure of the Shen'dralar | [Beastmaster's Cap](https://www.wowhead.com/forever/item=226887), about the same as the 2nd<br>Tier 0.5 chain, sold by Mokvar | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.1% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Darkspear Epaulets](https://www.wowhead.com/forever/item=272106) **PvP**, about the same<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 0.7% less<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about 0.4% less<br>crafted, Leatherworking | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Beastmaster's Tunic](https://www.wowhead.com/forever/item=226886), about 1.5% less<br>Tier 0.5 chain, sold by Mokvar | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about the same<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about the same (loses the Beastmaster Armor 2-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about the same as the 2nd (loses the Beastmaster Armor 2-piece bonus)<br>quest: Unfinished Gordok Business | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.3% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.1% less<br>world drop: the auction house | [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.8% less (loses the Beastmaster Armor 2-piece bonus)<br>crafted, Leatherworking | [Beaststalker's Boots](https://www.wowhead.com/forever/item=16675), about the same as the 2nd (loses the Beastmaster Armor 2-piece bonus)<br>Nerub'enkan, Stratholme, about 17% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: The Dark Crystal | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.2% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 0.9% less<br>auction house | [Riphook](https://www.wowhead.com/forever/item=12653), about 1.3% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

</details>

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Stratholme Militia Shoulderguard](https://www.wowhead.com/forever/item=18742) | world drop: the auction house | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) | world drop: the auction house | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 1.0% less<br>quest: The Treasure of the Shen'dralar | [Dinofrill Casque](https://www.wowhead.com/forever/item=280019), about 1.4% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.1% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686), about 1.1% less<br>Rattlegore, Scholomance, about 11% a run | [Spaulders of the Unseen](https://www.wowhead.com/forever/item=13116), about the same as the 2nd<br>auction house | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about 0.4% less<br>crafted, Leatherworking | [Windserpent Scaled Cloak](https://www.wowhead.com/forever/item=284866), about the same as the 2nd<br>world drop, Arash-ethis, Feralas | Essence of Fire |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 1.6% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | [Icemail Jerkin](https://www.wowhead.com/forever/item=1981), about the same as the 2nd<br>world drop, Cinderscale Warrior, Riverglades | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Satyrhide Armbands](https://www.wowhead.com/forever/item=270125), about the same as the 2nd<br>quest: Lethtendris's Web (Alliance) or Lethtendris's Web (Horde) | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about the same (loses the Beastmaster Armor 2-piece bonus)<br>quest: Unfinished Gordok Business | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Beastmaster Armor 2-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.3% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | *without the auction house:* [Infernal Trickster Leggings](https://www.wowhead.com/forever/item=17754), about 1.6% less<br>Lord Vyletongue, Maraudon, about 25% a run | [Legguards of the Chromatic Defier](https://www.wowhead.com/forever/item=12903), about the same as the 2nd<br>quest (its turn-in comes from the auction house), quest: Legplates of the Chromatic Defier | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.8% less (loses the Beastmaster Armor 2-piece bonus)<br>crafted, Leatherworking | [Beaststalker's Boots](https://www.wowhead.com/forever/item=16675), about the same as the 2nd (loses the Beastmaster Armor 2-piece bonus)<br>Nerub'enkan, Stratholme, about 17% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.7% less<br>Princess Theradras, Maraudon, about 45% a run | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.5% less<br>Princess Theradras, Maraudon, about 45% a run | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: Mapping the Way Forward (Alliance) or The Dark Crystal (Horde) | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.2% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 0.9% less<br>auction house | [Riphook](https://www.wowhead.com/forever/item=12653), about 1.3% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.0.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09)* | crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 0.6% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 0.9% less<br>quest: The Treasure of the Shen'dralar | - |
| Neck | *without the raids:* [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.6% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Epaulets](https://www.wowhead.com/forever/item=271956) **PvP**, about the same<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about 0.3% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about the same as the 2nd<br>crafted, Leatherworking | Essence of Fire |
| Chest | [Beastmaster's Tunic](https://www.wowhead.com/forever/item=226886), about 1.5% less<br>Tier 0.5 chain, sold by Deliana | [Furbolg Rib Protector](https://www.wowhead.com/forever/item=280084), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 47% a run | - |
| Wrist | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about 0.3% less<br>Halycon, Blackrock Spire, about 24% a run | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Hands | *without the raids:* [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 0.1% less<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Mourning Handguards](https://www.wowhead.com/forever/item=279257), about the same as the 2nd<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Warpwood Binding](https://www.wowhead.com/forever/item=18393), about 0.6% less<br>Tendris Warpwood, Dire Maul, about 25% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.2% less<br>world drop: the auction house | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.7% less<br>crafted, Leatherworking | [Timmy's Galoshes](https://www.wowhead.com/forever/item=13402), about the same as the 2nd<br>dungeon, Timmy the Cruel, Stratholme | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: Mapping the Way Forward | [Flameslash Crescent](https://www.wowhead.com/forever/item=280056), about 1.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 31% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Hyper Deluxe Sniper Rifle Mk XVII](https://www.wowhead.com/forever/item=279273), about 0.6% less<br>crafted, Engineering (raid materials: Hyjal Summit and The Barrow Deeps) | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 1.0% less<br>auction house | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Currency: 75 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09)* | crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 0.6% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 0.9% less<br>quest: The Treasure of the Shen'dralar | - |
| Neck | *without the raids:* [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.6% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Darkspear Epaulets](https://www.wowhead.com/forever/item=272106) **PvP**, about the same<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 0.7% less<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about 0.3% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about the same as the 2nd<br>crafted, Leatherworking | Essence of Fire |
| Chest | [Beastmaster's Tunic](https://www.wowhead.com/forever/item=226886), about 1.5% less<br>Tier 0.5 chain, sold by Mokvar | [Furbolg Rib Protector](https://www.wowhead.com/forever/item=280084), about the same as the 2nd<br>Sabella No-Eyes, Blackmaw Hold, about 47% a run | - |
| Wrist | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about 0.3% less<br>Halycon, Blackrock Spire, about 24% a run | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885), about the same as the 2nd<br>Tier 0.5 chain, sold by Mokvar | - |
| Hands | *without the raids:* [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about 0.1% less<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Mourning Handguards](https://www.wowhead.com/forever/item=279257), about the same as the 2nd<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Warpwood Binding](https://www.wowhead.com/forever/item=18393), about 0.6% less<br>Tendris Warpwood, Dire Maul, about 25% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.2% less<br>world drop: the auction house | [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.7% less<br>crafted, Leatherworking | [Timmy's Galoshes](https://www.wowhead.com/forever/item=13402), about the same as the 2nd<br>dungeon, Timmy the Cruel, Stratholme | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: The Dark Crystal | [Flameslash Crescent](https://www.wowhead.com/forever/item=280056), about 1.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 31% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Hyper Deluxe Sniper Rifle Mk XVII](https://www.wowhead.com/forever/item=279273), about 0.6% less<br>crafted, Engineering (raid materials: Hyjal Summit and The Barrow Deeps) | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 1.0% less<br>auction house | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Currency: 75 Tarnished Undermine Reals.*

</details>

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.1% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Shoulders (Shadowcraft Spaulders): the raid items (Neck, Hands) break True Pre-BiS's Beastmaster Armor (2pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Marksman Bands](https://www.wowhead.com/forever/item=18296) | Wildspawn Betrayer, Dire Maul, about 2.8% a run; 4 other creatures there drop it too (1.4%-2.7% a kill) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901) *(a raid reward, from 2026-12-09)* | crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) | world drop: the auction house | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 0.6% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 0.9% less<br>quest: The Treasure of the Shen'dralar | - |
| Neck | *without the raids:* [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.6% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Stratholme Militia Shoulderguard](https://www.wowhead.com/forever/item=18742), about 1.0% less<br>world drop: the auction house | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686), about the same as the 2nd<br>Rattlegore, Scholomance, about 11% a run | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about 0.4% less<br>crafted, Leatherworking | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Furbolg Rib Protector](https://www.wowhead.com/forever/item=280084), about 1.5% less<br>Sabella No-Eyes, Blackmaw Hold, about 47% a run | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about 0.3% less<br>Halycon, Blackrock Spire, about 24% a run | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | *without the raids:* [Mourning Handguards](https://www.wowhead.com/forever/item=279257), about 0.1% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about the same as the 2nd<br>quest: Unfinished Gordok Business | - |
| Waist | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Warpwood Binding](https://www.wowhead.com/forever/item=18393), about 0.6% less<br>Tendris Warpwood, Dire Maul, about 25% a run | - |
| Legs | *without the auction house:* [Wildstalker's Legguards](https://www.wowhead.com/forever/item=273900), about 1.5% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Infernal Trickster Leggings](https://www.wowhead.com/forever/item=17754), about the same as the 2nd<br>Lord Vyletongue, Maraudon, about 25% a run | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.7% less<br>crafted, Leatherworking | [Timmy's Galoshes](https://www.wowhead.com/forever/item=13402), about the same as the 2nd<br>dungeon, Timmy the Cruel, Stratholme | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.7% less<br>Princess Theradras, Maraudon, about 45% a run | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.4% less<br>Princess Theradras, Maraudon, about 45% a run | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: Mapping the Way Forward (Alliance) or The Dark Crystal (Horde) | [Flameslash Crescent](https://www.wowhead.com/forever/item=280056), about 1.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 31% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Hyper Deluxe Sniper Rifle Mk XVII](https://www.wowhead.com/forever/item=279273), about 0.6% less<br>crafted, Engineering (raid materials: Hyjal Summit and The Barrow Deeps) | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 1.0% less<br>auction house | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8.2% (cap 8%).*
*Currency: 75 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl9sFFUX3zMzO3v30K/d3hZYLgUu+wXot2k304H9Pugn7hYjVhMNuijG+MDQzu5Oujt3MzNL6Rv2wZgGo9En/jxoQGwqmMiT4QVjSERf1BjBBx9MHwyaGAkEE/tk7my3nS764APxPMyce/78fnfOPfdkcIBACtLAYRCOQhUacBLgNYB3AOYBaFfoVaR3L7Bz3YSkVOZjgrw3C+lf+1Ajr14G1Mj1WUCdnKum7/0fE+TrWUj/Jg1nK+lTRdTIhVkZ9N1lwAS52MpMkM9moeW9/qb0fjQXPj8EVMnrdUyQH+d60zf7MYYq+eVYZvPgt+/2zIF6bb7nDGiXrO/HFkA55dyBa/M9B0i4TSjCVWVbfrdpGMZI3siPGCOmOWwY+d1G3jAN+Rg2byjaVwpZVM534XZcvwgUU4c9a2KKB1WbB5ZXsYMMQR21YXOPj+sxyRIYH9TIfdE2m6tmndxdMRs+cuxfgF7sWdK7EA81azXuWW7FXo4Y2efTDawfU9luolNlNMZ01FDJ+6MxuoVtxlSmG7uuQBJVcl9QJRVfYab76ZaDznGbC4/Xhdfepz/KXxC1mj2TYwPLqOoixFgcVYT8LMh0ldwS9DG68/C0eDD76WYtcIZLVRHwsuP5QY5tegDHlHDkm37KWBr/lVmHSVPiEnLPYW2FTtFiyfYathvwUuC4FS5c3mzwQPCg6tkrjHy66tRs/iSvWsdtXrdcS4b4Dcuzc2wX9mZ7SJwqx2ISGNW8seMAXWZIqS2bUffpE+xxfISOYo4OYf+S3os9z/s2LzXrdeHycWt6KmId8yYs1+byE5EsKnFUx8fHsq0XfZm99HdB6GArFRlBfVAjt35/Zo2eXK7Jl4IW2aNoUuMv0NOZDX/OEAErsP0dCJG4DoQI9uoWtrNt2Lekp7Bbhow5dXtylUMn8+eBbmUDkZDVhmifuqCFUmB5ARfl8IaUnUo1GOUVO5BHV5/hfkMEfNoJqqIZ8Jrw5elbLh9rBiLkyrEh3JodIApNfKFrqKQ01rofpaoQQZi+CElMHLFqU9xx02r2nLKyoj8BfRvCxSrbEK8JMRXyVCzH5fZx25vhnm1NBI5weeDU7RwvBaKx3G71mdXd7PL5tONONhvc8flETfjhnfKaruu4lSFuuZMtIPlxtjVR5b68HMfssrx101YtpBVujj2L+zL/wzzdjXiXtAuOO9i/sXdJ78auIy2WkAK7l/R1mHyq6Qch3gL0YWcNUkB3UFYKLHdSUpSFt2bfOZbIxFG9qsWy9oMDiyZZIjywm+tkN8q5Qi6ehRX9/Yg+H9EXIvoHEf3SWTBZZ9PQcIoFXtM2N3d2C01iAuNlq+ZLZ2errsns7NaIsz9aEBoOxxHT7I+O0pbVzJsH15aY/pftCUeXRuOfKgqJM1kr5NmtRG9b+q4oKaLQ+M8JuYrflS9zS+RcqARQacsTAtxWbsAdZfIVNRbKYHEONuFGXE/OvAWppVOQ1v8TC+VO4SjJvKEmpR47WS72yncslituOnNayueF7eVQbhbM20pa44XsJ0rsH5Gg2NYequy8/NB59oXP5y4Ux5YNxaPy1+U0hIvYD4WsSj7eeCDyh2PAXijCOByCF6EKDTgBJ7Q/BgBh2N6A)
- True Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl1sFFUU3jMzO3v3UHantwWGS4HLGqBu2s10YBWq2C1GrCYadFGM8YGhne1OujuzmZml9MEEfSIEMdHE8PegQbGpQALRxJAY/HtAYyIJEXwgwdQXNCQSCInWmJiZ7bbTRR98IJ6HmXPPPff77py/DHYRUEAFDt2wC8pQg30A+wHeBZgEoG3hrhDsbgJ2MkWIIrJXMUE++ySt/taBCfL1GVD3J1Ail79TUCbHy+qdRzBBvvo4rf6cwgT5/RCoN0LLzcXqoQJK5MfTgAly7Sw0AL64uVi9nkKJ/PUOoEQOX1JQJG9UUSJnzwSOf36QVq90Ygxlct1UD8czK7p/eC99AMQLk+mjIJ0yrg1OgXDQugUXJtNbSXhhKMB5YXV+g65pWl9ey/dpfbreq2n5DVpe07Xg0atfFKRLApkWTrThGlwyDRSVHa4xPMb9ssl9wx01/QxBGaVefaOHSzDJEhjvlshdp2nW580yuT1n1jzk2DkF7ZiekdsQt9crFe4a9qg569G32aNLWScq2RSRqdAfYzJKKOS9/hhdyVagkklh2zlIokjuOlRQ4nPMdAtduc3aY3LH5VXHbd7T6+cvOpWKOZFjXbOo4jTEWBxFhPzrEBwXyVWHPk7X7Rh37j39TL3iW73FsuPzkuV6fo4tvwdHD+DI5U7KmIqLM4swqQe4hNyxWFOhY7RQNN2aafu86Fv2KHdsXq9x3+F+2TXnGPl42aqY/CleNvaYvGrYRuDi1QzXzLH12J5NkzgVdscCYBTz2tqtdJZBERs2rerRJ9kT+Cjtxxztwc4ZuR3TL3gmL9arVcfmQ8b4WMQ66A4btsmDT0QyLcRRHBoazDZe9BX28n8Fod2No8gIyt0SufrHswv05GxMvndogT2GOtX+BV3NLP1nhgjYANvSghDxa0GIYM9fYQ1bjR0zsoKpwGXQqpoj8xwymTwBdBXrirjMF0Qz6w4dKPqG63OnFHZIyRot+/181PSD1FUnuFdzfD5u+WWn7vOK4wXZN2w+WPedkCvHenBVtosINPGtLKGgSKzRH8Wy4/jh8WlIYmKnURnjlq2K2ePC3Ir+AvRtCBfzbD284jhjIc+oYdnc3GO6E9w1jWHfcmzuW1Uzx4u+U5stt+rE/G3We3zcskfqNW55fLjieGFPuXXbtuzRHm7YIw2g4ONMY7jMvaA5dpuloOvGjUpI69g59hxuzjyMeboB8TZpBhzXsgewfUZOYdvOBktIgakZeREmn657fog3BR3YGgMF6FrKir5hjwQUJcddcO8cS2TiKJ6XYlnz3oFFkywRJuzKoqAag7lCTh6DOf3DiD4Z0aci+kcR/dQx0Flr0dBwivlu3dRXtFYLTWIC4yWj4gWbraW64GRrtUY2O6MBoeFw7NP1zugobVj1vL5tYYjpQ2xjOLokGv9SEEicBbFCnl1F5Kal45ygEIHGf00Eq/jt4KWvjOSFBgAibeyEADeEi3BLGHlNjIXSXTgAy3EZLiFH3wJl5iCo8oOxUG4N7CKZN8VkoMf2lQrtwTsWyxWWHz0SyDcDa0qhXBnQbwiqxAeynwux/0X8QlO7r7Lu9H3n2Rw+n3+/MDhrKOwKfmKOQLiI/TSQFcmny7ZG/nU02AQFGILt8BKUoQZ7Ya/09wDSU+UR)
- True BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl1sFNUX3zMzO3v3UHantwWGS4HL/gP0v2k304FVqGK3GLGaaNBFMcYHhna2O+nuzGZmltIHE/SJEIREE8PXgwbFpoIJRBNDYvDjBY2JJEQwkQRTfUCjkUBItMbE3Nl+bIs++EA8DzPnnnvu73fnfGWwg4AGOnDohF1QhhrsA9gP8AbAOABtiXYlsbsJ2KkUIZrMXsQE+eiDtP5rGybID4dB359AhVz+UkOVnCjrtx/ABPns/bT+fQoT5LdDoN8Qll++1fRDBVTIN2cAE+TaWWgAfPLzYv16ChXy5+uACjlySUOZvFJFhZx9Tzj+8XZav9KOMVTJdVs/Es+s6Pz6zfQBkC+Mp4+Bctq61j8B0kHnJlwYT28l0YWhAOel1fkNpmEYPXkj32P0mGa3YeQ3GHnDNMSj27woKZckMimdbME1uGQSKGo7fGtwhIdlm4eWP2yHGYIqKt3mxgCXYJIlMN6pkDvejNmcM6vk1qzZCJBj+wS0YnpKbUHcXq9UuG+5w/a0R8/mgC5l7ahlU0SlUm+MqaiglA96Y3QlW4FaJoUt5yCJMrnjUUmLzzLTLXTlNmePzT2fVz1/5p5BL3/Wq1TssRzrmEaVJyHG4igj5F8GcVwmVz36MF23Y9S7+/QT9UrodBfLXshLjh+EObb8LhxTwJHL7ZQxHRdnFmHSFLiE3HbYjEJHaKFo+zXbDXkxdNxh7rm8XuOhx8Oyb88y8tGyU7H5Y7xs7bF51XIt4RLULN/OsfXYmk2TOJV2xwQwynlj7VY6zaDJDZtRDeij7BF8kPZijnZh+5TaiulnApsX69Wq5/IBa3SkydrvD1quzcUnIpmU4igPDPRnGy/6Anv+34LQzsZRZATVToVc/f3JeXpyOiZfebTAHkKTGv+ArmeW/j1DE1gf27IAoclvAUIT9twV1rDV2DalapgSLv1O1R6a41DJ+Emgq1hHk8tcQcxk3aN9xdDyQ+6Vog4pOcPlsJcP26FIXXWMBzUv5KNOWPbqIa94gci+5fL+euhFXDnWhauyHUSiiS9UBSVNYY3+KJY9L4yOT0ISEzutygh3XF3OnpBmV/RHoK9BtJhj6+IVzxuJeIYtx+X2Htsf475tDYaO5/LQqdo5Xgy92nS5VcfmbrM+4KOOO1SvcSfggxUviHrKr7uu4w53ccsdagCJj7OtwTIPRHPstkui60atSkTruTn2FG7O3I95ugHxFpkJOK5l/8PWKTWFLTsbLBEFpqbURZh8vB6EEd4EtOHCGGhA11JWDC13SFCUPH/evXMskYmjfF6JZe27BxZNskSUsCuLRDWKuUJOHYdZ/Z0mfbxJn2jS323STx8Hky0sGhpNsdCv2+aKhdVCk5jAeMmqBGJzYanOO7mwWps225sDQqPh2GOa7c2jtGE18+a2+SGm97GN0ehSaPxTSSJxJmKFPLuKqDOWtnOSRiQa/ykhVvFb4mWubMoLFQAybexEADeki3BTGnpJjkXSWTgAy3EZLiHHXgVt6iDo6v9jkdzs20Uyh+Wk0GP7SoVW8Y7FcoXlx44K+bxvTSmSK33mDUlXeF/2Yyn2n0hYmNHuqaw7c895NkfPp98q9E8bCrvET8xRiBax7/qyMvlw2damfx0DNkEBBmA7PAdlqMFe2Kv8NQDND+Uu)

</details>

**Changed in the game since this page's data:**

- Blizzard's hotfixes since 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot, Multi-Shot and Strider Kick cooldowns 1 sec shorter); the simulator has the change since its update of 2026-12-10. Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists.

> **Notes on the lists**
>
> - True Pre-BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
> - True BiS: Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
> - Easy Pre-BiS: Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever).
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The three core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 45% of them.
> The gains were measured on 2026-12-12 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.8% | 14 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +1.8% | 14 |
| Flank au Poivre | +20 Agility (Well Fed), 15 min | +1.4% | 26 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Ground Scorpok Assay**: A Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok). It binds when picked up.
- **Flank au Poivre**: Cooking. The recipe drops in Mount Hyjal.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +0.9% | 34 |
| Major Frenzy Potion | +80 attack power, 30 sec, once a pull | +0.6% | 20 |

<details>
<summary>Where they come from</summary>

- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Major Frenzy Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).

</details>

### Shopping list for one raid night

- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Ground Scorpok Assay (turn-in)
- [ ] 26 × Flank au Poivre
- [ ] 34 × Juju Might (turn-in)
- [ ] 20 × Major Frenzy Potion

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
  - Per hour of raiding: 1 Elixir of the Mongoose, 4 Flank au Poivre, 6 Juju Might, 1 Ground Scorpok Assay.
  - Per boss pull: 1 Major Frenzy Potion.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Flank au Poivre, Juju Might, Ground Scorpok Assay.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Marksmanship — Summon Hawk](../research/raid/builds/mm-hawk-raid.md) (22/29/0, 938 DPS in a full raid) — [open the talent tree](https://talentsforever.com/hunter/60/53200005051001-105355000150004--12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

