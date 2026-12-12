# Frostfire Mage — Raid (group)

[Mage](../README.md) > [Raid (group)](README.md) > Frostfire

*Built around Frostfire Bolt, a new Forever spell that uses both trees.* (a hybrid: Fire/Frost).

**[Frostfire — Frostfire Bolt (0/29/22)](../research/raid/builds/frostfire-ffb-raid.md)** (0/29/22) — [open the talent tree](https://talentsforever.com/mage/60/-5550000123011303-2035010311013002-12)

**Points with no effect on a boss:** **Frost Warding** (2) is a tier point for **Ice Shards**; **Ice Block** (1; a defensive button you press), **Improved Blizzard** (1; on trash: adds a Chill effect to your Blizzard spell) and **Improved Frost Nova** (1; on trash: reduces the cooldown of your Frost Nova spell by 2 sec) are tier points for **Fingers of Frost**; **Ice Lance** (1; on trash: deals 300% increased damage to Frozen targets) is needed for **Fingers of Frost**.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Pyroblast**.

**Talents with no line below:** **Ice Lance**: taken because Fingers of Frost requires it.

**Then press the first one that is ready**, top to bottom:

1. **Scorch** when either the target has fewer than 5 stacks of Fire Vulnerability or Fire Vulnerability has under 5 seconds left and either the target has fewer than 4 stacks of Fire Vulnerability or you are not already casting Scorch
2. **Pyroblast** when you have exactly 3 stacks of Heating Up and you are not already casting Pyroblast
3. **Fire Blast** when you have fewer than 2 stacks of Fingers of Frost
4. **Frostfire Bolt**

**Frostfire Bolt** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Evocation**: when you run low on mana (about 1 time a fight)

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Frostfire is a Fire list whose main spell is **Frostfire Bolt**: it counts as both Fire and Frost, so both trees' talents apply, its chill rolls **Fingers of Frost**, and its crits stack **Heating Up** for a 1.5-second **Pyroblast**. **Scorch** keeps Fire Vulnerability at 5 stacks and **Fire Blast** goes out on cooldown. **Ice Lance** is in the build only because **Fingers of Frost** requires it: the list never casts it. It is the official simulator's own Frostfire build and list (its FFB preset) since 2026-11-20; our tuned list was 0.46% ahead with these talents, under the 0.5% bar. In a 3-minute raid fight: **Frostfire Bolt** 40 casts, **Fire Blast** 21, **Pyroblast** 14, **Scorch** 12, **Evocation** 1; **Frostfire Bolt** 40% of the damage, **Pyroblast** 24%, **Fire Blast** 16%, **Ignite** 15%, **Scorch** 6%. 871 DPS in a full raid, 8% behind the Fire page.

**Why it works**

- **Scorch** comes first: with **Improved Scorch** each one adds a stack of Fire Vulnerability, 3% more Fire damage from you for 30 seconds, up to 5, and **Frostfire Bolt** counts as Fire. The list casts it while the boss has fewer than 5 stacks or they have under 5 seconds left, and from 4 stacks on never twice in a row. Trinkets and the other cooldowns wait for the fifth stack.
- **Pyroblast** at 3 stacks of **Heating Up**, never twice in a row: each crit of **Frostfire Bolt**, **Fire Blast** or **Scorch** takes 25% off your next Pyroblast's cast (the stacks last 20 seconds), and each **Fire Blast** that hits adds a stack of its own, so three stacks turn 6 seconds into 1.5. One full cast before the pull, timed to finish as the fight starts.
- **Fire Blast** whenever it is ready, every 6 seconds with **Improved Fire Blast**, except while both charges of **Fingers of Frost** are up. A proc (15% on each chill; every **Frostfire Bolt** that lands is one) treats your next 2 spells as cast on a frozen target, where **Shatter** adds 50% crit chance. Holding the instant **Fire Blast** sends the first charge to a cast spell: a **Frostfire Bolt**, whose critical bonus **Ice Shards** doubles, unless a **Scorch** or **Pyroblast** is due; with one charge left, **Fire Blast** may take it. **Incineration** gives **Fire Blast** 10% crit.
- **Frostfire Bolt** fills the rest: 2.5 seconds with **Accelerant**, 370 mana less **Frost Channeling**'s 15%, **Critical Mass**'s 6% crit and **Ice Shards**' doubled critical bonus; each crit adds **Ignite**, a **Heating Up** stack and **Master of Elements**' refund. Its 40% slow is the chill that rolls for **Fingers of Frost**.
- **Ice Lance** has no line: the talent is the point **Fingers of Frost** requires, and the charges go to your Fire and Frostfire spells.
- **Fire Power** adds 3% Fire damage per Fire effect of yours on the target, up to 12%: Fire Vulnerability, **Ignite** and **Pyroblast**'s burn count; **Frostfire Bolt**'s own burn, a mixed school, does not.
- Mana: **Evocation** when your mana falls below a **Pyroblast**'s 440, channelled back to 99%; its 8-minute cooldown makes it once a fight, and even with the raid's mana buffs the simulator channels it in every 3-minute fight. The rest comes with the cooldowns (two mana potions and a Demonic Rune, which shares its cooldown with your mana gem) and from **Master of Elements**: its one point refunds 10% of a spell's base cost on each Fire or Frost crit.

**Caveats**

- Fire Vulnerability is yours alone: in Forever it raises the Fire damage you deal (in Classic, everyone's), so another mage's **Scorch** does not hold your stacks; the simulator's raid debuffs bring none.
- **Fingers of Frost** charges go to your next 2 spells, whatever they are.
- Moving: **Fire Blast** is your only instant here; a 1.5-second **Scorch** or a 3-stack **Pyroblast** fits a short stop. Packs: **Flamestrike** and **Blizzard**; the simulator fights one boss.
- **Frostfire Bolt** is new in Forever: its numbers are the simulator's model, not measured in game. Against Fire resistance it keeps its damage (the lower of the target's Fire and Frost resistance counts), while **Fire Blast**, **Scorch** and **Pyroblast** lose some.
- The setting: a full raid, every raid buff and debuff, **Mage Armor** on.

**When to change it**

- The list has no end-of-fight rule: in the last 3 seconds a **Frostfire Bolt** (2.5 seconds plus its flight) may land after the boss dies; **Fire Blast** if it is ready, else **Scorch**.
- Out of mana with **Evocation** spent: **Scorch** (150 mana, half a **Frostfire Bolt**) keeps Fire Vulnerability and **Heating Up** going until a potion or your gem is back.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Fire | 29 | Incineration 5, Accelerant 5, Ignite 5, Pyroblast 1, Improved Fire Blast 2, Improved Scorch 3, Heating Up 1, Master of Elements 1, Critical Mass 3, Fire Power 3 |
| Frost | 22 | Frost Warding 2 (tier point: needed to reach Ice Shards), Precision 3, Ice Shards 5, Improved Frost Nova 1 (tier point: needed to reach Fingers of Frost), Frost Channeling 3, Improved Blizzard 1 (tier point: needed to reach Fingers of Frost), Ice Lance 1 (needed for Fingers of Frost), Ice Block 1 (tier point: needed to reach Fingers of Frost), Shatter 3, Fingers of Frost 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a short check on 2026-11-20 (the simulator's build; every one-move and chain-move neighbour raced in a full raid, two rounds; nothing better) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 871 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 740 | - |
| True Pre-BiS | 871 | +17.7% over Easy Pre-BiS |
| True BiS | 871 | +17.8% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.7.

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
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Second Wind](https://www.wowhead.com/forever/item=11819) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | [Dreadmist Mask](https://www.wowhead.com/forever/item=16698), about 2.2% less<br>dungeon, Darkmaster Gandling, Scholomance | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.3% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 1.0% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.7% less<br>Baron Rivendare, Stratholme, about 20% a run | [Rotgrip Mantle](https://www.wowhead.com/forever/item=17732), about the same as the 2nd<br>dungeon, Rotgrip, Maraudon | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about 0.3% less<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.4% less<br>Immol'thar, Dire Maul, about 17% a run | [Robe of Combustion](https://www.wowhead.com/forever/item=18450), about the same as the 2nd<br>dungeon, Guard Mol'dar, Dire Maul | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.6% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Wyrmthalak's Shackles](https://www.wowhead.com/forever/item=13958), about the same as the 2nd<br>quest: Maxwell's Mission | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about 0.5% less<br>dungeon, Dark Coffer, Blackrock Depths | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554), about 0.9% less<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Waist | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about 0.6% less<br>Kirtonos the Herald, Scholomance, about 19% a run | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about 1.0% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about 0.3% less<br>Baron Rivendare, Stratholme, about 11% a run | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about the same as the 2nd<br>dungeon, The Beast, Blackrock Spire | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.4% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392), about 0.5% less<br>Postmaster Malown, Stratholme, about 18% a run | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.7% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392), about the same as the 2nd<br>Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.8% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about 1.4% less<br>dungeon, Cannon Master Willey, Stratholme | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about 0.8% less<br>dungeon, Cannon Master Willey, Stratholme | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 1.1% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Inventor's Focal Sword](https://www.wowhead.com/forever/item=17719), about the same as the 2nd<br>dungeon, Tinkerer Gizlock, Maraudon | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.3% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about the same as the 2nd<br>quest: A Lesson in Literacy | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.3% less<br>dungeon, Baron Rivendare, Stratholme | [Ragefire Wand](https://www.wowhead.com/forever/item=7513), about the same as the 2nd<br>quest: Mage's Wand | - |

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
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Second Wind](https://www.wowhead.com/forever/item=11819) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | [Dreadmist Mask](https://www.wowhead.com/forever/item=16698), about 2.2% less<br>dungeon, Darkmaster Gandling, Scholomance | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.3% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 1.0% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.7% less<br>Baron Rivendare, Stratholme, about 20% a run | [Rotgrip Mantle](https://www.wowhead.com/forever/item=17732), about the same as the 2nd<br>dungeon, Rotgrip, Maraudon | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about 0.3% less<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.4% less<br>Immol'thar, Dire Maul, about 17% a run | [Robe of Combustion](https://www.wowhead.com/forever/item=18450), about the same as the 2nd<br>dungeon, Guard Mol'dar, Dire Maul | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.6% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Wyrmthalak's Shackles](https://www.wowhead.com/forever/item=13958), about the same as the 2nd<br>quest: Warlord's Command | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about 0.5% less<br>dungeon, Dark Coffer, Blackrock Depths | [Hands of the Exalted Herald](https://www.wowhead.com/forever/item=12554), about 0.9% less<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Waist | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about 0.6% less<br>Kirtonos the Herald, Scholomance, about 19% a run | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP**, about 1.0% less<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | - |
| Legs | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about 0.3% less<br>Baron Rivendare, Stratholme, about 11% a run | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about the same as the 2nd<br>dungeon, The Beast, Blackrock Spire | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.4% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392), about 0.5% less<br>Postmaster Malown, Stratholme, about 18% a run | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.7% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392), about the same as the 2nd<br>Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.8% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 1.2% less<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 0.5% less<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 1.1% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Inventor's Focal Sword](https://www.wowhead.com/forever/item=17719), about the same as the 2nd<br>dungeon, Tinkerer Gizlock, Maraudon | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.3% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Personal Spellbook](https://www.wowhead.com/forever/item=221344), about the same as the 2nd<br>quest: A Lesson in Literacy | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.3% less<br>dungeon, Baron Rivendare, Stratholme | [Ragefire Wand](https://www.wowhead.com/forever/item=7513), about the same as the 2nd<br>quest: Mage's Wand | - |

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
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Inferno Gloves](https://www.wowhead.com/forever/item=18408) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Tome of Fiery Arcana](https://www.wowhead.com/forever/item=19311) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748) | Pyromancer Loregrain, Blackrock Depths, about 23% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 0.2% less<br>auction house | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935), about 0.5% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936), about 0.6% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.0% less<br>auction house | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same as the 2nd<br>Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Sorcerer's Robes](https://www.wowhead.com/forever/item=226932), about 2.1% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Netherflame Cuffs](https://www.wowhead.com/forever/item=254065) *(you need Tailoring)*, about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.1% less<br>crafted, Tailoring | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | **Alliance:** [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.8% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.8% less<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | **Alliance:** [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 0.4% less (loses the Sorcerer's Regalia 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about 0.4% less (loses the Sorcerer's Regalia 2-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.8% less (loses the Sorcerer's Regalia 2-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Fire Striders](https://www.wowhead.com/forever/item=13369), about 0.2% less (loses the Sorcerer's Regalia 2-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd (loses the Sorcerer's Regalia 2-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | not raced | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.4% less<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same as the 2nd<br>auction house | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.4% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | **Alliance:** [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 0.9% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Mindfang](https://www.wowhead.com/forever/item=20214) **PvP**, about 0.9% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Flarethorn](https://www.wowhead.com/forever/item=22266), about 1.9% less<br>dungeon, Gorosh the Dervish, Blackrock Depths | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP**, about 0.7% less<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 1.2% less<br>Pusillin, Dire Maul, about 21% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 13% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Elemental Mage Staff](https://www.wowhead.com/forever/item=944) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748) | Pyromancer Loregrain, Blackrock Depths, about 23% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 0.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>auction house | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about 0.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.0% less<br>auction house | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same as the 2nd<br>Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Combustion](https://www.wowhead.com/forever/item=18450), about 2.2% less<br>dungeon, Guard Mol'dar, Dire Maul | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Netherflame Cuffs](https://www.wowhead.com/forever/item=254065) *(you need Tailoring)*, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.9% less<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Ghostweave Pants](https://www.wowhead.com/forever/item=14144), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Feet | [Fire Striders](https://www.wowhead.com/forever/item=13369), about 0.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same as the 2nd<br>auction house | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.5% less<br>auction house | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.4% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | *without the auction house:* [Flarethorn](https://www.wowhead.com/forever/item=22266), about 1.9% less<br>dungeon, Gorosh the Dervish, Blackrock Depths | [Grove Subjugator's Blade](https://www.wowhead.com/forever/item=287034), about the same as the 2nd<br>world drop, Azshara | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.5. It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Inferno Gloves](https://www.wowhead.com/forever/item=18408) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Tome of Fiery Arcana](https://www.wowhead.com/forever/item=19311) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748) | Pyromancer Loregrain, Blackrock Depths, about 23% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 0.2% less<br>auction house | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935), about 0.5% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906), about 0.2% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936), about 0.6% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.0% less<br>auction house | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same as the 2nd<br>Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robes of Fiery Devastation](https://www.wowhead.com/forever/item=279266), about 1.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Netherflame Cuffs](https://www.wowhead.com/forever/item=254065) *(you need Tailoring)*, about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.1% less<br>crafted, Tailoring | [Manaflare Gloves](https://www.wowhead.com/forever/item=273905), about the same as the 2nd<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | **Alliance:** [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.8% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.8% less<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | **Alliance:** [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 0.4% less (loses the Sorcerer's Regalia 2-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about 0.4% less (loses the Sorcerer's Regalia 2-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.8% less (loses the Sorcerer's Regalia 2-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Manaflare Boots](https://www.wowhead.com/forever/item=273907), about 0.2% less (loses the Sorcerer's Regalia 2-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Fire Striders](https://www.wowhead.com/forever/item=13369), about the same as the 2nd (loses the Sorcerer's Regalia 2-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.1% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.3% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.4% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | **Alliance:** [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 0.9% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Mindfang](https://www.wowhead.com/forever/item=20214) **PvP**, about 0.9% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Flarethorn](https://www.wowhead.com/forever/item=22266), about 1.9% less<br>dungeon, Gorosh the Dervish, Blackrock Depths | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP**, about 0.7% less<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 1.2% less<br>Pusillin, Dire Maul, about 21% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Elemental Mage Staff](https://www.wowhead.com/forever/item=944) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748) | Pyromancer Loregrain, Blackrock Depths, about 23% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 0.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>auction house | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | *without the raids:* [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906), about 0.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about 0.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.0% less<br>auction house | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same as the 2nd<br>Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robes of Fiery Devastation](https://www.wowhead.com/forever/item=279266), about 1.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Netherflame Cuffs](https://www.wowhead.com/forever/item=254065) *(you need Tailoring)*, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Manaflare Gloves](https://www.wowhead.com/forever/item=273905), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.9% less<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Ghostweave Pants](https://www.wowhead.com/forever/item=14144), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Feet | [Manaflare Boots](https://www.wowhead.com/forever/item=273907), about 0.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Fire Striders](https://www.wowhead.com/forever/item=13369), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | - |
| Finger | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about 0.3% less<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.5% less<br>auction house | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.4% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | *without the auction house:* [Flarethorn](https://www.wowhead.com/forever/item=22266), about 1.9% less<br>dungeon, Gorosh the Dervish, Blackrock Depths | [Grove Subjugator's Blade](https://www.wowhead.com/forever/item=287034), about the same as the 2nd<br>world drop, Azshara | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*
*2 of the 7 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVE1IXFcUfufeNzNnzijOXFt7e+tCx1r1Vct78xxQu5inUGpbi9JVsVDUFusUrUJt69K2LkojKmaj5gcjWYSACGaTmVUcEpisErJIlook6CKCMwtBskh4b2aii8Sd5Fu8c8853/fdnweHqhHCIKEGGmEARmACpgH+A1gFuAEgyrwuc7ttoJb8iGFUv1MAX6yDPKykAP67AfKSQzquLgJx3OunAB5fiMgjoABuLYDMfU4c7/1COj64DOTH/LAr5JgaIR2vbbiil4PEcWGMdLzrUWbH5JJDAZydB3ngyp/+EG0OZ5ONB6Pm0VDf3Br8D2wmuQjsaGgFfM/nYK/zJvifWXPJ2eQOzCS70Ds3OJBm0ZZ4PG6apmnFbNOybNNuiZl23LRM27JMyzbNWJbBQxbaZVd1qqOA8hEP50ajcpO9j1wEV5ifdDxeBOUnnViLRR8TqmLt7SxRr+qo0oggF6xfU8E8LxJ2IUTBL/4c/2lwMjn+m/hL/UGj4lfqUG2kDIlclGeASMeNWyBYmLnHIYiXeuk39ZqVcYa2lcqiRJgHH3Hc7nVFuN0roqqGqg2FICoyUHYiklC07dBEXNnUJBqoyngPQQQz4N4hl5IFhk3l0RAF83Dq6m4UdaqWpFGFXIQygKTjlbQs2cbcgE96BanCK25lvpHcWIPTj/KV+pKqhSr4b3r+6ey3FHyku8tUrifWUPwHqVwPffQPSOJ48UcVMSrQL9iQpgLkI97eXi++Vt30qWoqWL3WF9I1KKUnm5zhtc+ycMh+/ptrHlodT08MITrPg25Jmx52Im7UtM+cD1eWXdxP1A57eJyI7TOp1ySMO0x7J5h0SqtzxSfr575Pu/f97rrTWSw4A+7YWgYv0XYSBsfbH3Sdmm4mtIED3dAH38MITMAUTOmvBgCkCbqF)
- True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVE9IHGcUn/fN7M7bty6On639+tWDrrXqVMvMjgv+OewolNrWovRUWijWFnGLVQ+29VRs66G0RYsNwm5ICCaHEKKCgRD3lGwum9uSQ3JUJBIJSlxDhJBLmNnd6CHxJvkd9r33e+/3+/Z9Ax/VIhggoA6aYQhGYRJmAP4CuABwGYBX+F3mdTtAXgwiGih/Ix2fL4PYryYd/1wFkXZJw0dngDQ8mzcoiLlxcbWXdPwnBaLQTTruzIPHaLg9D6Tj091IUf1kN1Lkb6946sW8QRpezxuk4n8/kY6PV0CkXC9ZBLHXTSo++CbaauSSzXtj1uHw4NwS/A1sNrkA7HA4DYHdOXjYcwWC2/Zc8t/kJswme9FfAVzIsGhbPB63LMuyY45l247ltMUsJ27ZlmPblu1YVizHIM/CW+y8Rg2kywCpRmEsKtbY26jyUJoFScNnCyCDpBFrs+l9QlniXj/FG2UDVZtVqHL2tSJDB2ppYAvCFPr4l4nvv5tKTozzX+XPNMZ/pC7ZQdIUqPJIFog0XL0GnBnM+zsE8XIv86peqzRP0LZTRZQIDyBAKm4MeCLcGOBRWUe1pkTglVmoOBIJKNl2KTwuHWrhTVRjvoXAQ1nwdiisi+KEQ5FomEIHcGx1L/IGWU/CrEGVh7OApOG5jCjbxryA9wc4yeIt3sp+LlRzCY5fyqfyE6rlsui/5vtncl9Q6K7mpeuF/lhT6RusF/rpvT9AkIr/fyurzEoMcjasSJ0CpHZ2NvLPZB99KFuKVi/1xXIJyuXRISd47bAc7LMfflcVH+2uryeGEJ1XQx6lzIy4VV5UlI/cd9MpD3cS9SM+7iViO0xodQnzJlPeCKbccnaq+GD51M/p9H+/vOT2lAh3yHvBUuAXymbCVPHGO73HHjoLOsCFPhiEr2AUJmEaprUXAwDG+r/U)
- True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVE9IHGcUn/fN7M7bty6On639+tWDrrXqVMvMjgv+OewolNrWovRUWijWFnGLVQ+29VRs66G0RYsNwm5ISEwOIcQIBkLcU7KnTU5LDslRkUgkKHENEUIuYWZ3o4fEm+R32Pfe773f79v3DXxUi2CAgDpohiEYhUmYAfgL4BzAJQBe4XeZ1+0AeSGIaKD8jXR8vgxir5p0/HMFRNolDR+dAtLwdN6gIObGxZVe0vGfFIhCN+m4PQ8eo+HWPJCOT3ciRfWTnUiRv3PeUy/mDdLwet4gFf/7iXR8fBVEyvWSRRC73aTig2+irUYu2bw7Zh0MD84twd/AZpMLwA6G0xDYmYOHPZchuGXPJf9NbsBsshf9FcCFDIu2xeNxy7IsO+ZYtu1YTlvMcuKWbTm2bdmOZcVyDPIsvMnOatRAugyQahTGomKVvY0qD6VZkDR8tgAySBqxNpveJ5Ql7vVTvFE2ULVZhSpnXysytK+WBjYhTKGPf5n4/rup5MQ4/1X+TGP8R+qSHSRNgSqPZIFIw5VrwJnBvL9DEC/3Mq/qtUrzGG07VUSJcB8CpOL6gCfC9QEelXVUa0oEXpmFikORgJJtl8Lj0qEW3kQ15lsIPJQFb4fCmihOOBSJhim0D0dW9yJvkPUkzBpUeTgLSBqeyYiybcwLeH+Akyze4q3s50I1l+DopXwqP6FaLov+q75/JvcFhe5qXrpW6I81lb7BWqGf3vsDBKn4/7eyyqzEIGfDitQpQGpnZyP/TPbRh7KlaPVSXyyXoFweHnKM1zbLwR774XdV8dHu+npiCNF5NeRRysyIW+VFRfnIfTed8nA7UT/i414its2EVpcwbzLljWDKLWcnig+WT/ycTv/3y4tuT4lwh7wXLAV+oWwkTBVvvNN75KGzoANc6INB+ApGYRKmYVp7MQCsAb/O)

