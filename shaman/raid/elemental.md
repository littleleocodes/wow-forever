# Elemental Shaman — Raid (group)

[Shaman](../README.md) > [Raid (group)](README.md) > Elemental

**[Elemental (optimized)](../research/raid/builds/opt-elemental-dps-raid-dps.md)** (31/11/9) — [open the talent tree](https://talentsforever.com/shaman/60/5500331003011351-05500001-0522-12)

**Points with no effect on a boss:** **Elemental Reach** (1; on trash: increases the range of your Lightning Bolt, Chain Lightning, and Fire Nova spells by 3 yards) is a tier point for **Elemental Fury**; **Eye of the Storm** (3; on trash: gives your Lightning Bolt and Chain Lightning spells a 70% chance to not lose casting time when you take damage) is a tier point for **Call of Thunder**.

**Taken for raid utility:** **Natural Grace** (2) changes nothing the raid simulator measures: it is there for threat.

## How to play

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

## Why this rotation

**Lightning Bolt** fills every gap. Around it you keep a **Searing Totem** down and **Flame Shock** ticking, and cast **Chain Lightning** when two or more enemies stand together or when your mana is ahead of the time left. You play the same list from pull to kill. The official simulator ships no Elemental rotation, so this is the project's own: built on the deleted ElliotWood/Forever fork's preset and tuned in a full raid in 17 passes from 2026-09-28 to 2026-11-17; the play check of 2026-11-20 took out two lines that cast nothing (Lava Burst, no longer in Forever's spellbook, and an id the simulator does not know). This 31/11/9 build takes **Lightning Mastery**: about twice a fight it gives 15 seconds of **Lightning Bolt** casts 0.5 seconds faster and **Chain Lightning** without its cooldown. In a 3-minute raid fight: **Lightning Bolt** 65 casts, **Chain Lightning** 19, **Flame Shock** 9, **Searing Totem** 4; **Lightning Bolt** 64% of the damage, **Chain Lightning** 20%, **Flame Shock** 11%, **Searing Totem** 4%. 865 DPS in a full raid.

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
- Ranks: the list casts **Flame Shock** at rank 5, the trainer's top rank: rank 6 comes from a class book that is not in Forever on the evidence there is (2026-11-20; the raids opened on 2026-12-09, after these numbers; their loot is still to be checked for class books).
- Moving: **Flame Shock** (20 yards) and your totems are instant; the bolts are not.

**When to change it**

- In the last 10 seconds, do not drop a new **Searing Totem**: it would shoot only a few times. Cast a **Lightning Bolt** instead.
- On a boss that lives much longer than 3 minutes, count the real time left for the **Chain Lightning** rule: counted against a shorter fight, it spends mana you will need later.
- If the boss will die before a 2-second cast can finish, only an instant still lands: an **Earth Shock** hits harder at once than **Flame Shock** (the two share a cooldown).
- If you play a build with fewer than 31 points in Elemental (under Other builds), it has no **Lightning Mastery**: the cooldown line is your trinkets and potion alone.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Elemental | 31 | Concussion 5, Convection 5, Call of Flame 3, Elemental Alacrity 3, Elemental Focus 1, Eye of the Storm 3 (tier point: needed to reach Call of Thunder), Call of Thunder 1, Elemental Reach 1 (tier point: needed to reach Elemental Fury), Lightning Overload 3, Elemental Fury 5, Lightning Mastery 1 |
| Enhancement | 11 | Ancestral Knowledge 5, Thundering Strikes 5, Shamanistic Focus 1 |
| Restoration | 9 | Tidal Focus 5, Mindfulness 2, Natural Grace 2 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 865 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 742; True Pre-BiS 865 (+16.6% over Easy Pre-BiS); True BiS 865 (+16.6% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.8.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133) | quest: The Darkreaver Menace | - |
| Waist | [Barrage Girdle](https://www.wowhead.com/forever/item=18721) | Cannon Master Willey, Stratholme, about 17% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240) | High Interrogator Gerstahn, Blackrock Depths, about 23% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) (Thorium Brotherhood, Honored) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395) | Magmus, Blackrock Depths, about 19% a run | - |

*Hit: spells 10.8% (cap 17%).*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133) | quest: The Darkreaver Menace | - |
| Waist | [Barrage Girdle](https://www.wowhead.com/forever/item=18721) | Cannon Master Willey, Stratholme, about 17% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Greaves of Withering Despair](https://www.wowhead.com/forever/item=22240) | High Interrogator Gerstahn, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Mighty Spirit](https://www.wowhead.com/forever/spell=23797) (Thorium Brotherhood, Honored) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395) | Magmus, Blackrock Depths, about 19% a run | - |

*Hit: spells 10.8% (cap 17%).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.2.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) (needs Death Lotus x4) |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) (needs Death Lotus x4) |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018) | Tier 0.5 chain, sold by Mokvar | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) (needs Death Lotus x4) |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Hand of Edward the Odd](https://www.wowhead.com/forever/item=2243) *(otherwise [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about as good)* | world drop: the auction house, about 800 gold | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.2.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) (needs Death Lotus x4) |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) (needs Death Lotus x4) |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018) | Tier 0.5 chain, sold by Mokvar | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Coif of The Five Thunders](https://www.wowhead.com/forever/item=227002) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Pauldrons of The Five Thunders](https://www.wowhead.com/forever/item=227003) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Bindings of The Five Thunders](https://www.wowhead.com/forever/item=227001) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gauntlets of The Five Thunders](https://www.wowhead.com/forever/item=227006) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Natural Power](https://www.wowhead.com/forever/spell=1248645) (needs Death Lotus x4) |
| Waist | [Girdle of The Five Thunders](https://www.wowhead.com/forever/item=227018) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Slippers of The Five Thunders](https://www.wowhead.com/forever/item=227007) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18471) | quest: Frost Shock and You | - |
| Main hand | [Hand of Edward the Odd](https://www.wowhead.com/forever/item=2243) *(otherwise [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about as good)* | world drop: the auction house, about 800 gold | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: spells 13.8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 275 Tarnished Undermine Reals.*

*2 of the 11 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/shaman/elemental/#eJzElE9IFG0cx+f3PLM7j7/3RXcf5X3HeV9iWqh0aeyZWTd0C3YUguiknsJL7rpju7HuLu4WdlMSChMVbxqBWVEIWxAdolNdwm6eunQRIfQimAchPBTP5IKg16XvYXjm92++z2ceHvyfQQh0MKENhiALJZgAeACwDPASgP/tZ4nMdoGxqjEW0ozbqLGDKui7zaixe69Bf+SiypYXACnbGkSN/XgY1vcBNfZxHvTvl1Blzx8DquzJAmCQ7Y3ITpVtVGXDzxRSNplGyuZHUWUv5mXJzKh+vwU1NjMH+o7sP3gFkfOhtVzbTl7sp/tmV2AayFRuAch+egnIVs8qNGw9bfpmz+ZmchswletlvnNw4T05FY8LEYvZQsSEbcfitiVkRAi5cJw1QtcJbJK3AeSoGQGkbPtORMMAUssp8yrwTKqUv1EsVUxHOBct27aEkzCHs6nCTS9jFsfMVCbjZcz0XbOS9cyxYiVVyRULZtlLjQ1nzbay55le3hv1CpVU3sqUylatxPpd0nGrXCy0G1fwMk9gKNrIgNNNUKQTBBubo2Gm8sA0JYwaQVSROGUMR5tYkJNriuEbtUVZlrNP/bzTcLCdn/MHBY8Mck4YdNj1dYD/Y7TgX5EG1Bw5Zr3fj6/3c9UgCYVPHmMgLCdeBwat/sYoJ+nDjXWJM4aKRNf5ykn/obMOHhJoGxdOwPdftFUiH1SM8BvSyKhP38cYFz6unQFePM5JdNfBY+2Y6nSbrMEuyUxSxVeHuwcqJ6hE5miDDCgTI264lmtdWpT6nDw94utL0tkmumomox+I8kdUcWuruupste7f6fafA8/cnsOAOyQv0kXwX5SNZJSyd//2HrlvBXSBC1ehD65DFkowDuPqrwEAwuEPVw==); True Pre-BiS: [full raid](https://wowsims.com/forever/shaman/elemental/#eJzEVEFIFF8Yn+/NrPP8/v/V3WfUOEVMC5Uujb2ZdUPXYEchiE7qKbrkrju2G+vu4i6hNyUPIaERFGhBYR0i0iAsyqKCQOy2py5dRBC9bFgHzzFPFwS9Lv0Ow5vv+73f/N5vHh+eoBAADQxogQFIQwHGAe4APAV4AcD+F13idTtAX1QpDaj6GKp0ueLXtptQpbdfgzbnoEI/Vvyo0EflAKr0U8WvvepBlX6o+LXfXajSzxW/9sCjbcwAqnRlqXF3+5ddpkK/LQIq9GE5gDK9N4wKfSeUNh6D9qsLJVTok7cQOhdYzbRUsnwn2Ts9D1NAJjP3gewk54Bsdr+E+s1njRvWdOZuZg0mMz1UuAcHlsnJaJTzSMTiPMItKxK1TO5VOPcWtr1K5DKBdbLkQ4aq7kOZbt0KqehD2bSLbAFYKlHIXs8XSobN7QumZZncjhmD6UTuhpsy8iNGIpVyU0ZyzCilXWMkX0qUMvmcUXQTI4Npo6XouoabdYfdXCmRNVOFolmlmLuUtpvFfK5Vv4QXWQwD4QYKTF4HyXOCYGFTOEgV5puSCZX1OlSQ2EUMhhtpHSNXJF0YtXjRo9OVPtau29jKzgqhun1C9iFCe7t+9rOj+hH8L1SPqu3JlPtEvdzHFJ3EJDZxIANu2tEaZNAsDiYzktw7WAc/rStINI3NH/Yf2mvgIYaWfv6Q+I6Hm73Ir0l68A1poLJIX8QY5SKuSj/LH8yJd9bAY/WaavIWWYVtkpqQJYE25w8ojKAUmpHrvYI0PuQEq73muVkP3+OnhgR+xO0toilGPPyVSP8EJae6qinOLNT8O53i2f/c6d4rOAPeMJ0F8SKtxcMyfX+sZ9/M5dABDlyGXrgKaSjAKIwqfwcALUsTCA==); True BiS: [full raid](https://wowsims.com/forever/shaman/elemental/#eJzEVEFIFF8Yn+/NrPP8/v/V3WfUOEVMC5Uujb2ZdUPXYEchiE7qKbrkrju2G+vu4i6hNyUPIaERFGhBYR0i0iAsyqKCQOy2py5dRBC9bFgHzzFPFwS9Lv0Ow5vv+73f/N5vHh+eoBAADQxogQFIQwHGAe4APAV4AcD+F13idTtAX1QpDaj6GKp0ueLXtptQpbdfgzbnoEI/Vvyo0EflAKr0U8WvvepBlX6o+LXfXajSzxW/9sCjbcwAqnRlqXF3+5ddpkK/LQIq9GE5gDK9N4wKfSeUNh6D9qsLJVTok7cQOhdYzbRUsnwn2Ts9D1NAJjP3gewk54Bsdr+E+s1njRvWdOZuZg0mMz1UuAcHlsnJaJTzSMTiPMItKxK1TO5VOPcWtr1K5DKBdbLkQ4aq7kOZbt0KqehD2bSLbAFYKlHIXs8XSobN7QumZZncjhmD6UTuhpsy8iNGIpVyU0ZyzCilXWMkX0qUMvmcUXQTI4Npo6XouoabdYfdXCmRNVOFolmlmLuUtpvFfK5Vv4QXWQwD4QYKTF4HyXOCYGFTOEgV5puSCZX1OlSQ2EUMhhtpHSNXJF0YtXjRo9OVPtau29jKzgqhun1C9iFCe7t+9rOj+hH8L1SPqu3JlPtEvdzHFJ3EJDZxIANu2tEaZNAsDiYzktw7WAc/rStINI3NH/Yf2mvgIYaWfv6Q+I6Hm73Ir0l68A1poLJIX8QY5SKuSj/LH8yJd9bAY/WaavIWWYVtkpqQJYE25w8ojKAUmpHrvYI0PuQEq73muVkP3+OnhgR+xO0toilGPPyVSP8EJae6qinOLNT8O53i2f/c6d4rOAPeMJ0F8SKtxcMyfX+sZ9/M5dABDlyGXrgKaSjAKIwqfwcALUsTCA==).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Mana Potion (made by alchemists; about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of Nature Power (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold), Elixir of Fire Power (made by alchemists; about 60 copper), Greater Arcane Elixir (made by alchemists; about 1 gold), Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Notes on the lists:**

- Hand of Edward the Odd: its proc rate changed in the simulator's data after this page's: was 1 proc a minute, now 1.15 procs a minute; re-chosen at the next update.
- Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet.
- Easy Pre-BiS: Waist: Barrage Girdle, or Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), the same within 0.2%.
- The simulator's own Standard build: 865 (+0.01% against this page's 865), level within the 0.5% the pages use.

## Other builds of this spec

- [Elemental — Raid (32/11/8)](../research/raid/builds/elemental-ml-raid.md) (32/11/8, 865 DPS in a full raid) — [open the talent tree](https://talentsforever.com/shaman/60/5503331002001351-05500001-053-12)
- [Elemental — Lightning Overload / Elemental Fury](../research/raid/builds/elemental-raid-dps.md) (29/22/0, 842 DPS in a full raid) — [open the talent tree](https://talentsforever.com/shaman/60/550233100200134-255000013400002--12)
- [Elemental — Raid (30/8/13)](../research/raid/builds/elemental-raid.md) (30/8/13, 836 DPS in a full raid) — [open the talent tree](https://talentsforever.com/shaman/60/550033100301135-053-05305-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-10 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

