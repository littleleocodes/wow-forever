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

Shadow in a raid is **Shadowform** before the pull, **Shadow Word: Pain** and **Devouring Plague** kept on the boss, **Mind Blast** and **Shadow Word: Death** each time they are ready, and **Mind Flay** in every gap; the list is the official simulator's own. The best priest damage page: 920 DPS in a full raid.

**Why it works**

- **Shadowform** is what makes the spec work: 10% more Shadow damage, half the mana cost on every Shadow spell, a doubled critical strike bonus and 15% less physical damage taken. You cannot cast heals in it.
- **Shadow Word: Pain** (8 casts, 19%) comes first: 762 damage over 18 seconds, 24 with **Improved Shadow Word: Pain**, for one global cooldown; the list recasts it only once it has run out (its timing, the rotation's “SWP Refresh”: the dot is not on the target), never early. Every Shadow spell also stacks **Shadow Weaving** on the target (3% more Shadow damage from you per stack, up to 5, for 15 seconds), so steady casting keeps it full.
- **Devouring Plague** (8 casts, 11%) next, whenever it is not on the boss: 848 damage over 24 seconds that heals you for what it deals; **Devouring Contagion** halves its 985 mana.
- **Mind Blast** whenever it is ready (22 casts, 18%): 477-503 damage, its cooldown 2.5 seconds shorter with **Improved Mind Blast**. Then **Shadow Word: Death** on its 18-second cooldown (9 casts, 8%): 444-472 damage, instant.
- **Mind Flay** fills every gap and is 43% of your damage (37 casts), channelled in full (its timing, the rotation's “MF3”: stop only after the third tick): 390 damage over 3 seconds for 205 mana (102 in **Shadowform**), each tick 35% stronger than the last with **Improved Mind Flay**, and **Darkness** adds 10% to everything. **Inner Focus** makes the next spell free, and the official list spends it on a **Mind Flay** (about once a fight).
- In a full raid the simulator's priest uses two Demonic Runes a fight for mana; the potion in the page's sets is a Major Spellblasting Potion (spell power), not a mana potion.

**Caveats**

- **Shadow Word: Death** hits you for 30% of your maximum health every time the target survives it (the 2026-11-02 patch tripled the backlash), about 9 times in a 3-minute fight: nearly three health bars that your healers pay for. The damage numbers ignore that. **Devouring Plague** heals a little of it back.
- **Mind Blast** causes a lot of threat (its tooltip says so) and comes right after your two dots. In the first seconds of a fight or after a tank swap, hold it until the tank is ahead.
- When you must move, **Mind Flay** and **Mind Blast** stop: use the instants, **Shadow Word: Death**, **Devouring Plague** and **Shadow Word: Pain** if it fell off. **Shadow Weaving** drops after 15 seconds without a Shadow spell.
- In a long fight the mana runs out: in the last fight-length run (training dummy, your own buffs, the simulator at 03b1a2c1e, 2026-11-24, before client 1.60.1.71309; not repeated since) this build did 598 damage a second over 3 minutes and 486 over 6, 19% less ([the run's own table](../research/raid/raidsim/shadow-dps-environments.md)).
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

**How this pick was checked:** a full search on 2026-11-03 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 920 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 826; True Pre-BiS 920 (+11.4% over Easy Pre-BiS); True BiS 922 (+11.6% over Easy Pre-BiS).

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
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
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
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring; otherwise [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.6% less)* | crafted, Tailoring | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.0.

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
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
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
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring; otherwise [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.6% less)* | crafted, Tailoring | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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

*2 of the 11 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9sFGUUnzd/37zZlukn3Z1+rbBsCGnWtJmd7WotJl1QsZqiTZEg6IEWdtnWbRc6kPYIejFIStNDDWgiIZo0TaDGAxGjiX+T6sWGg2fDBTQhafdQ4nLQfLOzuyX+uRFeNjvzfb/33u+993vJUAeCDQ7EoROOQgFOwlmA9wCuACwCsEiAygLtBX7dRLQ1fooMfHANnLUnyMB3l8H5MEsqXpkHUvDOETLwz/dbnA0gA7+dA2d9Nyn44wlS8ZePgHQs50WggtffIgX/GiEFz42SgnMTpOLXi0AaflpwdpKBFy6Cc08El4uJp+yVsc57RXdjdGj2KpwH5ebilnmQN0Yvg3xnzxLoF8Y+G5gdW4Obi1v2YlA0ZOFLebvrZjzxc910V7or46bEe8pLp9Ku52ZSKzKsytZt+SuDGBlcI8VeLyYM0kjpSvu0g6JEFd0g7fWpUrHIkfROHdcWoOESJZMbpHWa+P3BhEkGaV2p7ozPYryVIgki/Bw0UnB9RiTH9RnWztuoqaIT4QsjU2/HD4wcC9JqOPdgP+PcoeaKbpH56tiJwun4i8U810nFD8qDLMq3hsW8NFmayAX3y+VBZvPm22CR+XypVDxemp70mcrlPok9ydvJruhNZB04NBQfzuWncn4hqBVx9iDr4JyaExEiT9DruLoAYX+rC8As3miLRTgFkIo/3H+NWQg8GBXemGav8AF6jvXRtmQHasz6Qxd+Bv6+ADw86Hh/HshJRlFntAS1pKJ8knt8Xg9g7Qg85rVWdcCPfaJNYNu/QUFuMdF3IFo78ggnwoqukbJ/X9pRkonNoyGOgtm+sWozs9qGPTfhbWuowVjSRpXJRyTBTqrYHW83tbw8OZmbiu8rHTvjx4fPFHM+28V2Vid4td4ViWCdyX1hcE93xvc6HlKANSUsMr2aDt7WcLmYdUut75c3vWkD2DgrkHlLDReB3mSHSTkPUjhUc7yWSyhGSsr1qZc/TW3JmBj5eEPeOlyFrCVoYIEcvb53KlwvVmD5GulyeZAOs0NV0liy9WHSMJKe4ZmazOP/yPt/lNsDpZiIBWb9rNSVFeoQpKsO3n86eHflFViTj59TpMB6st+BymWSEhcVU1xIZ/PZFvGUpO5s2+VLwn7q35EP7Nd+767sqPH+5Dey9FjsdLb29kht17VHzvNs8D/8SXZPeJE9Kj4mlyA4SL/1JxX8IrZ30zfHhV7IwgAMwRtQgJMwAzPq3wMAy5IILg==); True Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9sG9UT3tm/s7Nxun2/Jt685Ne6Fqoio0TrdQwhQYoboASUQpRSlcKlaWvjBMcu2UbJscAFtZBEOQQlIIEqDlEEFPUQtcABFYQCJ6tCnFGlioIUlOTQSuYAeuu1nYo/t4qR5d0335v5ZuYbaakDwQYHYtAJpyAP5+ACwFsAHwKsArCmAJUF2gv8qoloa3yaDHxnM+Js/Y8MfHMRnJUMqXhpM0Iqvle2ScdrRefjQTLw0jI42/2k443AoeLteSADv/0UqsHzm5Gq/4tVIAX/GCMV18s2KbgwSQbefh+c3/pJIgV/yMcftjfGOzcL7t3TI3OX4SIo11f3LIJ89/QKyD8fXgP97fHPhubGt+D66p5BDAqHDHwuH3DdtCd+rpvqSnWl3aR4T3qpZMr13HRyQ4aybN2SvzSIkcE1UuztQtwgjZSulE8HqZWoohukvTBVKhQ4kt6p49YSNK60kskN0jpN/Pp43CSDtK5kd9pnUd5CTXEivAoaKbg9K5Lj9ixr520UqehE+OTY1KuxY2NngrQaLvx+lHHuUHNFt8h8bvyV/PnYU4Uc10nFd3eGWSvfFxbzdLE0mQ38V3aGmc2bb4FF5hOlUuFsaaboM5XLfRL7P28nu6JHyDp2YiQ2ms1NZf18UCvi3HHWwTk1x5uIPEGvY3kJwv7KS8As3miLNXEKIBW/ufc8sxB4MCpcn2HP8iF6nPXR/kQHasz6VRf3DPxlCXh40PHeIpCTaEWd0RrUkorySe7xeT2AtSPwqNdS1QE/8Il2gW1/BwW5xUTfgNbakTdxIqzoGilHj6QcJRHfPRriKJjt9bLNzGob9sKkt7+hBmMJG1UmvyQJdlLF7nj9tPeZYjE7FTtSOjPtx0anC1mfHWIPVSd4ud4ViWCdyX1hcE932vc67lOAReIWmV5NB29fuFzMuqnW98ub2bUBbILlybyphotAL7OTpFwEKRyqOVHLJRQjJen61MsfobZEVIx8oiFvHa5C1ho0sECOXt97LVwvlme5GumVnWE6yU5USaOJlvtJw0h6lKdrMk/8Je+/UR4IlGIiFpj1vVJXVqhDkKpe8P7xgndH3oAt+ezrihRYT+YGqFwmKT6vmMIhXchl9oqnJHVn2laWhX03cDAX2I8D3h3ZUWMDia9k6T+x85na2wO1Q588cJ7Hgv/RjzKHQ0fmlPigLENwkH4aSCh4LTq467vjQi9kYAhG4EXIwzmYhVn1zwEAqIIKOw==); True BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9oHGUUnzd/37zJptPPJjv5EtvtIiWsJMzOZjUmQrZRa5RUQ2qp1UvTdtdN3OzWTENyrJ6k1ST0EEkUlOIhBLXSQ2jVg1SR6Gkp4lmKxSpEkhxaWA/KNzu7m+KfW+lj2Znv/b73fu+934OhDgQbHIhBJ5yAPJyBcwBvA3wEsALAmgJUFmgv8Csmoq3xaTLw3Y2Is/kQGfjLPDjLGVLxwkaEVHy/bJOOV4vOJ4Nk4IUlcLb6ScfrgUPFW/NABn73GVSD5zciVf+XK0AK/jVGKq6VbVJwYZIMvPUBOH/0k0QK/piPP2qvj3duFNw7J0fmLsF5UK6t7LoI8p2TyyD/enAV9HfGPx+aG9+Eayu7BjEoHDLwhbzPddOe+LluqivVlXaT4j3ppZIp13PTyXUZyrJ1U/7KIEYG10ixtwpxgzRSulI+7adWoopukPbSVKlQ4Eh6p46bi9C40komN0jrNPGbo3GTDNK6kt1pn0V5CzXFifAKaKTg1qxIjluzrJ23UaSiE+HTY1Ovx46MnQrSarjw52HGuUPNFd0i84Xx1/JnY88UclwnFd/bHmatfE9YzLPF0mQ28F/eHmY2b74JFplPlUqF06WZos9ULvdJ7GHeTnZFj5B15NhIbDSbm8r6+aBWxLmjrINzao43EXmCXsfyIoT9lReBWbzRFmviFEAqfnv3RWYh8GBUuDbDnudD9CTro72JDtSY9bsu7hn42yLw8KDj3YtATqIVdUarUEsqyie5x+f1ANaOwKNeS1UH/NAn2gG2/RsU5BYTfQtaa0fexImwomukHD6UcpREfOdoiKNgttfKNjOrbdgLk97ehhqMJWxUmfyKJNhJFbvj9dPu54rF7FTsUOnUtB8bnS5kfXaAPVKd4KV6VySCdSb3hcE93Wnf67hHARaJW2R6NR28PeFyMeuGWt8vb2bHBrAJlifzhhouAr3KjpNyHqRwqOZELZdQjJSk61Mvf4zaElEx8omGvHW4Clmr0MACOXp9741wvVie5Wqkl7eH6Tg7ViWNJlruJQ0j6XGersk88Y+8/0e5L1CKiVhg1g9KXVmhDkGqesH7zwvebXkdNuXTbypSYD2Z66BymaT4vGIKh3Qul9ktnpLUnWlbXhL2/cD+XGA/DXi3ZUeNDSS+lqUHYmcztbf7agc+ve88TwT/ox9nDoaOzAnxQVmC4CD9PJBQ8Gp0cMd3x4VeyMAQjMDLkIczMAuz6t8DAPyVCpk=).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Spellblasting Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Elixir of Shadow Power (about 2 gold), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Notes on the lists:**

- These lists were made for Shadow (optimized) (17/3/31), a build close to this page's Shadow — Raid (16/0/35): their stat values are within about 1% of each other, so the lists stand.
- With about 50 haste rating or more (none of the lists below has any), the rotation without Mind Flay clipping is as good or better: +0.4% at 50, +0.5% at 100.

## Other builds of this spec

- [Shadow (optimized)](../research/raid/builds/opt-shadow-dps-raid-dps.md) (17/3/31, 914 DPS in a full raid) — [open the talent tree](https://talentsforever.com/priest/60/00520520003-3-50152001231302051-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-10 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