</details>

> **Notes on the lists**
>
> - Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet.
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP), or Clutch of Andros without PvP, about 0.1% less.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The eight core items give most of the gain; the flask alone is worth about 14%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one mana gem each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-11 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +14.1% | 2 |
| Major Mana Potion | restores mana, once a pull | +12.2% | 20 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +3.0% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.4% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +2.0% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.9% | 14 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +1.4% | 14 |
| Kreeg's Stout Beatdown | +25 Spirit, -5 Intellect, 15 min | +1.2% | 26 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
- **Major Mana Potion**: Alchemy.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
  Scroll of Imbue Greater Flame works on a staff only; with a staff it goes beside Wizard Oil, never in its place (+1.1% in the model with the Elemental Mage Staff (Spellblasting) in place of this set's weapons: ahead of the page's set); mages make them (Study, from a Light Feather; they come out of a Bundle of Scrolls), or on the auction house.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Kreeg's Stout Beatdown**: Sold in Dire Maul after a tribute run.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of Fire Power | +10 fire damage, 1 hour | +0.8% | 14 |
| Mana Ruby (your own gem) | restores mana, once a pull | in every run (the model always uses your gems) | conjured |

<details>
<summary>Where they come from</summary>

- **Elixir of Fire Power**: Alchemy.
- **Mana Ruby (your own gem)**: Your own spell, Conjure Mana Ruby. Conjure it before the raid and again after each use.
  Demonic Rune or Dark Rune in its place: about 0 in the model; they share its cooldown, so buying or farming runes gains a mage nothing.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 20 × Major Mana Potion
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Cerebral Cortex Compound (turn-in)
- [ ] 26 × Kreeg's Stout Beatdown
- [ ] 14 × Elixir of Fire Power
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
  - the Demonic Rune taken away, your gems kept (the model uses a mage's gems in every run): -0.1% / -0.2% (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Flame + the oil: +1.1% / +1.1% (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Frost + the oil: -0.5% / -0.5% (seeds 1 / 2)
  - staff + Scroll of Imbue Precision + the oil: +0.7% / +0.6% (seeds 1 / 2)
  - staff + the oil, no scroll: -0.5% / -0.5% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil needs the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of Fire Power, Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of Fire Power, 1 Greater Arcane Elixir, 1 Elixir of the Mongoose, 4 Lobster Stew, 4 Kreeg's Stout Beatdown, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Mana Ruby (your own gem).
  - Per death, to put back: 1 each of Elixir of Fire Power, Greater Arcane Elixir, Elixir of the Mongoose, Lobster Stew, Kreeg's Stout Beatdown, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Frostfire — Raid](../research/raid/builds/frostfire-ml-raid.md) (0/29/22, 872 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/-3550000123013303-2135000301113002-12)
- [Frostfire — Fingers of Frost / Ice Lance](../research/raid/builds/frostfire-fingers-of-frost-raid.md) (0/29/22, 858 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/-3550010113013303-2135000301113002-12)
- [Frostfire — Frostfire Bolt (7/31/13)](../research/raid/builds/frostfire-raid.md) (7/31/13, 785 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/0410011-32510301230133031-20350003-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

