# Arcane Mage — Raid (group)

[Mage](../README.md) > [Raid (group)](README.md) > Arcane

**✅ Recommended** for raid (the best mage spec here, or within 3% of it).

**[Arcane — Fire filler](../research/raid/builds/arcane-fire-raid.md)** (32/16/3) — [open the talent tree](https://talentsforever.com/mage/60/050205203100311531-525000012001-003-12)

**Points with no effect on a boss:** **Improved Channeling** (5) is a tier point for **Arcane Subtlety**.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Arcane Wrath**.

**Then press the first one that is ready**, top to bottom:

1. **Pyroblast** when you have exactly 3 stacks of Heating Up and you are not already casting Pyroblast
2. **Fire Blast**
3. **Arcane Missiles** when Missile Barrage is active
4. **Presence of Mind**, then straight away **Arcane Wrath**; no global cooldown, so press it alongside the others
5. **Arcane Blast** (timing: see below)
6. **Arcane Wrath**
7. **Scorch**

**Scorch** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Arcane Power**: a cooldown, use it when Missile Barrage is active or Arcane Wrath is ready (about 1 time a fight)
- **Evocation**: when you run out of mana (needed in about 8 of 10 fights)
- Use your trinkets together with your big cooldowns; your potion is a mana potion: drink it for when your mana runs low.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Arcane with a Fire filler: **Fire Blast** on every cooldown and **Pyroblast** whenever three **Heating Up** stacks make it a 1.5-second cast, between the Arcane spells: **Arcane Missiles** on every **Missile Barrage** proc, **Arcane Blast** kept at three stacks of its buff, and **Arcane Wrath**. 920 DPS in a full raid. This is the official simulator's own Arcane build (its Arcane Fire preset, the page's pick since 2026-11-20) under its own list (arcaneFireFill, since 2026-12-04: 1.3% ahead of our tuned list in the same fights); our own Arcane build (under Other builds) is 1.8% behind.

**Why it works**

- **Pyroblast** first, at three **Heating Up** stacks (10 casts, 16% of the damage): every Fire Blast hit and every critical Fire Blast or Scorch adds a stack, each taking 25% off its cast. **Ignite** adds 40% of each Fire critical strike over 4 seconds (5%).
- **Fire Blast** whenever it is ready (26 casts, 17%): a 6-second cooldown with **Improved Fire Blast**, an instant that feeds Heating Up. **Incineration** adds 10% critical chance to it, to **Arcane Blast** and to **Scorch**.
- **Arcane Missiles** on **Missile Barrage** (13 casts, 24%): **Arcane Blast** procs it 40% of the time and **Arcane Wrath** 20%, and the proc makes the next Missiles free and twice as fast. Rank 7 is your top rank.
- **Arcane Blast** to three stacks of its buff (35 casts, 20%): each cast gives you 12% of your Intellect as spell damage for 18 seconds and doubles the next one's mana cost. The list keeps three up and casts a fourth only while your mana is above a share that falls as the fight goes on.
- **Arcane Wrath** whenever it is ready (10 casts, 16%), the first one made instant by **Presence of Mind**: it gains 5% of your maximum mana as spell damage. **Arcane Power** goes out with a Missile Barrage proc or Arcane Wrath.
- **Scorch** is the filler when your mana is short (4 casts).

**Caveats**

- Mana: the list spends fast. Below 10% it uses your mana gem and channels **Evocation**: about 8 of 10 three-minute fights in the simulator get there, and a longer fight more surely.
- Moving: **Fire Blast** is instant and **Presence of Mind** makes one cast instant; the rest needs you to stand.
- Threat: **Arcane Subtlety** cuts Arcane threat by 30%; the Fire spells keep theirs.
- Several targets: **Arcane Explosion** and **Flamestrike**. The simulator's fights are one boss.

**When to change it**

