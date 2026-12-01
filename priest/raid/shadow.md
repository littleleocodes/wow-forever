# Shadow Priest — Raid (group)

[Priest](../README.md) > [Raid (group)](README.md) > Shadow

**✅ Recommended** for raid (the best priest spec here, or within 3% of it).

**[Shadow — Raid](../research/raid/builds/shadow-ml-raid.md)** (16/0/35) — [open the talent tree](https://talentsforever.com/priest/60/005305201--50552001201312251-12)

**Points with no effect on a boss:** **Spirit Tap** (5) is a tier point for **Devouring Contagion**; **Vampiric Embrace** (1) is needed for **Shadowform**.

**Taken for raid utility:** **Martyrdom** (2) changes nothing the raid simulator measures: it is there for its protection from pushback; **Silence** (1) is not in the rotation: it is there for its interrupt, which the raid simulator does not measure; **Silent Resolve** (3) changes nothing the raid simulator measures: it is there for its threat cut.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

**Before the pull:** **Mind Blast**.

**Keep up all fight:** **Shadowform**.

**Talents with no line below:** **Vampiric Embrace**: taken because Shadowform requires it.

**Then press the first one that is ready**, top to bottom:

1. **Shadow Word: Pain** (timing: see below)
2. **Devouring Plague**: keep it on the target
3. **Mind Blast**
4. **Shadow Word: Death**
5. **Inner Focus**, then straight away **Mind Flay**; no global cooldown, so press it alongside the others
6. **Mind Flay** (timing: see below)

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Shadow in a raid is **Shadowform** before the pull, **Mind Blast** every time it is ready, **Shadow Word: Pain** kept on the boss, **Devouring Plague** and **Shadow Word: Death** on cooldown, and **Mind Flay** in every gap. The best priest damage page: 833 DPS in a full raid.

**Why it works**

- **Shadowform** is what makes the spec work: 10% more Shadow damage, half the mana cost on every Shadow spell, a doubled critical strike bonus and 15% less physical damage taken. You cannot cast heals in it.
- **Mind Blast** on cooldown (22 casts): the list keeps **Shadow Word: Pain** and **Devouring Plague** up first, then **Mind Blast**, then **Shadow Word: Death**.
- **Shadow Word: Pain** (8 casts, 20%): 762 damage over 24 seconds with **Improved Shadow Word: Pain**, for one global cooldown. Recast it when it falls off, not in the last 10 seconds. Every Shadow spell also stacks **Shadow Weaving** on the target (2% more Shadow damage from you per stack, up to 5, for 15 seconds), so steady casting keeps it full.
- **Inner Focus** makes your next spell free, and the list spends it on the first **Devouring Plague**: its 985 mana is halved by **Devouring Contagion** but it is still the dearest spell you have; the 25% crit bonus does not apply to a damage-over-time spell, so the pair only saves mana.
- **Shadow Word: Death** (9 casts, 9%) and then **Devouring Plague** (7 casts, 11%) each time they are ready: **Shadow Word: Death** is instant on an 18-second cooldown; **Devouring Plague** lasts 24 seconds on a 24-second cooldown, so it is up all fight, and heals you for the damage it deals.
- **Mind Flay** fills every gap and is 40% of your damage (38 casts): 390 damage over 3 seconds for 205 mana (102 in **Shadowform**), each tick 20% stronger than the last with **Improved Mind Flay**, and **Darkness** adds 10% to everything.
- Mana is not your problem in a full raid: the simulator's priest never runs dry with one mana potion and two Demonic Runes a fight.

**Caveats**

- **Shadow Word: Death** hits you for 30% of your maximum health every time the target survives it (the 2026-11-02 patch tripled the backlash), about 9 times in a 3-minute fight: nearly three health bars that your healers pay for. The damage numbers ignore that. **Devouring Plague** heals a little of it back.
- **Mind Blast** causes a lot of threat (its tooltip says so) and leads the list. In the first seconds of a fight or after a tank swap, hold it until the tank is ahead.
- When you must move, **Mind Flay** and **Mind Blast** stop: use the instants, **Shadow Word: Death**, **Devouring Plague** and **Shadow Word: Pain** if it fell off. **Shadow Weaving** drops after 15 seconds without a Shadow spell.
- A 6-minute fight: the simulator's DPS falls from 788 at 3 minutes to 483 at 6 as the mana runs out.
- With about 50 haste rating or more (none of the lists below has any), the rotation without **Mind Flay** clipping is as good or better: +0.4% at 50, +0.5% at 100.

**When to change it**

- If your healers struggle, save **Shadow Word: Death** for the last 20% of the boss's health: fewer casts, and on a kill no backlash for them to heal. You give up a few percent of damage.
- With adds up, keep **Shadow Word: Pain** on the ones that live longest and **Devouring Plague** on one that dies first: **Devouring Contagion** makes the plague jump to two nearby enemies when its target dies. The simulator fights one target.
- **Vampiric Embrace** has no line because the simulator counts only damage: on the boss, for 30 seconds your party heals for 20% of your Shadow damage, for 40 mana and one global cooldown.
- Out of mana in a long fight: **Dark Sacrifice** (an Undead racial spell, so only Undead priests have it) turns 1,600 of your health over 15 seconds into 1,600 mana plus your Spirit, once every 10 minutes; the full list holds it below **Mind Flay**, so it only fires when you cannot afford a **Mind Flay**.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Discipline | 16 | Twin Disciplines 5, Mental Strength 5, Inner Focus 1, Martyrdom 2, Silent Resolve 3 |
| Shadow | 35 | Shadow Focus 5, Improved Mind Blast 5, Improved Shadow Word: Pain 2, Mind Flay 1, Improved Mind Flay 2, Vampiric Embrace 1 (needed for Shadowform), Shadow Weaving 3, Devouring Contagion 2, Early Demise 2, Darkness 5, Shadowform 1, Silence 1, Spirit Tap 5 (tier point: needed to reach Devouring Contagion) |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-03, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-30): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 833 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 747; True Pre-BiS 833 (+11.5% over Easy Pre-BiS); True BiS 834 (+11.7% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.5.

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
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Scepter of the Unholy](https://www.wowhead.com/forever/item=13349) | Baron Rivendare, Stratholme, about 14% a run | [Enchant: Fiery Blaze](https://www.wowhead.com/forever/item=5421) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 3.8% (cap 17%).*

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
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Scepter of the Unholy](https://www.wowhead.com/forever/item=13349) | Baron Rivendare, Stratholme, about 14% a run | [Enchant: Fiery Blaze](https://www.wowhead.com/forever/item=5421) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 3.8% (cap 17%).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.8.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691) | Vectus, Scholomance, about 3.9% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691) | Vectus, Scholomance, about 3.9% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691) | Vectus, Scholomance, about 3.9% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring; otherwise [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19596), about 0.2% less)* | crafted, Tailoring | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) (Horde; Alliance: [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563)) | quest: The Princess Saved? | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563)) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Main hand | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023) | Nanaya, The Shaper's Terrace, about 38% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

*Hit: spells 1% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc).*
*Currency: 200 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.0.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

