# Fire Mage — Raid (group)

[Mage](../README.md) > [Raid (group)](README.md) > Fire

**✅ Recommended** for raid (the best mage spec here, or within 3% of it).

**[Fire — Raid](../research/raid/builds/fire-open-raid.md)** (17/31/3) — [open the talent tree](https://talentsforever.com/mage/60/0502052001002-55500001230123031-003-12)

**Points with no effect on a boss:** **Improved Channeling** (5) is a tier point for **Arcane Subtlety**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Fire — Ignite / Heating Up), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

**Before the pull:** **Pyroblast**.

**Then press the first one that is ready**, top to bottom:

1. **Pyroblast** when you have exactly 3 stacks of Heating Up and you are not already casting Pyroblast
2. **Fire Blast**
3. **Scorch** when either the target has fewer than 5 stacks of Fire Vulnerability or Fire Vulnerability has under 5 seconds left and either the target has fewer than 2 stacks of Fire Vulnerability or you are not already casting Scorch
4. **Arcane Blast**: keep its buff stacked on you, when you are not already casting Arcane Blast
5. **Arcane Missiles** when Missile Barrage is active
6. **Fireball**
7. **Scorch**

**Scorch** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Combustion**: a cooldown, use it at the start of the fight and again whenever it is ready (about 1 time a fight)
- Use your trinkets and a potion together with your big cooldowns.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Fire keeps its own **Improved Scorch** debuff at 5 stacks, fires **Fire Blast** every 6 seconds, casts **Pyroblast** whenever three crits have made it a 1.5-second cast, keeps one stack of its **Arcane Blast** buff up, spends **Missile Barrage** procs on free **Arcane Missiles**, and fills with **Fireball** or **Scorch**. The best mage page in the simulator: 945 DPS in a full raid.

**Why it works**

