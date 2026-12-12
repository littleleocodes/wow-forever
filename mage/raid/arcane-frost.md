# Arcane-Frost Mage — Raid (group)

[Mage](../README.md) > [Raid (group)](README.md) > Arcane-Frost

*Arcane's Missile Barrage, Arcane Wrath, Arcane Mind and Arcane Instability on a Frostbolt filler (Improved Frostbolt, Ice Shards).* (a hybrid: Arcane/Frost).

**[Arcane-Frost — Raid](../research/raid/builds/arcane-frost-open-raid.md)** (28/10/13) — [open the talent tree](https://talentsforever.com/mage/60/03222420310001053-55-0535-12)

**Points with no effect on a boss:** **Arcane Resilience** (2) and **Improved Channeling** (3) are tier points for **Arcane Subtlety**; **Magic Absorption** (2) is a tier point for **Arcane Mind**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Frost — Arcane Power / Frostbolt), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Press the first one that is ready**, top to bottom:

1. **Arcane Missiles** when Missile Barrage is active
2. **Arcane Blast**: keep its buff stacked on you
3. **Arcane Wrath** until the last 20 seconds of the fight
4. **Frostbolt**

**Frostbolt** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Fire Blast**: in the last 3 seconds of the fight, when there is no time left for another **Frostbolt**

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Arcane-Frost is an Arcane list with a **Frostbolt** filler: keep two stacks of your **Arcane Blast** buff up, **Arcane Wrath** whenever it is ready, a free **Arcane Missiles** on every **Missile Barrage** proc, and **Frostbolt** in every gap, which rolls for the proc too. There is no cooldown to press: the build takes neither Presence of Mind nor Arcane Power. 762 DPS in a full raid, in its own entry (arcane-frost-raid, the rotation its search tuned), 17% behind the Arcane page.

**Why it works**

- **Arcane Missiles** on **Missile Barrage** comes first: 14 casts and 29% of the damage. **Arcane Blast** gives a 40% chance per cast, **Arcane Wrath** and **Frostbolt** 20% each, so with three sources the proc is up often; it makes the next Missiles free, 2.5 seconds long and twice as dense. **Arcane Impact** adds 6% crit, **Arcane Mind** doubles the crit bonus of your Arcane spells, and **Arcane Instability** adds 3% damage and 3% crit to everything.
- **Arcane Blast**, 25 casts and 16%: keep its buff stacked on you. Each cast gives you 12% of your Intellect as spell damage for 18 seconds, stacking to 4, and adds 100% to its mana cost per stack; the list casts it when the buff is missing or about to run out and until it has 2 stacks, then lets **Frostbolt** fill. Adding that line was the raid search's biggest gain for this entry (+6.1%).
- **Arcane Wrath** whenever it is ready (14 casts, 25%): 3 seconds with **Accelerant**, a 6-second cooldown, 406-496 damage plus 5% of your maximum mana as spell damage, and its own **Missile Barrage** roll. The list stops it with 20 seconds left: late casts and their flight time overrun the fight (+0.4% in the search).
- **Frostbolt** fills everything else (26 casts, 28%): 2.5 seconds with **Improved Frostbolt**, 260 mana at rank 10, the trainer's top rank, **Precision**'s 6% hit, **Ice Shards**' doubled crit bonus, and a 20% **Missile Barrage** roll of its own. The Frost half ends at **Ice Shards**: this build has no Ice Lance, Shatter or Fingers of Frost.
- **Fire Blast** only in the last 3 seconds, when a **Frostbolt** would land too late; **Incineration** gives it 10% crit.
- Mana: a Demonic Rune below 80% mana (it shares its cooldown with your mana gem, and the simulator measured the rune better), a mana potion, **Arcane Concentration** at 4 points (8% free casts) and **Magic Absorption** (2% of your mana back for each spell you fully resist). With a raid's buffs the simulator almost never needed **Evocation** here (one fight in 3,000); its line fires below 20% mana with more than 25 seconds left.

**Caveats**

- The Arcane page's build (the official simulator's Arcane Fire, since 2026-11-20) is the same Arcane core with Arcane's cooldowns and a Fire half: it takes Presence of Mind, Arcane Power, Pyroblast and Heating Up, casts **Fire Blast** on cooldown and a 1.5-second Pyroblast at three Heating Up stacks: 921 against 762. This page exists because the hybrid split is its own spec on these pages.
- Several targets: **Arcane Explosion**, **Blizzard** and **Cone of Cold**; the simulator fights one boss.
- Moving: **Fire Blast** is your only instant. Threat: **Arcane Subtlety** cuts Arcane threat by 30%; the simulator ignores threat.