*Hit: spells 3% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

*Hit: spells 3% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

This set also differs from True Pre-BiS outside the raid slots, in Shoulders (Virtuous Epaulets): the True BiS make chose it with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring; otherwise [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19596), about 0.2% less)* | crafted, Tailoring | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) | Prince Skaldrenox, Silithus | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Main hand | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023) | Nanaya, The Shaper's Terrace, about 38% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

*Hit: spells 3% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

*2 of them are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9oHGUUn/fNvzdvWrv5THZnv5R2uxQJKwmzs1lNo5Bp1Rgh1ZC61FYPTdrdbuI222ZakmOrB6WWNeQQaRUsRSEEasSDtIIHjUL0YunBc/FSFQLpHlLcHJRvdpKm+OdWfOzOm+/93p+P3+/B0E6EGDiQgg44BmU4DecB3gW4CjAPwLeFKJNoD4gVRIzp4gyZuH4dnNXHycS3F8H50CcNr84CqXj3KJn4x3stzhqQid/MgHPvGVLx+5Ok4U8fARlYL8lCFT97g1T8c4RUvDBKKs6cIg2/ngfS8dOys5dMvPQ+OCuyuF5JPxlbHutYqbhro0O1a3AR1JvzO2aBrY1eAXZ3/wIYl8Y+H6iNrcLN+R0HMLw0+PAV2+26eU/+XDfXmevMu1n5nvVy2ZzrufnsMoNbzP6FrRu0h+JEDcMk/dXJaqUikIwOA1fnIG2STmpnLqA4WcIkvcPCpULaIpP0zmxXPuAJ0Ubb0kT4Beik4r1p0XQ8KRK0vWEQ4fMjk2+mDo0cFwZpOLN+kAvh0GMNwybr5bGT5bOpFyqlEPugPsjjojW6yosT1VPFML5YH+SaYL0KbxdJijWM7WQfOjyUGi6WJotBOZxYK3BHxJtX8WTRrTkQkeeWMMOkpQIngWH4u/uvcBshAr6c4gOin57lvbQrsxN1bv9uSBJM/G0ORHQw8P4skJOJo8FpATbYkO2IdQfSy3TejiASXhs1W38cEInNXjz5T1DYWUJvQStp8iC2CSJsGDqpB/tzjpppJ+u5arVyojo1EXAmlK1/b9cDkjnPxFDj7Kgih5Im5ff2UctLExPFyVR/9fi5IDV8rlIM+F6ebtJ1LVRuqUCy1OCsNyrt7soHnniIam5L7T2ZXyt4rdG+cPu2trky3tQWWfk4L5N1W4vUpdf5EVIvghKxaI1LEhFrBblbpGbdgHrEU5TMJCTH482mUslNuAnZC/AAC/nvCbwz0c7wMi9tDF2sD9IRfrg5NJFpe3hoVElPi/yGruN/6/tfI3eH8nBZC9z+Ud0UU+pLkGsmeP+a4P3KlmGVnbigKqF1+9+CJhgp6XdUSwaU8yW/RXpF6fKTVy5L+6FvTym0n/u8O8zRUn2ZG0z5X+ysv/H2SO2J649szr7wOfyJvz8K+MfkN+AyhAflTl9GxRuJA1s+FS70gA8DMASvQRlOwzRMs78GAFuu+5Q=); True Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9oHGUUn/fN7MzbN1m7/Ux2Z7+UdruIhJWE2dmspqmQadQYIdWQutTqpWm76yZud2umITlWPSitbksOkURBKR5CUCseSqq3RiR6CkU8F6H4ByJJDi1sD8o3M0lT/HMrfezOm+/93p+P3+/B0B6EOFiQhg44DhU4A+cA3gP4FGABgLf4KJNoD4gNRIxHxCQZ+MFazFp/lAx8ZwaseZc0vLAWIw0/Wo2Tjks16/N+MvDCHFgbB0nH635Aw1sXgQz8/ksIii+uxYL4twtAKv41ShpeXY2TipdOk4G3Pgbrz4OkkIo/VTJPxFfGOtaq9u0Tw43LcB7Uawu7ZoDdPjEP7NdDi6C/P/bVYGNsHa4t7OpH/+Lgwjdsn20XHPmz7XxnvrNg5+R7zsnn8rZjF3IrDFaZ+Qu7q9N+ShA1dYMiL0/Uq1WBpHfouD4LGYMipHbmPUpQVBgU6YjicjETJYMinbmugseToo1aMkT4NURIxY1pETieEkmKNXUifHZ04o30kdGTQicNL909zIWw6JGmblL0xbHXK2fTz1XLPvbh5hBPiNbwKs/X6qdLfvzK5hDXBOtVeLtIUbypx8g8cnQ4PVIqT5S8ij+xUeSWSARXcWTR6iyI0POoMPyk5SIngX74uzsvcRMhBK5O8UExQE/zXtqb3YMRbv6hSxIM/H0WRHjQ8c4MkJVNoM5pEbbYkO2IdXvSy3TejiCSThsFrT/xiMR2L576N8jvLKG3oZU0eRAtggibeoTUwwN5S822U/SZer16qj5V8zgTys6/s/ceyZxn46hx9qoih5Im5XcO0O4XarXSRHqgfnLSS49MVksef4xnArou+8otF0mW6pz1hqXdXQXPEfdRzU2pvSPzG0WnNdwXbt7QtlfGmdohKx/nFYre0EJ16TV+jNTzoIQsRscliYiNotwtUnO2Rz3iSUplk5Lj8aCpVHIbDiBzEe5hPv89nvNmuDO8wstbQ69sDtExfjQYmsy23T80rKSnRGFL1/F/9P2/kft8ebisBW7+qG6LKfUlyAcJzn8mOL+xFVhnp95SFd+63eugCUZK5l01KgPKubK7W3pF6XJT83PSfujbX/bt5z7nJrO0dF92iSkPxc66W28P1B7/4oHNOeA/Rz5zD4UB97j8DsyBf1Bu9mVVXEr27/hc2NADLgzCMLwCFTgD0zDN/h4Ao9L9oQ==); True BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9oHGUUn/fN7MzbN1m7/Ux2Z7+UdruIhJWE2dmspqmQadQYIdWQutTqpWm76yZud2umITlWL0qrm9JDJFFQiocQ1IqHkuqtEYmeQhHPRSz+gUiSQwvbg/LNTNIU/9xKH7vz5nu/9+fj93swtAchDhakoQOOQwXOwDmAdwE+AVgA4C0+yiTaA2IDEeMRMUkGvr8Ws9YfJQN/mQFr3iUNL6zFSMMPV+Ok41LN+qyfDLwwB9bGQdLxuh/Q8NYMkIHffQFB8cxaLIh/swCk4l+jpOHV1TipePE0GXjrI7D+PEgKqfhjJfNEfGWsY61q3z4x3LgM50G9trDrErDbJ+aB/XpoEfT3xr4cbIytw7WFXf3oXxxc+Jrts+2CI3+2ne/MdxbsnHzPOflc3nbsQm6FwSozf2Z3ddpPCaKmblDk5Yl6tSqQ9A4d12chY1CE1M68RwmKCoMiHVFcLmaiZFCkM9dV8HhStFFLhgi/ggipuDEtAsdTIkmxpk6Ez45OvJE+MnpS6KThxbuHuRAWPdLUTYq+OPZ65Wz6uWrZxz7YHOIJ0Rpe5fla/XTJj1/ZHOKaYL0Kbxcpijf1GJlHjg6nR0rliZJX8Sc2itwSieAqjixanQUReh4Vhp+0XOQk0A9/e+clbiKEwNUpPigG6GneS3uzezDCzT90SYKBv8+CCA863rkEZGUTqHNahC02ZDti3Z70Mp23I4ik00ZB6489IrHdi6f+DfI7S+htaCVNHkSLIMKmHiH18EDeUrPtFH2mXq+eqk/VPM6EsvPv7L1HMufZOGqcvarIoaRJ+Z0DtPuFWq00kR6on5z00iOT1ZLHH+OZgK7LvnLLRZKlOme9YWl3V8FzxH1Uc1Nq78j8RtFpDfeFmze07ZVxpnbIysd5haI3tFBdeo0fI/U8KCGL0XFJImKjKHeL1JztUY94klLZpOR4PGgqldyGA8hchHuYz3+P57wZ7gyv8PLW0CubQ3SMHw2GJrNt9w8NK+kpUdjSdfwfff9v5D5fHi5rgZs/qNtiSn0J8kGC858Jzm9sBdbZqbdUxbdu9zpogpGSeUeNyoByruzull5RutzU/Jy07/v2l337qc+5ySwt3ZddYspDsbPu1tsDtcc/f2BzDvjPkU/dQ2HAPS6/A3PgH5SbfVkVl5L9Oz4XNvSAC4MwDK9ABc7ANEyzvwcA3Rf9/w==).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Spellblasting Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Elixir of Shadow Power (about 2 gold), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Notes on the lists:**

- These lists were made for Shadow (optimized) (17/3/31), a build close to this page's Shadow — Raid (16/0/35): their stat values are within about 1% of each other, so the lists stand.
- With about 50 haste rating or more (none of the lists below has any), the rotation without Mind Flay clipping is as good or better: +0.4% at 50, +0.5% at 100.

## Other builds of this spec

- [Shadow (optimized)](../research/raid/builds/opt-shadow-dps-raid-dps.md) (17/3/31, 827 DPS in a full raid) — [open the talent tree](https://talentsforever.com/priest/60/00520520003-3-50152001231302051-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

