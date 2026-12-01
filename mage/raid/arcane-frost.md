# Arcane-Frost Mage — Raid (group)

[Mage](../README.md) > [Raid (group)](README.md) > Arcane-Frost

*Arcane's Missile Barrage, Arcane Wrath, Arcane Mind and Arcane Instability on a Frostbolt filler (Improved Frostbolt, Ice Shards).* (a hybrid: Arcane/Frost).

**[Arcane-Frost — Raid](../research/raid/builds/arcane-frost-open-raid.md)** (28/10/13) — [open the talent tree](https://talentsforever.com/mage/60/03222420310001053-55-0535-12)

**Points with no effect on a boss:** **Arcane Resilience** (2) and **Improved Channeling** (3) are tier points for **Arcane Subtlety**; **Magic Absorption** (2) is a tier point for **Arcane Mind**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Frost — Arcane Power / Frostbolt), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

**Press the first one that is ready**, top to bottom:

1. **Arcane Missiles** when Missile Barrage is active
2. **Arcane Blast**: keep its buff stacked on you
3. **Arcane Wrath** until the last 20 seconds of the fight
4. **Frostbolt**

**Frostbolt** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Fire Blast**: in the last 3 seconds of the fight, when there is no time left for another **Frostbolt**

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Arcane-Frost is an Arcane list with a **Frostbolt** filler: keep two stacks of your **Arcane Blast** buff up, **Arcane Wrath** whenever it is ready, a free **Arcane Missiles** on every **Missile Barrage** proc, and **Frostbolt** in every gap, which rolls for the proc too. There is no cooldown to press: the build takes neither Presence of Mind nor Arcane Power. 760 DPS in a full raid, in its own entry (arcane-frost-raid, the rotation its search tuned), 16% behind the Arcane page.

**Why it works**

- **Arcane Missiles** on **Missile Barrage** comes first: 14 casts and 29% of the damage. **Arcane Blast** gives a 40% chance per cast, **Arcane Wrath** and **Frostbolt** 20% each, so with three sources the proc is up often; it makes the next Missiles free, 2.5 seconds long and twice as dense. **Arcane Impact** adds 6% crit, **Arcane Mind** doubles the crit bonus of your Arcane spells, and **Arcane Instability** adds 3% damage and 3% crit to everything.
- **Arcane Blast**, 24 casts and 16%: keep its buff stacked on you. Each cast gives you 12% of your Intellect as spell damage for 18 seconds, stacking to 4, and adds 100% to its mana cost per stack; the list casts it when the buff is missing or about to run out and until it has 2 stacks, then lets **Frostbolt** fill. Adding that line was the raid search's biggest gain for this entry (+6.1%).
- **Arcane Wrath** whenever it is ready (14 casts, 25%): 3 seconds with **Accelerant**, a 6-second cooldown, 406-496 damage plus 5% of your maximum mana as spell damage, and its own **Missile Barrage** roll. The list stops it with 20 seconds left: late casts and their flight time overrun the fight (+0.4% in the search).
- **Frostbolt** fills everything else (26 casts, 29%): 2.5 seconds with **Improved Frostbolt**, 260 mana at rank 10, the trainer's top rank, **Precision**'s 6% hit, **Ice Shards**' doubled crit bonus, and a 20% **Missile Barrage** roll of its own. The Frost half ends at **Ice Shards**: this build has no Ice Lance, Shatter or Fingers of Frost.
- **Fire Blast** only in the last 3 seconds, when a **Frostbolt** would land too late; **Incineration** gives it 10% crit.
- Mana: a Demonic Rune below 80% mana (it shares its cooldown with your mana gem, and the simulator measured the rune better), a mana potion, **Arcane Concentration** at 4 points (8% free casts) and **Magic Absorption** (2% of your mana back for each spell you fully resist). With a raid's buffs the simulator almost never needed **Evocation** here (one fight in 3,000); its line fires below 20% mana with more than 25 seconds left.

**Caveats**

- The Arcane page's build (the official simulator's Arcane Fire, since 2026-11-20) is the same Arcane core with Arcane's cooldowns and a Fire half: it takes Presence of Mind, Arcane Power, Pyroblast and Heating Up, casts **Fire Blast** on cooldown and a 1.5-second Pyroblast at three Heating Up stacks: 829 against 692. This page exists because the hybrid split is its own spec on these pages.
- Several targets: **Arcane Explosion**, **Blizzard** and **Cone of Cold**; the simulator fights one boss.
- Moving: **Fire Blast** is your only instant. Threat: **Arcane Subtlety** cuts Arcane threat by 30%; the simulator ignores threat.

**When to change it**

