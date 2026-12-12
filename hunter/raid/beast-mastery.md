# Beast Mastery Hunter — Raid (group)

[Hunter](../README.md) > [Raid (group)](README.md) > Beast Mastery

**✅ Recommended** for raid (the best hunter spec here, or within 3% of it).

**[Beast Mastery — Raid](../research/raid/builds/beast-mastery-ml-raid.md)** (31/20/0) — [open the talent tree](https://talentsforever.com/hunter/60/5320001505101251-00530502005--12)

**Points with no effect on a boss:** **Endurance Training** (3) is a tier point for **Bestial Swiftness**; **Bestial Swiftness** (1) is needed for **Intimidation**; **Intimidation** (1; on trash: command your pet to Stun the target for 3 sec on its next successful attack, which also gains 100% increased critical strike chance) is needed for **Bestial Wrath**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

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

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Beast Mastery in a raid shoots from range with its cat out: keep **Hunter's Mark** and **Serpent Sting** on the boss, spend the cooldown **Summon Hawk** shares with **Arcane Shot** as hawk, hawk, **Arcane Shot**, fire **Aimed Shot** whenever it is ready, and use **Bestial Wrath** and **Rapid Fire** as they come up. This is the official simulator's own rotation with hawks (its turret_hawk file; since 2026-11-20, when it beat ours by 2.1% on this build). In a 3-minute raid fight: **Aimed Shot** 23 casts, **Summon Hawk** 20, **Serpent Sting** 12, **Arcane Shot** 10, **Bestial Wrath** 2, **Rapid Fire** 1; **Auto Shot** 34% of the damage, the cat's and the hawks' swings 28% (one line in the record), **Aimed Shot** 13%, **Serpent Sting** 12%, the cat's Claw 6%, **Arcane Shot** 3%, the hawks' dives 2.5%. 976 DPS in a full raid.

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

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Beast Mastery | 31 | Deadly Aspects 5, Endurance Training 3 (tier point: needed to reach Bestial Swiftness), Focused Fire 2, Bestial Swiftness 1 (needed for Intimidation), Unleashed Fury 5, Ferocity 5, Summon Hawk 1, Intimidation 1 (needed for Bestial Wrath), Bestial Discipline 2, Frenzy 5, Bestial Wrath 1 |
| Marksmanship | 20 | Lethal Attacks 5, Improved Stings 3, Careful Aim 5, Improved Arcane Shot 2, Mortal Shots 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-10-16 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 976 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 860 | - |
| True Pre-BiS | 976 | +13.5% over Easy Pre-BiS |
| True BiS | 982 | +14.3% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.5.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421) | quest: The Treasure of the Shen'dralar | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686) | Rattlegore, Scholomance, about 11% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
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
| Main hand | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910) | quest: Mapping the Way Forward | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Beaststalker's Cap](https://www.wowhead.com/forever/item=16677), about 0.6% less<br>Darkmaster Gandling, Scholomance, about 9.8% a run | [Crown of Tyranny](https://www.wowhead.com/forever/item=13359), about the same as the 2nd<br>dungeon, Balnazzar, Stratholme | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.4% less<br>dungeon, Immol'thar, Dire Maul | [Sentinel's Medallion](https://www.wowhead.com/forever/item=19538) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708), about the same<br>Cannon Master Willey, Stratholme, about 16% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about the same as the 2nd<br>dungeon, Balnazzar, Stratholme | - |
| Back | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about 0.4% less<br>dungeon, General Drakkisath, Blackrock Spire | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | Essence of Fire |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 0.2% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | [Beaststalker's Tunic](https://www.wowhead.com/forever/item=16674), about 0.5% less<br>General Drakkisath, Blackrock Spire, about 10% a run | - |
| Wrist | [Satyrhide Armbands](https://www.wowhead.com/forever/item=270125), about the same<br>quest: Lethtendris's Web | [Crypt Demon Bracers](https://www.wowhead.com/forever/item=12112), about 0.3% less<br>quest: Incendius! | - |
| Hands | [Voone's Vice Grips](https://www.wowhead.com/forever/item=13963), about the same<br>quest: Maxwell's Mission | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about the same as the 2nd<br>quest: Unfinished Gordok Business | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.2% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Warpwood Binding](https://www.wowhead.com/forever/item=18393), about the same as the 2nd<br>Tendris Warpwood, Dire Maul, about 25% a run | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.2% less<br>The Beast, Blackrock Spire, about 17% a run | [Leggings of Destruction](https://www.wowhead.com/forever/item=18524), about the same as the 2nd<br>King Gordok, Dire Maul, about 26% a run | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 0.6% less<br>Rattlegore, Scholomance, about 17% a run | [Beaststalker's Boots](https://www.wowhead.com/forever/item=16675), about the same as the 2nd<br>Nerub'enkan, Stratholme, about 17% a run | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about 0.1% less<br>quest: Blackmaw Reclamation | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about 0.3% less<br>quest: Blackmaw Reclamation | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18473), about the same as the 2nd<br>quest: The Greatest Race of Hunters | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18473), about the same as the 2nd<br>quest: The Greatest Race of Hunters | - |
| Main hand | [Dreadforge Retaliator](https://www.wowhead.com/forever/item=11931), about 1.2% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Barbarous Blade](https://www.wowhead.com/forever/item=18520), about the same as the 2nd<br>King Gordok, Dire Maul, about 21% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Stoneshatter](https://www.wowhead.com/forever/item=18388), about the same<br>dungeon, Prince Tortheldrin, Dire Maul | [Houndmaster's Bow](https://www.wowhead.com/forever/item=11628), about 0.2% less<br>Houndmaster Grebmar, Blackrock Depths, about 27% a run | - |

*Hit: ranged 7.6% (cap 8%).*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421) | quest: The Treasure of the Shen'dralar | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686) | Rattlegore, Scholomance, about 11% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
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
| Main hand | [Flameslash Crescent](https://www.wowhead.com/forever/item=280056) | Impaan the Imprisoner, Blackmaw Hold, about 31% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Riphook](https://www.wowhead.com/forever/item=12653) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Beaststalker's Cap](https://www.wowhead.com/forever/item=16677), about 0.6% less<br>Darkmaster Gandling, Scholomance, about 9.8% a run | [Crown of Tyranny](https://www.wowhead.com/forever/item=13359), about the same as the 2nd<br>dungeon, Balnazzar, Stratholme | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.4% less<br>dungeon, Immol'thar, Dire Maul | [Scout's Medallion](https://www.wowhead.com/forever/item=19534) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708), about the same<br>Cannon Master Willey, Stratholme, about 16% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about the same as the 2nd<br>dungeon, Balnazzar, Stratholme | - |
| Back | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about 0.4% less<br>dungeon, General Drakkisath, Blackrock Spire | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | Essence of Fire |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 0.2% less<br>General Drakkisath, Blackrock Spire, about 9.9% a run | [Beaststalker's Tunic](https://www.wowhead.com/forever/item=16674), about 0.5% less<br>General Drakkisath, Blackrock Spire, about 10% a run | - |
| Wrist | [Satyrhide Armbands](https://www.wowhead.com/forever/item=270125), about the same<br>quest: Lethtendris's Web | [Crypt Demon Bracers](https://www.wowhead.com/forever/item=12112), about 0.3% less<br>quest: Disharmony of Fire | - |
| Hands | [Voone's Vice Grips](https://www.wowhead.com/forever/item=13963), about the same<br>quest: Warlord's Command | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about the same as the 2nd<br>quest: Unfinished Gordok Business | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.2% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Warpwood Binding](https://www.wowhead.com/forever/item=18393), about the same as the 2nd<br>Tendris Warpwood, Dire Maul, about 25% a run | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.2% less<br>The Beast, Blackrock Spire, about 17% a run | [Leggings of Destruction](https://www.wowhead.com/forever/item=18524), about the same as the 2nd<br>King Gordok, Dire Maul, about 26% a run | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 0.6% less<br>Rattlegore, Scholomance, about 17% a run | [Beaststalker's Boots](https://www.wowhead.com/forever/item=16675), about the same as the 2nd<br>Nerub'enkan, Stratholme, about 17% a run | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about 0.1% less<br>quest: Blackmaw Reclamation | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about 0.3% less<br>quest: Blackmaw Reclamation | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Dreadforge Retaliator](https://www.wowhead.com/forever/item=11931), about 1.2% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Barbarous Blade](https://www.wowhead.com/forever/item=18520), about the same as the 2nd<br>King Gordok, Dire Maul, about 21% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Stoneshatter](https://www.wowhead.com/forever/item=18388), about the same<br>dungeon, Prince Tortheldrin, Dire Maul | [Houndmaster's Bow](https://www.wowhead.com/forever/item=11628), about 0.2% less<br>Houndmaster Grebmar, Blackrock Depths, about 27% a run | - |

*Hit: ranged 7.5% (cap 8%).*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.2.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 1.0% less<br>quest: The Treasure of the Shen'dralar | [Beastmaster's Cap](https://www.wowhead.com/forever/item=226887), about 1.3% less<br>Tier 0.5 chain, sold by Deliana | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.1% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Epaulets](https://www.wowhead.com/forever/item=271956) **PvP**, about the same<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 0.1% less<br>Baron Rivendare, Stratholme, about 14% a run | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about 0.4% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Beastmaster's Tunic](https://www.wowhead.com/forever/item=226886), about 1.5% less<br>Tier 0.5 chain, sold by Deliana | [Icemail Jerkin](https://www.wowhead.com/forever/item=1981), about the same as the 2nd<br>world drop, Cinderscale Warrior, Riverglades | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about the same (loses the Beastmaster Armor 3-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about the same (loses the Beastmaster Armor 3-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 0.2% less (loses the Beastmaster Armor 3-piece bonus)<br>quest: Unfinished Gordok Business | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.3% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.2% less<br>world drop: the auction house | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.9% less (loses the Beastmaster Armor 3-piece bonus)<br>crafted, Leatherworking | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: Mapping the Way Forward | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.3% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 1.0% less<br>auction house | [Riphook](https://www.wowhead.com/forever/item=12653), about 1.4% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 1.0% less<br>quest: The Treasure of the Shen'dralar | [Beastmaster's Cap](https://www.wowhead.com/forever/item=226887), about 1.3% less<br>Tier 0.5 chain, sold by Mokvar | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.1% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Darkspear Epaulets](https://www.wowhead.com/forever/item=272106) **PvP**, about the same<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 0.7% less<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 0.1% less<br>Baron Rivendare, Stratholme, about 14% a run | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about 0.4% less<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Beastmaster's Tunic](https://www.wowhead.com/forever/item=226886), about 1.5% less<br>Tier 0.5 chain, sold by Mokvar | [Icemail Jerkin](https://www.wowhead.com/forever/item=1981), about the same as the 2nd<br>world drop, Cinderscale Warrior, Riverglades | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about the same (loses the Beastmaster Armor 3-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about the same (loses the Beastmaster Armor 3-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 0.2% less (loses the Beastmaster Armor 3-piece bonus)<br>quest: Unfinished Gordok Business | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.3% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.2% less<br>world drop: the auction house | [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.9% less (loses the Beastmaster Armor 3-piece bonus)<br>crafted, Leatherworking | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: The Dark Crystal | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.3% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 1.0% less<br>auction house | [Riphook](https://www.wowhead.com/forever/item=12653), about 1.4% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

</details>

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Bone Golem Shoulders](https://www.wowhead.com/forever/item=18686) | Rattlegore, Scholomance, about 11% a run | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Beastmaster's Gauntlets](https://www.wowhead.com/forever/item=226883) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736) | world drop: the auction house | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Beastmaster's Treads](https://www.wowhead.com/forever/item=226881) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023) | The Razza, Feralas, about 3.3% a kill | [Sniper Scope](https://www.wowhead.com/forever/item=10548) |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about 1.0% less<br>quest: The Treasure of the Shen'dralar | [Dinofrill Casque](https://www.wowhead.com/forever/item=280019), about 1.3% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.1% less<br>quest: Falrin's Vendetta | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about the same as the 2nd<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Stratholme Militia Shoulderguard](https://www.wowhead.com/forever/item=18742), about 1.0% less<br>world drop: the auction house | [Spaulders of the Unseen](https://www.wowhead.com/forever/item=13116), about the same as the 2nd<br>auction house | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 0.1% less<br>Baron Rivendare, Stratholme, about 14% a run | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about 0.4% less<br>crafted, Leatherworking | Essence of Fire |
| Chest | [Icemail Jerkin](https://www.wowhead.com/forever/item=1981), about 1.8% less<br>world drop, Cinderscale Warrior, Riverglades | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 0.1% less (loses the Beastmaster Armor 3-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Satyrhide Armbands](https://www.wowhead.com/forever/item=270125), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>quest: Lethtendris's Web (Alliance) or Lethtendris's Web (Horde) | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 0.2% less (loses the Beastmaster Armor 3-piece bonus)<br>quest: Unfinished Gordok Business | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.3% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | *without the auction house:* [Infernal Trickster Leggings](https://www.wowhead.com/forever/item=17754), about 1.7% less<br>Lord Vyletongue, Maraudon, about 25% a run | [Legguards of the Chromatic Defier](https://www.wowhead.com/forever/item=12903), about the same as the 2nd<br>quest (its turn-in comes from the auction house), quest: Legplates of the Chromatic Defier | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.9% less (loses the Beastmaster Armor 3-piece bonus)<br>crafted, Leatherworking | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.5% less<br>Princess Theradras, Maraudon, about 45% a run | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.2% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: Mapping the Way Forward (Alliance) or The Dark Crystal (Horde) | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.3% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about 1.0% less<br>auction house | [Riphook](https://www.wowhead.com/forever/item=12653), about 1.4% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.4.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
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
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 0.7% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about the same as the 2nd<br>quest: The Treasure of the Shen'dralar | - |
| Neck | *without the raids:* [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.5% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Epaulets](https://www.wowhead.com/forever/item=271956) **PvP**, about the same<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about 0.4% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Beastmaster's Tunic](https://www.wowhead.com/forever/item=226886), about 1.6% less<br>Tier 0.5 chain, sold by Deliana | [Icemail Jerkin](https://www.wowhead.com/forever/item=1981), about the same as the 2nd<br>world drop, Cinderscale Warrior, Riverglades | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about the same (loses the Beastmaster Armor 3-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901), about the same (loses the Beastmaster Armor 3-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.2% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.2% less<br>world drop: the auction house | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.9% less (loses the Beastmaster Armor 3-piece bonus)<br>crafted, Leatherworking | [Beaststalker's Boots](https://www.wowhead.com/forever/item=16675), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Nerub'enkan, Stratholme, about 17% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: Mapping the Way Forward | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.4% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Hyper Deluxe Sniper Rifle Mk XVII](https://www.wowhead.com/forever/item=279273), about 0.8% less<br>crafted, Engineering (raid materials: Hyjal Summit and The Barrow Deeps) | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about the same as the 2nd<br>auction house | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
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
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 0.7% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about the same as the 2nd<br>quest: The Treasure of the Shen'dralar | - |
| Neck | *without the raids:* [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.5% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Darkspear Epaulets](https://www.wowhead.com/forever/item=272106) **PvP**, about the same<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 0.7% less<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | [Deathguard's Cloak](https://www.wowhead.com/forever/item=20068) **PvP**, about 0.4% less<br>battleground (The Defilers, Exalted), The Defilers reputation | Essence of Fire |
| Chest | [Beastmaster's Tunic](https://www.wowhead.com/forever/item=226886), about 1.6% less<br>Tier 0.5 chain, sold by Mokvar | [Icemail Jerkin](https://www.wowhead.com/forever/item=1981), about the same as the 2nd<br>world drop, Cinderscale Warrior, Riverglades | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about the same (loses the Beastmaster Armor 3-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Wildstalker's Gauntlets](https://www.wowhead.com/forever/item=273901), about the same (loses the Beastmaster Armor 3-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.2% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 1.2% less<br>world drop: the auction house | [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.9% less (loses the Beastmaster Armor 3-piece bonus)<br>crafted, Leatherworking | [Beaststalker's Boots](https://www.wowhead.com/forever/item=16675), about the same as the 2nd (loses the Beastmaster Armor 3-piece bonus)<br>Nerub'enkan, Stratholme, about 17% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: The Dark Crystal | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.4% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Hyper Deluxe Sniper Rifle Mk XVII](https://www.wowhead.com/forever/item=279273), about 0.8% less<br>crafted, Engineering (raid materials: Hyjal Summit and The Barrow Deeps) | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about the same as the 2nd<br>auction house | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 8% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc), Beastmaster Armor (3pc).*
*Currency: 150 Tarnished Undermine Reals.*

</details>

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-11-28 with the simulator of that date): Ranged/relic: [Premier High Warlord's Recurve](https://www.wowhead.com/forever/item=272594) (Horde only; Alliance: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841)) in place of [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Shoulders (Shadowcraft Spaulders), Back (Cape of the Black Baron): the raid items (Neck, Hands) break True Pre-BiS's Beastmaster Armor (3pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Beastmaster's Bindings](https://www.wowhead.com/forever/item=226885) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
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
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 0.7% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Backwood Helm](https://www.wowhead.com/forever/item=18421), about the same as the 2nd<br>quest: The Treasure of the Shen'dralar | - |
| Neck | *without the raids:* [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 0.5% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Stratholme Militia Shoulderguard](https://www.wowhead.com/forever/item=18742), about 0.9% less<br>world drop: the auction house | [Spaulders of the Unseen](https://www.wowhead.com/forever/item=13116), about the same as the 2nd<br>auction house | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411), about 0.5% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about the same as the 2nd<br>crafted, Leatherworking | Essence of Fire |
| Chest | [Icemail Jerkin](https://www.wowhead.com/forever/item=1981), about 1.7% less<br>world drop, Cinderscale Warrior, Riverglades | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same (loses the Beastmaster Armor 2-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Satyrhide Armbands](https://www.wowhead.com/forever/item=270125), about the same as the 2nd (loses the Beastmaster Armor 2-piece bonus)<br>quest: Lethtendris's Web (Alliance) or Lethtendris's Web (Horde) | - |
| Hands | *without the raids:* [Mourning Handguards](https://www.wowhead.com/forever/item=279257), about the same<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about the same as the 2nd<br>quest: Unfinished Gordok Business | - |
| Waist | [Sash of the Grand Hunt](https://www.wowhead.com/forever/item=22207), about 0.2% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | [Ranger's Belt](https://www.wowhead.com/forever/item=272397), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | *without the auction house:* [Wildstalker's Legguards](https://www.wowhead.com/forever/item=273900), about 1.5% less<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Infernal Trickster Leggings](https://www.wowhead.com/forever/item=17754), about the same as the 2nd<br>Lord Vyletongue, Maraudon, about 25% a run | - |
| Feet | [Mongoose Boots](https://www.wowhead.com/forever/item=18506), about 0.9% less (loses the Beastmaster Armor 2-piece bonus)<br>crafted, Leatherworking | [Beaststalker's Boots](https://www.wowhead.com/forever/item=16675), about the same as the 2nd (loses the Beastmaster Armor 2-piece bonus)<br>Nerub'enkan, Stratholme, about 17% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.7% less<br>Princess Theradras, Maraudon, about 45% a run | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.5% less<br>Princess Theradras, Maraudon, about 45% a run | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.4% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.3% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Main hand | *without Blacksmithing:* [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.7% less<br>quest: Mapping the Way Forward (Alliance) or The Dark Crystal (Horde) | [Huntsman's Harpoon](https://www.wowhead.com/forever/item=22314), about 1.4% less<br>Tier 0.5 chain, Isalien, Dire Maul | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Hyper Deluxe Sniper Rifle Mk XVII](https://www.wowhead.com/forever/item=279273), about 0.8% less<br>crafted, Engineering (raid materials: Hyjal Summit and The Barrow Deeps) | [Dwarven Hand Cannon](https://www.wowhead.com/forever/item=2099), about the same as the 2nd<br>auction house | Mithril Tube, Star Ruby, Truesilver Bar x2 |

*Hit: ranged 7.2% (cap 8%).*
*Set bonuses on: Beastmaster Armor (2pc).*
*Currency: 75 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVk1sG8UX99tdr8ev+SfOJG3dadr/1KhtsFJrs62hDRQ7RZSABCq4UIQ4dJus7VXsHWt33TS3wglFRSlwoR8HUBFEoUWiXFAvRQiJwgUkRIsQB5QDKkgVVasikQNCs46TjQsHDhXv4HnzPn6/8Zs3T4sDBFKQBg6DcBiq0IDjAK8CvA0wB0C7Qq8ivbuBvdVNSEplHibInVlI/9aHKvn4GGrkz9cBdXK2mr79ECbIwklI/w6YIF/MQvpGN2rkwiygRr6/II0/zISZOpmtp08UUSMfzUjn5ycBVfJaXRo+lHE/z/Smr/ZjDFVy40hm4+B37/TMgHp5ruc0aOetH0fnQTnh3ITLcz37SHhKKMIlZSC/0zQMYzhv5IeNYTM/vMMw8juNvGEaRv6Kon2jkAXlXBduwbULQDF10LPGJ3lQtXlgeRU7yBDUUdth7vJxLSZZAuODGrkj2mZzxayTW8tmw0eO/fPQiz2LehfigWatxj3LrdhLEcN7fLqO9WMq2010qozEmI4aKnl/JEY3sY2YynRj10VIokruCKqk4svMdC/dtN85anPh8brw2uf0R/jzolazp3NsYAlVXYAYi6OKkH8FZLpKrgn6KN12cErcnf1UsxY4O0pVEfCy4/lBjm24C8eUcOTbfspYGv+XWYNJU+ISctthbYVO0mLJ9hq2G/BS4LgVLlzebPBA8KDq2cuMfKrq1Gz+BK9aR21et1xLhvgNy7NzbDv2ZntInCpHYhIY1byxdR9dYkipLZtR9+nj7DF8mI5gjg5h/6Leiz3P+TYvNet14fIxa2oyYh31xi3X5vIvIllQ4qiOjY1mWwt9ib34b0HoYCsVGUF9UCPX/nh6lZ5cqsnXghbZI2hS4x/Q05l1f88QASuwvR0IkbgOhAj2yhG2sP9j36Kewm4ZMurU7YkVDp3MnQO6mQ1EQlYaon3rghZKgeUFXJTDF1J2KtVghFfsQF5dfZr7DRHwKSeoimbAa8KXt2+5fLQZiJArx4Zwc3aAKDTxla6hktJY632UqkIEYfoCJDFxyKpNcsdNq9mzyvKO/gL0TQg3K2xDvCbEZMhTsRyX20dtb5p7tjUeOMLlgVO3c7wUiMZSu9WnV06z3edTjjvRbHDH5+M14Ydvymu6ruNWhrjlTrSA5J+zrfEq9+XjOGKX5aubsmohrXBz7Bnck3kQ83Qn4i3SLjhuZfdh76LejV2HWiwhBXYv6msw+WTTD0K8eejDzhqkgG6lrBRY7oSkKAtv1blzLJGJo3pJi2XtuwcWTbJEeGFX18hulHOFvHcGlvX3I/pcRJ+P6B9E9PNnwGSdTUPDKRZ4Tdvc2NktNIkJjJetmi+dna26KrOzWyPO/mhBaDgch02zPzpKW1Yzb+5fXWL6ANsVji6Nxj9TFBJnslbIs5uJ3rb0XVRSRKHxXxNyF78lF3NT5F6oBFBpyxMCXFeuwE1l4mU1FspgcQY24HpcS06/AanFE5DW74+FcrNwmGRm1aTUY8fLxV65xmK54obTp6R8WdhSDuVqwbyupDVeyH6qxP4TCYpt7Z7Ktgv3nGdP+Pvsu8XRJUPxsPxsOQXhJvZTIauST9bvi3zdGLAbijAGB+AFqEIDjsEx7a8BAPNR3y4=)
- True Pre-BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl1sFNUX3zMzO3P30O5ObwsMl8L/sv8A/W/KZjqwf6GK3WLEaqJBF8UYHxja2e6kuzObmVlKXwz6RAhqoonhwxgNqE0FEogmhsTgZ4LGRBIi+ECCqS9oSCQQHqwxMTPbj+miDz4Qz8Pec8+99/c7e74y2E1ABQ049MBuqEAd9gMcAHgbYBKAtkWnQni6GdiJNCGqyF5AhXzyUUb7tRMV8uVp0A4oKJFL36qokLcuqtrt+1EhX3yY0X5Ko0K+utGuXY8sN9q1V4ookR9OASrk6hloInx2o127lkaJ/PEGoEQOX1RRImdOA4rk5Roq5Pd3M9rlLkygTK5Z2uFkdmXP9+9kDoJ4fjJzFKST5tXBKRAO2Tfh/GRmG4k8hiKcE7oLGw1d1/sKeqFP7zMKfRt0vbBRL+iGrhcuCNJFgUwLx9twDS6dBorqTs8cHuNBxeKB6Y1aQZagjNIGY5OPSzHFFEz2SOSOO2c2FswyuTVv1n3k2DUFHZiZkdsQdzSqVe6Zzqg1e6Nvi0+XsS5Uc2kiU6E/wWSUUCj4/Qm6iq1ENZvGtrOQQpHccamgJueZ6Va6aru91+Kux2uuN+en38+fcatVayLPumdRxWlIsCSKCIWXIHwukisufYiu2znu3v368UY1sDeUKm7Ay7bnB3m24i4cI4Qjl7ooYxq2Z5dgyghxCbltszmFjtFiyfLqlhPwUmA7o9x1eKPOA5cHFc+aZ+TjFbtq8Ud5xdxr8ZrpmOEVv256Vp6tx45chiSpsCcRAqNY0Nduo7MMqti06TWfPsIexgdoP+ZpL3bNyB2Yedq3eKlRq7kOHzLHx2LWQW/YdCwe/kUk00ISxaGhwVxzoc+z5/4pCO1pPkVGUO6RyJXfnlikp2Zj8p1Li+xBNKj+N+hadtlfM8TABtjWFoTYvRaEGPaCC2vYf7BzRlYxHV4ZtGvWyAKHTCaPA13NumNXFgpiLusuHSgFphdwtxx1SNkerQT9fNQKwtTVJrhfdwM+bgcVtxHwquuH2TcdPtgI3Igrz3pxda6bCFT5RpZQUCXW7I9SxXWD6Pk0pFDZZVbHuO1oYu5NYX5Hfwb6OkSbBbZeXnXdsYhn1LQdbu21vAnuWeZwYLsOD+yaleelwK3PllttYsGb9T4ft52RRp3bPh+uun7UU17DcWxntJebzkgTKPxzljlc4X7YHHuscth142Y1onWdPHsSt2TvwwLdiHiLzAUc17L/YseMnMa2XU2WiALTM/ISTD3W8IMIbwo6sTUGKtC1lJUC0xkJKcqut8jvPFOySRTPSYmcdffAoimmRAm7vCSsxnCukPeOwbz+fkyfjOlTMf2DmH7yGBistWhoNMUCr2EZK1urhaZQwWTZrPrhYWupLnrZWq2xw654QGg0HPsMoys+SptWo2BsXxxi+n+2KRpdEk1+LggkycJYIc+tJvKcpfOsoBKBJn9Rwl3yVrgYq2J5oSGASJsnEcB14QLcFEZeFBOR9BQPwgpcjkvJ0ddAnTkEmvy/RCQ3B3aT7KtiKtQT+8vFjnBNJPLFFUePhPL1wJpyJJcHjOuCJvGB3KdC4l+RoDin3VNZd+qe82yJfp86URycNRR3h58wRyDaJH4cyInk4+XbYl86OmyGIgzBDngWKlCHfbBP+nMAp/HlMg==)
- True BiS: [full raid](https://wowsims.com/forever/hunter/dps/#eJzEVl1sFNUX3zMzO3P30O5ObwsMl8L/sv8A/W/KZjqwf6GK3WLEaqJBF8UYHxja2e6kuzObmVlKXwz6RAhKoonhwxgNqE0FE4gmhsTgR0zQmEhCBB9IMNUHNCQSCA/WmJiZ7cd00QcfiOdh77nnnvv73T1fGewmoIIGHHpgN1SgDvsBDgC8BTAJQNuiUyE83QzsZJoQVWQvoEI++Sij/dqJCvnpMGgHFJTIpW9UVMibF1Xt9v2okC8+zGg/plEhX95o165Hlhvt2itFlMj3pwEVcvUMNBE+u9GuXUujRP54HVAiRy6qKJKXayiRMx+Ejr+/k9Eud2ECZXLN0o4ksyt7vns7cxDE85OZYyCdMq8OToFwyL4J5ycz20j0YijCOaG7sNHQdb2voBf69D6j0LdB1wsb9YJu6HrhgiBdFMi0cKIN1+DSaaCo7vTM4TEeVCwemN6oFWQJyihtMDb5uBRTTMFkj0TuuHNmY8Esk1vzZt1Hjl1T0IGZGbkNcUejWuWe6Yxasx59W3y6jHWhmksTmQr9CSajhELB70/QVWwlqtk0tp2FFIrkjksFNTnPTLfSVdvtvRZ3PV5zvbl3+v38GbdatSbyrHsWVZyGBEuiiFB4CcLrIrni0ofoup3j7t23H29UA3tDqeIGvGx7fpBnK+7CMUI4cqmLMqZhe3YJpowQl5DbNptT6BgtliyvbjkBLwW2M8pdhzfqPHB5UPGseUY+XrGrFn+UV8y9Fq+Zjhm6+HXTs/JsPXbkMiRJhT2JEBjFgr52G51lUMWmTa/59BH2MD5A+zFPe7FrRu7AzNO+xUuNWs11+JA5PhazDnrDpmPx8C8imRaSKA4NDeaaC32ePfdPQWhP8yoygnKPRK789sQiPTUbk29dWmQPokH1v0HXssv+miEGNsC2tiDE/FoQYtgLT1jD/oOdM7KK6dBl0K5ZIwscMpk8AXQ16465LBTEXNZdOlAKTC/gbjnqkLI9Wgn6+agVhKmrTXC/7gZ83A4qbiPgVdcPs286fLARuBFXnvXi6lw3EajytSyhoEqs2R+liusG0fVpSKGyy6yOcdvRxNwbwvyO/gz0NYg2C2y9vOq6YxHPqGk73NpreRPcs8zhwHYdHtg1K89LgVufLbfaxMJr1vt83HZGGnVu+3y46vpRT3kNx7Gd0V5uOiNNoPDPWeZwhfthc+yxymHXjZvViNZ18uxJ3JK9Dwt0I+ItMhdwXMv+ix0zchrbdjVZIgpMz8hLMPVYww8ivCnoxNYYqEDXUlYKTGckpCi73qJ355mSTaJ4TkrkrLsHFk0xJUrY5SVhNYZzhbx7HOb192L6ZEyfiunvx/RTx8FgrUVDoykWeA3LWNlaLTSFCibLZtUPD1tLddHN1mqNHXbFA0Kj4dhnGF3xUdq0GgVj++IQ0/+zTdHokmjyc0EgSRbGCnluNZHnLJ1nBZUINPmLEu6St8LFWBXLCw0BRNo8iQCuCxfgpjDyopiIpKd4EFbgclxKjr0K6swh0OT/JSK5ObCbZA+LqVBP7C8XO8I1kcgXVxw7GspXA2vKkVweMK4LmsQHcp8KiX9FguKcdk9l3el7zrMl+n3qZHFw1lDcHX7CHIVok/hhICeSj5dvi33p6LAZijAEO+BZqEAd9sE+6c8BAK/l5TM=)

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
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.7% | 14 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +1.7% | 14 |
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

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

