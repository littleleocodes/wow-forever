# Demonology Warlock — Raid (group)

[Warlock](../README.md) > [Raid (group)](README.md) > Demonology

**✅ Recommended** for raid (the best warlock spec here, or within 3% of it).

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

- **Death Coil**: at the very end of the fight, when another **Searing Pain** would no longer land in time
- **Searing Pain**: at the very end of the fight, when another **Shadow Bolt** would no longer land in time
- **Curse of the Elements**: first thing in the fight, once: it lasts 5 minutes (the simulated raid leaves this curse to you)

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Before the pull you sacrifice the Imp with **Demonic Sacrifice**, then fight with the Succubus out and **Soul Link** on; **Demonic Pact** keeps the sacrifice while she is out. In the fight you keep **Curse of the Elements** on the boss, cast **Bane of Doom** every minute while more than a minute is left, keep **Corruption** and **Immolate** up and **Demonic Brand** up with **Searing Pain**, and cast **Shadow Bolt** the rest of the time. This is the official simulator's own Demo (Shadow Brand) rotation, played since 2026-11-19 (+8.1% over the rotation it replaced on this build in a full raid), with two changes from our rotation search of 2026-11-20: **Death Coil** at the top of the full list (it fires only in the fight's last moments) and **Life Tap** below 50% mana instead of 30% (+0.2% for this build on a third seed). In a 3-minute raid fight: **Shadow Bolt** 41 casts, **Searing Pain** 20, **Life Tap** 11, **Immolate** 10, **Corruption** 9, **Bane of Agony** 2, **Bane of Doom** 2, and the Succubus' Lash of Pain 15; **Shadow Bolt** 43% of the damage, **Corruption** 11%, **Bane of Doom** 11%, **Demonic Brand**'s hits 9%, **Immolate** 8%, **Searing Pain** 8%, the Succubus' melee 7%, **Bane of Agony** 3%.

**Why it works**

