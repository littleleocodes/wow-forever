# Elemental Shaman — Raid (group)

[Shaman](../README.md) > [Raid (group)](README.md) > Elemental

**[Elemental (optimized)](../research/raid/builds/opt-elemental-dps-raid-dps.md)** (31/11/9) — [open the talent tree](https://talentsforever.com/shaman/60/5500331003011351-05500001-0522-12)

**Points with no effect on a boss:** **Elemental Reach** (1; on trash: increases the range of your Lightning Bolt, Chain Lightning, and Fire Nova spells by 3 yards) is a tier point for **Elemental Fury**; **Eye of the Storm** (3; on trash: gives your Lightning Bolt and Chain Lightning spells a 70% chance to not lose casting time when you take damage) is a tier point for **Call of Thunder**.

**Taken for raid utility:** **Natural Grace** (2) changes nothing the raid simulator measures: it is there for threat.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Lightning Bolt**.

**Keep up all fight:** **Searing Totem**.

**Then press the first one that is ready**, top to bottom:

1. **Flame Shock**: keep it on the target
2. **Chain Lightning** when you have mana to spare for the rest of the fight
3. **Lightning Bolt**

**Lightning Bolt** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Lightning Mastery**: a cooldown, use it at the start of the fight and again whenever it is ready (about 2 times a fight)
- Use your trinkets together with your big cooldowns; your potion is a mana potion: drink it for when your mana runs low.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

**Lightning Bolt** fills every gap. Around it you keep a **Searing Totem** down and **Flame Shock** ticking, and cast **Chain Lightning** when two or more enemies stand together or when your mana is ahead of the time left. You play the same list from pull to kill. The official simulator ships no Elemental rotation, so this is the project's own: built on the deleted ElliotWood/Forever fork's preset and tuned in a full raid in 17 passes from 2026-09-28 to 2026-11-17; the play check of 2026-11-20 took out two lines that cast nothing (Lava Burst, no longer in Forever's spellbook, and an id the simulator does not know). This 31/11/9 build takes **Lightning Mastery**: about twice a fight it gives 15 seconds of **Lightning Bolt** casts 0.5 seconds faster and **Chain Lightning** without its cooldown. In a 3-minute raid fight: **Lightning Bolt** 65 casts, **Chain Lightning** 19, **Flame Shock** 9, **Searing Totem** 4; **Lightning Bolt** 64% of the damage, **Chain Lightning** 20%, **Flame Shock** 11%, **Searing Totem** 4%. 866 DPS in a full raid.

**Why it works**

- **Searing Totem** first: a new one when the old has 2 seconds or less left, so it never lapses (it lasts 55 seconds, 4 a fight), but none in the last 10 seconds. It shoots an enemy within 20 yards; the simulator stands you 15 yards from the boss. It is 4% of your damage, with **Call of Flame**'s 15% and **Elemental Fury**'s bigger crits on it.
- **Flame Shock** whenever it is off the boss: 11% of your damage. With 3 points in **Call of Flame** it lasts 21 seconds and hits 15% harder, so it is recast about every 21 seconds; the shocks' 6-second cooldown never holds it up.
- Then your cooldowns and a potion: the simulated gear's trinkets (Talisman of Ephemeral Power twice a fight, Weakness Analyzer once) and a Demonic Rune (twice) whenever ready, a Major Mana Potion below 80% mana (about twice). The class cooldown on that line is **Lightning Mastery** (3-minute cooldown, about twice a fight: at the pull and once more): for 15 seconds it takes 0.5 seconds off each **Lightning Bolt** and removes **Chain Lightning**'s cooldown.
- **Chain Lightning** (6-second cooldown) on two or more targets whenever it is ready, and on one target while your mana is at least 50 for every second of the fight left (3,000 mana with a minute to go): 19 casts, 20% of your damage. On one target it deals about 7% more per cast than a **Lightning Bolt** in the same 2 seconds (this build's full-raid damage per cast), but costs 315 mana against 220, so on one target the list casts it only while you have mana to spare by that rule. Our rotation search lowered the threshold from 100 to 50 a second on 2026-11-04 (+2.2% on two seeds), and the list no longer saves Clearcasting for **Chain Lightning**.
- **Lightning Bolt** is the filler, 65 casts and 64% of your damage, at the top rank (rank 10); the list drops to rank 8 only when it cannot pay for rank 10, which never happened in the full-raid runs. **Elemental Alacrity** (3 points) makes **Lightning Bolt** and **Chain Lightning** 2-second casts. Start the first **Lightning Bolt** 2 seconds before the pull so it lands as the fight starts.
- The rest of the build feeds the bolts: **Concussion** adds 5% to **Lightning Bolt** and **Chain Lightning**, **Call of Thunder** and **Thundering Strikes** 5% crit each, **Elemental Fury** (5 points) 100% to your crit bonus (a spell crit deals 200% instead of 150%), **Lightning Overload** a 30% chance of a second, half-damage copy at no cost, and **Elemental Focus** sometimes makes your next damage spell free. **Convection** and **Shamanistic Focus** cut your mana costs. From Enhancement, **Ancestral Knowledge** adds 10% Intellect. From Restoration, **Tidal Focus** adds 5% to your chance to hit, **Mindfulness** (2 points) keeps a third of your mana regeneration going while you cast, and **Natural Grace** (2 points) takes 10% off your spells' threat. **Eye of the Storm** and **Elemental Reach** are there to reach the next tiers: the simulator finds no change without either.

**Caveats**

- **Lightning Overload** on **Chain Lightning**: in the simulator each target it hits rolls its own copy at a third of **Lightning Bolt**'s chance; the tooltip gives both 30%.
- Several targets: with two or more enemies close together the list casts **Chain Lightning** whenever it is ready (3 targets, each jump 30% weaker), and once your Fire totem has run out it drops a **Magma Totem** instead of a **Searing Totem**: 20 seconds, hitting enemies within 8 yards of it, at your feet.
- Mana: in a full raid the list almost never runs short in 3 minutes: it never fell back to rank 8 **Lightning Bolt** in the runs. Without a raid's mana buffs, or in a longer fight, the **Chain Lightning** rule spends less on its own, as long as you count the time left right.
- Your other totems: the simulated full raid already counts **Mana Spring Totem**, **Strength of Earth Totem** and **Windfury Totem** as up, so this list drops only your Fire totem. If you are your group's shaman, drop what your group needs at the pull: they last 5 minutes.
- Ranks: the list casts **Flame Shock** at rank 5, the trainer's top rank: rank 6 comes from a class book that is not in Forever on the evidence there is (2026-11-20; the raids' loot, read on 2026-12-11, holds none).
- Moving: **Flame Shock** (20 yards) and your totems are instant; the bolts are not.

**When to change it**

- In the last 10 seconds, do not drop a new **Searing Totem**: it would shoot only a few times. Cast a **Lightning Bolt** instead.
- On a boss that lives much longer than 3 minutes, count the real time left for the **Chain Lightning** rule: counted against a shorter fight, it spends mana you will need later.
- If the boss will die before a 2-second cast can finish, only an instant still lands: an **Earth Shock** hits harder at once than **Flame Shock** (the two share a cooldown).
- If you play a build with fewer than 31 points in Elemental (under Other builds), it has no **Lightning Mastery**: the cooldown line is your trinkets and potion alone.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Elemental | 31 | Concussion 5, Convection 5, Call of Flame 3, Elemental Alacrity 3, Elemental Focus 1, Eye of the Storm 3 (tier point: needed to reach Call of Thunder), Call of Thunder 1, Elemental Reach 1 (tier point: needed to reach Elemental Fury), Lightning Overload 3, Elemental Fury 5, Lightning Mastery 1 |
| Enhancement | 11 | Ancestral Knowledge 5, Thundering Strikes 5, Shamanistic Focus 1 |
| Restoration | 9 | Tidal Focus 5, Mindfulness 2, Natural Grace 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 866 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 741 | - |
| True Pre-BiS | 866 | +16.9% over Easy Pre-BiS |
| True BiS | 904 | +21.9% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.9.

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
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133) | quest: The Darkreaver Menace | - |
| Waist | [Barrage Girdle](https://www.wowhead.com/forever/item=18721) | Cannon Master Willey, Stratholme, about 17% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240) | High Interrogator Gerstahn, Blackrock Depths, about 23% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) (Thorium Brotherhood, Honored) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395) | Magmus, Blackrock Depths, about 19% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.0% less<br>dungeon, Magistrate Barthilas, Stratholme | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about the same as the 2nd<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.5% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about the same as the 2nd<br>quest: Falrin's Vendetta | Pyrite x4, Rosecap x4 |
| Shoulders | [Denwatcher's Shoulders](https://www.wowhead.com/forever/item=18494), about the same<br>dungeon, Guard Mol'dar, Dire Maul | [Halycon's Muzzle](https://www.wowhead.com/forever/item=13961), about the same as the 2nd<br>quest: Maxwell's Mission | - |
| Back | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same<br>quest: In Dreams | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same as the 2nd<br>Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [Vest of Elements](https://www.wowhead.com/forever/item=16666), about 0.9% less<br>General Drakkisath, Blackrock Spire, about 9.2% a run | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about the same as the 2nd<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | [Modest Armguards](https://www.wowhead.com/forever/item=18458), about the same<br>dungeon, Guard Mol'dar, Dire Maul | [Loomguard Armbraces](https://www.wowhead.com/forever/item=13969), about 0.3% less<br>Kirtonos the Herald, Scholomance, about 20% a run | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.9% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Gordok's Gauntlets](https://www.wowhead.com/forever/item=18367), about the same as the 2nd<br>quest: Unfinished Gordok Business | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.2% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Ketharas' Linked Belt](https://www.wowhead.com/forever/item=275741), about the same as the 2nd<br>quest: Work Well Done | - |
| Legs | [Luminary Kilt](https://www.wowhead.com/forever/item=11823), about 0.6% less<br>dungeon, Golem Lord Argelmach, Blackrock Depths | [Silvermoon Leggings](https://www.wowhead.com/forever/item=18378), about the same as the 2nd<br>dungeon, Prince Tortheldrin, Dire Maul | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.2% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Waterspout Boots](https://www.wowhead.com/forever/item=18322), about the same as the 2nd<br>Hydrospawn, Dire Maul, about 19% a run | - |
| Finger | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about 0.8% less<br>quest: Aurius' Reckoning | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about 0.8% less<br>quest: Aurius' Reckoning | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.4% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.6% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Mastersmith's Hammer](https://www.wowhead.com/forever/item=18048), about 0.9% less<br>Goraluk Anvilcrack, Blackrock Spire, about 22% a run | [Hammer of the Fallen Thane](https://www.wowhead.com/forever/item=227935), about 1.7% less<br>quest: A Thane's Gratitude | - |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.1% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run<br>*May be the best:* [Depleted Eye of Influence](https://www.wowhead.com/forever/item=275630), about 0.9% less on its stats alone (its effect is not simulated) | Essence of Air, Essence of Water |
| Ranged/relic | [Totem of Charged Flames](https://www.wowhead.com/forever/item=263412), about 0.3% less<br>quest: Call of Fire | not raced | - |

*Hit: spells 10.8% (cap 17%).*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.2.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Face of The Five Thunders](https://www.wowhead.com/forever/item=227021), about 1.1% less<br>Tier 0.5 chain, sold by Deliana | [Crown of The Five Thunders](https://www.wowhead.com/forever/item=227013), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Barbed Thorn Necklace](https://www.wowhead.com/forever/item=18289), about the same as the 2nd<br>dungeon, Dire Maul | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 2.0% less (loses The Five Thunders 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about 2.5% less (loses The Five Thunders 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.1% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024), about the same<br>Tier 0.5 chain, sold by Deliana | [Tunic of The Five Thunders](https://www.wowhead.com/forever/item=227016), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017), about 0.4% less<br>Tier 0.5 chain, sold by Deliana | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.2% less (loses The Five Thunders 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022), about 0.6% less<br>Tier 0.5 chain, sold by Deliana | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133), about 1.2% less (loses The Five Thunders 6-piece bonus)<br>quest: The Darkreaver Menace | Death Lotus x4 |
| Waist | [Sash of the Windreaver](https://www.wowhead.com/forever/item=18676), about 0.4% less (loses The Five Thunders 6-piece bonus)<br>The Windreaver, Silithus, about 17% a kill | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606), about 0.4% less<br>crafted, Leatherworking | [Kilt of The Five Thunders](https://www.wowhead.com/forever/item=227005), about 1.3% less<br>Tier 0.5 chain, sold by Deliana | - |
| Feet | [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023), about 0.7% less<br>Tier 0.5 chain, sold by Deliana | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240), about 1.5% less (loses The Five Thunders 6-piece bonus)<br>High Interrogator Gerstahn, Blackrock Depths, about 23% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.6% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.3% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Totem of Thunder](https://www.wowhead.com/forever/item=228176), about 1.7% less<br>Pix Xizzix, Booty Bay, 15 Tarnished Undermine Reals, Enchanting | [Totem of Rage](https://www.wowhead.com/forever/item=22395), about 1.9% less<br>Magmus, Blackrock Depths, about 19% a run | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Hand of Edward the Odd](https://www.wowhead.com/forever/item=2243) | world drop: the auction house | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses The Five Thunders 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Blue Dragonscale Helm](https://www.wowhead.com/forever/item=252604), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>crafted, Leatherworking | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.2% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Barbed Thorn Necklace](https://www.wowhead.com/forever/item=18289), about the same as the 2nd<br>dungeon, Dire Maul | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 2.0% less (loses The Five Thunders 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about 2.5% less (loses The Five Thunders 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.1% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.4% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | [Vest of Elements](https://www.wowhead.com/forever/item=16666), about 1.9% less<br>General Drakkisath, Blackrock Spire, about 9.2% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.8% less (loses The Five Thunders 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Modest Armguards](https://www.wowhead.com/forever/item=18458), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>dungeon, Guard Mol'dar, Dire Maul | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133), about 1.2% less (loses The Five Thunders 6-piece bonus)<br>quest: The Darkreaver Menace | [Storm Gauntlets](https://www.wowhead.com/forever/item=12632), about 1.6% less (loses The Five Thunders 6-piece bonus)<br>crafted, Leatherworking | Death Lotus x4 |
| Waist | [Sash of the Windreaver](https://www.wowhead.com/forever/item=18676), about 0.4% less (loses The Five Thunders 6-piece bonus)<br>The Windreaver, Silithus, about 17% a kill | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd (loses The Five Thunders 6-piece bonus)<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606), about 0.4% less<br>crafted, Leatherworking | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.5% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240), about 1.5% less (loses The Five Thunders 6-piece bonus)<br>High Interrogator Gerstahn, Blackrock Depths, about 23% a run | [Waterspout Boots](https://www.wowhead.com/forever/item=18322), about 1.8% less (loses The Five Thunders 6-piece bonus)<br>Hydrospawn, Dire Maul, about 19% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.6% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | *without the auction house:* [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about the same<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about 1.5% less<br>Nanaya, The Shaper's Terrace, about 38% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | not raced | not raced | Essence of Air, Essence of Water |
| Ranged/relic | [Totem of Thunder](https://www.wowhead.com/forever/item=228176), about 1.7% less<br>Pix Xizzix, Booty Bay, 15 Tarnished Undermine Reals, Enchanting | [Totem of Rage](https://www.wowhead.com/forever/item=22395), about 1.9% less<br>Magmus, Blackrock Depths, about 19% a run | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 64.2. Here it differs from True Pre-BiS outside the raid slots, in Hands (Skyfury Gauntlets): the raid items (Head, Shoulders, Back, Wrist, Waist, Legs, Feet) break True Pre-BiS's The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc), so the set is chosen again around them.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spiritcaller Headdress](https://www.wowhead.com/forever/item=280963) *(a raid reward)* | Corrupted Helm of the Harbinger from Onyxia (Onyxia's Lair; 57%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Auroral Epaulets](https://www.wowhead.com/forever/item=278607) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 5.7% a kill | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Vambraces of Echoing Stone](https://www.wowhead.com/forever/item=279494) *(a raid reward)* | Amethrax, The Barrow Deeps, about 1.5% a kill | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133) *(True Pre-BiS's Gauntlets of The Five Thunders wins only with The Five Thunders 6-piece bonus; True BiS doesn't keep it)* | quest: The Darkreaver Menace | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) |
| Waist | [Waistband of Ala'ro](https://www.wowhead.com/forever/item=278320) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 3 of 13 kills | - |
| Legs | [Miststalker Leggings](https://www.wowhead.com/forever/item=278414) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 5.0% a kill | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Phasewalkers](https://www.wowhead.com/forever/item=278301) *(a raid reward)* | Anara Chillwind, Hyjal Summit, seen in 1 of 23 kills | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Face of The Five Thunders](https://www.wowhead.com/forever/item=227021), about 1.1% less<br>Tier 0.5 chain, sold by Deliana | [Crown of The Five Thunders](https://www.wowhead.com/forever/item=227013), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 2.0% less<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about 2.5% less<br>crafted, Tailoring | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.1% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024), about the same<br>Tier 0.5 chain, sold by Deliana | [Tunic of The Five Thunders](https://www.wowhead.com/forever/item=227016), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | *without the raids:* [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017), about 0.4% less<br>Tier 0.5 chain, sold by Deliana | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP**, about 1.2% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022), about 0.6% less<br>Tier 0.5 chain, sold by Deliana | [Storm Gauntlets](https://www.wowhead.com/forever/item=12632), about 1.6% less<br>crafted, Leatherworking | Death Lotus x4 |
| Waist | *without the raids:* [Sash of the Windreaver](https://www.wowhead.com/forever/item=18676), about 0.4% less<br>The Windreaver, Silithus, about 17% a kill | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | *without the raids:* [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606), about 0.4% less<br>crafted, Leatherworking | [Kilt of The Five Thunders](https://www.wowhead.com/forever/item=227005), about 1.3% less<br>Tier 0.5 chain, sold by Deliana | - |
| Feet | *without the raids:* [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023), about 0.7% less<br>Tier 0.5 chain, sold by Deliana | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240), about 1.5% less<br>High Interrogator Gerstahn, Blackrock Depths, about 23% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.6% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.3% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Totem of Thunder](https://www.wowhead.com/forever/item=228176), about 1.7% less<br>Pix Xizzix, Booty Bay, 15 Tarnished Undermine Reals, Enchanting | [Totem of Rage](https://www.wowhead.com/forever/item=22395), about 1.9% less<br>Magmus, Blackrock Depths, about 19% a run | - |

*Hit: spells 14.9% (cap 17%).*
*Currency: 200 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Hands (Skyfury Gauntlets): the raid items (Head, Shoulders, Back, Wrist, Waist, Legs, Feet, Main hand) break True Pre-BiS's The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spiritcaller Headdress](https://www.wowhead.com/forever/item=280963) *(a raid reward)* | Corrupted Helm of the Harbinger from Onyxia (Onyxia's Lair; 57%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Auroral Epaulets](https://www.wowhead.com/forever/item=278607) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 5.7% a kill | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dreamsap Wristguards](https://www.wowhead.com/forever/item=278542) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 5 of 13 kills | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133) *(True Pre-BiS's Gauntlets of The Five Thunders wins only with The Five Thunders 6-piece bonus; True BiS doesn't keep it)* | quest: The Darkreaver Menace | [Enchant Gloves - Minor Haste](https://www.wowhead.com/forever/spell=13928) |
| Waist | [Waistband of Ala'ro](https://www.wowhead.com/forever/item=278320) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 3 of 13 kills | - |
| Legs | [Miststalker Leggings](https://www.wowhead.com/forever/item=278414) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 5.0% a kill | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Phasewalkers](https://www.wowhead.com/forever/item=278301) *(a raid reward)* | Anara Chillwind, Hyjal Summit, seen in 1 of 23 kills | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Key to the Kingdom](https://www.wowhead.com/forever/item=228166) *(a raid reward)* | Onyxia, Onyxia's Lair, about 8.1% a kill | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less<br>General Drakkisath, Blackrock Spire, about 22% a run | [Blue Dragonscale Helm](https://www.wowhead.com/forever/item=252604), about the same as the 2nd<br>crafted, Leatherworking | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 2.0% less<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about 2.5% less<br>crafted, Tailoring | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.1% less<br>crafted, Leatherworking | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about 1.4% less<br>Ras Frostwhisper, Scholomance, about 2.3% a run | [Vest of Elements](https://www.wowhead.com/forever/item=16666), about 1.9% less<br>General Drakkisath, Blackrock Spire, about 9.2% a run | - |
| Wrist | *without the raids:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 1.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Modest Armguards](https://www.wowhead.com/forever/item=18458), about the same as the 2nd<br>dungeon, Guard Mol'dar, Dire Maul | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Storm Gauntlets](https://www.wowhead.com/forever/item=12632), about 1.6% less<br>crafted, Leatherworking | [Gordok's Gauntlets](https://www.wowhead.com/forever/item=18367), about 2.1% less<br>quest: Unfinished Gordok Business | Wildvine |
| Waist | *without the raids:* [Sash of the Windreaver](https://www.wowhead.com/forever/item=18676), about 0.4% less<br>The Windreaver, Silithus, about 17% a kill | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | *without the raids:* [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606), about 0.4% less<br>crafted, Leatherworking | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.5% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | *without the raids:* [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240), about 1.5% less<br>High Interrogator Gerstahn, Blackrock Depths, about 23% a run | [Waterspout Boots](https://www.wowhead.com/forever/item=18322), about 1.8% less<br>Hydrospawn, Dire Maul, about 19% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.2% less<br>quest: The Princess's Surprise | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.6% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | *without the raids:* [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.3% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Totem of Thunder](https://www.wowhead.com/forever/item=228176), about 1.7% less<br>Pix Xizzix, Booty Bay, 15 Tarnished Undermine Reals, Enchanting | [Totem of Rage](https://www.wowhead.com/forever/item=22395), about 1.9% less<br>Magmus, Blackrock Depths, about 19% a run | - |

*Hit: spells 15.9% (cap 17%).*
*Currency: 200 Tarnished Undermine Reals.*
*2 of the 5 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/shaman/elemental/#eJzEVE9IFFEYn+/N7M7zK3T3KTVOEdNCpUtjb2bd0C3YUQiik3oKL7nrju3Gurs4i9hNSShMVLxpBGZFUWxCdIhOdQm7eerSRYTQi2AehPBQvMkFQa9Lv8PwzffnN7/3m8eHZymEQAMDWmAAslCCcYBHAEsArwHYSb9KRLUD9LcqpSFVH0WV7ldA22lElT5YAe2JgwpdmgeU6WY/qvT347C2B6jSL3Og/bqGCn35FFChz+YBg3R3SEwqdL0iBv6kRGFFhHPDqNBXc6Jnelh72IQqnZ4FbVsQ7L+DyOXQaq5lO8/30j0zyzAFZDI3D2QvvQhks+sN1G0+b/hpzeSmc+swmeumvnRw4BM5F49zHotZnMe4ZcXilslFhnMR2PYqkdcIbJAPAWSo6gGU6dZoRMUAyqbtsQqwTKqUv1MslQ2b21dNyzK5nTAGs6nCXTdjFEeMVCbjZoz0faOcdY2RYjlVzhULhuemRgazRovnuoabd4fdQjmVNzMlz6y2mP9a2u55xUKrfgOvswSGovUUmLwBklCCYGFjNEwVFpiSCZX1ICpIbA/D0QYaZOSWpPtCLe6Jdvq1l7XrNraySz5R8BCRfQzRwdSPPnZKb8ITkTpUbUGz1uvn13qZopOExCaOeMBNO14DD5r9g8mMpA8O1sEv6AoSTWPLx/2H9hpoSKClXznGvjPRZmF5v6SH35N6Kvvu+zbGuW/Xdh8rHvWJd9ZAY/WaavIWWYUdkpmQJR9tzi4ojKAUmZXrREIaH3LC1Vrz4oLAt+T5IR/fk/YW0RQjGf1MpP+CslONaoqLlZp/p9N/9r1wug4SzoDYpAvgv0jryahMP57uPrRwOXSAAzehB25DFkowBmPK3wEAGjoPyA==)
- True Pre-BiS: [full raid](https://wowsims.com/forever/shaman/elemental/#eJzEVEFIFG0YnvebWefz/f/V3c+fv3GKmBYqXRr7ZtYNXYMdhSA6qafokrvu2G5su4uzhHVS8hAWFkGBFhQWFJEJYVEGFQRinfbUpYsIopcJ6yB0ixldEPS69Bw+vnnf53vm+Z4ZXjxAIQQKaNACA5CFEowCXAd4BPAMgP3rd4nX7QB1TqY0JKtXUaYLblDZaEKZXpsDZdpCib53gyjR+5UQyvT3jbDyogdl+s4NKj+7UKYf3KBy16N9dYMo08X5xq3jH92gx5To55eAEr1XCaFE3/jr09uAMl19AMqPLhRQog9fQ+RYaCnX4ub5Zrp3cgYmgIzn7gDZTE8DWet+DvVrjxtXjcnczdwyjOd6qG8fLFggB+NxzmMxg/MYN4xY3NC5V+Hc25jmEhErBFbIfAAZymoARbp+OSJjAEXddNgssEyqlD9fLJU1k5sndMPQuZnQBrOpwgU7oxWHtVQmY2e09BWtnLW14WI5Vc4VC5pjp4YHs1qLY9uanbcv2YVyKq9nSo5epehblLaLTrHQqp7CkyyBoWgDBSaugOA5QTCwKRqmEgtMiISKah1KSEwHw9FGWsfIGUH1jRrc8eh0sY+1qya2sqO+UN0OIXMPoe1T3/vZ/+p/+E+kHmXTk6n0+fVKH5NUkhDY2K4MuG7Ga5BBs38xkZH09sU6+GFVQqIobGav79BeAw8JNNTje8S3P9rsRX5OUMOvSAMV/fT9GOPcj8vtZ8XdOfHOGnis/qaKuE6WYINkxkTBR5v1CyRGUIjcEuu9gjA6ZIWrvebpKQ9fkoeGfHxLmutEkbRk9BMR/grKVnVXUxyZrfl7Ov21/4nVvV2wBrxpOgX+g7CcjIr07b6eHUOXQwdYcBp64SxkoQQjMCL9GQByJBN0)
- True BiS: [full raid](https://wowsims.com/forever/shaman/elemental/#eJzEVEFIFF8Yn+/NrPP8/n905hk1ThHTQqVLY29m3dA12FEIopN6ii65647txra7uEtYp5WEQsOiKFCSwooiMiMqolMQiJ3aU5cuIoheDOsgdLGY0QVBr0u/w+Ob7/u93/zeb4aHBygooIEBTdAHKchDCeAGwCOA5wDsf39KvGkb6LMypYqsX0WZXruramsNXjEL2qSDEv1aUlGiYyUVZfp7TNVedqFM566r2s8OlOnTKdDuebTXGwrKdPyPsrl9akPxmBL9/ApQovfLCkr0vb8+uw0o06UHoP3oQAEl+vAdBI8p8+mm1QxfT3SPT8MokJH0HSDriUkgy50voHb5cf2SNZ6+mV6AkXQX9e2DAx/JwUiE83DY4jzMLSscsUzudTj3CtueJ2KZwCJ5G0CGsh5Aka5cDsoYQNG0C2wGWDKez5zP5YuGze0TpmWZ3I4a/al49oKbNHKDRjyZdJNG4opRTLnGYK4YL6ZzWaPgxgf7U0ZTwXUNN+NecrPFeMZM5gtmhWJuUlouFnLZZv0UnmRRVEJ1FJi4CILnBMHChpBKJRYYFQkV9RqUkNgFVEP1tIaRM4LuG7V4waPTuR7WqtvYzI76QjXbhOxdhLZ2fe9le/U9+F+wFmXbkyn3+P1yD5N0EhXY8I4MuGlHqpBBo38wkZHE1sHa+GFdQqJpbHq379BaBQ9RtPTju8S3P9ToRX5O0NU3pI6Kfvp+jBHux7Xay3I7c+LtVfBY+U01cYXMwxpJDouCjxbnF0iMoBC8JdZ6DaE04KiVWePkhIcvsUMDPr7F7BWiSUYs9IkI/wRFp1JVFUdmqv6edn/tfeJ0bjWcPu82nQD/QViIhUT6YV/XtkuXQxs4cBq64SykIA9DMCT9HQCv7xFp)

</details>

> **Notes on the lists**
>
> - Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The six core items give most of the gain; the flask alone is worth about 12%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one rune each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +12.0% | 2 |
| Elixir of Nature Power | +40 nature damage, 1 hour | +2.6% | 14 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.6% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.0% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.7% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.6% | 14 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Elixir of Nature Power**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.4% | 14 |

<details>
<summary>Where they come from</summary>

- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of Fire Power | +10 fire damage, 1 hour | +0.1% | 14 |
| Demonic Rune | restores mana (costs some health), once a pull | about 0 | 20 |
| Major Mana Potion | restores mana, once a pull | about 0 | 20 |

<details>
<summary>Where they come from</summary>

- **Elixir of Fire Power**: Alchemy.
- **Demonic Rune**: It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked in Forever).
  Dark Rune is the one you can buy on the auction house: it does the same and shares the Demonic Rune's cooldown, so carry one of them.
- **Major Mana Potion**: Alchemy.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Elixir of Nature Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Cerebral Cortex Compound (turn-in)

Optional (marginal or about 0 in the model):

- [ ] 14 × Elixir of Fire Power
- [ ] 20 × Demonic Rune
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
| Ankh | Reincarnation |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.

The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).

</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: -0.1% / -0.1% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil needs the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of Nature Power, Elixir of Fire Power, Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of Nature Power, 1 Elixir of Fire Power, 1 Greater Arcane Elixir, 1 Elixir of the Mongoose, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Demonic Rune.
  - Per death, to put back: 1 each of Elixir of Nature Power, Elixir of Fire Power, Greater Arcane Elixir, Elixir of the Mongoose, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil stays on the weapon through a death (checked in game).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Elemental — Raid (32/11/8)](../research/raid/builds/elemental-ml-raid.md) (32/11/8, 866 DPS in a full raid) — [open the talent tree](https://talentsforever.com/shaman/60/5503331002001351-05500001-053-12)
- [Elemental — Lightning Overload / Elemental Fury](../research/raid/builds/elemental-raid-dps.md) (29/22/0, 839 DPS in a full raid) — [open the talent tree](https://talentsforever.com/shaman/60/550233100200134-255000013400002--12)
- [Elemental — Raid (30/8/13)](../research/raid/builds/elemental-raid.md) (30/8/13, 839 DPS in a full raid) — [open the talent tree](https://talentsforever.com/shaman/60/550033100301135-053-05305-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