- **Pyroblast** at 3 stacks of **Heating Up** is the first spell on the list (14 casts, 25%; its crits also feed **Ignite**, 10%): crits from **Fireball**, **Fire Blast** and **Scorch** each cut its 6-second cast by 25%, and **Fire Blast** adds a stack on every hit, so three stacks come about every 13 seconds and the cast takes 1.5 seconds. One hard cast before the pull lands as the fight starts.
- **Fire Blast** on cooldown (29 casts, 21%): every 6 seconds with **Improved Fire Blast**, instant, 10% crit from **Incineration** and 6% from **Critical Mass**; its crits start **Ignite** (40% of the hit over 4 seconds) and every hit feeds **Heating Up**.
- **Scorch** keeps Fire Vulnerability at 5 stacks (**Improved Scorch**: 3% more Fire damage per stack for 30 seconds) and refreshes it under 5 seconds left. It is also the short filler (23 casts in all, 11%): when **Fire Blast** will be back before a 3-second **Fireball** could land, the list casts a 1.5-second **Scorch** instead.
- **Fire Power** is why the burns matter: 3% more Fire damage per Fire effect of yours on the target, up to 12%, and Fire Vulnerability, **Ignite**, **Pyroblast**'s burn and **Fireball**'s burn are four. **Fireball** (18 casts, 20%) casts in 3 seconds with all five points of **Accelerant**; the list names rank 11 (rank 12 comes from a tome).
- The 17 Arcane points: one **Arcane Blast** about every 20 seconds (9 casts, 4%) keeps its buff on you (12% of your Intellect as spell damage for 18 seconds) and rolls 40% for **Missile Barrage**, which **Fireball** rolls at 20%; the proc's free, fast **Arcane Missiles** are 9% of the damage (6 casts). **Arcane Concentration** makes one cast in ten free.
- **Combustion** once Fire Vulnerability has 5 stacks (the list holds every cooldown until then; one a fight on its 3-minute cooldown): each Fire hit adds 10% Fire crit until you land 3 crits, which fills **Heating Up** fast.
- Mana: a mana potion whenever it is ready (2 a fight, the list's top line), a Demonic Rune (one a fight: it shares its cooldown with your mana gem), and **Master of Elements**' 20% refund on every Fire crit. The raid list no longer channels **Evocation**: the search dropped that line on 2026-11-10 (+0.4%). Without a raid's mana buffs the simulator's DPS falls 23% from a 3-minute to a 6-minute fight: the mana runs out.

**Caveats**

- Mana without a raid's buffs: the simulator's list for playing alone adds **Evocation** below 10% mana with more than 25 seconds left.
- Several targets: **Flamestrike** (this build has no Blast Wave); **Fire Blast** hits one target only.
- Fire resistance: the simulator's boss resists nothing. Against a target that resists Fire, **Frostbolt** is your fallback and most of this list loses value.
- Threat: this build skips Burning Soul, so only **Arcane Subtlety** lowers your threat, and only for the Arcane spells; the simulator ignores threat.

**When to change it**

- In the last 3 seconds a **Fireball** would land too late: **Scorch** or **Fire Blast**.
- Moving: **Fire Blast** and the 1.5-second **Scorch** keep the stacks and **Heating Up** going; **Pyroblast** and **Fireball** wait.
- The list has no 2-stack **Pyroblast** line (the simulator's own Fire rotation, which this list is built on, dropped it): with 2 stacks and the boss about to die, a **Scorch** and a **Fire Blast** in the same 3 seconds are its choice.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arcane | 17 | Arcane Subtlety 2, Arcane Concentration 5, Missile Barrage 2, Arcane Blast 1, Arcane Meditation 2, Improved Channeling 5 (tier point: needed to reach Arcane Subtlety) |
| Fire | 31 | Incineration 5, Accelerant 5, Ignite 5, Pyroblast 1, Improved Fire Blast 2, Improved Scorch 3, Heating Up 1, Master of Elements 2, Critical Mass 3, Fire Power 3, Combustion 1 |
| Frost | 3 | Precision 3 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-11, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 945 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 813; True Pre-BiS 945 (+16.2% over Easy Pre-BiS); True BiS 948 (+16.6% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.2.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [The Postmaster's Trousers](https://www.wowhead.com/forever/item=13389) | Postmaster Malown, Stratholme, about 17% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) | Postmaster Malown, Stratholme, about 14% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) | Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 10.8% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [The Postmaster's Trousers](https://www.wowhead.com/forever/item=13389) | Postmaster Malown, Stratholme, about 17% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) | Postmaster Malown, Stratholme, about 14% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) | Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 10.8% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.5.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.6% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Tome of Fiery Arcana](https://www.wowhead.com/forever/item=19311) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 13% (cap 17%).*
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
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.6% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 13% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.2. Here it also differs from True Pre-BiS outside the raid slots, in Waist (Sorcerer's Belt), Trinket (Smolderweb's Eye): the True BiS make chose them with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906) *(a raid reward, from 2026-12-09; otherwise [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less)* | a raid of 2026-12-09, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.3% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Sorcerer's Belt](https://www.wowhead.com/forever/item=226934) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Tome of Fiery Arcana](https://www.wowhead.com/forever/item=19311) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 14.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**True BiS without PvP rewards** (the set most players can wear now):

This set also differs from True Pre-BiS outside the raid slots, in Waist (Sorcerer's Belt), Trinket (Smolderweb's Eye): the True BiS make chose them with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906) *(a raid reward, from 2026-12-09; otherwise [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less)* | a raid of 2026-12-09, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.3% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Sorcerer's Belt](https://www.wowhead.com/forever/item=226934) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 14.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl09sFFUYwPebXbpvXyG0I8I49vBRrG23u2VmliWlGLuQiEUw23jypLzdebv7YDqzmZm1cAMk0SgBghykcCBogsFUErzQJhzEmNSD0ZAg0QvEiH8OJLSHJkSj5s1uoSaEk8RDX7L73rxvvj/z+7733gztItABGiD0wR6oQR0OArwLcA7gEwB1ZSRVpHQI9DMaIR1ED2iS/DEF2r2naJK8fQm0MwWaIOdOAo2Tq/tpktx/v1NbAJokX5wAbW4rjZOvqjRBvj0LtI3MV6Rigtyckvf/zWicHCrRODkxThPkzyl5y9Fx7cMCTZKjx0G7K9Xnne5Mx6zou+sYC6WxY+fhPVCOiJOgLJQmQfl120VIHRV3Plp9xzwmbsMRsZ1EcUMBZpQNRt6wjLxlGKZhWNl8Pm8YhmFaueiXM7OGkZtV4Dul/Sfl3FraRTspuZ5YQePkd643u+4kXUHjWSugz1Git9EEuX8SurXLytMkrqYmldaMlFAla6qnFfUXYLbNbbQMa3PWNLOWgX1hjaNwbV7nrs3dEFnDFmFvgKNm/zDuLHPcznxfcB9ZlQkXJ2rcxR2+qAobx7wJ7mdQhAEOmPke3OF7QYg2G2dVjhXPRxPHhZvBGguw4drcRwsDdHgl3IrVBvNtbmPpwL+clLhwq7jP9SbcDAYelhrCsQOcEGHNa4Qog82Z2bon3LDlLmROFLbPseGWa8ytclsfpD3qhofE6Lp0BGUGJJRP/xprQrGCFkp1n7qH1Z03vXr4gI1hDmPLHHo+NsGVDkQh+F7IQuG5GHDml2vYF3COFeHzrM+EnV0UZ5viwb2B5/brSems44hQP1PUBWi6MbI5czgy6VUqoiyYg4EYbzgs9PzeACXIjXY92MjqTrDR5ry+Q/h8kNWdyCayEPObypyVN+eGkNlePeQ29j1w77BqM53IKiH3Iz8+z9aFO4wD1uBQT5QkOcvd0D/QG2CJB2GTOQoXGVYajoPymTIthdDDgU2D+aamTLwjAuk00gkyaBoZwzCwIqq1MMCIELcDtJC5Nub69RztV3vp2vQaAmrqWpSOuWlNkqGQo6u622lqHpZUruzVw8sYWFQ15GZR/QEeUaO5/7hGG9RR99JhfYjqaY3E1VXXgNIEufQ5qEqHIkOhkF+UzTxKltHTj9G16MpuSsk8yIe6VZRK5FZRPbOME4y0K60TUFdfg5UPcWnQAjocU79cxnRG6YvqC3RA76ftP7YRmiBXpzUNWhXW2s+vTmt667w7dWPX0k3k1I1deqtXjy9jimto+2WQ9L6R9GRlkZ+L6tllTGQ91dJrSZtKLkZb0c2iTiYVObrQ3JQuFJf5qSNPnVtFLZ4+DzT10lteOYpV3am/TLtUvbnILkfLb2b2VZq6npDD6bndVm/rZXR6bjd99jBoNE4+eEPvTK8mbapSiunRW+uWLT3qK/potLAjUw/0m5bPw+LlQyePsfWbMgv3FPtQPBa1TYVInyoEut+Jp+RU7GCl0Cn7WGyw8Mzkadm+Hllfidr3I9ZtRUvgSPqKEvtfWlhYHD3R9vzUE/OzJfp/7ePCttZEYY/8YjsN0UXs9kg6Tq6s277kw86AISjAKIzB61CDOuyH/co/AwAEa53d); True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl19sFEUYwO/bO3rTKQ3HiLCuffgo1rbXu7K7x5FSjD2aiEUwbXzySdm7nbsb2O5edvcsvBhEEo0xYJCQtPhA0IhBhQQTQ5vwAi/1waQhQaIvECP+SUqkNaK+GDN7V8CE8CTxoZPczez35fu+md/3zcwu7SCQAhUQemA3VKEGBwDeBjgJ8AkAWxlpFakdAO1jlZAU0V6nSfLHfLt6+zGaJG+eA3WqQBPkz/l2miAn5lK0hcy66mfDNEkW5tvVha00SRbn26UkQW4eAZokvy9Z/7YkPz6Xogly+SzQOHlvnCbIl3MpmiS/ngV1siAHx0G9tZXGyaLTmUnNip5bjn6nOHb4FLwDyiFxFJQ7xSlQftp2BlrfFTc/XHXTOCxuwCExTKIlQAFmlA16Xjf1vKnrhq6b2Xw+r+u6bpi56Jczsrqem1VgTmn7Xjm5lnbQ1ZRcSaygcfIL1xpdZ5KuoPGsGdCnKNFaaIL8dRQ61fPK4yTOWqeUpkRqqJI12KTCfgTLtrmNpm5uzhpG1tSxJ6xyFK7Na9y1uRuiVbdF2B3giNE7iDtKHIct3xfcR6tiCRcnqtzF7b6oCBvHvAnuZ1CEAfYZ+S7c7ntBiLY1blU4lj0fDRwXbgarVoB11+Y+mhigw8vhVqzULd/mNhb3/ytIkQu3gntdb8LNYOBhsS4cO8AJEVa9eohysjkjW/OEGzbDhZYTTdvnWHdLVcutcFvrp11swz1idF06gjIDEsqnf481oJhBEyXby3ZbNedVrxbeZaMbg9h0h56PDXDF/dEUfC+0QuG5GHDLL1WxJ+Acy8LnWd8SdnZJnW2o+/cEnturJWWw1CHBzirsDjTC6NmcMRi59MplURKWg4EYrztW6PndAUqQG+1asNGqOcFGm/PaduHzfqvmRD7RCjG/qcSt0ubcAFq2Vwu5jT13wztWpZFOtMoh96M4Ps/WhDuIfWb/QFeUJCnlbujv7w6wyIOwwRyFixaW646Dck2ZpkHoYd+m/nzDUibeEYEMGtkEGTT0jK7rWBaVahhgRIjbAZpouTbmerUc7WXddG16DQHWeilKx8K0KslQyNH2zjbaugj3Va7s2cFlDCyqGnJtlH0LD6jR3H9co3XqsD10UBugWlolcdZ+CShNkHNfAFNSipwKhfySbuZBuoyWfoitSVd2UkoWQS7q+qg0ItdH2YllnGCkHWmNAFt1CVbew6VCE+hgjF1exnRG6LPsGdqn9dK271oITZCL06oKzQprnucXp1Wted8du7rz/kPk2NWdWrNnR5YxxTW07TxIel9LerKyyA+j7INlTGQ9VdNrSQsjZ6Kj6NqoRqYUOTrdOJROjy7zW0feOtdH1Xj6FNDW517zStFc2Q7tedrBtMYmOx9tv5nZF2nrlYQcTi/sMrubL6PTC7vokwdBpXHy/iva6vQq0sKUYkyL3lq3bOliL2gj0caOXN21b3g+BUuP94I8xNfPyizcVuw34rGobSpE9lQh0PlWvFWKYgfKhdWyj8X6C09MTcr21dD6ctS+GTJvKGoCh9IXlNj/0sLC0uiRtqc/f2RxtkT/L31U2NYUFHbLj7dJiB5iN4bScXJh3fB933g6DEABRmAMXoYq1GAf7FP+GQC4OqTq); True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl19oFFcXwPfMrtmbG4Pr/fx0vvnycIxfviSb3Tgz60qMpVkDtbFaNvSpT62zO3d3r44zy8xsoy/FWqGlFAtWhMQWxJZabKtgoZiAL/qSPhSCYKXtg1Jq/0CkJqUpfSnlzm7UgvhU6UMu7N4753DOufd3zr13hnYRSIEKCH2wF2pQh8MArwOcBvgQgK2OtIrUDoH2gUpIimgv0yT5bb5TvfsvmiSvXgB1qkATZPGbFE2QU3Mp2kZmXfXjUZokC/Od6sJ2miSL851SkiBL8500SX5dtv5lWX5yTlpfPQ80QT6bS9E4ebdKk+Tn86BOFuTgJKh3ttM4WXS6M6lZ0XfH0ZdK48fOwBugHBXHQVkqTYHyw45z0P6muP3emtvGMXELjopREi0BCjCjbNLzuqnnTV03dN3M5vN5Xdd1w8xFv5yR1fXcrAJzSse3yun1tIuupeRaYhWNk5+41uy6k3QVjWfNgP6PEq2NJsjvx6Fbvaj8m8RZ+5TSkkgNVbIGm1TY92DZNrfR1M2tWcPImjr2hTWOwrV5nbs2d0O0GrYIewMcM/qHcVeZ46jl+4L7aFUt4eJEjbu40xdVYeO4N8H9DIowwAEj34M7fS8I0bYOWFWOFc9HAw8IN4M1K8CGa3MfTQzQ4ZVwO1Yblm9zG0uH/hKkxIVbxf2uN+FmMPCw1BCOHeCECGteI0Q52ZyRrXvCDVvhQsuJpu1zbLjlmuVWua0N0h626T4xuiEdQZkBCeWjP8abUMyghZLtZ3utuvOiVw/vsdGNYWy5Q8/HJrjSoWgKvhdaofBcDLjll2vYF3COFeHzrG8JO7uszjbVg/sCz+3XkjJY6qhg5xW2BM0wejZnDEcuvUpFlIXlYCAONBwr9PzeACXIzXY92GzVnWCzzXl9p/D5oFV3Ip9ohZjfUuZWeWtuCC3bq4fcxr574R2r2kwnWpWQ+1Ecn2frwh3GAXNwqCdKkpRyN/QP9QZY4kHYZI7CRQsrDcdBuaZMyyD0cGDLYL5pKRPviEAGjWyCDBp6Rtd1rIhqLQwwIsTtAE20XBtz/VqO9rNeuj69jgBrvxKlY2FalWQo5GhndwdtX4QHKlf27MgKBhZVDblRZF/BQ2o09zfXaIM6bB8d1oaollZJnHVeAUoT5MKnwJSUIqdCIb+sm3mYLqOlH2Fr0tXdlJJFkIu6WZRG5GaRnVrBCUbaldYIsDVXYPV9XCq0gA7H2NUVTGeMPsmeoANaP+34uo3QBLk8rarQqrDWeX55WtVa992J67sfPEROXN+ttXr21gqmuI52XARJ7wtJT1YW+a7I3lnBRDZSNb2etDFyLjqKbhQ1MqXI0dnmoXS2uMJvHXnr3Cyq8fQZoO1PveSVo7myXdrTtItpzU12Mdp+M7PP0vZrCTmcXthj9rZeRqcX9tD/HgGVxsnbL2hr02tIG1NKMS16a922rYc9o41FGztydc++6fkMLD/eD/IIXz8qs3BXsV+Jx6K2pRDZU4VA92vxdimKHa4U1so+Fhss/GdqUrbPRzZWovbliHlLURM4kr6kxP6RFhaWR4+1/f+TxxZnW/T/3PuFHS1BYa/8eJuE6CF2ayQdJ5c2jD7wjafDEBRgDMbheahBHQ7CQeXPAQB+BqVX).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Mana Potion (made by alchemists; about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Greater Mageblood Elixir (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold), Elixir of Fire Power (made by alchemists; about 60 copper), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Notes on the lists:**

- Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update.
- Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP), or Dustfeather Sash without PvP, about 0.4% less.
- Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.

## Other builds of this spec

- [Fire — Ignite / Heating Up](../research/raid/builds/fire-raid.md) (16/32/3, 925 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/0502152000001-35500201230133031-003-12)
- [Fire (optimized)](../research/raid/builds/opt-fire-raid-raid-dps.md) (18/31/2, 909 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/0502152000003-35500101230133031-002-12)

## Builds that play as a hybrid

- Frostfire — Frostfire Bolt (7/31/13) (7/31/13): 30+ points in Fire, but it plays as the [Frostfire](frostfire.md); it is ranked there

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

