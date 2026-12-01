# Demonology Warlock — Raid (group)

[Warlock](../README.md) > [Raid (group)](README.md) > Demonology

**[Demonology — Raid](../research/raid/builds/demonology-ml-raid.md)** (2/31/18) — [open the talent tree](https://talentsforever.com/warlock/60/011-0025003031220301351-0550005003-12)

**Points with no effect on a boss:** **Demonic Embrace** (2) is a tier point for **Improved Sayaad**; **Master Summoner** (2) is a tier point for **Decimation**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

**Setup, before the pull:** **Summon Imp** and **Demonic Sacrifice** it, then **Summon Succubus** and keep it out all fight: **Demonic Pact** keeps the sacrifice's buff while it is out. Keep **Demon Armor** on you.

**Before the pull:** **Shadow Bolt**, **Corruption**.

**Talents with no line below:** **Demonic Sacrifice**: before the pull, summon your Imp and sacrifice it (+15% Shadow damage: Forever swapped Classic's aspects, so the Imp, not the Succubus, is the Shadow sacrifice), then summon your Succubus: Demonic Pact keeps the Imp's buff while another demon is out; **Soul Link**: turn it on with your demon out (it lasts while the demon lives).

**Then press the first one that is ready**, top to bottom:

1. **Bane of Doom** (timing: see below)
2. **Searing Pain** (timing: see below)
3. **Bane of Agony**: keep it on the target, when Bane of Doom is not on the target
4. **Corruption** and **Immolate**: keep them on the target
5. **Life Tap** when your mana is below 50%, until the last 60 seconds of the fight
6. **Shadow Bolt**

**Shadow Bolt** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Death Coil**: in the last 3 seconds of the fight, when there is no time left for another **Searing Pain**
- **Searing Pain**: in the last 3 seconds of the fight, when there is no time left for another **Shadow Bolt**
- **Curse of the Elements**: about 1 time a fight

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Before the pull you sacrifice the Imp with **Demonic Sacrifice**, then fight with the Succubus out and **Soul Link** on; **Demonic Pact** keeps the sacrifice while she is out. In the fight you keep **Curse of the Elements** on the boss, cast **Bane of Doom** every minute while more than a minute is left, keep **Corruption** and **Immolate** up and **Demonic Brand** up with **Searing Pain**, and cast **Shadow Bolt** the rest of the time. This is the official simulator's own Demo (Shadow Brand) rotation, played since 2026-11-19 (+8.1% over the rotation it replaced on this build in a full raid), with two changes from our rotation search of 2026-11-20: **Death Coil** at the top of the list and **Life Tap** below 50% mana instead of 30% (+0.2% for this build on a third seed). In a 3-minute raid fight: **Shadow Bolt** 40 casts, **Searing Pain** 20, **Life Tap** 11, **Immolate** 10, **Corruption** 9, **Bane of Agony** 2, **Bane of Doom** 2, and the Succubus' Lash of Pain 15; **Shadow Bolt** 41% of the damage, **Corruption** 11%, **Bane of Doom** 10%, **Demonic Brand**'s hits 8%, **Immolate** 8%, **Searing Pain** 8%, the Succubus' melee 6%, **Bane of Agony** 5%.

**Why it works**

- Before the pull: **Summon Imp**, **Demonic Sacrifice** (+15% Shadow damage for 2 hours: Forever's Imp is the Shadow sacrifice), then **Summon Succubus** (6 seconds with 2 points in **Master Summoner**) and **Soul Link**. Open with a **Shadow Bolt** timed to land as the fight starts and **Corruption** right at the pull.
- The Succubus earns her place: while she is out, **Master Demonologist** gives you and her 10% more Shadow damage, **Soul Link** 3% more damage and **Demonic Knowledge** 60 more spell damage (100% of your level). In the official simulator her attack power (17% of your spell damage) and spell damage (10%) follow yours all fight; her melee is 6% of your damage and her Lash of Pain 2%.
- **Curse of the Elements** goes up first, about once a fight: 5 minutes of 10% more magic damage taken. The simulator turns the raid's own copy off and leaves it to you. As a Curse it sits beside your Bane.
- **Bane of Doom** next, whenever it is ready and more than a minute of the fight is left: it deals its damage after exactly one minute, 10% of yours from two casts. It holds the Bane slot, so **Bane of Agony** goes on only while no Doom is on the boss and more than 24 seconds are left: in a 3-minute fight, after the second Doom lands.
- **Searing Pain** ("Searing Pain for Brand") whenever **Demonic Brand** is off the boss or has under 2.5 seconds left: each cast brands the boss for 10 seconds, and the Succubus' next 6 attacks there deal extra Shadow damage. That is why the list casts it 20 times a fight: **Searing Pain** is 8% of your damage and the brand's hits another 8%.
- **Corruption** (a 1.6-second cast with this build's one point in **Improved Corruption**) and **Immolate** go back up once they are off the boss, unless the fight ends before they would run out: no **Corruption** in the last 18 seconds, no **Immolate** in the last 15, no **Bane of Agony** in the last 24.
- **Shadow Bolt** is the filler because nearly everything you stacked is Shadow: the sacrificed Imp's 15%, **Master Demonologist**'s 10% and **Improved Shadow Bolt**'s 20% for 12 seconds after your own crits, and **Ruin** makes those crits deal double damage. **Bane** cuts its cast to 2.5 seconds, **Agonizing Flames** adds 10% to it (and to **Immolate** and **Searing Pain**), and **Decimation** 6% once the boss is below 35% health.
- **Life Tap** (a global cooldown with no damage) below 50% mana while more than a minute is left, and in the last minute only when nothing else can be cast: 11 taps a fight. The list saves Talisman of Ephemeral Power for the last 15 seconds of a **Bane of Doom** (or a stretch with none up), and in a Doom's last 15 seconds it casts **Shadow Bolt** ahead of tapping.
- At the very end: **Searing Pain** when a **Shadow Bolt** would no longer land, and **Death Coil** (instant) in the last 1.5 seconds, when not even a **Searing Pain** would finish.

**Caveats**

- If the Succubus dies, summon her again (6 seconds and a Soul Shard) unless the boss is about to die, and turn **Soul Link** back on: without her you lose **Master Demonologist**, **Soul Link**, **Demonic Knowledge**, **Demonic Brand**'s hits and her own damage. Never summon the Imp in the fight: that cancels your sacrifice even with **Demonic Pact**.
- Threat: **Searing Pain** causes a high amount of threat. **Demonic Brand** halves it, but the brand's Shadow hits carry high threat of their own.
- Moving: **Bane of Doom**, **Bane of Agony**, **Curse of the Elements**, **Death Coil** and **Life Tap** are instant; **Corruption** keeps a 1.6-second cast in this build.
- Several targets (the simulated fights are one boss): with two or more, the list spreads **Bane of Agony** (on up to four targets), **Corruption** and **Immolate** over them, changing target to place them; with three or more it moves you within 5 yards and, once three stand that close, channels **Hellfire**, which burns you as well.
- The official list also has a **Shadow Bolt** line for the Enchant Weapon - Revelation: its buff makes your next spell a critical strike, and the list spends it on a **Shadow Bolt** when Shadow Vulnerability, your **Improved Shadow Bolt** debuff, is off the boss or about to run out. The simulated weapon carries Enchant Weapon - Spell Power, so that line never fires and the list above leaves it out. The list's other cooldown lines (a Major Spellblasting Potion, the racials Eureka!, Blood Fury and Berserking) do not apply either: the simulated warlock is a gnome with racials off and drinks Major Mana Potions.
- Ranks: the list casts **Corruption** at rank 6, **Immolate** at rank 7 and **Shadow Bolt** at rank 9, the trainer's top ranks: the class books' ranks above them are not in Forever on the evidence there is (2026-11-20; checked again when the raids open on 2026-12-09).
- The list never casts **Soul Fire**, so **Decimation**'s Soul Fire half does nothing here; **Demonic Embrace** and **Master Summoner** only count toward the points the tree needs (the simulator finds no change without them).

**When to change it**

- In the last minute start no **Bane of Doom**: it would not land. In the last 24 seconds start no **Bane of Agony**, in the last 18 no **Corruption** and in the last 15 no **Immolate**: cast **Shadow Bolt**, then **Searing Pain** and **Death Coil** at the very end.
- A boss needs only one **Curse of the Elements** (in Classic two never stacked): if another warlock keeps it up, take the curse your raid gives you, such as **Curse of Recklessness** for the physical fighters.
- If your threat nears the tank's, stop the brand's **Searing Pain** casts first: the tooltips give them and the brand's Shadow hits high threat.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Affliction | 2 | Suppression 1, Improved Corruption 1 |
| Demonology | 31 | Demonic Embrace 2 (tier point: needed to reach Improved Sayaad), Unholy Power 5, Fel Vitality 3, Improved Sayaad 3, Demonic Sacrifice 1, Master Summoner 2 (tier point: needed to reach Decimation), Decimation 2, Demonic Brand 3, Soul Link 1, Demonic Knowledge 3, Master Demonologist 5, Demonic Pact 1 |
| Destruction | 18 | Improved Shadow Bolt 5, Bane 5, Ruin 5, Agonizing Flames 3 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-10-03, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 960 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 842; True Pre-BiS 960 (+14.0% over Easy Pre-BiS); True BiS 967 (+14.9% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.4.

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
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 4.8% (cap 17%).*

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
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 4.8% (cap 17%).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.7.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.1% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 7% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.1% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 6% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.1% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 9% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.8.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

This set also differs from True Pre-BiS outside the raid slots, in Feet (Kayser's Boots of Precision): the True BiS make chose it with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09; otherwise [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less)* | a raid of 2026-12-09, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.6% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 8.9% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

**Horde**

This set also differs from True Pre-BiS outside the raid slots, in Legs (Deathmist Leggings), Feet (Kayser's Boots of Precision): the True BiS make chose them with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09; otherwise [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less)* | a raid of 2026-12-09, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.6% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 8.9% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09; otherwise [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less)* | a raid of 2026-12-09, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring; otherwise [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.6% less)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) (needs Cerulean Dye x4, Sulfuric Acid x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 9.9% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

*3 of them are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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); True Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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); True BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Mana Potion (made by alchemists; about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Greater Mageblood Elixir (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold), Elixir of Shadow Power (about 2 gold), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Major Spellstone (you make it) with Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Changed in the game since this page's data:**

- This simulator build plays pets without melee crits, as the game did until Blizzard's fix of 2026-11-25, so the Succubus's share (16% of this build's damage here) reads low.

**Notes on the lists:**

- Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update.
- Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP), or Clutch of Andros without PvP, about 0.6% less.

## Other builds of this spec

- [Demonology — Demonic Pact](../research/raid/builds/demonology-pact-raid.md) (2/31/18, 952 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warlock/60/101-0035003021220301351-0550005003-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