**When to change it**

- In the last 20 seconds no **Arcane Wrath**; in the last 3 seconds **Fire Blast** instead of a **Frostbolt**.
- Without raid mana buffs, the simulator's list for playing alone channels **Evocation** only below 5% mana while more than 50 seconds remain; later, the mana comes back too late to spend.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arcane | 28 | Improved Channeling 3 (tier point: needed to reach Arcane Subtlety), Arcane Resilience 2 (tier point: needed to reach Arcane Subtlety), Arcane Subtlety 2, Arcane Concentration 4, Missile Barrage 2, Arcane Impact 3, Arcane Blast 1, Arcane Wrath 1, Arcane Mind 5, Arcane Instability 3, Magic Absorption 2 (tier point: needed to reach Arcane Mind) |
| Fire | 10 | Incineration 5, Accelerant 5 |
| Frost | 13 | Improved Frostbolt 5, Precision 3, Ice Shards 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a short check on 2026-11-20 (every one-move and chain-move neighbour raced in a full raid, two rounds; nothing better) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 762 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 645 | - |
| True Pre-BiS | 762 | +18.0% over Easy Pre-BiS |
| True BiS | 765 | +18.5% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.2.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421) | quest: In Dreams | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589) | Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Seal of Rivendare](https://www.wowhead.com/forever/item=13345) | Baron Rivendare, Stratholme, about 14% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468) | quest: The Arcanist's Cookbook | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Magister's Crown](https://www.wowhead.com/forever/item=16686), about 1.0% less<br>dungeon, Darkmaster Gandling, Scholomance | - |
| Neck | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about 0.4% less<br>quest: Falrin's Vendetta | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Pyrite x4, Rosecap x4 |
| Shoulders | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 0.1% less<br>Ramstein the Gorger, Stratholme, about 11% a run | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 0.1% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 0.8% less<br>Immol'thar, Dire Maul, about 17% a run | [Magister's Robes](https://www.wowhead.com/forever/item=16688), about 1.0% less<br>General Drakkisath, Blackrock Spire, about 10% a run | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.2% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Bloodband Bracers](https://www.wowhead.com/forever/item=11469), about 0.6% less<br>quest: The Captain's Chest | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about 0.4% less<br>dungeon, Dark Coffer, Blackrock Depths | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about the same as the 2nd<br>quest: Winterfall Activity | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.3% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about the same as the 2nd<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.6% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.1% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Ironweave Boots](https://www.wowhead.com/forever/item=22311), about 0.7% less<br>dungeon, The Beast, Blackrock Spire | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.4% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Rune of Perfection](https://www.wowhead.com/forever/item=21565) **PvP**, about 1.0% less<br>battleground (Silverwing Sentinels, Friendly), sold by Illiyana Moonblaze | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Rune of Perfection](https://www.wowhead.com/forever/item=21565) **PvP**, about 0.6% less<br>battleground (Silverwing Sentinels, Friendly), sold by Illiyana Moonblaze | - |
| Main hand | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about 1.0% less<br>Warder Stilgiss, Blackrock Depths, about 23% a run | [Mind Carver](https://www.wowhead.com/forever/item=18396), about the same as the 2nd<br>dungeon, Prince Tortheldrin, Dire Maul | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.3% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about the same as the 2nd<br>quest: A Lesson in Literacy | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.2% less<br>dungeon, Baron Rivendare, Stratholme | [Felflick's Fire Flicker](https://www.wowhead.com/forever/item=275837), about the same as the 2nd<br>quest: A Revenge Now Bitter | - |

*Hit: spells 10.8% (cap 17%).*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421) | quest: In Dreams | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589) | Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [Seal of Rivendare](https://www.wowhead.com/forever/item=13345) | Baron Rivendare, Stratholme, about 14% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468) | quest: The Arcanist's Cookbook | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Magister's Crown](https://www.wowhead.com/forever/item=16686), about 1.0% less<br>dungeon, Darkmaster Gandling, Scholomance | - |
| Neck | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about 0.4% less<br>quest: Falrin's Vendetta | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Pyrite x4, Rosecap x4 |
| Shoulders | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 0.1% less<br>Ramstein the Gorger, Stratholme, about 11% a run | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Deep Woodlands Cloak](https://www.wowhead.com/forever/item=19121), about the same<br>quest: Wanted: Vile Priestess Hexx and Her Minions | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 0.8% less<br>Immol'thar, Dire Maul, about 17% a run | [Magister's Robes](https://www.wowhead.com/forever/item=16688), about 1.0% less<br>General Drakkisath, Blackrock Spire, about 10% a run | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.2% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Bloodband Bracers](https://www.wowhead.com/forever/item=11469), about 0.6% less<br>quest: The Captain's Chest | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about 0.4% less<br>dungeon, Dark Coffer, Blackrock Depths | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about the same as the 2nd<br>quest: Winterfall Activity | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.3% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about the same as the 2nd<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.6% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.1% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Ironweave Boots](https://www.wowhead.com/forever/item=22311), about 0.7% less<br>dungeon, The Beast, Blackrock Spire | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.4% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 0.8% less<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 0.4% less<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about 1.0% less<br>Warder Stilgiss, Blackrock Depths, about 23% a run | [Mind Carver](https://www.wowhead.com/forever/item=18396), about the same as the 2nd<br>dungeon, Prince Tortheldrin, Dire Maul | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.3% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about the same as the 2nd<br>quest: A Lesson in Literacy | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.2% less<br>dungeon, Baron Rivendare, Stratholme | [Felflick's Fire Flicker](https://www.wowhead.com/forever/item=275837), about the same as the 2nd<br>quest: A Revenge Now Bitter | - |

*Hit: spells 10.8% (cap 17%).*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.4.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 2.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about 0.2% less<br>world drop: the auction house | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.0% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | *without Tailoring:* [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 0.6% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about the same as the 2nd<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | - |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | Skin of Shadow x2 |
| Waist | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | **Alliance:** [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | **Alliance:** [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.3% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.2% less<br>quest: The Princess Saved? | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.6% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.3% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same as the 2nd<br>auction house | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468), about the same as the 2nd<br>quest: The Arcanist's Cookbook | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | **Alliance:** [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 1.0% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Mindfang](https://www.wowhead.com/forever/item=20214) **PvP**, about 1.0% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Wit's Edge](https://www.wowhead.com/forever/item=276632), about 1.3% less<br>crafted | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 0.2% less<br>Pusillin, Dire Maul, about 21% a run | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 2.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about 0.2% less<br>world drop: the auction house | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.0% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | *without Tailoring:* [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 0.6% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about the same as the 2nd<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | Skin of Shadow x2 |
| Waist | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 2.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, The Beast, Blackrock Spire | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | **Alliance:** [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.3% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.2% less<br>quest: The Princess Saved? | **Alliance:** [Band of the Damned](https://www.wowhead.com/forever/item=276073), about 0.6% less<br>Vectus, Scholomance, about 4.0% a run<br>**Horde:** [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.3% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same as the 2nd<br>auction house | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468), about the same as the 2nd<br>quest: The Arcanist's Cookbook | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Wit's Edge](https://www.wowhead.com/forever/item=276632), about 1.3% less<br>crafted | [Witchblade](https://www.wowhead.com/forever/item=13964), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 13% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.4% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about the same as the 2nd<br>quest: A Lesson in Literacy | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.2. It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop). Here it also differs from True Pre-BiS outside the raid slots, in Chest (Sorcerer's Robes): the True BiS make chose it with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Sorcerer's Robes](https://www.wowhead.com/forever/item=226932) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 2.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 3.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about 0.4% less<br>world drop: the auction house | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.0% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)*, about 0.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | Skin of Shadow x2 |
| Waist | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | **Alliance:** [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.4% less<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.4% less<br>quest: The Princess Saved? | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.2% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468), about the same as the 2nd<br>quest: The Arcanist's Cookbook | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | **Alliance:** [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 1.2% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Mindfang](https://www.wowhead.com/forever/item=20214) **PvP**, about 1.2% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Wit's Edge](https://www.wowhead.com/forever/item=276632), about 1.8% less<br>crafted | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 0.2% less<br>Pusillin, Dire Maul, about 21% a run | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.5% less<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 12.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

This set also differs from True Pre-BiS outside the raid slots, in Chest (Sorcerer's Robes): the True BiS make chose it with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Sorcerer's Robes](https://www.wowhead.com/forever/item=226932) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 2.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 3.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about 0.4% less<br>world drop: the auction house | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.0% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)*, about 0.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | Skin of Shadow x2 |
| Waist | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.3% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about 2.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.4% less<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.4% less<br>quest: The Princess Saved? | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.2% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468), about the same as the 2nd<br>quest: The Arcanist's Cookbook | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Wit's Edge](https://www.wowhead.com/forever/item=276632), about 1.8% less<br>crafted | [Witchblade](https://www.wowhead.com/forever/item=13964), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 13% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.5% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about the same as the 2nd<br>quest: A Lesson in Literacy | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 12.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzElk+IHMUXx6e6Z3drK7+fu+n867Q5vCxsnB23Jz09mWWzgewkihiDZtGD4sGkZrpmuqSna+iqySQXSRRRYkxC9JKIEEKEYFiFHMQNBIwQWAVBBM1VRDAegjGHoAgq1dObjeRqYh1mqt/3vXqfeu81NNmA0SiyEaAC2odC1EGHEHoToTMInUfI+l+qGlqdRs5H/8d4FDsJGcJ/zCP75ioyhF/7GNnv1UgenzmJiIkvHyBD+Pe3Vtq3ERnCV04g+9dtxMRXW8TE83UyiG81dVwef/K2dv+LEhMfrhMTn2iTPD53ApFBfLRtv7GaDOGjx5F9Q0ffisYmRhd54Ubk3a7PHTuLjiBz4fzISWTcrp9Gxk87PkT5o/wYv4kWzo/sxCkzqqFLxnqv4vv+Ft+rlD3PK3vVilutul61Ul000NfGih+MKyuIRYacAWLin9nYEBkgputL65u8NZ+nQcAC8D1/yi2X3fJWKHQlS2ZgLBQ94BJ2NRjspEnCWQKxUNATiQqBK2iKBJ5IhFRQKpVglwIeNxJGJZMQ0DZtMQhEzKB+EHxvHHohjxhwJYE2FN/PxiZm/nF0L2Qx28/0kbzFA5gTPZZMpgGPlqvjWabsYJ26DG0eT0JIJXTjgCXgg4SINdU2UCEDGXIWBUCDQEJ1OT2EIgokFCRvb9ZHbeYNtrfeZyi1BLRFwCIJdaHCiRI8IyARiiouYhBNEN1EQkgDaFCpgKtJkAI09EGQjCaNEPbTqMuCFEDRiMUKqAIPaNy39S9R73LNIJXodFigPSpeJnUEj5WEAle69DqkUnZTY3bexAyImMGOpEFjBn2Fx0qkNNr/eR4rljwi4bGQR1E/F1T9CrjboTo9DY/PPZfiNHU+tx25CeUBTJVTh6kpD3gMFJrdKIJUKUxNep4HTd4KlZxwgKwrrsGmNXwJDZI8vvDnnDNI8sTwZTZd1gVkvY7uGipvq+tPzywRP82l5BGTIHSa7CkdAt3XTiIak9Dq0kSH1w8C7SZ0l9wdi16sa02z+/S4CkVX3RPfnyDdHQlcORuJba0lw1/mNepXCzYZvoiybUr74x7rA2RR2on2io7K3gHP9Ssz0Ahp3GIBiESPUB9Gl/fOOGQNL0jGslrqcrlLutvXSy9LEU84NTLlbCFO0V6u3OUF2xk+bejtu9/uJmuLq7X2+R1tgJgE+U6mWxsch6wsjuC8ZdRzTvoGT3vj+haji9utvGPM5KyKUyYFa1PqZy77+d54ahqwjKeWTNV+u955yTr0QArwcEoweBeBJ9O7vfrbnLXGWbXUmfcv2an5l2u7rVfuBfP8fxtsPRktPpSBpYNc6Vfm6h7rCHoQAONkQ9HRAC/mHOuiMYLN5SKVy14Kc22PbV43FtFNIzhs5tK1pXZWjwoxMBo7bg5rU+5Qs7ZS/+dypdr606f0+mJ2YzNd38361w07D7PFz4zcf7JUbWl3X9em+fueZ2v6++y52o7MUNunPyZOofQh9/1s0cSfrtt51zeHh6ZRDT2J5tALKEQddAAdyP89AAIXBk4=)
- True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEll9oHNUXx/fOTrI3t7806fTXdjr24TSQulmz29nZbkgTaLZRxFq0QR8UH2zv7tzNXJnMXebe7bYPSlUEKdKKSqERQYpCsVahD2IKggpCFIQiaB8VsVghpf+w9knlzk6aSl9tvQ+7d873nnM+95wzMGQTRoPIRoDyaB8KUAsdQuhVhN5F6CRC1v8S1dDqOHIW+jEexM7zJIf/WOq3r6wlOfzyx8ierxET31zqJyZ++9wg6cWLkX1hNcnhq0v99tVJksPXlvrtHyeJiS8cRSSHf1/2vr7Ub384TUx87NwgyeK/KDHxJ8n29TmSw5c/QvbxGsnh68eQfWmSZPG1cGhkcJHnL4XujfrMkRPoMMounBx4Axk36vPI+HXnB8h8jR/hV9DCyYFpnOCjGjprbHQrnudt89xK2XXdslutFKvVolutVBcNdM5Y9bPxxSpikZzTQ7L4NzaUIz0kW/Sk9Z1pnTap7zMfPNcbK5bLxfJ2yLcliydgKBAd4BJ2NRhM0zjmLIZIKOiIWAXAFTRFDA/HQioolUqwSwGPGjGjkknw6RydZeCLiEH9IHjuMHQCHjLgSgJtKL6fDY1M/CN0J2AR2890SD7LfZgRHRaPJg4PlKvDaaY0sE5dhjkejUJAJbQjn8XggYSQNdUkqICBDDgLfaC+L6G6kh4CEfoS8pLPbdWhtvIG21vvMpRmBcwJn4US6kIFIyV4XEAsFFVcRCCaINqxhID60KBSAVejIAVo6IMgGY0bAeynYZv5CYCiIYsUUAUu0Khr616i3uaaQSrRajFfn6i4qdQSPFIS8lzp0muXSrmYGNN4IxMgIgY74waNGHQVHimR0OjzT/FIsfh+CQ8GPAy7uaDqVaC4A6rj4/DQzJMJTlPnK86FxZhyH8bKyYGxMRd4BBSa7TCERMmPjbquC00+Gyg54gDZUFiHs1bfWdRLTHzqzxmnl5jE8GQ6XdYpZL2Cbhsqd3vRG59YJn6MS8lDJkHoNOlTMgS6r61YNEZhtk1j7V4/CLQd011ydyQ6ka41Te/T4SoQbXWHf3eCdHckcOVsJra1nvR9Y2rUbxds0ncGpduE9pc91vvIorQV7hUtlb4DbtGrTEAjoNEs80HEeoS6MLq8t8YhbXheMpbWUperuKwXu3rpOSmiEadGxpxtxCnYK5X7bMF2+uYNvX3r+91kfeH/WvvyltZDsgR5TqpbmxyHrCkMYNMy6hkneYPH3WF9i8HFHZbpGBMZq+KUSd7akpzLrpzz3OHE1GMZjy6bqt12vfmsdeieFOC+hKD3NgJXJnd76eaMtc5Zu9yZd87aifny+d3WC3eCud6/DbaRDBZWp2DJIFe6lflqj3UY3QuAYbKp4GiAZzKOdcYYwNmVIpXLbgJzfo+dvWgsoiuG/2I2k6xttRN6VIiB0dDRbJ82ZQ41a2v0fyZTqm2cP67X11Obm8n6Ycq7aNgmTBU+NzL/yVK15d1dXVtO3/U825PfJ96r7UwNtX36u+I4Sh4yP00VsvjTDdO3fX64aBzV0CNoBj2NAtRCB9AB8+8BAGBIDs4=)
- True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVl9oHEUYv9nb9CZT01y3tt2uffgaSL2c2eveXi+kCTTXKGIt2qAPig+2e7dz2ZHNzrEz12tftCqCFGlFpdCIoEWhWKvQBzEVQQUhFoQgaB98UMRihZT+0+qTyOxtmkpfbZ2Hu9nv9/35fb/vW1iyEaM8MhGgAtqLAtRCBxF6GaG3ETqBkHFXgmoKHUXWp30Y57H1HMnhPxf7zMtrSA6/+BEyZ2tEx1d/yBMdv7mQJzn8+2KfeX4VyeEri33mlXGSw1cX+8wfx4mOzx9BJIf/WAq/tthnfjBJdHx0QYWffQcRHX+8kCdZ/OoMyeFLHyLzWI3k8LWjyLw4TrL4ajgwlJ9nhYuhc70+dfg4OoSycyf6X0Pa9fos0n7d8T7SX2GH2WU0d6J/EicNoBo6o21wKq7rbnWdStlxnLJTrdjVqu1UK9V5DS1oK3/WvlhJDJKzekgW/0YHcqSHZG1XGN/qxind833qg+u4I3a5bJe3QaEtaDwGAwHvABOws0Fh0otjRmOIuIQOj2UATEKTx/BgzIWEUqkEOyWwqBFTT1ABvjfjTVPweUShfgBcZxA6AQspMCnAa0i2jw4Mjf0rdSegEd1HVUo2zXyY4h0aDycB95Wrg2mlNLEqXYYZFg1D4AloRz6NwQUBIW3KcZABBREwGvrg+b6A6nJ5CHjoCygINrNFpdrCGnRPvcuhNM1hhvs0FFDnMhgqwaMcYi49yXgEvAm8HQsIPB8anpDA5DAIDor0ARDUixsB7PPCNvUTAtILaSTBk+CAF3Vt3SbqbaY4CMlbLeorj4qTQi3OIimgwKSSXoVUynZiTPMNjQGPKOyIG15EoYuwSPKEjfJ/gkWSxvcKuD9gYditBVW3AvZ2qI6OwgNTjyd0mqqePRPascd8GCknDiMjDrAIPGi2wxASpDAy7DgONNl0IMWQBWR9cS3OGr1n0Aqi45N/T1kriE40V6TbZZxExkvopqVyttnu6NgS40eYECykArgqkz4lS6Dm2op5Yxim216swusHwGvH3k6xK+KdSGntpf10mAx4W94S390gNR0BTFqbiGmsI71ndUX1mzmT9J5G6TVh+8tu4z1keF4r3MNbMn0HHNutjEEj8KJp6gOP1Qp1ySh5b6xDOvCCoDTVUsllL+F2Fy89I3g0ZNXIiLWVWEVzWbnP5kyrd1ZT1ze+20XWFe9W2Jc3sB6SJci1UtzYaFlkdbEf64ZWz1jJGzzqDKou8vPbDd3SxjJGxSqTgrE58csu+7nOYGLqMbSHl0zV7rhef9o4eEcEuCdhsOImBo5IenvhryljrbVmaTJvnTET86Vzu4xnbyXmuP81sQ0kX1yVEksWudJV5qvdxiF0JwgMko1FSxF4KmMZp7V+nF0WqVx2EjLndpvZC9o8uqz5z2czydlaO65WhWgYDRzJ9ipT5mCztlr9ZzKl2obZY+p8PbGpmZzvJ9wLmqnDRPFzLfO/HFlbut3Ws/nUba+zLfl97N3ajtRQ26u+LI6h5CHz00Qxiz9ZP3nTB4iDRlENPYSm0JMoQC20H+3X/xkAbcYPgw==)

</details>

> **Notes on the lists**
>
> - Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet.
> - Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain; the flask alone is worth about 12%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one mana gem each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-11 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +11.8% | 2 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.5% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.0% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.7% | 8 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +1.4% | 14 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.3% | 14 |
| Major Spellblasting Potion | +47 spell damage, 30 sec, once a pull | +1.1% | 20 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
  Scroll of Imbue Precision works on a staff only; with a staff it goes beside Wizard Oil, never in its place (-3.8% in the model with the Elemental Mage Staff (Spellblasting) in place of this set's weapons: behind the page's set); mages make them (Study, from a Light Feather; they come out of a Bundle of Scrolls), or on the auction house.
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Major Spellblasting Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Mana Ruby (your own gem) | restores mana, once a pull | in every run (the model always uses your gems) | conjured |

<details>
<summary>Where they come from</summary>

- **Mana Ruby (your own gem)**: Your own spell, Conjure Mana Ruby. Conjure it before the raid and again after each use.
  Demonic Rune or Dark Rune in its place: about 0 in the model; they share its cooldown, so buying or farming runes gains a mage nothing.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 14 × Cerebral Cortex Compound (turn-in)
- [ ] 14 × Elixir of the Mongoose
- [ ] 20 × Major Spellblasting Potion
- [ ] Mana Ruby, conjured before the raid

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |
| Arcane Powder | Arcane Brilliance for the raid |
| Light Feather | Slow Fall |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.

The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).

</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-11: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - the Demonic Rune taken away, your gems kept (the model uses a mage's gems in every run): about 0 / about 0 (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Flame + the oil: -4.6% / -4.5% (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Frost + the oil: -4.2% / -4.1% (seeds 1 / 2)
  - staff + Scroll of Imbue Precision + the oil: -3.8% / -3.8% (seeds 1 / 2)
  - staff + the oil, no scroll: -4.6% / -4.5% (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: -0.2% / -0.2% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil needs the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Spellblasting Potion, Mana Ruby (your own gem).
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Frost — Arcane Power / Frostbolt](../research/raid/builds/frost-arcane-power-raid.md) (32/3/16, 752 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/050205203100311531-3-053500020001-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

