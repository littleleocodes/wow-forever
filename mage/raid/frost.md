# Frost Mage — Raid (group)

[Mage](../README.md) > [Raid (group)](README.md) > Frost

**[Frost — Raid](../research/raid/builds/frost-ml-raid.md)** (17/2/32) — [open the talent tree](https://talentsforever.com/mage/60/0232152000002-2-053500030100331251-12)

**Points with no effect on a boss:** **Arcane Resilience** (3) and **Improved Channeling** (2) are tier points for **Arcane Subtlety**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds); it beat the hand-made build (Frost — Winter's Chill). A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Ice Barrier**, **Frostbolt**.

**Then press the first one that is ready**, top to bottom:

1. **Cold Snap** when **Cone of Cold** is at least 7 seconds from ready; no global cooldown, so press it alongside the others
2. **Cone of Cold** when the target has exactly 5 stacks of Winter's Chill
3. **Ice Lance** when you have exactly 1 stack of Fingers of Frost and you are casting Frostbolt
4. **Ice Barrier** when Frigid Power has under 3 seconds left
5. **Frostbolt**

**Frostbolt** is your filler: cast it whenever nothing above is ready.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Frost in a raid builds **Winter's Chill** on the boss with **Frostbolt** and spends it with **Cone of Cold**: every Frostbolt adds a stack, and at five stacks Cone of Cold deals twice its damage plus 35% of your spell damage, a quarter of the build's damage from one cast about every 15 seconds. **Ice Lance** takes the second charge of each **Fingers of Frost** proc, **Ice Barrier** keeps Frigid Power up, and **Cold Snap** buys one more Cone of Cold a fight. Cone of Cold is a cone in front of you: stand within 10 yards of the boss and face it (behind it, with the melee). 854 DPS in a full raid. This build is this project's machine-learning search's 17/2/32 under the official simulator's Frost list; the simulator's own Frost build (Frost Med, 18/0/33, under Other builds) is 0.8% behind it on both seeds (854 / 854 against 847 / 847 in this page's True Pre-BiS set).

**Why it works**

- **Frostbolt** is the base: 60 casts and 67% of the damage, at rank 10, the trainer's top rank. **Improved Frostbolt** takes its cast to 2.5 seconds, **Ice Shards** doubles its critical bonus and **Precision** adds 6% hit. With 5 points in **Winter's Chill** every Frostbolt that hits puts a stack on the boss: 20% more damage from your next **Cone of Cold** and 7% of your spell damage added to it, up to 5 stacks.
- **Cone of Cold** at five stacks (12 casts, 25% of the damage): twice its damage and 35% of your spell damage on top, and **Improved Cone of Cold** adds 35%. Its 10-second cooldown is shorter than five Frostbolts, so the list waits for the stacks, not for the cooldown. 
- **Ice Lance** on the last charge of **Fingers of Frost** (6 casts, 8%): each chill has a 15% chance to give you two charges that make your next spells count as cast on a frozen target, which **Shatter** turns into 50% more critical chance. The first charge goes to a Frostbolt; the instant Ice Lance takes the second and adds a Winter's Chill stack of its own.
- **Ice Barrier** before the pull and whenever Frigid Power has under 3 seconds left (4 casts): 15% more Frost damage for a minute, and 5% more while the shield holds.
- **Cold Snap** once a fight, when **Cone of Cold** still has 7 seconds or more of its cooldown left: it ends every other Frost cooldown, so one more five-stack Cone. This build takes no Ice Block.

**Caveats**

- Range: **Cone of Cold** reaches 10 yards in front of you. Where you cannot stand that close or face the boss, it goes: cast **Frostbolt** instead, and the **Winter's Chill** points add nothing. The simulator's fights stand you at 10 yards.
- Frost Med, the simulator's own 18/0/33 under Other builds, plays the same list and is 0.8% behind on both seeds: above the 0.5% a build needs to lead, but close. If you already have its talents, the difference is small.
- Threat: **Frost Channeling** (3 points) takes 30% off your Frost spells' threat and 15% off their mana cost; **Arcane Subtlety** takes 30% off your Arcane threat, and its 15 Spell Piercing counts toward Forever's piercing bonus.
- Mana: below 5% the list uses your mana gem and channels **Evocation**. With a raid's mana buffs a 3-minute fight never gets there; a long fight does.
- Several targets: **Blizzard**, and **Cone of Cold** hits everything in the cone. The simulator's fights are one boss.

**When to change it**

- If you cannot stand within 10 yards of the boss: **Frostbolt** in place of **Cone of Cold**.
- When raid damage breaks the shield, recast **Ice Barrier** as soon as its 30-second cooldown allows: the extra 5% lasts only while the shield holds.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arcane | 17 | Improved Channeling 2 (tier point: needed to reach Arcane Subtlety), Arcane Resilience 3 (tier point: needed to reach Arcane Subtlety), Arcane Subtlety 2, Magic Absorption 1, Arcane Concentration 5, Missile Barrage 2, Arcane Meditation 2 |
| Fire | 2 | Incineration 2 |
| Frost | 32 | Improved Frostbolt 5, Precision 3, Ice Shards 5, Frost Channeling 3, Ice Lance 1, Shatter 3, Improved Cone of Cold 3, Cold Snap 1, Fingers of Frost 2, Winter's Chill 5, Ice Barrier 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-20 (under that date's simulator and rotation), then a point moved by hand on 2026-12-04 (the build's notes say why); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 854 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 749 | - |
| True Pre-BiS | 854 | +13.9% over Easy Pre-BiS |
| True BiS | 893 | +19.2% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.6.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Boreal Mantle](https://www.wowhead.com/forever/item=11782) | Warder Stilgiss, Blackrock Depths, about 22% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Riptide Shoes](https://www.wowhead.com/forever/item=18307) | Hydrospawn, Dire Maul, about 18% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Wand of Biting Cold](https://www.wowhead.com/forever/item=19108) | quest: Korrak the Bloodrager | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.5% less<br>dungeon, Magistrate Barthilas, Stratholme | [Cowl of Dark Ambition](https://www.wowhead.com/forever/item=280072), about 2.2% less<br>Unbound Spirit, Blackmaw Hold, about 31% a run | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Horn of Ve'han](https://www.wowhead.com/forever/item=275736), about the same as the 2nd<br>quest: Work Well Done | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.8% less<br>Baron Rivendare, Stratholme, about 20% a run | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Frostweaver Cape](https://www.wowhead.com/forever/item=12968), about the same<br>dungeon, The Beast, Blackrock Spire | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Coldtouch Phantom Wraps](https://www.wowhead.com/forever/item=13535), about 1.0% less<br>dungeon, Baroness Anastari, Stratholme | [Freezing Lich Robes](https://www.wowhead.com/forever/item=14340), about 1.5% less<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.4% less<br>quest: Water of Hyjal | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.4% less<br>quest: Winterfall Activity | [Shivery Handwraps](https://www.wowhead.com/forever/item=18693), about the same as the 2nd<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Waist | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about 0.4% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589), about the same as the 2nd<br>Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.9% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.3% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.7% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.7% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about 1.1% less<br>dungeon, Cannon Master Willey, Stratholme | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.4% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about the same as the 2nd<br>dungeon, Cannon Master Willey, Stratholme | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 0.8% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about the same as the 2nd<br>Warder Stilgiss, Blackrock Depths, about 23% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.1% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run<br>*May be the best:* [Depleted Eye of Influence](https://www.wowhead.com/forever/item=275630), about 0.8% less on its stats alone (its effect is not simulated) | Essence of Air, Essence of Water |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 10.8% (cap 17%).*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.1.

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
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)* | crafted, Enchanting | - |
| Main hand | [Elemental Mage Staff](https://www.wowhead.com/forever/item=944) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Wand of Biting Cold](https://www.wowhead.com/forever/item=19108) | quest: Korrak the Bloodrager | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Boreal Mantle](https://www.wowhead.com/forever/item=11782), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 22% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 1.3% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 1.3% less<br>crafted, Tailoring | - |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Netherfroth Cuffs](https://www.wowhead.com/forever/item=254063) *(you need Tailoring)*, about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.2% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.6% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Riptide Shoes](https://www.wowhead.com/forever/item=18307), about 1.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Hydrospawn, Dire Maul, about 18% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | *without Enchanting:* [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | *without the auction house:* Sageblade + Tome of the Ice Lord, about 1.0% less<br>crafted, Blacksmithing | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 12.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 63.1. Here it differs from True Pre-BiS outside the raid slots, in Head (Spellweaver's Turban), Wrist (Dryad's Wrist Bindings): the raid items (Shoulders, Back, Legs, Feet, Trinket) break True Pre-BiS's Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc), so the set is chosen again around them.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) *(True Pre-BiS's Sorcerer's Crown wins only with the Sorcerer's Regalia 6-piece bonus; True BiS doesn't keep it)* | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=280454) *(a raid reward)* | Corrupted Pauldrons of the Warden from Kathris (Hyjal Summit; seen in 17 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** *(True Pre-BiS's Sorcerer's Bindings wins only with the Sorcerer's Regalia 6-piece bonus; True BiS doesn't keep it)* | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Sorcerer's Gauntlets](https://www.wowhead.com/forever/item=226930) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Wildweave Pants](https://www.wowhead.com/forever/item=278389) *(a raid reward)* | Tracker Stillwind, Hyjal Summit, seen in 1 of 7 kills | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Manaflare Boots](https://www.wowhead.com/forever/item=280452) *(a raid reward)* | Corrupted Boots of the Warden from Tracker Stillwind (Hyjal Summit; seen in 2 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Prism of Duality](https://www.wowhead.com/forever/item=278304) *(effect not simulated)* *(a raid reward)* | Anara Chillwind, Hyjal Summit, seen in 5 of 23 kills | - |
| Main hand | [Elemental Mage Staff](https://www.wowhead.com/forever/item=944) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Wand of Biting Cold](https://www.wowhead.com/forever/item=19108) | quest: Korrak the Bloodrager | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.6% less<br>dungeon, Magistrate Barthilas, Stratholme | [Spellpower Goggles Xtreme Plus](https://www.wowhead.com/forever/item=15999) *(you need Engineering 270 to wear it)*, about 3.0% less<br>crafted, Engineering | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.3% less<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.7% less (loses the Manaflare Regalia 2-piece bonus)<br>crafted, Tailoring | [Boreal Mantle](https://www.wowhead.com/forever/item=11782), about the same as the 2nd (loses the Manaflare Regalia 2-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 22% a run | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | [Frostweaver Cape](https://www.wowhead.com/forever/item=12968), about the same as the 2nd<br>dungeon, The Beast, Blackrock Spire | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.4% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.8% less<br>crafted, Tailoring | - |
| Wrist | [Netherfroth Cuffs](https://www.wowhead.com/forever/item=254063) *(you need Tailoring)*, about 2.0% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.5% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.0% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.0% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 1.4% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | *without the raids:* [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.9% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | *without the raids:* [Riptide Shoes](https://www.wowhead.com/forever/item=18307), about 1.4% less (loses the Manaflare Regalia 2-piece bonus)<br>Hydrospawn, Dire Maul, about 18% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 1.7% less (loses the Manaflare Regalia 2-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | *without the raids:* [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | *without the auction house:* Sageblade + Tome of the Ice Lord, about 0.8% less<br>crafted, Blacksmithing | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 16.3% (cap 17%).*
*Set bonuses on: Manaflare Regalia (2pc).*
*Currency: 200 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Head (Spellweaver's Turban), Hands (Gloves of Spell Mastery), Main hand (Sageblade): the raid items (Shoulders, Back, Wrist, Legs, Feet, Trinket, Off hand) break True Pre-BiS's Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) *(True Pre-BiS's Sorcerer's Crown wins only with the Sorcerer's Regalia 6-piece bonus; True BiS doesn't keep it)* | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Manaflare Mantle](https://www.wowhead.com/forever/item=280454) *(a raid reward)* | Corrupted Pauldrons of the Warden from Kathris (Hyjal Summit; seen in 17 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robe of the Archmage](https://www.wowhead.com/forever/item=14152) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Manaflow Bracers](https://www.wowhead.com/forever/item=278928) *(a raid reward)* | Well of Sorrow, The Barrow Deeps, about 10% a kill | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) *(True Pre-BiS's Sorcerer's Gauntlets wins only with the Sorcerer's Regalia 6-piece bonus; True BiS doesn't keep it)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Wildweave Pants](https://www.wowhead.com/forever/item=278389) *(a raid reward)* | Tracker Stillwind, Hyjal Summit, seen in 1 of 7 kills | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Manaflare Boots](https://www.wowhead.com/forever/item=280452) *(a raid reward)* | Corrupted Boots of the Warden from Tracker Stillwind (Hyjal Summit; seen in 2 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Prism of Duality](https://www.wowhead.com/forever/item=278304) *(effect not simulated)* *(a raid reward)* | Anara Chillwind, Hyjal Summit, seen in 5 of 23 kills | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Ancient Cornerstone Grimoire](https://www.wowhead.com/forever/item=17067) *(a raid reward)* | Onyxia, Onyxia's Lair, about 9.3% a kill | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Wand of Biting Cold](https://www.wowhead.com/forever/item=19108) | quest: Korrak the Bloodrager | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.6% less<br>dungeon, Magistrate Barthilas, Stratholme | [Spellpower Goggles Xtreme Plus](https://www.wowhead.com/forever/item=15999) *(you need Engineering 270 to wear it)*, about 3.0% less<br>crafted, Engineering | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.3% less<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.7% less (loses the Manaflare Regalia 2-piece bonus)<br>crafted, Tailoring | [Boreal Mantle](https://www.wowhead.com/forever/item=11782), about the same as the 2nd (loses the Manaflare Regalia 2-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 22% a run | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | [Frostweaver Cape](https://www.wowhead.com/forever/item=12968), about the same as the 2nd<br>dungeon, The Beast, Blackrock Spire | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.4% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.8% less<br>crafted, Tailoring | - |
| Wrist | *without the raids:* [Netherfroth Cuffs](https://www.wowhead.com/forever/item=254063) *(you need Tailoring)*, about 2.0% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.0% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Frostweave Gloves](https://www.wowhead.com/forever/item=13870), about the same as the 2nd<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.0% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Magician's Cord](https://www.wowhead.com/forever/item=272393), about 1.5% less<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | *without the raids:* [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.9% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Spellshock Leggings](https://www.wowhead.com/forever/item=9484), about 2.5% less<br>dungeon, Zul'Farrak | - |
| Feet | *without the raids:* [Riptide Shoes](https://www.wowhead.com/forever/item=18307), about 1.4% less (loses the Manaflare Regalia 2-piece bonus)<br>Hydrospawn, Dire Maul, about 18% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 1.7% less (loses the Manaflare Regalia 2-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.4% less<br>quest: The Princess's Surprise | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.3% less<br>quest: The Princess's Surprise | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | *without the raids:* [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 2.2% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Lord Valthalak's Staff of Command](https://www.wowhead.com/forever/item=22335), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | *without the raids:* [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), not raced<br>Pusillin, Dire Maul, about 21% a run | not raced | Essence of Air, Essence of Water |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 16.3% (cap 17%).*
*Set bonuses on: Manaflare Regalia (2pc).*
*Currency: 200 Tarnished Undermine Reals.*
*2 of the 5 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. Effects not simulated (the item counts for its stats only): Prism of Duality. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVEFoXFUU/ee9P//fuVPamReb/nmtOhknbfiQ8meGsR27mJ+iIKhMEBcuRDqDTTvQ2oJddFltEdHQKYrQjhY0ZiGRGDKrmJUGghEX6kbBVZiNySKYZBEQQeX9mTEqkl3oWfx7/73nvnfPWTw+RkjCQwYjOIeLuIobwFvAR8CngDoQdYXpnob+2iFKkr7GLv0+C29zgF26OQfvg5AlvfkS2/R5E+zSb++kvB2TfHUH3tYZlrR8gW367kOwQ9sTZtCmm02wpD9rbNPHcya9c5kl3b/ADk1e9u6G7NJkE97GGbZp+n1kTyRXGiMbl4Kd+vjtKbwNcavxLsROvQXxy9gM7MnG7cYqbjXOUrQzQiyKbFAoFvKlQmBQGC2MBqViKQiCYpAPgmIxXyjlVwS+F4mO+MHmJ9nVMZa0fj5bbovHSSq/LU4QVLotBgmKWsK0l6uaZv7OWq7J1s9rh20Wo3ku9k5ZrmZH2mKY5F7jvSH1mB7ipH+QbCXqVveo0nAHB5ifq71ay7xw5cql11RKH+JEG8Q23V/0PDxhqWNaR3OOkh1Y5l5GsYMYy7HqUyqjH+HD/gA5imZMjearXcopE2ihpo7rHB/10wR1cAkJlvRJXYlkzIMhMEom0HxVBfok51SWB/2HCCq+BKe7hOkz8kzb2FVEv/70jBrSj0ZsW8UXI/Znf4z39uuZrOK675Qn/VP/ksqajAv0xdaz6mF99A14LOm9l3XKP0RO5JHLMZbl8rB/F12xxkLPHyRHJZZ2Peot2NeR09k9SP3dDSutjvy/d6W+d4f1APPPjhuJ8fBfVd9W18QKNsUrr0srQi6cMkawIGSbMm5K1o2JMGWiZZ0M0617Bt9UhiYi/FgprAnPzlT8L4X1QHAt7Gf7iuOz+35POfo+Px2O9QrhOfPK3UP0Y61WfEkLR87+4zEMcBohnsY4XsRFXMV1XLf/GgC6RLnx)
- True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVE1IXFcUfue+N++dOePoeK365mrbcTr+8EB5M8NUpy7mKS0U2jJSuuiq6FDFAVGhXbi0rYtSikJLS522UKyLYH6dRTCugkGY4MZsEshKBkIUJokaYrJJCPfNTExCcCf5Fu+cd8537j3ft7jUihAAE0LQBcMwDtMwC/AzwH8AZwB4jdtlstsHYktHDKCYIQMfl/zmfgMZ+NNFMHMOafik5CcN/94OkI6FSfPcIBl4UPKbB/1k4GHJLysa3lkAMvBRdfphtX7tApCGf24HSMPL7vfpP3Wk4yXDvN9PCmm4/AeEOwOFbNe9CfsoMzS/BL8Am8v+BuwokwN2d2AFtF+z89kdmMsOors3OLDOwnYsHosmYrZErDvWbSfiCdu243bUtuPxaCwRLTDYZr4iu6HRx2QID6m4NxpO5tmHqHIrzzoReDDPmhA45phsb6YFrrzIcobM9kaFThqx7ijFK6dspsNdedaO6knjlSH+gWijgFWLGmcZpXxUor0INURfjEyOhL6ampr4jteLOvLlAUnDf9dNEz5SeKsQ7pzO1SIo8l6CeBE8pA6kP+Eh8R41Wg2oc1yRNVxNlym9MuDaCO8QEWqxggi8dgN8pOL/Gc4CHhMkgSAhA66muS16KMLD1GS9g8C9G6CXl5B9gijhIRwrwge3PuNt4n2XrXHvuss++2yosl/FZO4VVadM1ep9RSoJlC7glYPP+bui5UcwScXfvxH1Vh3qrkcGeUhNJtutv6AsVlpoWk2oc9/GsUeVBas6IiJ8Aqm6u2QFefObvUtUvWsUDUS3dcMVY8LrqrbSu6wA++zbH1TFRcRZkkYQQwgvqF5ZUmbHnHoZFaXHCeYWJa6n2sZc3EzFdpmphVLWVaa8FXzvVLNTRcf5U78n6X6/XHYGKgVnWL50i+D+KDspS8W15sGXHkQb+sCBT2EIvoZxmIYZmNGeDwDx4r8h)
- True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVE9II2cUn/fNZOblxerks+rk07YxjX8YUCYJqaYeMkoLhbZESg89FQ1VDIgK7cGjbaWUWgy0tNRAQayHYmtbcyiup8VFyOLFvezCniSwrML+UWG9LMjyTZJ1d1m8yf4O896893vf936/w0dtCCZYEIZuGIEJmIE5gO8BlgH+BOB1XpfJbj+IXR3RRDFLBj5eB+uokQz89l+wCi5p+F0+SBouzAVJx9KU9fcQGbiwBNbxABl4cu81WdHwTh7IwEdnZmV6Ph+s1K/9A6Thr3smafi/910+M0nH/wzrwQAppOHqLxDpMku57vuTzml2eHEFfgA2n/sJ2Gm2AOzu4BpoP+YWc/swnxtCb29wYYtFnHgiHkvGHYl4T7zHSSaSjuMknJjjJBKxeDJWYrDHAmV2Q6P3yBA+UvFwLJIqsndQ5XaRdSHwUJE1I3AsMNneyQhce5oVDJkdjgmdNGI9MUpUT9nJRLqLrAPVi8arQ/xt0U6mXY8aZ1mlclSyowx1RB+PTo2GP52envySB0UDBYqApOHvW5YF7yq8TQhvTudqGRR5L0GiDD5SBzPv87B4k5rsRtQ5rskabmQqlD4ZcHOUd4ootdohBF6/DQFS8Y8sZ6bPAkkgSMqAGxnuiF6K8gg1268jcP826JUlZJ8gRngC54rw4a0Pebt4y2Nr3L/lsf86G67uVzWZ+0XNKUu1+56TSgKlC3jl+CP+hmj9BixS8efPRdBuQN3zyCAfqalUh/0bVMRKCy27GXUe2D73qLpgTUdURC4g1XaXrBBvebl3yZp3TaKR6LZueGIseFHVbuaAleCIffG1qniIuivSCGIIkbzqlyVlbtwNyqgovW6osCRxPd0+7uFmOn7ALC2ctq8y5ZXgK7eWXSo61y/9npT3/WTVHawW3BH50i2B96Psp20VN1uGnnkQHegHFz6AYfgMJmAGZmFWezIA/AW8Pg==)

</details>

> **Notes on the lists**
>
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, about 0.5% less.
> - True Pre-BiS: Elemental Mage Staff (the auction house) with Spellblasting, or Sageblade + Tome of the Ice Lord, about 1.0% less.
> - True BiS: Elemental Mage Staff (the auction house) with Spellblasting, or Sageblade + Tome of the Ice Lord, about 1.1% less.
> - Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The five core items give most of the gain; the flask alone is worth about 13%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one mana gem each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +13.1% | 2 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.8% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.2% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.9% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.5% | 14 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
  Scroll of Imbue Greater Frost goes on your staff beside Wizard Oil: +1.5% in the model; it is not in the set above yet; mages make them (Study, from a Light Feather; they come out of a Bundle of Scrolls), or on the auction house.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.4% | 14 |
| Mana Ruby (your own gem) | restores mana, once a pull | in every run (the model always uses your gems) | conjured |

<details>
<summary>Where they come from</summary>

- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Mana Ruby (your own gem)**: Your own spell, Conjure Mana Ruby. Conjure it before the raid and again after each use.
  Demonic Rune or Dark Rune in its place: about 0 in the model; they share its cooldown, so buying or farming runes gains a mage nothing.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Major Mana Potion | restores mana, once a pull | +0.3% | 20 |

<details>
<summary>Where they come from</summary>

- **Major Mana Potion**: Alchemy.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Cerebral Cortex Compound (turn-in)
- [ ] Mana Ruby, conjured before the raid

Optional (marginal or about 0 in the model):

- [ ] 20 × Major Mana Potion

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
  - the Demonic Rune taken away, your gems kept (the model uses a mage's gems in every run): +0.1% / about 0 (seeds 1 / 2)
  - Scroll of Imbue Greater Flame beside the oil: about 0 / about 0 (seeds 1 / 2)
  - Scroll of Imbue Greater Frost beside the oil: +1.5% / +1.5% (seeds 1 / 2)
  - Scroll of Imbue Precision beside the oil: +0.7% / +0.8% (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: about 0 / -0.1% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil needs the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Mana Ruby (your own gem).
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil stays on the weapon through a death (checked in game).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Frost — Winter's Chill and Cone of Cold](../research/raid/builds/frost-med-raid.md) (18/0/33, 847 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/2032250100003--053500001121331251-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