- In the last 20 seconds no **Arcane Wrath**; in the last 3 seconds **Fire Blast** instead of a **Frostbolt**.
- Without raid mana buffs, the simulator's list for playing alone channels **Evocation** only below 5% mana while more than 50 seconds remain; later, the mana comes back too late to spend.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arcane | 28 | Improved Channeling 3 (tier point: needed to reach Arcane Subtlety), Arcane Resilience 2 (tier point: needed to reach Arcane Subtlety), Arcane Subtlety 2, Arcane Concentration 4, Missile Barrage 2, Arcane Impact 3, Arcane Blast 1, Arcane Wrath 1, Arcane Mind 5, Arcane Instability 3, Magic Absorption 2 (tier point: needed to reach Arcane Mind) |
| Fire | 10 | Incineration 5, Accelerant 5 |
| Frost | 13 | Improved Frostbolt 5, Precision 3, Ice Shards 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a short check on 2026-11-20 (every one-move and chain-move neighbour raced in a full raid, two rounds; nothing better), under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 759 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 641; True Pre-BiS 759 (+18.3% over Easy Pre-BiS); True BiS 762 (+18.8% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.2.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421) | quest: In Dreams | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589) | Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Seal of Rivendare](https://www.wowhead.com/forever/item=13345) | Baron Rivendare, Stratholme, about 14% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468) | quest: The Arcanist's Cookbook | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 10.8% (cap 17%).*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421) | quest: In Dreams | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589) | Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [Seal of Rivendare](https://www.wowhead.com/forever/item=13345) | Baron Rivendare, Stratholme, about 14% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18468) | quest: The Arcanist's Cookbook | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 10.8% (cap 17%).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.4.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring; otherwise [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 0.6% less)* | crafted, Tailoring | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring; otherwise [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 0.6% less)* | crafted, Tailoring | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 12% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.2. It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop). Here it also differs from True Pre-BiS outside the raid slots, in Chest (Sorcerer's Robes): the True BiS make chose it with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906) *(a raid reward, from 2026-12-09; otherwise [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.7% less)* | a raid of 2026-12-09, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Sorcerer's Robes](https://www.wowhead.com/forever/item=226932) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.2% less)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 12.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

This set also differs from True Pre-BiS outside the raid slots, in Chest (Sorcerer's Robes): the True BiS make chose it with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906) *(a raid reward, from 2026-12-09; otherwise [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.7% less)* | a raid of 2026-12-09, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Sorcerer's Robes](https://www.wowhead.com/forever/item=226932) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Major Intellect](https://www.wowhead.com/forever/spell=19991) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.2% less)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 12.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzElk+IHMUXx6e6Z3drK7+fu+n867Q5vCxsnB23Jz09mWWzgewkihiDZtGD4sGkZrpmuqSna+iqySQXSRSJxBhD9JKIEEKEYFiFHCQbyCFCYBUEETTXIIJ6CMYcgiKoVE9vNpKriXWYqX7f9+p96r3X0GQDRqPIRoAKaB8KUQcdQugthM4gdB4h63+pamh1Gjmf/B/jUewkZAj/MY/sW6vIEH7jU2R/UCN5fOYkIia+coAM4d/fXmnfQWQIXz2B7F+3ERNfaxETz9fJIL7d1HF5/Nk72v0vSkx8uE5MfKJN8vjcCUQG8bG2fWQ1GcLH3kX2TR19OxqbGF3khZuRd6c+d/wsOorMhfMjJ5Fxp34aGT/u+Bjlj/Hj/BZaOD+yE6fMqIYuG+u9iu/7W3yvUvY8r+xVK2616nrVSnXRQF8bK743rq4gFhlyBoiJf2ZjQ2SAmK4vrW/y1nyeBgELwPf8KbdcdstbodCVLJmBsVD0gEvY1WCwkyYJZwnEQkFPJCoErqApEngqEVJBqVSCXQp43EgYlUxCQNu0xSAQMYP6QfC9ceiFPGLAlQTaUHw/G5uY+cfRvZDFbD/TR/IWD2BO9FgymQY8Xq6OZ5myg3XqMrR5PAkhldCNA5aADxIi1lTbQIUMZMhZFAANAgnV5fQQiiiQUJC8vVkftZk32N56n6HUEtAWAYsk1IUKJ0rwnIBEKKq4iEE0QXQTCSENoEGlAq4mQQrQ0AdBMpo0QthPoy4LUgBFIxYroAo8oHHf1r9Evcs1g1Si02GB9qh4mdQRPFYSClzp0uuQStlNjdl5EzMgYgY7kgaNGfQVHiuR0mj/F3msWPKYhCdCHkX9XFD1K+Buh+r0NDw590KK09T53HbkJpQHMFVOHaamPOAxUGh2owhSpTA16XkeNHkrVHLCAbKuuAab1vBlNEjy+MKfc84gyRPDl9l0WReQ9Sa6Z6i8ra4/PbNE/CyXkkdMgtBpsqd0CHRfO4loTEKrSxMdXj8ItJvQXXJ3LHqxrjXN7tPjKhRddV98f4J0dyRw5WwktrWWDH+Z16hfLdhk+CLKtintD3usj5BFaSfaKzoqewc816/MQCOkcYsFIBI9Qn0YXd6745A1vCAZy2qpy+Uu6W5fL70qRTzh1MiUs4U4RXu5clcWbGf4tKG373+7m6wtrtba53e1AWIS5DuZbm1wHLKyOILzllHPOekbPO2N61uMLm638o4xk7MqTpkUrE2pn7ns53vjqWnAMp5ZMlX77XrvFevQQynAoynB4D0Enkzv9vpvc9YaZ9VSZz68bKfmX67vtl67H8zz/22w9WS0+EgGlg5ypV+Za3uso+hhAIyTDUVHA7ycc6yLxgg2l4tULnspzPU9tvmTsYhuGcFhM5euLbWzelSIgdHYEXNYm3KHmrWV+j+XK9XWnz6l1xezG5vp+m7Wv2HYeZgtXjJy/8lStaXdA12b5h9Ynq3p7/PnajsyQ22f/og4hdKH3I3Zookvrdt5z7eGh6ZRDT2N5tBLKEQddAAdMP4eAPjuBjQ=); True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEll9oHNUXx/fOTrI3t7806fTXdjr24TSQulmz29nZbkgTaLZRxFq0QR8UH2zv7tzNXJnMXebe7bYPSlVEKVJFpdCIIEWhWKvQB2kKPigIURCKoH20iEWFlP7D2ieVOztpKn219T7s3jnfe8753HPOwJBNGA0iGwHKo30oQC10CKHXEHofoRMIWf9LVEOr48hZ6Md4EDvPkxz+Y6nfvrKW5PDLnyJ7vkZMfHOpn5j43XODpBcvRvbF1SSHry7121cnSQ5fW+q3f5wkJr74BiI5/Puy9/WlfvvjaWLio+cGSRb/RYmJP0u2b86RHL78CbKP1UgOXz+K7EuTJIuvhUMjg4s8fyl0b9RnjhxHh1F24cTAW8i4UZ9Hxi87P0Lm6/wIv4IWTgxM4wQf1dBZY6Nb8Txvm+dWyq7rlt1qpVitFt1qpbpooHPGqp+ML1YRi+ScHpLFv7GhHOkh2aInre9M65RJfZ/54LneWLFcLpa3Q74tWTwBQ4HoAJewq8FgmsYxZzFEQkFHxCoArqApYng4FlJBqVSCXQp41IgZlUyCT+foLANfRAzqB8Fzh6ET8JABVxJoQ/H9bGhk4h+hOwGL2H6mQ/JZ7sOM6LB4NHF4oFwdTjOlgXXqMszxaBQCKqEd+SwGDySErKkmQQUMZMBZ6AP1fQnVlfQQiNCXkJd8bqsOtZU32N56l6E0K2BO+CyUUBcqGCnB4wJioajiIgLRBNGOJQTUhwaVCrgaBSlAQx8EyWjcCGA/DdvMTwAUDVmkgCpwgUZdW/cS9TbXDFKJVov5+kTFTaWW4JGSkOdKl167VMrFxJjGG5kAETHYGTdoxKCr8EiJhEaff4pHisX3S3gw4GHYzQVVrwLFHVAdH4eHZp5McJo6X3EuLMaU+zBWTg6MjbnAI6DQbIchJEp+bNR1XWjy2UDJEQfIhsI6nLX6zqJeYuKTf844vcQkhifT6bJOIusVdNtQuduL3vjEMvFjXEoeMglCp0mfkiHQfW3FojEKs20aa/f6QaDtmO6SuyPRiXStaXqfDleBaKs7/LsTpLsjgStnM7Gt9aTvG1Ojfrtgk77TKN0mtD/vsT5EFqWtcK9oqfQdcIteZQIaAY1mmQ8i1iPUhdHlvTUOacPzkrG0lrpcxWW92NVLz0kRjTg1MuZsI07BXqnc5wu20zdv6O073+8m6wv/19qXt7QekiXIc1Ld2uQ4ZE1hAJuWUc84yRs87g7rWwwu7rBMx5jIWBWnTPLWluRcduWc5w4nph7LeHTZVO226+1nrUP3pAD3JQS9txG4MrnbSzdnrHXO2uXOvHfWTsyXz++2XrgTzPX+bbCNZLCwOgVLBrnSrcxXe6zD6F4ADJNNBUcDPJNxrNPGAM6uFKlcdhOY83vs7K/GIrpi+C9mM8naVjuuR4UYGA29mu3TpsyhZm2N/s9kSrWN88f0+npqczNZP0x5FwzbhKnCGSPznyxVW97d1bXl1F3Lsz35feKD2s7UUNunvyeOoeQhc2GqkMVnNkzf9tnhonFUQ4+gGfQ0ClALHUAHjL8HABMuDrQ=); True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVk9oHFUY3zc76b68mmY7te107OFrIHWzZrazs92QJtBso4i1aIMeFA+2sztvM08m85Z5b7vtRasiSpEqKoVGBC0KxVqFHqSpeFAQYkEIgvbgwSIWFVL6T6snkTc7aSq92voOu2++3/fn9/2+b2DIRozyyESACmgvClALHUToFYTeReg4QsZdCaopdBRZn/VhnMfWcySH/1zsMy+vITn84ifInK0RHV/9IU90/PZCnuTw74t95oVVJIevLPaZV8ZJDl9d7DN/HCc6vvAaIjn8x1L4tcU+86NJouMjCyr87HuI6PjThTzJ4tdnSA5f+hiZR2skh68dQebFcZLFV8OBofw8K1wMnev1qcPH0CGUnTve/wbSrtdnkfbLjg+R/io7zC6jueP9kzhpANXQGW2DU3Fdd6vrVMqO45SdasWuVm2nWqnOa2hBW/mT9sVKYpCc1UOy+Dc6kCM9JGu7wvhWN07qnu9TH1zHHbHLZbu8DQptQeMxGAh4B5iAnQ0Kk14cMxpDxCV0eCwDYBKaPIYHYy4klEol2CmBRY2YeoIK8L0Zb5qCzyMK9QPgOoPQCVhIgUkBXkOyfXRgaOxfqTsBjeg+qlKyaebDFO/QeDgJuK9cHUwrpYlV6TLMsGgYAk9AO/JpDC4ICGlTjoMMKIiA0dAHz/cFVJfLQ8BDX0BBsJktKtUW1qB76l0OpWkOM9ynoYA6l8FQCR7lEHPpScYj4E3g7VhA4PnQ8IQEJodBcFCkD4CgXtwIYJ8XtqmfEJBeSCMJngQHvKhr6zZRbzPFQUjealFfeVScFGpxFkkBBSaV9CqkUrYTY5pvaAx4RGFH3PAiCl2ERZInbJT/EyySNL5XwP0BC8NuLai6FbC3Q3V0FB6Yejyh01T17JnQjj3mw0g5cRgZcYBF4EGzHYaQIIWRYcdxoMmmAymGLCDri2tx1ug9g1YQHZ/4e8paQXSiuSLdLuMEMl5CNy2Vs812R8eWGD/ChGAhFcBVmfQpWQI111bMG8Mw3fZiFV4/AF479naKXRHvREprL+2nw2TA2/KW+O4GqekIYNLaRExjHek9qyuq38yZpPcUSq8J2593Gx8gw/Na4R7ekuk74NhuZQwagRdNUx94rFaoS0bJe2Md0oEXBKWplkouewm3u3jpGcGjIatGRqytxCqay8p9PmdavbOaur713S6yrni3wr68gfWQLEGuleLGRssiq4v9WDe0esZK3uBRZ1B1kZ/fbuiWNpYxKlaZFIzNiV922c91BhNTj6E9vGSqdsf15tPGwTsiwD0JgxU3MXBE0tsLf00Za601S5N554yZmC+d22U8eysxx/2viW0g+eKqlFiyyJWuMl/tNg6hO0FgkGwsWorAUxnLOKX14+yySOWyk5A5t9vM/qrNo8ua/3w2k5yttWNqVYiG0cDL2V5lyhxs1lar/0ymVNswe1Sdryc2NZPz/YR7XjN1mCie1jL/y5G1pdttPZtP3rY625Lfx96v7UgNtb3qi+IoSh4y5yeKWXx6/eRNHx4OGkU19BCaQk+iALXQfrRf+2cAGwQPaQ==).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Spellblasting Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Notes on the lists:**

- Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update.
- Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.

## Other builds of this spec

- [Frost — Arcane Power / Frostbolt](../research/raid/builds/frost-arcane-power-raid.md) (32/3/16, 750 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/050205203100311531-3-053500020001-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

