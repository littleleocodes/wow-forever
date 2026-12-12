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

**How this pick was checked:** a full search on 2026-11-11 (under that date's simulator and rotation), then a point moved by hand on 2026-11-20 (the build's notes say why); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 945 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 814 | - |
| True Pre-BiS | 945 | +16.1% over Easy Pre-BiS |
| True BiS | 948 | +16.5% over Easy Pre-BiS |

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
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less<br>dungeon, Magistrate Barthilas, Stratholme | [Dreadmist Mask](https://www.wowhead.com/forever/item=16698), about 1.9% less<br>dungeon, Darkmaster Gandling, Scholomance | - |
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
| Trinket | [Fire Ruby](https://www.wowhead.com/forever/item=20036), about 0.7% less<br>quest: Destroy Morphaz | [Second Wind](https://www.wowhead.com/forever/item=11819), about 1.1% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Trinket | [Fire Ruby](https://www.wowhead.com/forever/item=20036), about 0.1% less<br>quest: Destroy Morphaz | [Second Wind](https://www.wowhead.com/forever/item=11819), about 0.4% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 1.1% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about the same as the 2nd<br>Warder Stilgiss, Blackrock Depths, about 23% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.3% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about the same as the 2nd<br>quest: It's Dangerous to Go Alone | Essence of Air, Essence of Water |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748), about 0.1% less<br>Pyromancer Loregrain, Blackrock Depths, about 23% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 10.8% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [The Postmaster's Trousers](https://www.wowhead.com/forever/item=13389) | Postmaster Malown, Stratholme, about 17% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) | Postmaster Malown, Stratholme, about 14% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) | Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less<br>dungeon, Magistrate Barthilas, Stratholme | [Dreadmist Mask](https://www.wowhead.com/forever/item=16698), about 1.9% less<br>dungeon, Darkmaster Gandling, Scholomance | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.2% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Arcane Crystal Pendant](https://www.wowhead.com/forever/item=20037), about 0.6% less<br>quest: Destroy Morphaz | Pyrite x4, Rosecap x4 |
| Shoulders | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 0.2% less<br>Ramstein the Gorger, Stratholme, about 11% a run | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Deep Woodlands Cloak](https://www.wowhead.com/forever/item=19121), about the same as the 2nd<br>quest: Wanted: Vile Priestess Hexx and Her Minions | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.1% less<br>Immol'thar, Dire Maul, about 17% a run | [Robe of Combustion](https://www.wowhead.com/forever/item=18450), about the same as the 2nd<br>dungeon, Guard Mol'dar, Dire Maul | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.4% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Ironweave Bracers](https://www.wowhead.com/forever/item=22313), about the same as the 2nd<br>dungeon, Halycon, Blackrock Spire | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about 0.6% less<br>dungeon, Dark Coffer, Blackrock Depths | [Dreadmist Wraps](https://www.wowhead.com/forever/item=16705), about the same as the 2nd<br>dungeon, Lorekeeper Polkelt, Scholomance | - |
| Waist | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589), about 0.6% less<br>Solakar Flamewreath, Blackrock Spire, about 17% a run | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | - |
| Legs | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about 0.5% less (loses The Postmaster 3-piece bonus)<br>Baron Rivendare, Stratholme, about 11% a run | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>dungeon, The Beast, Blackrock Spire | - |
| Feet | [Fire Striders](https://www.wowhead.com/forever/item=13369), about the same (loses The Postmaster 3-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.3% less (loses The Postmaster 3-piece bonus)<br>Darkmaster Gandling, Scholomance, about 11% a run | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Trinket | [Fire Ruby](https://www.wowhead.com/forever/item=20036), about 0.7% less<br>quest: Destroy Morphaz | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Fire Ruby](https://www.wowhead.com/forever/item=20036), about 0.1% less<br>quest: Destroy Morphaz | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 1.1% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about the same as the 2nd<br>Warder Stilgiss, Blackrock Depths, about 23% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about 0.3% less<br>General Drakkisath, Blackrock Spire, about 23% a run | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about the same as the 2nd<br>quest: It's Dangerous to Go Alone | Essence of Air, Essence of Water |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748), about 0.1% less<br>Pyromancer Loregrain, Blackrock Depths, about 23% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 10.8% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.5.

<details>
<summary>The True Pre-BiS set</summary>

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
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Tome of Fiery Arcana](https://www.wowhead.com/forever/item=19311) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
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
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Inferno Gloves](https://www.wowhead.com/forever/item=18408), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.2% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.6% less<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | **Alliance:** [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Fire Striders](https://www.wowhead.com/forever/item=13369), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.2% less<br>quest: The Princess Saved? | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.2% less<br>quest: The Princess Saved? | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | **Alliance:** [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 1.0% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Mindfang](https://www.wowhead.com/forever/item=20214) **PvP**, about 1.0% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Wit's Edge](https://www.wowhead.com/forever/item=276632), about 1.8% less<br>crafted | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP**, about 0.3% less<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 0.7% less<br>Pusillin, Dire Maul, about 21% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748), about 0.1% less<br>Pyromancer Loregrain, Blackrock Depths, about 23% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 13% (cap 17%).*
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
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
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
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.2% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 0.6% less<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Cindercloth Pants](https://www.wowhead.com/forever/item=14045), about 2.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Feet | [Fire Striders](https://www.wowhead.com/forever/item=13369), about 1.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.2% less<br>quest: The Princess Saved? | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.5% less<br>auction house | - |
| Finger | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.2% less<br>quest: The Princess Saved? | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.5% less<br>auction house | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Wit's Edge](https://www.wowhead.com/forever/item=276632), about 1.8% less<br>crafted | [Witchblade](https://www.wowhead.com/forever/item=13964), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 13% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.9% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Pyric Caduceus](https://www.wowhead.com/forever/item=11748), about 0.1% less<br>Pyromancer Loregrain, Blackrock Depths, about 23% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 13% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.2. Here it differs from True Pre-BiS outside the raid slots, in Waist (Sorcerer's Belt), Trinket (Smolderweb's Eye): the True BiS make chose them with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Sorcerer's Belt](https://www.wowhead.com/forever/item=226934) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Tome of Fiery Arcana](https://www.wowhead.com/forever/item=19311) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 2.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>auction house | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.3% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less<br>crafted, Tailoring | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 1.1% less<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.4% less<br>auction house | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.2% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Inferno Gloves](https://www.wowhead.com/forever/item=18408), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), about 0.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | **Alliance:** [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 2.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about 2.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Fire Striders](https://www.wowhead.com/forever/item=13369), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | - |
| Finger | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about 0.3% less<br>crafted, Enchanting | **Alliance:** [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.1% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | **Alliance:** [Sageclaw](https://www.wowhead.com/forever/item=20070) **PvP**, about 1.1% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Mindfang](https://www.wowhead.com/forever/item=20214) **PvP**, about 1.1% less<br>battleground (The Defilers, Exalted), The Defilers reputation | [Wit's Edge](https://www.wowhead.com/forever/item=276632), about 2.1% less<br>crafted | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Therazane's Touch](https://www.wowhead.com/forever/item=19315) **PvP**, about 0.3% less<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about 0.6% less<br>Pusillin, Dire Maul, about 21% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 14.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Waist (Sorcerer's Belt), Trinket (Smolderweb's Eye): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Sorcerer's Crown](https://www.wowhead.com/forever/item=226935) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=273906) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sorcerer's Bindings](https://www.wowhead.com/forever/item=226929) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Sorcerer's Belt](https://www.wowhead.com/forever/item=226934) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Legs | [Sorcerer's Leggings](https://www.wowhead.com/forever/item=226933) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Sorcerer's Sandals](https://www.wowhead.com/forever/item=226931) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Eye of Flame](https://www.wowhead.com/forever/item=3075), about 2.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>auction house | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.3% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less<br>crafted, Tailoring | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 1.1% less<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | [Mageflame Cloak](https://www.wowhead.com/forever/item=13007), about 1.4% less<br>auction house | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.2% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Inferno Gloves](https://www.wowhead.com/forever/item=18408), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), about 0.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Cindercloth Pants](https://www.wowhead.com/forever/item=14045), about 2.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>War Master Voone, Blackrock Spire, about 15% a run | [Fire Striders](https://www.wowhead.com/forever/item=13369), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Grand Crusader Dathrohan, Stratholme, about 19% a run | - |
| Finger | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.4% less<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.4% less<br>quest: The Princess Saved? | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.3% less<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.3% less<br>quest: The Princess Saved? | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about 0.6% less<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about 0.3% less<br>crafted, Enchanting | **Alliance:** [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.1% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Wit's Edge](https://www.wowhead.com/forever/item=276632), about 2.1% less<br>crafted | [Witchblade](https://www.wowhead.com/forever/item=13964), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 13% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.9% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 14.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl09sFFUYwPebXbpvXyG0I8I49vBRrG23u2VmliWlGLuQiEUw23jypLzdebv7YDqzmZm1cAPkYJQAQQ5SOBA0wWAqCV5sExLFmNSD0ZAg0QvEiOKBhPbQhGjUvNkt1IRwknjoS3bfm/fN92d+3/fem6FdBDpAA4Q+2AM1qMNBgHcAzgF8DKCujKSKlA6BfkYjpIPoAU2SP6ZAu/cUTZK3L4F2pkAT5NxJoHFyZT9NkvvvdWoLQJPkyxOgzW2lcfJ1lSbId2eBtpH5ilRMkBtT8v6/GY2TQyUaJyfGaYL8OSVvOTqufVCgSXL0OGh3pfq8053pmBV9dx1joTR27Dy8C8oRcRKUhdIkKL9tuwipo+L2h6tvm8fELTgitpMobijAjLLByBuWkbcMwzQMK5vP5w3DMEwrF/1yZtYwcrMKfK+0/6ycW0u7aCcl1xIraJz8zvVm152kK2g8awX0OUr0Npog909Ct3ZZeZrE1dSk0pqREqpkTfW0ov4KzLa5jZZhbc6aZtYysC+scRSuzevctbkbImvYIuwNcNTsH8adZY7bme8L7iOrMuHiRI27uMMXVWHjmDfB/QyKMMABM9+DO3wvCNFm46zKseL5aOK4cDNYYwE2XJv7aGGADq+EW7HaYL7NbSwd+JeTEhduFfe53oSbwcDDUkM4doATIqx5jRBlsDkzW/eEG7bchcyJwvY5NtxyjblVbuuDtEfd8JAYXZeOoMyAhPLJX2NNKFbQQqnuU/ewuvOmVw8fsDHMYWyZQ8/HJrjSgSgE3wtZKDwXA878cg37As6xInye9Zmws4vibFM8uDfw3H49KZ11HBHqp4q6AE03RjZnDkcmvUpFlAVzMBDjDYeFnt8boAS50a4HG1ndCTbanNd3CJ8PsroT2UQWYn5TmbPy5twQMturh9zGvgfuHVZtphNZJeR+5Mfn2bpwh3HAGhzqiZIkZ7kb+gd6AyzxIGwyR+Eiw0rDcVA+U6alEHo4sGkw39SUiXdEIJ1GOkEGTSNjGAZWRLUWBhgR4naAFjLXxly/nqP9ai9dm15DQE1djdIxN61JMhRydFV3O03Nw5LKlb16eBkDi6qG3CiqP8IjajT3H9dogzrqXjqsD1E9rZG4uuoqUJoglz4DVelQZCgU8ouymUfJMnr6MboWXdlNKZkH+VA3i1KJ3CyqZ5ZxgpF2pXUC6uqrsPIhLg1aQIdj6lfLmM4ofVF9gQ7o/bT9pzZCE+TKtKZBq8Ja+/mVaU1vnXenru9auomcur5Lb/Xq8WVMcQ1tvwyS3reSnqws8ktRPbuMiaynWnotaVPJxWgrulHUyaQiRxeam9KF4jI/deSpc7OoxdPngaZeessrR7GqO/WXaZeqNxfZ5Wj5zcy+SlPXEnI4Pbfb6m29jE7P7abPHgaNxsn7b+id6dWkTVVKMT16a92ypUd9RR+NFnZk6oF+0/J5WLx86OQxtu4os3BPsQ/FY1HbVIj0qUKg+3g8JadiByuFTtnHYoOFZyZPy/bNyPpK1H4Yse4oWgJH0l8osf+lhYXF0RNtz089cT9bov/XPipsa00U9sgvt9MQXcRujaTj5PN125d84BkwBAUYhTF4HWpQh/2wP/HPAMsJnfc=)
- True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl1FsFEUYgO/fO3rTKQ3HiLCuffgp1rbXu7K7x5FSjD2aiEUwbXzySdm7nbsb2O5edvcsvBhEHowxYJCQtPhA0IhBhQQTY5uQGHipDyYNCRJ9gRhRTEqkNaK+GDN7V8CE8CTxoZPczez/5///me//Z2aXdhBIgQoIPbAbqlCDAwBvAZwE+BiArYy0itQOgPaRSkiKaK/TJPljvl29/RhNkjfPgTpVoAny53w7TZATcynaQmZd9dNhmiQL8+3qwlaaJIvz7VKSIDeOAE2S35esf1uSH59L0QS5dBZonLw7ThPki7kUTZJfz4I6WZCD46De2krjZNHpzKRmRc8tR79THDt8Ct4G5ZA4Csqd4hQoP287A63viBsfrLphHBbX4ZAYJtESoAAzygY9r5t63tR1Q9fNbD6f13VdN8xc9MsZWV3PzSowp7T9oJxcSzvoakouJ1bQOPmFa42uM0lX0HjWDOhTlGgtNEH+Ogqd6nnlcRJnrVNKUyI1VMkabFJhP4Fl29xGUzc3Zw0ja+rYE1Y5CtfmNe7a3A3Rqtsi7A5wxOgdxB0ljsOW7wvuo1WxhIsTVe7idl9UhI1j3gT3MyjCAPuMfBdu970gRNsatyocy56PBo4LN4NVK8C6a3MfTQzQ4eVwK1bqlm9zG4v7/xWkyIVbwb2uN+FmMPCwWBeOHeCECKtePUQ52ZyRrXnCDZvhQsuJpu1zrLulquVWuK310y624R4xui4dQZkBCeWTv8caUMygiZLtZbutmvOqVwvvstGNQWy6Q8/HBrji/mgKvhdaofBcDLjll6rYE3COZeHzrG8JO7ukzjbU/XsCz+3VkjJY6pBgZxV2Bxph9GzOGIxceuWyKAnLwUCM1x0r9PzuACXIjXYt2GjVnGCjzXltu/B5v1VzIp9ohZjfVOJWaXNuAC3bq4Xcxp674R2r0kgnWuWQ+1Ecn2drwh3EPrN/oCtKkpRyN/T3dwdY5EHYYI7CRQvLdcdBuaZM0yD0sG9Tf75hKRPviEAGjWyCDBp6Rtd1LItKNQwwIsTtAE20XBtzvVqO9rJuuja9hgBrvRilY2FalWQo5Gh7ZxttXYT7Klf27OAyBhZVDbk6yr6DB9Ro7j+u0Tp12B46qA1QLa2SOGu/CJQmyLnPgSkpRU6FQn5JN/MgXUZLP8TWpCs7KSWLIBd1bVQakWuj7MQyTjDSjrRGgK26CCvv4VKhCXQwxi4tYzoj9Fn2DO3Temnb9y2EJsiFaVWFZoU1z/ML06rWvO+OXdl5/yFy7MpOrdmzI8uY4hradh4kvW8kPVlZ5MdR9v4yJrKequm1pIWRM9FRdHVUI1OKHJ1uHEqnR5f5rSNvnWujajx9Cmjrc695pWiubIf2PO1gWmOTnY+238zsi7T1ckIOpxd2md3Nl9HphV30yYOg0jh57xVtdXoVaWFKMaZFb61btnSxF7SRaGNHru7aNzyfgqXHe0Ee4uumMgu3FfuNeCxqmwqRPVUIdB6Jt0pR7EC5sFr2sVh/4YmpSdm+Hlpfjtq3Q+ZNRU3gUPorJfa/tLCwNHqk7enPHnmcLdH/Sx8WtjUFhd3yI24SoofY9aF0nHy5bvi+bz0dBqAAIzAGL0MVarAP9iX+GQC3T6UE)
- True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzkl1FsFEUYgO/fO3rTKQ3HiLCuffgp1rbXu7K7x5FSjD2aiEUwbXzySdm7nbsbWHYvu3sWXgwiD8YYSJCQtGhC0IhBhQQTY5uQGHipDyYNCRL1AWJEMSmR1ljjizGzdwVMCE8SHzrJ3cz+f/7/n/n+f2Z2aQeBFKiA0AO7oQo1OAjwFsApgI8B2MpIq0jtAGgfqYSkiPY6TZI/59rVO4/RJHnzPKiTBZogCz+kaIKcnE3RFjLjqp8O0ySZn2tX57fSJFmYa5eSBFmca6dJ8seS9e9L8hOz0vryOaAJ8sVsisbJ+xWaJL+dA3WiIAcnQL29lcbJgtOZSc2IntuOvlgcO3Ia3gblsDgGymJxEpRftp2F1nfEzQ9W3TSOiBtwWAyTaAlQgGllg57XTT1v6rqh62Y2n8/ruq4bZi765YysrudmFJhV2n5UTq2lHXQ1JVcSK2ic/Mq1RteZpCtoPGsG9ClKtBaaIH8dg071gvI4ibPWSaUpkRqqZA02obCfwbJtbqOpm5uzhpE1dewJqxyFa/Mad23uhmjVbRF2Bzhi9A7ijhLHYcv3BffRqljCxfEqd3G7LyrCxjFvnPsZFGGAfUa+C7f7XhCibe2zKhzLno8G7hNuBqtWgHXX5j6aGKDDy+FWrNQt3+Y2Fg/8K0iRC7eCe11v3M1g4GGxLhw7wHERVr16iHKyOSNb84QbNsOFlhNN2+dYd0tVy61wW+unXWzDPWJ0XTqCMg0Syid/jzWgmEETJdvLdls151WvFt5loxuD2HSHno8NcMUD0RR8L7RC4bkYcMsvVbEn4BzLwudZ3xJ2dkmdbaj79wSe26slZbDUYcHOKWwRGmH0bM4YjFx65bIoCcvBQOyrO1bo+d0BSpAb7Vqw0ao5wUab89p24fN+q+ZEPtEKMb+pxK3S5twAWrZXC7mNPXfDO1alkU60yiH3ozg+z9aEO4h9Zv9AV5QkKeVu6B/oDrDIg7DBHIWLFpbrjoNyTZmmQehh36b+fMNSJt4RgQwa2QQZNPSMrutYFpVqGGBEiNsBmmi5NuZ6tRztZd10bXoNAdZ6KUrH/JQqyVDI0fbONtq6APdVruzZoWUMLKoacm2UfQcPqNHcf1yjdeqwPXRQG6BaWiVx1n4JKE2Q858DU1KKnAqF/JJu+kG6jJZ+iK1JV3ZSShZALur6qDQi10fZyWWcYKQdaY0AW3UJVt7DpUIT6GCMXV7GdEbos+wZ2qf10rbvWwhNkItTqgrNCmue5xenVK153x2/uvP+Q+T41Z1as2dHlzHFNbTtAkh630h6srLIT6PsvWVMZD1V02tJCyNno6Po2qhGJhU5OtM4lM6MLvNbR94610fVePo00NbnXvNK0VzZDu152sG0xia7EG2/6ZkXaeuVhBxOze8yu5svo1Pzu+iTh0ClcfLuK9rq9CrSwpRiTIveWrds6WIvaCPRxo5c3bVveD4NS4/3gjzE1y1lBu4o9hvxWNQ2FSJ7qhDoPBpvlaLYwXJhtexjsf7CE5MTsn09tL4ctW+HzFuKmsCh9FdK7H9pYWFp9Ejb05898jhbov+XPixsawoKu+VH3ARED7EbQ+k4+XLd8H3fejoMQAFGYAxehirUYD/sT/wzAICDpXE=)

</details>

> **Notes on the lists**
>
> - Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet.
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP), or Dustfeather Sash without PvP, about 0.4% less.
> - Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The six core items give most of the gain; the flask alone is worth about 13%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one mana gem each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 35% of them.
> The gains were measured on 2026-12-11 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +12.8% | 2 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.7% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.2% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.8% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.5% | 14 |
| Major Mana Potion | restores mana, once a pull | +1.4% | 20 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
  Scroll of Imbue Greater Flame works on a staff only; with a staff it goes beside Wizard Oil, never in its place (+0.4% in the model with the Elemental Mage Staff (Spellblasting) in place of this set's weapons: a tie with the page's set); mages make them (Study, from a Light Feather; they come out of a Bundle of Scrolls), or on the auction house.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Major Mana Potion**: Alchemy.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of Fire Power | +10 fire damage, 1 hour | +0.7% | 14 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.6% | 14 |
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
- **The gains.** Measured 2026-12-11: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - the Demonic Rune taken away, your gems kept (the model uses a mage's gems in every run): about 0 / about 0 (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Flame + the oil: +0.4% / +0.3% (seeds 1 / 2)
  - staff + Scroll of Imbue Greater Frost + the oil: -0.9% / -0.9% (seeds 1 / 2)
  - staff + Scroll of Imbue Precision + the oil: -0.1% / -0.1% (seeds 1 / 2)
  - staff + the oil, no scroll: -0.9% / -0.9% (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: about 0 / -0.1% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil and Mageblood Elixir need the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Fire Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Mageblood Elixir, 1 Elixir of Fire Power, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Mana Ruby (your own gem).
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Fire Power, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Fire — Ignite / Heating Up](../research/raid/builds/fire-raid.md) (16/32/3, 924 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/0502152000001-35500201230133031-003-12)
- [Fire (optimized)](../research/raid/builds/opt-fire-raid-raid-dps.md) (18/31/2, 909 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/0502152000003-35500101230133031-002-12)

</details>

## Builds that play as a hybrid

<details>
<summary>Builds with 30+ points here that are ranked on a hybrid's page</summary>

- Frostfire — Frostfire Bolt (7/31/13): 30+ points in Fire, but it plays as the [Frostfire](frostfire.md); it is ranked there

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

