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

**How this pick was checked:** a full search on 2026-11-20 (under that date's simulator and rotation), then a point moved by hand on 2026-12-04 (the build's notes say why); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 854 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 751 | - |
| True Pre-BiS | 854 | +13.6% over Easy Pre-BiS |
| True BiS | 858 | +14.1% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.5.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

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
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.5% less<br>dungeon, Magistrate Barthilas, Stratholme | [Crown of the Ogre King](https://www.wowhead.com/forever/item=18526), about 2.4% less<br>dungeon, King Gordok, Dire Maul | - |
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
| Trinket | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about 1.1% less<br>dungeon, Cannon Master Willey, Stratholme | [Rune of Perfection](https://www.wowhead.com/forever/item=21565) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Friendly), sold by Illiyana Moonblaze | - |
| Trinket | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about 0.6% less<br>dungeon, Cannon Master Willey, Stratholme | [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 0.8% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about the same as the 2nd<br>Warder Stilgiss, Blackrock Depths, about 23% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.1% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 10.8% (cap 17%).*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Boreal Mantle](https://www.wowhead.com/forever/item=11782) | Warder Stilgiss, Blackrock Depths, about 22% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Riptide Shoes](https://www.wowhead.com/forever/item=18307) | Hydrospawn, Dire Maul, about 18% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Wand of Biting Cold](https://www.wowhead.com/forever/item=19108) | quest: The Legend of Korrak | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.5% less<br>dungeon, Magistrate Barthilas, Stratholme | [Crown of the Ogre King](https://www.wowhead.com/forever/item=18526), about 2.4% less<br>dungeon, King Gordok, Dire Maul | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Horn of Ve'han](https://www.wowhead.com/forever/item=275736), about the same as the 2nd<br>quest: Work Well Done | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.8% less<br>Baron Rivendare, Stratholme, about 20% a run | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Frostweaver Cape](https://www.wowhead.com/forever/item=12968), about the same<br>dungeon, The Beast, Blackrock Spire | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Coldtouch Phantom Wraps](https://www.wowhead.com/forever/item=13535), about 1.0% less<br>dungeon, Baroness Anastari, Stratholme | [Freezing Lich Robes](https://www.wowhead.com/forever/item=14340), about 1.5% less<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.4% less<br>quest: Water of Hyjal | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.4% less<br>quest: Winterfall Activity | [Shivery Handwraps](https://www.wowhead.com/forever/item=18693), about the same as the 2nd<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Waist | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP**, about 0.4% less<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589), about the same as the 2nd<br>Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.9% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.3% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.7% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.7% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 0.9% less<br>quest: Job Opening: Guard Captain of Revantusk Village | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about the same as the 2nd<br>dungeon, Cannon Master Willey, Stratholme | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 0.3% less<br>quest: Job Opening: Guard Captain of Revantusk Village | [Cannonball Runner](https://www.wowhead.com/forever/item=13382), about 0.6% less<br>dungeon, Cannon Master Willey, Stratholme | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 0.8% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Arbiter's Blade](https://www.wowhead.com/forever/item=11784), about the same as the 2nd<br>Warder Stilgiss, Blackrock Depths, about 23% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.1% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 10.8% (cap 17%).*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.1.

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
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)* | crafted, Enchanting | - |
| Main hand | [Elemental Mage Staff](https://www.wowhead.com/forever/item=944) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Wand of Biting Cold](https://www.wowhead.com/forever/item=19108) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Boreal Mantle](https://www.wowhead.com/forever/item=11782), about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 22% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 1.3% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.3% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 1.3% less<br>crafted, Tailoring | - |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Netherfroth Cuffs](https://www.wowhead.com/forever/item=254063) *(you need Tailoring)*, about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.2% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.2% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | **Alliance:** [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.6% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.6% less<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 2.1% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | **Alliance:** [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Riptide Shoes](https://www.wowhead.com/forever/item=18307), about 1.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Hydrospawn, Dire Maul, about 18% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | *without Enchanting:* [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | *without the auction house:* Sageblade + Tome of the Ice Lord, about 1.0% less<br>crafted, Blacksmithing | **Alliance:** [Ironbark Staff (Alliance)](https://www.wowhead.com/forever/item=20069) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Ironbark Staff (Horde)](https://www.wowhead.com/forever/item=20220) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 12.9% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.9. Here it differs from True Pre-BiS outside the raid slots, in Waist (Sorcerer's Belt): the True BiS make chose it with its raid items in the set.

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
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)* | crafted, Enchanting | - |
| Main hand | [Elemental Mage Staff](https://www.wowhead.com/forever/item=944) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Wand of Biting Cold](https://www.wowhead.com/forever/item=19108) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.6% less (loses the Sorcerer's Regalia 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.3% less<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.7% less<br>crafted, Tailoring | [Boreal Mantle](https://www.wowhead.com/forever/item=11782), about the same as the 2nd<br>Warder Stilgiss, Blackrock Depths, about 22% a run | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | [Frostweaver Cape](https://www.wowhead.com/forever/item=12968), about the same as the 2nd<br>dungeon, The Beast, Blackrock Spire | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.4% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.8% less<br>crafted, Tailoring | - |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.3% less (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Netherfroth Cuffs](https://www.wowhead.com/forever/item=254063) *(you need Tailoring)*, about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.5% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 2.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), about 0.8% less (loses the Sorcerer's Regalia 6-piece bonus)<br>crafted, Tailoring | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.0% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.9% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | **Alliance:** [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about the same as the 2nd (loses the Sorcerer's Regalia 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Riptide Shoes](https://www.wowhead.com/forever/item=18307), about 1.4% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Hydrospawn, Dire Maul, about 18% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 1.7% less (loses the Sorcerer's Regalia 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | *without Enchanting:* [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | *without the auction house:* Sageblade + Tome of the Ice Lord, about 0.8% less<br>crafted, Blacksmithing | **Alliance:** [Ironbark Staff (Alliance)](https://www.wowhead.com/forever/item=20069) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Ironbark Staff (Horde)](https://www.wowhead.com/forever/item=20220) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: Sorcerer's Regalia (2pc), Sorcerer's Regalia (3pc), Sorcerer's Regalia (4pc), Sorcerer's Regalia (6pc).*
*Set bonus not simulated: Sorcerer's Regalia (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVEGIW1UU/ee9n/9vbkqbvLHTn9eqScy0w4cp/yfENnaRP0VBUMkgLlyINMFOG2htoS66bG0R0aEpitBGC1K7kJEqzarOSgcCIy7UjYKrko0zi8GZWQyIoPJ+EkdFZjf0Lv69/95z3zvnLB4fIKThIYdJnMBpnMcl4G3gY+BTQO2Kp8JMj0L3HKI06Qvs0u934a2NsUtXvoD3YcSS3nqFbfq8DXbpt3cz3qYpvr4Ob/0YS+qdYpu++wjs0MasWbTpShss6c8GS7rcZEnXz7KkW6fYobmz3o2IXZprw1s9xjbd+QCFQ+ml1uTqmWCzOXPtNt6BuNp6D2Kz2YH4ZXoe9lzrWusBrraOU0wZERZEvhSUS6VKEAZBEJSnpoJKuWLKMCyF5XJYqoRLAt+LVF/8YPPT7OoES1o5Wah2xZMkld8Vhwgq2xXjBEUdYca9uqb5v6uOa6qVk9phm8VUyOXhKb16YbIrJkhutz5cUk/oPKf93WQr0bQGR1Um+tjF/ELj9UbupXPnzlxQGb2HU10Q23RrwfPwlKUOaB3vOUr2YZl7GeU+Eiyn68+onH6M9/pj5CiaNz26Vx9AjphE9xvqoC7yfj9LULsXkWJJnzSVSCc8GACjYhLdq6tAH+aiKvC4/whBJRfhDEiYOSNk2sCWIvr1p+dUXj8eo22VXIjRn/0xM+Q3NFkl9cgpT/pH/iWVNRkX6Mv159Wjev+b8FjS+6/qjL+HnNgjlxMsq9UJ/wYGYo2Fnj9Ojkotbnk0JDjSUdSFbUAj7gaVVfv+37vKyLu9eoz5Z8eNxXj4r6pv68tiCWvitcvSiqMY3TZGsCAU2jJpWtal2ShjsmUdjrKdmya+qeVn4/ixVloWnp2r+V8J66HEG9Go2tE4eHfH76nG3xfvRNPDRnTCvHE3Ef9YD2q+pPv7jv/jKQxwFBGexQxexmmcx0VctP8aAIGXuU4=)
- True Pre-BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVE1IXFcUfue+N++dOePoeK365mrbcTr+8EB5M9OpTl3MU1ootGWkdNFV0aGKA6JCu3BpWxelFIWWljptoVgXxfw6i2BcBYMwwY3ZJJCVDIQoTBI1xGSTEO6bmZiE4E7yLd4575zv3Hu+b3GpFSEAJoSgC4ZhHKZhFuAngH8B/gfgNW6XyW4fiC0dMYBihgx8VPKb+w1k4I8XwMw5pOHjkp80/Gs7QDoWJs2zg2TgQclvHvSTgYclv6xoeHsByMCH1ekH1frV80Aa/rEdIA0vud8nf9eRjhcN814/KaTh8u8Q7gwUsl13J+yjzND8EvwMbC77K7CjTA7YnYEV0H7Jzmd3YC47iO7e4MA6C9vvR2PRRMyWiHXHuu1EPGHbdtyO2nY8Ho0logUG28xXZNc1+ogM4SEV90bDyTz7AFVu5VknAg/mWRMCxxyT7c20wJXnWc6Q2d6o0Ekj1h2leOWUzXS4K8/aUT1pvDLE3xNtFLBqUeMso5SPSrQXoYbo85HJkdCXU1MT3/J6UUe+PCBp+M+6acKHCm8Vwp3TuVoERd5LEC+Ch9SB9Mc8JN6hRqsBdY4rsoar6TKlVwZcG+EdIkItVhCB126Aj1T8L8NZwGOCJBAkZMDVNLdFD0V4mJqstxC4dwP08hKyTxAlPIRjRXj/5qe8TbzrsjXuXXfZZ54OVfarmMy9ouqUqVq9L0klgdIFvHzwGX9btPwAJqn429ei3qpD3fXIIA+pyWS79SeUxUoLTasJde7bOPaosmBVR0SETyBVd5esIG9+vXeJqneNooHolm64Ykx4VdVWepcVYJ99872quIg4S9IIYgjhBdUrS8rsmFMvo6L0OMHcosS1VNuYixup2C4ztVDKusKUN4LvnGp2qug4d+r3JN3vF8vOQKXgDMuXbhHcH2UnZam41jz4woNoQx848AkMwVcwDtMwAzPaswEA8eS/IQ==)
- True BiS: [full raid](https://wowsims.com/forever/mage/dps/#eJzEVE1IXFcUfue+N++dOePoeK365mrbcTr+8EB5M9OpTl3MU1ootGWkdNFV0aGKA6JCu3BpWxelFAstLXWaQDAugvl1FsG4CgZhghuzSSDZyGyiMEnUELNKCPfNTExCcCf5Fu+ed853zj3ft7jUihAAE0LQBcMwDtMwC/AbwBmAcwC8xq0yWe0DsakjBlDMkIFPS35zr4EM/PUymDmHNDy4FyAN/98KkI6FSfPCIBm4X/Kb+/1k4EHJLzMaHpb8ZOCTavfjav7GJSAN/92SM66632en6kjHK4b5sJ8U0nDpHwh3BgrZrgcT9mFmaH4Rfgc2l/0L2GEmB+z+wDJof2Tns9swlx1Ed29wYI2F7Y+jsWgiZkvEumPddiKesG07bkdtOx6PxhLRAoMt5iuyWxp9RobwkIq7o+Fknn2CKrfyrBOBB/OsCYFjjsnyRlrg8ssoZ8hod1TopBHrjlK8MmUjHe7Ks3ZUj2uvNPGPRBsFrFrUOMso5VGJ9iLUEH09MjkS+nZqauJHXi/qyJcHJA1Pr5kmfKrwViHcPp2rRVDkvQTxInhIHUh/zkPiA2q0GlDnuCxzuJIuU3rlgasjvENEqMUKIvDadfCRimcznAU8JkgCQUIeuJLmtuihCA9Tk/UeAveug15eQtYJooQHcKQIH935kreJD122xr1rLvv886HKfhWTuVdUnTJVq/c1qSRQuoDX9r/i74uWX8AkFf/+XtRbdai7HhnkITWZbLf+g7JYaaFpNaHOfetHHlUWrOqIiPAxpOrukhXkzW/3LlH1rlE0EN3VDVeMCW+q2kzvsALssR9+VhUXEWdRGkEMIfyn6pUpZXbMqZenovQ4wdyCxM1U25iL26nYDjO1UMq6zpR3gp+canSi6Lh44vck3e83S85AJeEMy5duAdwfZTtlqbjaPPjKg2hDHzjwBQzBdzAO0zADM9qLAQDThr+H)

</details>

> **Notes on the lists**
>
> - Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet.
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP), or Dustfeather Sash without PvP, about 0.5% less.
> - True BiS: Elemental Mage Staff (on the auction house) with Spellblasting, or Sageblade + Tome of the Ice Lord, about 0.8% less.
> - True Pre-BiS: Elemental Mage Staff (on the auction house) with Spellblasting, or Sageblade + Tome of the Ice Lord, about 1.0% less.
> - Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The five core items give most of the gain; the flask alone is worth about 13%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one mana gem each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-11 in this page's True Pre-BiS set, 12,000 fights on two seeds.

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

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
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
| Major Mana Potion | restores mana, once a pull | +0.1% | 20 |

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
- **The gains.** Measured 2026-12-11: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - the Demonic Rune taken away, your gems kept (the model uses a mage's gems in every run): +0.1% / about 0 (seeds 1 / 2)
  - Scroll of Imbue Greater Flame beside the oil: about 0 / about 0 (seeds 1 / 2)
  - Scroll of Imbue Greater Frost beside the oil: +1.5% / +1.6% (seeds 1 / 2)
  - Scroll of Imbue Precision beside the oil: +0.8% / +0.8% (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: -0.1% / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil needs the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Mana Ruby (your own gem).
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Frost — Winter's Chill and Cone of Cold](../research/raid/builds/frost-med-raid.md) (18/0/33, 847 DPS in a full raid) — [open the talent tree](https://talentsforever.com/mage/60/2032250100003--053500001121331251-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