- When mana runs short before the end, stop at three **Arcane Blast** stacks and fill with **Scorch**, as the list does below its mana line.
- In a fight longer than 3 minutes, use **Arcane Power** and **Presence of Mind** again when they are back.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arcane | 32 | Improved Channeling 5 (tier point: needed to reach Arcane Subtlety), Arcane Subtlety 2, Arcane Concentration 5, Missile Barrage 2, Arcane Impact 3, Arcane Blast 1, Arcane Meditation 3, Arcane Wrath 1, Presence of Mind 1, Arcane Mind 5, Arcane Instability 3, Arcane Power 1 |
| Fire | 16 | Incineration 5, Accelerant 2, Ignite 5, Pyroblast 1, Improved Fire Blast 2, Heating Up 1 |
| Frost | 3 | Precision 3 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a short check on 2026-11-20 (the simulator's build; every one-move and chain-move neighbour raced in a full raid, two rounds; the best kept move is +0.1%, under the 0.5% bar) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 920 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 788 | - |
| True Pre-BiS | 920 | +16.7% over Easy Pre-BiS |
| True BiS | 953 | +20.9% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.4.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421) | quest: In Dreams | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Draconic Infused Emblem](https://www.wowhead.com/forever/item=22268) | General Drakkisath, Blackrock Spire, about 24% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.0% less<br>dungeon, Magistrate Barthilas, Stratholme | [Chief Architect's Monocle](https://www.wowhead.com/forever/item=11839), about the same as the 2nd<br>dungeon, Fineous Darkvire, Blackrock Depths | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about the same as the 2nd<br>quest: Falrin's Vendetta | Pyrite x4, Rosecap x4 |
| Shoulders | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 0.1% less<br>Ramstein the Gorger, Stratholme, about 11% a run | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about 0.1% less<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.0% less<br>Immol'thar, Dire Maul, about 17% a run | [Magister's Robes](https://www.wowhead.com/forever/item=16688), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 10% a run | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.3% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Ironweave Bracers](https://www.wowhead.com/forever/item=22313), about the same as the 2nd<br>dungeon, Halycon, Blackrock Spire | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about 0.4% less<br>dungeon, Dark Coffer, Blackrock Depths | [Shadowy Laced Handwraps](https://www.wowhead.com/forever/item=18730), about the same as the 2nd<br>dungeon, Baroness Anastari, Stratholme | - |
| Waist | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589), about 0.3% less<br>Solakar Flamewreath, Blackrock Spire, about 17% a run | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about the same as the 2nd<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about 0.4% less<br>Baron Rivendare, Stratholme, about 11% a run | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about the same as the 2nd<br>dungeon, The Beast, Blackrock Spire | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.5% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Seal of Rivendare](https://www.wowhead.com/forever/item=13345), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 14% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.5% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Seal of Rivendare](https://www.wowhead.com/forever/item=13345), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 14% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.7% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468), about the same as the 2nd<br>quest: The Arcanist's Cookbook | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468), about the same as the 2nd<br>quest: The Arcanist's Cookbook | - |
| Main hand | [Inventor's Focal Sword](https://www.wowhead.com/forever/item=17719), about 1.1% less<br>dungeon, Tinkerer Gizlock, Maraudon | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about the same as the 2nd<br>Warder Stilgiss, Blackrock Depths, about 23% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.3% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about the same as the 2nd<br>quest: A Lesson in Literacy | Essence of Air, Essence of Water |
| Ranged/relic | [Sparklance Wand](https://www.wowhead.com/forever/item=280031), about 0.3% less<br>Bolt, The Shaper's Terrace, about 47% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 10.8% (cap 17%).*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.4.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 2.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.2% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about 1.0% less<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 0.6% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | [Sorcerer's Robes](https://www.wowhead.com/forever/item=226932), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | Skin of Shadow x2 |
| Waist | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.4% less<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.5% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.2% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 1.0% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Witchblade](https://www.wowhead.com/forever/item=13964), about 1.8% less<br>Darkmaster Gandling, Scholomance, about 13% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 0.2% less<br>Pusillin, Dire Maul, about 21% a run | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about the same as the 2nd<br>quest: A Lesson in Literacy | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 2.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.2% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about 1.0% less<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 0.6% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about the same as the 2nd<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Manacle Cuffs](https://www.wowhead.com/forever/item=11962), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>quest (its turn-in comes from the auction house), quest: The Love Potion | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | Skin of Shadow x2 |
| Waist | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.4% less<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.5% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.2% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same as the 2nd<br>auction house | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964), about 1.8% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Blade of Eternal Darkness](https://www.wowhead.com/forever/item=17780), about 2.1% less<br>dungeon, Princess Theradras, Maraudon | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about 0.4% less<br>quest: A Lesson in Literacy | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 63.1. Here it differs from True Pre-BiS outside the raid slots, in Wrist (Dryad's Wrist Bindings): the raid items (Shoulders, Back, Legs, Feet, Off hand, Ranged/relic) break True Pre-BiS's Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc), so the set is chosen again around them.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=280454) *(a raid reward)* | Corrupted Pauldrons of the Warden from Kathris (Hyjal Summit; seen in 17 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** *(True Pre-BiS's Sorcerer's Bindings wins only with the Sorcerer's Regalia 6-piece bonus; True BiS doesn't keep it)* | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Wildweave Pants](https://www.wowhead.com/forever/item=278389) *(a raid reward)* | Tracker Stillwind, Hyjal Summit, seen in 1 of 7 kills | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Manaflare Boots](https://www.wowhead.com/forever/item=280452) *(a raid reward)* | Corrupted Boots of the Warden from Tracker Stillwind (Hyjal Summit; seen in 2 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Ancient Cornerstone Grimoire](https://www.wowhead.com/forever/item=17067) *(a raid reward)* | Onyxia, Onyxia's Lair, about 9.3% a kill | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Wand of Forgotten Wails](https://www.wowhead.com/forever/item=278226) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 10% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 2.1% less (loses the Sorcerer's Regalia 2-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 3.0% less (loses the Sorcerer's Regalia 2-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.3% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less (loses the Manaflare Regalia 2-piece bonus)<br>crafted, Tailoring | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 1.1% less (loses the Manaflare Regalia 2-piece bonus)<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | *without Tailoring:* [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.5% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.9% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.9% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.6% less (loses the Sorcerer's Regalia 2-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.2% less (loses the Sorcerer's Regalia 2-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | Skin of Shadow x2 |
| Waist | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.3% less<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | *without the raids:* [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 2.0% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.3% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | *without the raids:* [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.8% less (loses the Manaflare Regalia 2-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd (loses the Manaflare Regalia 2-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.5% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.3% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.2% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 1.2% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Witchblade](https://www.wowhead.com/forever/item=13964), about 1.9% less<br>Darkmaster Gandling, Scholomance, about 13% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | *without the raids:* [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 0.2% less<br>Pusillin, Dire Maul, about 21% a run | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | *without the raids:* [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 14.1% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Manaflare Regalia (2pc).*
*Currency: 200 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Finger (Rune Band of Wizardry), Trinket (Smolderweb's Eye): the raid items (Shoulders, Back, Wrist, Legs, Feet, Off hand, Ranged/relic) break True Pre-BiS's Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=280454) *(a raid reward)* | Corrupted Pauldrons of the Warden from Kathris (Hyjal Summit; seen in 17 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Black Court Bindings](https://www.wowhead.com/forever/item=279047) *(a raid reward)* | Onyxia, Onyxia's Lair, about 1.9% a kill | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Wildweave Pants](https://www.wowhead.com/forever/item=278389) *(a raid reward)* | Tracker Stillwind, Hyjal Summit, seen in 1 of 7 kills | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Manaflare Boots](https://www.wowhead.com/forever/item=280452) *(a raid reward)* | Corrupted Boots of the Warden from Tracker Stillwind (Hyjal Summit; seen in 2 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Ancient Cornerstone Grimoire](https://www.wowhead.com/forever/item=17067) *(a raid reward)* | Onyxia, Onyxia's Lair, about 9.3% a kill | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Wand of Forgotten Wails](https://www.wowhead.com/forever/item=278226) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 10% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 2.1% less (loses the Sorcerer's Regalia 2-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 3.0% less (loses the Sorcerer's Regalia 2-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.3% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less (loses the Manaflare Regalia 2-piece bonus)<br>crafted, Tailoring | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 1.1% less (loses the Manaflare Regalia 2-piece bonus)<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | *without Tailoring:* [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.5% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.9% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | - |
| Wrist | *without the raids:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.9% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.6% less (loses the Sorcerer's Regalia 2-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.2% less (loses the Sorcerer's Regalia 2-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | Skin of Shadow x2 |
| Waist | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.3% less<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | *without the raids:* [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.3% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about 2.6% less<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | *without the raids:* [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.8% less (loses the Manaflare Regalia 2-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd (loses the Manaflare Regalia 2-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.5% less<br>quest: The Princess's Surprise | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468), about the same as the 2nd<br>quest: The Arcanist's Cookbook | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.2% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468), about the same as the 2nd<br>quest: The Arcanist's Cookbook | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964), about 1.9% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Blade of Eternal Darkness](https://www.wowhead.com/forever/item=17780), about 2.3% less<br>dungeon, Princess Theradras, Maraudon | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | *without the raids:* [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 0.2% less<br>Pusillin, Dire Maul, about 21% a run | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | *without the raids:* [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 17.1% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Manaflare Regalia (2pc).*
*Currency: 200 Tarnished Undermine Reals.*
*1 of the 5 sets here is a close call: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVEFoHFUYnv/N7M4//6rdfa3x9aXodtttkqmpb2a72lRhpwU11sgunjzVJkrsYtYWGiTHGnsQG9oSPdjVQ40epLAU5uQGCloQ1oMoguZoKRZ7sJDNITQoKG92sruC6Cn0P8x77///7/v//3vDo10IaRCQhWE4ASfhNJwFeA/gCsAXAPyBKMp09BDI323ENMpZsvGPBojV7WTju9dAfByQhVcWgUy8Pkc2bpzPiHUgG7++BKL9NJn4zRtk4fefACVxbVoDLVxp6Py/JsnCT6/p7aUaWfhnQ+cs1MRHAdm4cBHEXY1fm8k9nm5Vh+/OqPWpyoUleB/YueoisPWpOrDfjlwF57Z3+7NtC9UL1ZtwrnoUo8YhgGW2RxWVr4q+KnhKFTyvWPBGi35RKaU8XylvVKlCi8EPLHWLrSaoSLZMkJluz+TckA2hyQdDJhC4U2dJsnD+XkU6dXtzmySL2KhHTxJK7Wu2J/4X12xPdHF7Y9z8vUpOhOxhNPsBcRZ/ShZpPx8h4Q4g8NQNQLKw3RQCdK8EBXowlyJnDTRwYxFkvPJ9ci8NujvR4nQVbEoM27hSlg7ZlPCVqp3RcFwp8z1yN2XcbWhxNmVImxJkeip/C1LkPPv2qdcmZ6un3uJZ+ShJKSgVRvW/0/XJWYK428MGH5A7/hGN6H8t85zM9iX62zsa4/njvel5Tb5Jk/JVGnB3aBFuRLTXm2JzQukK7V/u+mOdPvzpRRrhQ/0KaNe/0xyUcZyT7JUel8/RM+5hTEbT+yF7AoFHIvgqL3MhewxNngnZQ1qfY4bGEfPOSKQkWd6BQr7L6sjOZL+UhekuQb96L8jnaReXnT7DqK3l1kvk/GjF/4Q/FKvRbE/Q4DwIMvGD41JfS7J3LWNjeX5MjtN+OdKh6uI7x47K+tgr8h9cd1gLVtnr75hGZAeDCE8MIXfRdLTLODsdZPRqGAeCnfXL2r4t7Z6O7OeSf4cJK1tyv2LGfbHZYHO3pbavseV1xqLvy58HR2JHcEI/xZchOhg3S66JXz5ytO/FVnAIAhiHCrwCJ+E0zMGc9fcAhMjlrw==)
- True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVE1oXFUUfue+N/POO+O0k9sab2+KptOmSV5Nve9NR5tGmNeAGmtkBleuahOldDBpCy3SjVBjF6LSSpVCxo1EF1L8gbcQJyBIV+NCGATtsqU42MUUMymtcaXcN29+BNFV6Fm8e8859/vOOd99XNqJkAEBwzAGx+AEnIbzAO8AfALwOQB/KMoynT0I8p6NmEH5Jtn4RzMt1raRjW9/DaISkIUbzTRZ+HE9Q0msnRSNLWRjq5kWrSmycb2ZFjemyMLGJSAb73XQd5tp8cU0WXilniET/5ojEz9YJAu/qWfIxt+/ArEckI13r4C4M0Umri9kH8/UymN3FtT9+dLFFXgX2IXyZWD35yvAfjt8FZyG1/h06/vli+WbcKE8jdEEEMAq263yyld5X+U8pXKel895E3k/r5RSnq+UN6FUrsagzlK32FqC8mTLBJmZ1kLWDdkomnwoZAKBOxWWJAuXNkrSqdidbZIsYhMePUkodazamv1fXLU128XtiXFLG6WsCNnDaPYD4lP8KZmnfXychDuIwFPXAMnCVlUI0L0S5CidTZGzDhr452WQ8cr3yj005O5Ai9NVsCkxZuP1onTIpoSv1OIZDcfrRb5b7qIBdytanM0b0qYEmZ4auQUpcp5549Src2fLp07yYfkoSSkoFUb1f9T1yVmBuNtDBh+U2/+Rjeh/LfKsHO476G9ra4zvHe1Nzxfl6zQnX6FBd7sW4VpE+11VdCaUrtDx1W481umjn1+gcT7ar4AO/TvNARnnOcle6Rn5LD3tHsJkNL0fsicQeCSCr0ZkNmSPockHQrZF63PE0Dhi3hmJlCTL258b6bI6sj3ZjaIw3RXoV+95+Rzt5LLdZxi1tVp7kZyfrPif8EdjNaqtWRpaAkEmfnhU6mtJ9q5lcnKEH5EztE+Ot6m6+LbbVlm7vSL/wXWb1WCNvfaWaUR2IIjwxBCyl0xHh4zzx4MBvRrG/mBHZVnbD4VdxyP7peDfZsIaLrjfM+OB2Nmgs9tU2/vlpteZjL4vfRYcjgPBMf0mL0PkGDcLronfPjLd93QrOAgBzEAJXoYTcBrOwTnr7wEAzgDsaw==)
- True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVF1oHFUUnnNndufMWdPO3tZ4e1M03TZNMjX1zmxXm1bINKDGGtnFJ59qE6V0sWkLLdIniTGKGOlKFWH3SaIPUv9gHsQNCNKn9UEIBe1jS3GxDy1mC8b64A93drK7guhT6XmYe8859/vOOd8dLm1HcEHAIIzAUTgOp2Ee4C2ADwE+AeD3xVmms/tBrtuILspXycbfbvaJtS1k4+tfgqiFZOGblSxZuDSfpTQ2TormJrJxqQqidZBsvH2zT1w9SBY2K0A2/vqn20YvVrLis0my8INVl0z8a4ZMfHeOLPxq1SUbf/kCRDUkGz99A8Qtjb/8h5t72G2UR26dUOuzpfPL8DawxfIFYOuzNWA/H7oITtNvfrT5nfL58jVYLE9iPAKEsMJ2qoIKVCFQeV+pvO8X8v5YISgopZQfKOWPKZVvMFhlmetsLUUFsmWKTLd1IudFbBhNPhAxgcCdGkuThQt3StKp2RvbNFnExnx6lFDqWL01/b+4emu6g9uV4BbulHIiYvej2QtITvHHZIH28FESXj8Cz1wCJAtbdSFA90qQp75chpzboIG/XwCZrHy33EUD3ja0OF0Em1IjNl4pSodsSgVKzZ3RcLxS5DvlDsp6m9HibNaQNqXI9NXQdciQ88Qrp16cOVs+dZIPygdJSkGZKK7/va5PzjIk3R4weL/c+o9sTP9TkefkYM/BYEtbY1w60p2ez8mXaUa+QP3eVi3CpZj2m7rYmFB6QsdXOvFEp/d/eIZG+XCvAjr07zT7ZJLnJLulp+ST9Lh3ANPx9EHEHkHgsQiBGpK5iD2EJs9GbJPW57ChccT8MxIpTZa/Nz/UYXVke7KrRWF6y9Cr3tPyKdrOZbvPKG5rpfEsOZet5J8IhhM16q1pGlgAQSa+d0Tqa0l3r2V8fIgfllO0R462qTr4tttWWbvdIv/BdYM1YI299JppxLYvjPHEEHIV09EhY/5YmNWrYewNt9Wq2r6b2HEsth8nghtMWIMT3rfMuCd2NtzY3VXb/fldrzMef5/7ODyUBMKj+lGuQuwY1yY8E79+YLLn7VawH0KYghI8D8fhNJyDc9bfAwBkWOn0)

</details>

> **Notes on the lists**
>
> - Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it.
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, the same within 0.2%.
> - Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain; the flask alone is worth about 11%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one mana gem each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 35% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +11.2% | 2 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.4% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +1.9% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.6% | 8 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +1.6% | 14 |
| Major Mana Potion | restores mana, once a pull | +1.5% | 20 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.4% | 14 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
  Scroll of Imbue Precision works on a staff only; with a staff it goes beside Wizard Oil, never in its place (-2.7% in the model with the Elemental Mage Staff (Spellblasting) in place of this set's weapons: behind the page's set); mages make them (Study, from a Light Feather; they come out of a Bundle of Scrolls), or on the auction house.
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Major Mana Potion**: Alchemy.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | +0.4% | 14 |
| Mana Ruby (your own gem) | restores mana, once a pull | in every run (the model always uses your gems) | conjured |

<details>
<summary>Where they come from</summary>

- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).
- **Mana Ruby (your own gem)**: Your own spell, Conjure Mana Ruby. Conjure it before the raid and again after each use.
  Demonic Rune or Dark Rune in its place: about 0 in the model; they share its cooldown, so buying or farming runes gains a mage nothing.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of Fire Power | +10 fire damage, 1 hour | +0.3% | 14 |

<details>
<summary>Where they come from</summary>

- **Elixir of Fire Power**: Alchemy.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 14 × Cerebral Cortex Compound (turn-in)
- [ ] 20 × Major Mana Potion
- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Greater Mageblood Elixir
- [ ] Mana Ruby, conjured before the raid

Optional (marginal or about 0 in the model):

- [ ] 14 × Elixir of Fire Power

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
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - the Demonic Rune taken away, your gems kept (the model uses a mage's gems in every run): about 0 / -0.1% (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Flame + the oil: -2.9% / -3.0% (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Frost + the oil: -3.4% / -3.5% (seeds 1 / 2)
  - staff + Scroll of Imbue Precision + the oil: -2.6% / -2.7% (seeds 1 / 2)
  - staff + the oil, no scroll: -3.4% / -3.5% (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: +0.1% / +0.1% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil and Mageblood Elixir need the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of Fire Power, Greater Mageblood Elixir, Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of Fire Power, 1 Greater Mageblood Elixir, 1 Elixir of the Mongoose, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Mana Ruby (your own gem).
  - Per death, to put back: 1 each of Elixir of Fire Power, Greater Mageblood Elixir, Elixir of the Mongoose, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil stays on the weapon through a death (checked in game).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Arcane — Raid](../research/raid/builds/arcane-open-raid.md) (31/17/3, 904 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/041205203100211531-554000011001-003-12)

</details>

## Builds that play as a hybrid

<details>
<summary>Builds with 30+ points here that are ranked on a hybrid's page</summary>

- Frost — Arcane Power / Frostbolt (32/3/16): 30+ points in Arcane, but it plays as the [Arcane-Frost](arcane-frost.md); it is ranked there

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