- Before the pull: **Summon Imp**, **Demonic Sacrifice** (+15% Shadow damage for 2 hours: Forever's Imp is the Shadow sacrifice), then **Summon Succubus** (6 seconds with 2 points in **Master Summoner**) and **Soul Link**. Open with a **Shadow Bolt** timed to land as the fight starts and **Corruption** right at the pull.
- The Succubus earns her place: while she is out, **Master Demonologist** gives you and her 10% more Shadow damage, **Soul Link** 3% more damage and **Demonic Knowledge** 60 more spell damage (100% of your level). In the official simulator her attack power (17% of your spell damage) and spell damage (10%) follow yours all fight; her melee is 7% of your damage and her Lash of Pain 2%.
- **Curse of the Elements** goes up first, about once a fight: 5 minutes of 10% more magic damage taken. The simulator turns the raid's own copy off and leaves it to you. As a Curse it sits beside your Bane.
- **Bane of Doom** next, whenever it is ready and more than a minute of the fight is left: it deals its damage after exactly one minute, 11% of yours from two casts. It holds the Bane slot, so **Bane of Agony** goes on only while no Doom is on the boss and more than 24 seconds are left: in a 3-minute fight, after the second Doom lands.
- **Searing Pain** ("Searing Pain for Brand") whenever **Demonic Brand** is off the boss or has under 2.5 seconds left: each cast brands the boss for 10 seconds, and the Succubus' next 6 attacks there deal extra Shadow damage. That is why the list casts it 20 times a fight: **Searing Pain** is 8% of your damage and the brand's hits another 9%.
- **Corruption** (a 1.6-second cast with this build's one point in **Improved Corruption**) and **Immolate** go back up once they are off the boss, unless the fight ends before they would run out: no **Corruption** in the last 18 seconds, no **Immolate** in the last 15, no **Bane of Agony** in the last 24.
- **Shadow Bolt** is the filler because nearly everything you stacked is Shadow: the sacrificed Imp's 15%, **Master Demonologist**'s 10% and **Improved Shadow Bolt**'s 20% for 12 seconds after your own crits, and **Ruin** makes those crits deal double damage. **Bane** cuts its cast to 2.5 seconds, **Agonizing Flames** adds 10% to it (and to **Immolate** and **Searing Pain**), and **Decimation** 6% once the boss is below 35% health.
- **Life Tap** (a global cooldown with no damage) below 50% mana while more than a minute is left, and in the last minute only when nothing else can be cast: 11 taps a fight. The list saves Talisman of Ephemeral Power for the last 15 seconds of a **Bane of Doom** (or a stretch with none up), and in a Doom's last 15 seconds it casts **Shadow Bolt** ahead of tapping.
- At the very end: **Searing Pain** when a **Shadow Bolt** would no longer land, and **Death Coil** (instant) in the last 1.5 seconds, when not even a **Searing Pain** would finish.

**Caveats**

- If the Succubus dies, summon her again (6 seconds and a Soul Shard) unless the boss is about to die, and turn **Soul Link** back on: without her you lose **Master Demonologist**, **Soul Link**, **Demonic Knowledge**, **Demonic Brand**'s hits and her own damage. Never summon the Imp in the fight: that cancels your sacrifice even with **Demonic Pact**.
- Threat: **Searing Pain** causes a high amount of threat. **Demonic Brand** halves it, but the brand's Shadow hits carry high threat of their own.
- Moving: **Bane of Doom**, **Bane of Agony**, **Curse of the Elements**, **Death Coil** and **Life Tap** are instant; **Corruption** keeps a 1.6-second cast in this build.
- Several targets (the simulated fights are one boss): with two or more, the list spreads **Bane of Agony** (on up to four targets), **Corruption** and **Immolate** over them, changing target to place them; with three or more it moves you within 5 yards and, once three stand that close, channels **Hellfire**, which burns you as well.
- The official list also has a **Shadow Bolt** line for the Enchant Weapon - Revelation: its buff makes your next spell a critical strike, and the list spends it on a **Shadow Bolt** when Shadow Vulnerability, your **Improved Shadow Bolt** debuff, is off the boss or about to run out. The short list above leaves that line out; it fires only when your weapon carries Revelation (the gear tables below give each list's weapon enchant). The list's other cooldown lines (a Major Spellblasting Potion, the racials Eureka!, Blood Fury and Berserking) do not apply either: the simulated warlock is a gnome with racials off and drinks Major Mana Potions.
- Ranks: the list casts **Corruption** at rank 6, **Immolate** at rank 7 and **Shadow Bolt** at rank 9, the trainer's top ranks: the class books' ranks above them are not in Forever on the evidence there is (2026-11-20; the raids opened on 2026-12-09, after these numbers; their loot is still to be checked for class books).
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

**How this pick was checked:** a full search on 2026-10-03 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-08): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 994 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 874; True Pre-BiS 994 (+13.7% over Easy Pre-BiS); True BiS 999 (+14.3% over Easy Pre-BiS).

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
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.8.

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
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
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

*3 of the 11 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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); True Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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); True BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Mana Potion (made by alchemists; about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Greater Mageblood Elixir (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold), Elixir of Shadow Power (about 2 gold), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Major Spellstone (you make it) with Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Changed in the game since this page's data:**

- Blizzard's hotfix of 2026-12-08 cut pets' auto attack damage by 20%. In the game demons do not take the cut yet (the official simulator's own combat log: a Sayaad's normal swing 154 after the hotfix, 153 expected without the cut, 122 with it), and neither do this page's numbers; the official simulator gives demons the cut. With it this build would read about 1.3% lower (its demon is 18% of its damage here). Checked again at every new hotfix.

**Notes on the lists:**

- Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet.
- Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP), or Clutch of Andros without PvP, about 0.6% less.

## Other builds of this spec

- [Demonology — Demonic Pact](../research/raid/builds/demonology-pact-raid.md) (2/31/18, 987 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warlock/60/101-0035003021220301351-0550005003-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-09 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; raid numbers: the official wowsims/forever simulator at 9d41fb0 (client 1.60.1.71309)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

