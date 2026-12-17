# Fire Mage — Raid (group)

[Mage](../README.md) > [Raid (group)](README.md) > Fire

**✅ Recommended** for raid (the best mage spec here, or within 3% of it).

**[Fire — Raid](../research/raid/builds/fire-open-raid.md)** (17/31/3) — [open the talent tree](https://talentsforever.com/mage/60/0502052001002-55500001230123031-003-12)

**Points with no effect on a boss:** **Improved Channeling** (5) is a tier point for **Arcane Subtlety**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Fire — Ignite / Heating Up), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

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

- **Combustion**: a cooldown, use it when the target has exactly 5 stacks of Fire Vulnerability (about 1 time a fight)
- Use your trinkets together with your big cooldowns; your potion is a mana potion: drink it whenever it is ready.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Fire keeps its own **Improved Scorch** debuff at 5 stacks, fires **Fire Blast** every 6 seconds, casts **Pyroblast** whenever three crits have made it a 1.5-second cast, keeps one stack of its **Arcane Blast** buff up, spends **Missile Barrage** procs on free **Arcane Missiles**, and fills with **Fireball** or **Scorch**. The best mage page in the simulator: 945 DPS in a full raid.

**Why it works**

- **Pyroblast** at 3 stacks of **Heating Up** is the first spell on the list (15 casts, 26%; its crits also feed **Ignite**, 12%): crits from **Fireball**, **Fire Blast** and **Scorch** each cut its 6-second cast by 25%, and **Fire Blast** adds a stack on every hit, so three stacks come about every 12 seconds and the cast takes 1.5 seconds. One hard cast before the pull lands as the fight starts.
- **Fire Blast** on cooldown (30 casts, 22%): every 6 seconds with **Improved Fire Blast**, instant, 10% crit from **Incineration** and 6% from **Critical Mass**; its crits start **Ignite** (40% of the hit over 4 seconds) and every hit feeds **Heating Up**.
- **Scorch** keeps Fire Vulnerability at 5 stacks (**Improved Scorch**: 3% more Fire damage per stack for 30 seconds) and refreshes it under 5 seconds left. It is also the short filler (18 casts in all, 8%): when **Fire Blast** will be back before a 3-second **Fireball** could land, the list casts a 1.5-second **Scorch** instead.
- **Fire Power** is why the burns matter: 3% more Fire damage per Fire effect of yours on the target, up to 12%, and Fire Vulnerability, **Ignite**, **Pyroblast**'s burn and **Fireball**'s burn are four. **Fireball** (18 casts, 21%) casts in 3 seconds with all five points of **Accelerant**; the list names rank 11 (rank 12 comes from a tome).
- The 17 Arcane points: one **Arcane Blast** about every 20 seconds (9 casts, 3%) keeps its buff on you (12% of your Intellect as spell damage for 18 seconds) and rolls 40% for **Missile Barrage**, which **Fireball** rolls at 20%; the proc's free, fast **Arcane Missiles** are 8% of the damage (6 casts). **Arcane Concentration** makes one cast in ten free.
- **Combustion** once Fire Vulnerability has 5 stacks (the list holds every cooldown until then; one a fight on its 3-minute cooldown): each Fire hit adds 10% Fire crit until you land 3 crits, which fills **Heating Up** fast.
- Mana: a mana potion whenever it is ready (2 a fight, the list's top line), a Demonic Rune (one a fight: it shares its cooldown with your mana gem), and **Master of Elements**' 20% refund on every Fire crit. The raid list no longer channels **Evocation**: the search dropped that line on 2026-11-10 (+0.4%). Without a raid's mana buffs the mana runs out in a long fight: the last fight-length run (training dummy, your own buffs; 2026-11-24, before client 1.60.1.71309) was a fifth lower at 6 minutes than at 3.

**Caveats**

- Mana without a raid's buffs: the simulator's list for playing alone adds **Evocation** below 10% mana with more than 25 seconds left.
- Several targets: **Flamestrike** (this build has no Blast Wave); **Fire Blast** hits one target only.
- Fire resistance: the simulator's boss resists nothing. Against a target that resists Fire, **Frostbolt** is your fallback and most of this list loses value.
- Threat: this build skips Burning Soul, so only **Arcane Subtlety** lowers your threat, and only for the Arcane spells; the simulator ignores threat.

**When to change it**

- In the last 3 seconds a **Fireball** would land too late: **Scorch** or **Fire Blast**.
- Moving: **Fire Blast** and the 1.5-second **Scorch** keep the stacks and **Heating Up** going; **Pyroblast** and **Fireball** wait.
- The list has no 2-stack **Pyroblast** line (the simulator's own Fire rotation, which this list is built on, dropped it): with 2 stacks and the boss about to die, a **Scorch** and a **Fire Blast** in the same 3 seconds are its choice.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arcane | 17 | Arcane Subtlety 2, Arcane Concentration 5, Missile Barrage 2, Arcane Blast 1, Arcane Meditation 2, Improved Channeling 5 (tier point: needed to reach Arcane Subtlety) |
| Fire | 31 | Incineration 5, Accelerant 5, Ignite 5, Pyroblast 1, Improved Fire Blast 2, Improved Scorch 3, Heating Up 1, Master of Elements 2, Critical Mass 3, Fire Power 3, Combustion 1 |
| Frost | 3 | Precision 3 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-11 (under that date's simulator and rotation), then a point moved by hand on 2026-11-20 (the build's notes say why); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 945 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 812 | - |
| True Pre-BiS | 945 | +16.4% over Easy Pre-BiS |
| True BiS | 979 | +20.5% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.5.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [The Postmaster's Trousers](https://www.wowhead.com/forever/item=13389) | Postmaster Malown, Stratholme, about 17% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) | Postmaster Malown, Stratholme, about 14% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) | Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less<br>dungeon, Magistrate Barthilas, Stratholme | [Cowl of Dark Ambition](https://www.wowhead.com/forever/item=280072), about 1.7% less<br>Unbound Spirit, Blackmaw Hold, about 31% a run | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.2% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Arcane Crystal Pendant](https://www.wowhead.com/forever/item=20037), about 0.6% less<br>quest: Destroy Morphaz | Pyrite x4, Rosecap x4 |
| Shoulders | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 0.2% less<br>Ramstein the Gorger, Stratholme, about 11% a run | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about 0.3% less<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.1% less<br>Immol'thar, Dire Maul, about 17% a run | [Robe of Combustion](https://www.wowhead.com/forever/item=18450), about the same as the 2nd<br>dungeon, Guard Mol'dar, Dire Maul | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.4% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Ironweave Bracers](https://www.wowhead.com/forever/item=22313), about the same as the 2nd<br>dungeon, Halycon, Blackrock Spire | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about 0.6% less<br>dungeon, Dark Coffer, Blackrock Depths | [Dreadmist Wraps](https://www.wowhead.com/forever/item=16705), about the same as the 2nd<br>dungeon, Lorekeeper Polkelt, Scholomance | - |
| Waist | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589), about 0.6% less<br>Solakar Flamewreath, Blackrock Spire, about 17% a run | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about 0.5% less (loses The Postmaster 3-piece bonus)<br>Baron Rivendare, Stratholme, about 11% a run | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>dungeon, The Beast, Blackrock Spire | - |
| Feet | [Fire Striders](https://www.wowhead.com/forever/item=13369), about the same (loses The Postmaster 3-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.3% less (loses The Postmaster 3-piece bonus)<br>Darkmaster Gandling, Scholomance, about 11% a run | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Trinket | [Fire Ruby](https://www.wowhead.com/forever/item=20036), about 0.7% less<br>quest: Destroy Morphaz | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about the same as the 2nd<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Trinket | [Fire Ruby](https://www.wowhead.com/forever/item=20036), about 0.1% less<br>quest: Destroy Morphaz | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about the same as the 2nd<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 1.1% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about the same as the 2nd<br>Warder Stilgiss, Blackrock Depths, about 23% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.3% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about the same as the 2nd<br>quest: It's Dangerous to Go Alone | Essence of Air, Essence of Water |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748), about 0.1% less<br>Pyromancer Loregrain, Blackrock Depths, about 23% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 10.8% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.5.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Sorcerer's Mantle](https://www.wowhead.com/forever/item=226936) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Tome of Fiery Arcana](https://www.wowhead.com/forever/item=19311) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>auction house | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.1% less<br>auction house | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.6% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.1% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Inferno Gloves](https://www.wowhead.com/forever/item=18408), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.2% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.6% less<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Fire Striders](https://www.wowhead.com/forever/item=13369), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 1.0% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Witchblade](https://www.wowhead.com/forever/item=13964), about 2.0% less<br>Darkmaster Gandling, Scholomance, about 13% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP**, about 0.3% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 0.7% less<br>Pusillin, Dire Maul, about 21% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748), about 0.1% less<br>Pyromancer Loregrain, Blackrock Depths, about 23% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 13% (cap 17%).*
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
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>auction house | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.1% less<br>auction house | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.6% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.1% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Netherflame Cuffs](https://www.wowhead.com/forever/item=254065) *(you need Tailoring)*, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Inferno Gloves](https://www.wowhead.com/forever/item=18408), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.2% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.6% less<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Cindercloth Pants](https://www.wowhead.com/forever/item=14045), about 2.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Feet | [Fire Striders](https://www.wowhead.com/forever/item=13369), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.5% less<br>auction house | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.5% less<br>auction house | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964), about 2.0% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Grove Subjugator's Blade](https://www.wowhead.com/forever/item=287034), about 2.4% less<br>world drop, Azshara | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.9% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748), about 0.1% less<br>Pyromancer Loregrain, Blackrock Depths, about 23% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 13% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 63.6. Here it differs from True Pre-BiS outside the raid slots, in Head (Spellweaver's Turban), Trinket (Briarwood Reed), Main hand (Elemental Mage Staff): the raid items (Shoulders, Back, Wrist, Legs, Feet, Ranged/relic) break True Pre-BiS's Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc), so the set is chosen again around them.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) *(True Pre-BiS's Sorcerer's Crown wins only with the Sorcerer's Regalia 6-piece bonus; True BiS doesn't keep it)* | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=280454) *(a raid reward)* | Corrupted Pauldrons of the Warden from Kathris (Hyjal Summit; seen in 17 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Black Court Bindings](https://www.wowhead.com/forever/item=279047) *(a raid reward)* | Onyxia, Onyxia's Lair, about 1.9% a kill | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Wildweave Pants](https://www.wowhead.com/forever/item=278389) *(a raid reward)* | Tracker Stillwind, Hyjal Summit, seen in 1 of 7 kills | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Manaflare Boots](https://www.wowhead.com/forever/item=280452) *(a raid reward)* | Corrupted Boots of the Warden from Tracker Stillwind (Hyjal Summit; seen in 2 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Elemental Mage Staff](https://www.wowhead.com/forever/item=944) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Wand of Forgotten Wails](https://www.wowhead.com/forever/item=278226) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 10% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 2.3% less<br>auction house | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.9% less<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: Celebrating Good Times | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.3% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less (loses the Manaflare Regalia 2-piece bonus)<br>crafted, Tailoring | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 1.1% less (loses the Manaflare Regalia 2-piece bonus)<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | *without the raids:* [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.4% less<br>auction house | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.2% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | *without the raids:* [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.4% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about 2.1% less<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less<br>crafted, Tailoring | [Inferno Gloves](https://www.wowhead.com/forever/item=18408), about the same as the 2nd<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.1% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | *without the raids:* [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 2.3% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | *without the raids:* [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.9% less (loses the Manaflare Regalia 2-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Fire Striders](https://www.wowhead.com/forever/item=13369), about the same as the 2nd (loses the Manaflare Regalia 2-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about 0.3% less<br>crafted, Enchanting | [Fire Ruby](https://www.wowhead.com/forever/item=20036), about 0.5% less<br>quest: Destroy Morphaz | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about 0.1% less<br>crafted, Enchanting | [Fire Ruby](https://www.wowhead.com/forever/item=20036), about the same as the 2nd<br>quest: Destroy Morphaz | - |
| Main hand | *without the auction house:* [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 1.1% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Witchblade](https://www.wowhead.com/forever/item=13964), about 2.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | *without the raids:* [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 16.1% (cap 17%).*
*Set bonuses on: Manaflare Regalia (2pc).*
*Currency: 200 Tarnished Undermine Reals.*
*1 of the 5 sets here is a close call: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl19sFFUXwPfMLO3tLYR2Pj4Yxz4cirXtdrfMzLKkFGMXErEIZhufjA/K3Z27uxemM+vMrIU3RB6MEiDIgy2YEDTBYJAEX2wTEsWY1AcCIUGiLxAjgg8klIcmxETNnd0CJoQniQ89ye69c0/On/mdM/fO0C4CHaADQh/sgCrUYC/A+wAnAD4H0JbGWkVqh8CY1AnpIMbbtJX8cQb0u/+jreS9s6Afy9MkOXEEqEpuvUFbyf0PO/V5oK3k28Ogz22kKvm+QpPk0nGgLeRiVRqq5FKVquQvRlVyWc4Oj1OVfFKhLeTAuP5xnraSA4dAvyON77nd6Y5Z0XfHNeeLYwdPwgeg7BdHQJkvToFya9NpaDsgbn66/KZ1UNyA/WIzibOGPMwoa8ycaZs52zQt07QzuVzONE3TsrPxL2tlTDM7q8Blpf0X5cRK2kU7KbmSXEJV8js3GkN3K11C1Ywd0ucoMVpoktw/At36OeX/RNXappTmitRQJWNpk4r2GzDH4Q7apr0+Y1kZ28S+qMpReA6vcc/hXoSs7oioN8RRq38Yt5Y4bmZBIHiArMKEhxNV7uGWQFSEg2P+BA/SKKIQB6xcD24J/DBCh42zCseyH6CF48JLY5WFWPccHqCNIbq8HG3ESp0FDnewuOcfQYpceBXc5fkTXhpDH4t14TohToio6tcjlMlmrUzNF17UDBcxN0474Fj3SlXmVbhjDNIebc1DYnRVKoYyAxLKF3+ONaDYYROltkvbwWruW34tesDGtIax6Q79ABvginviFAI/YpHwPQw5C0pV7As5x7IIeCZgwsksqDMN9eDO0Pf6jVYZrGO/0L5UtHlohDEzWWs4dumXy6IkmIuhGK+7LPKD3hAlyLVOLVzLam641uG8tkUEfJDV3Ngnsghz60qcldZnh5A5fi3iDvY9CO+ySqOcyMoRD+I4Ac/UhDeMA/bgUE9cJLnKvSjY0xtikYdRgzkKDxmW666L8p7STYPIx4F1g7mGpSy8K0IZNLYJ02iZadM0sSwq1SjEmBB3QrSReQ5m+40s7dd66crUCgJa24W4HHPTuiRDIUuXdbfTtnvwSOfKUdu3iIHFXUOuFbSf4DE9mv2Xe7ROXW0nHTaGqJHSiaotuwCUJsnZr0BTOhSZCoXcgm7mcbq0kXqCrU2XdlNK7oG8qesFaUSuF7Rji7jASLtSBgFt+QVY+hCXDk2gwwntu0VMZ5S+qL1AB4x+2v5zC6FJcn5a16HZYc39/Py0bjTPu6NXtz26iRy9us1ojtqhRUxxBW0/B5LeRUlPdhb5taAdX8REVlM9tZK0aOR0vBVdKxhkSpGzU41N6VRhkZ868tS5XtDV1EmgbS+945fiXLWtxsu0SzMaD9m5+PGbmX2Vtl1Jyun03Ha7t/kyOj23nT67D3Sqko/eNDpTy0mLphQTRvzWumFDj/aKMRo/2LGrB/YNzydh4fJhkCf4uq3Mwl3FeVdNxLIuH9tThUD3IbVNLiX2lvOdckwkBvPPTE1K+WFkdTmWH0fs24qexJHUN0riP5EovzB7qvL8maceZ0P8/9pn+U3NhfwO+d02CfFF4sZISiVfr9r8yOedCUOQh1EYg9ehCjXYDbuTfw8ArHmdOw==)
- True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl1FsFEUYgO/fO3rTKQ3HiLCuffgp1rbXu7K7x5FSjD2aiEUwbXzySdm7nbsb2O5edvcsvBhEHowxYJCQtPhA0IhBhQQTY5uQGHipDyYNCRJ9gRhRTEqkNaK+GDN7V8CE8CTxoZPczez/5///me//Z2aXdhBIgQoIPbAbqlCDAwBvAZwE+BiArYy0itQOgPaRSkiKaK/TJPljvl29/RhNkjfPgTpVoAny53w7TZATcynaQmZd9dNhmiQL8+3qwlaaJIvz7VKSIDeOAE2S35esf1uSH59L0QS5dBZonLw7ThPki7kUTZJfz4I6WZCD46De2krjZNHpzKRmRc8tR79THDt8Ct4G5ZA4Csqd4hQoP287A63viBsfrLphHBbX4ZAYJtESoAAzygY9r5t63tR1Q9fNbD6f13VdN8xc9MsZWV3PzSowp7T9oJxcSzvoakouJ1bQOPmFa42uM0lX0HjWDOhTlGgtNEH+Ogqd6nnlcRJnrVNKUyI1VMkabFJhP4Fl29xGUzc3Zw0ja+rYE1Y5CtfmNe7a3A3Rqtsi7A5wxOgdxB0ljsOW7wvuo1WxhIsTVe7idl9UhI1j3gT3MyjCAPuMfBdu970gRNsatyocy56PBo4LN4NVK8C6a3MfTQzQ4eVwK1bqlm9zG4v7/xWkyIVbwb2uN+FmMPCwWBeOHeCECKtePUQ52ZyRrXnCDZvhQsuJpu1zrLulquVWuK310y624R4xui4dQZkBCeWTv8caUMygiZLtZbutmvOqVwvvstGNQWy6Q8/HBrji/mgKvhdaofBcDLjll6rYE3COZeHzrG8JO7ukzjbU/XsCz+3VkjJY6pBgZxV2Bxph9GzOGIxceuWyKAnLwUCM1x0r9PzuACXIjXYt2GjVnGCjzXltu/B5v1VzIp9ohZjfVOJWaXNuAC3bq4Xcxp674R2r0kgnWuWQ+1Ecn2drwh3EPrN/oCtKkpRyN/T3dwdY5EHYYI7CRQvLdcdBuaZM0yD0sG9Tf75hKRPviEAGjWyCDBp6Rtd1LItKNQwwIsTtAE20XBtzvVqO9rJuuja9hgBrvRilY2FalWQo5Gh7ZxttXYT7Klf27OAyBhZVDbk6yr6DB9Ro7j+u0Tp12B46qA1QLa2SOGu/CJQmyLnPgSkpRU6FQn5JN/MgXUZLP8TWpCs7KSWLIBd1bVQakWuj7MQyTjDSjrRGgK26CCvv4VKhCXQwxi4tYzoj9Fn2DO3Temnb9y2EJsiFaVWFZoU1z/ML06rWvO+OXdl5/yFy7MpOrdmzI8uY4hradh4kvW8kPVlZ5MdR9v4yJrKequm1pIWRM9FRdHVUI1OKHJ1uHEqnR5f5rSNvnWujajx9Cmjrc695pWiubIf2PO1gWmOTnY+238zsi7T1ckIOpxd2md3Nl9HphV30yYOg0jh57xVtdXoVaWFKMaZFb61btnSxF7SRaGNHru7aNzyfgqXHe0Ee4uumMgu3FfuNeCxqmwqRPVUIdB6Jt0pR7EC5sFr2sVh/4YmpSdm+Hlpfjtq3Q+ZNRU3gUPorJfa/tLCwNHqk7enPHnmcLdH/Sx8WtjUFhd3yI24SoofY9aF0nHy5bvi+bz0dBqAAIzAGL0MVarAP9iX+GQC3T6UE)
- True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl19sFFUXwPfMLt3bUwi78/HBOPbhUKxtt7tlZpYlpRi7NBGLYLbxySdldufu7oVhZjMza+ENsVGjhiZITKgmEjTBoIDBxNgmJAZe6oMJIUGiLxAjiokaSiKJMRIzs1vAhPAk8aE32b0z5+T8md85994Z7GaQAgUI+mEn1KEB+wFeBzgK8BGAvDzSSqF2GNT3FcZSTJ3EJPvzJCg3/odJ9sppUGaKmGCvTqcxwd7cn8YONu8on4xhkr02lVYWNmOS3fxlRShJsGvTgEn2++1Uy3pqOt2Sv3MhhQl2/hRggn1+IYVxdoBjB/s0qfy2GWOYYBf/SvVkU/Oi/1dbu1WeOHgM3gBpShwC6VZ5BqSftpyAzrfEtQ9WXtMPiqswJcZYlDsUYU5apxU0QysYmqZrmpErFAqapmm6kY9+eT2nafl5CS5IXd9LR1djN6aRXUwswzj7mautqSeJyzCeM3x8DJnagQn2xyHoUc5I/2dxuXNGaktCDUo5XT4iyT+CaVncIkMzNuZ0PWdo1B/UOQnH4g3uWNwJyGxaIujzaVwfGKFtFU5jpucJ7pFZM4VDk3Xu0FZP1IRFE+4k97IkAp8G9UIvbfVcPyDL3GPWOFVdj3TaI5ws1U2fmo7FPTLIJ5tXg81Ua5qexS0q7/tHkDIXTo12O+6kkyXfpXJT2JZPkyKou82AwmTzeq7hCidohwtMO0rb49R0KnXTqXFLHcJeed1dYrgmE0GZgxDKx7cnWlAMv41S3i3vNBv2i24juMNG00eo7Y5cj1rgyvuiFDw3MAPhOuRz06vUqd/nnKrC4znPFFZuUZ1rqYd2+a4zoCbDYKkpIZ+S5FvQCqPl8vpI5NKtVkVFmDb5Yk/TNgPX6/MpBLneavjrzYbtr7c4b2wVHh8yG3bkk8yAChsq3KxszA+TabmNgFvUfye8bdZa5SSzGnAviuPxXEM4IzRoDA33RkUKpdwJvH19PpW5H7SYk3DIpGrTtil8pmzbIHBpcMNQoWUZFt4Wfhg0svGzpGtZTdOoKmr1wKeIELd8Msh0LMoPqHkckPtwdWYVA7nzXFSOhVklJIOQxxU9Xdh5E+7p3HCWDyxhYFHXsMsl+Vu4T4/m/+UebaIt78IRdRjVjMLi8opzgJhgpz8DWUpJYSoIhUXd3P10WTXzAFsDl/cgspsQPtSVUmjErpTkd5dwgQm7MyoDeeU5WH4XlwJtoCMx+fwSpjOOT8pP4KA6gF3fdTBMsLOzigLtDmvv52dnFbV93h2+tP3eTeTwpe1qe5anlzDFVdh1BkJ6X4f0ws5iP5Tk95YwkbWoZFazDpmdiLaiyyWVzUjh1fHWpnS8tMRPnfDUuVJS4pljgJ1PveRWolzlberT2C2rrUV2Jlp+c/PPYufFRHg5u7DD6Gu/jM4u7MBHD4CCcfb2C2o6s5J1yFI5pkZvrZs29crPqOPRwo5c3bFveT4Gi7d3gzzA13VpHm5I1svxWDQ2FCN7lBj0TMc7Q1Fsf7WYDudYbKj4yMyRcHw1urYajW9GjeuSkqDRzJdS7D8ZQXHx6qGOx08+9Dibov/nPixuaQuKO8OvtyMQ3cSujmbi7Is1Y/d85GkwDEUYhwl4HurQgL2wN/H3AGM0nwM=)

</details>

> **Notes on the lists**
>
> - Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it.
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, about 0.4% less.
> - Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The six core items give most of the gain; the flask alone is worth about 13%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one mana gem each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 35% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +12.8% | 2 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.7% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.2% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.8% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.6% | 14 |
| Major Mana Potion | restores mana, once a pull | +1.5% | 20 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
  Scroll of Imbue Greater Flame works on a staff only; with a staff it goes beside Wizard Oil, never in its place (+0.3% in the model with the Elemental Mage Staff (Spellblasting) in place of this set's weapons: a tie with the page's set); mages make them (Study, from a Light Feather; they come out of a Bundle of Scrolls), or on the auction house.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Major Mana Potion**: Alchemy.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of Fire Power | +10 fire damage, 1 hour | +0.7% | 14 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.7% | 14 |
| Mana Ruby (your own gem) | restores mana, once a pull | in every run (the model always uses your gems) | conjured |

<details>
<summary>Where they come from</summary>

- **Elixir of Fire Power**: Alchemy.
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Mana Ruby (your own gem)**: Your own spell, Conjure Mana Ruby. Conjure it before the raid and again after each use.
  Demonic Rune or Dark Rune in its place: about 0 in the model; they share its cooldown, so buying or farming runes gains a mage nothing.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | +0.2% | 14 |

<details>
<summary>Where they come from</summary>

- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 14 × Elixir of the Mongoose
- [ ] 20 × Major Mana Potion
- [ ] 14 × Elixir of Fire Power
- [ ] 14 × Cerebral Cortex Compound (turn-in)
- [ ] Mana Ruby, conjured before the raid

Optional (marginal or about 0 in the model):

- [ ] 14 × Greater Mageblood Elixir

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
  - the Demonic Rune taken away, your gems kept (the model uses a mage's gems in every run): about 0 / about 0 (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Flame + the oil: +0.3% / +0.3% (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Frost + the oil: -1.0% / -1.0% (seeds 1 / 2)
  - staff + Scroll of Imbue Precision + the oil: -0.1% / -0.1% (seeds 1 / 2)
  - staff + the oil, no scroll: -1.0% / -1.0% (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: about 0 / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil and Mageblood Elixir need the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Fire Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Mageblood Elixir, 1 Elixir of Fire Power, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Mana Ruby (your own gem).
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Fire Power, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil stays on the weapon through a death (checked in game).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Fire — Ignite / Heating Up](../research/raid/builds/fire-raid.md) (16/32/3, 924 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/0502152000001-35500201230133031-003-12)
- [Fire (optimized)](../research/raid/builds/opt-fire-raid-raid-dps.md) (18/31/2, 908 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/0502152000003-35500101230133031-002-12)

</details>

## Builds that play as a hybrid

<details>
<summary>Builds with 30+ points here that are ranked on a hybrid's page</summary>

- Frostfire — Frostfire Bolt (7/31/13): 30+ points in Fire, but it plays as the [Frostfire](frostfire.md); it is ranked there

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

