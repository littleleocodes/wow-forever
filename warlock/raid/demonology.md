# Demonology Warlock — Raid (group)

[Warlock](../README.md) > [Raid (group)](README.md) > Demonology

**✅ Recommended** for raid (the best warlock spec here, or within 3% of it).

**[Demonology — Raid](../research/raid/builds/demonology-ml-raid.md)** (2/31/18) — [open the talent tree](https://talentsforever.com/warlock/60/011-0025003031220301351-0550005003-12)

**Points with no effect on a boss:** **Demonic Embrace** (2) is a tier point for **Improved Sayaad**; **Master Summoner** (2) is a tier point for **Decimation**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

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

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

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
- Ranks: the list casts **Corruption** at rank 6, **Immolate** at rank 7 and **Shadow Bolt** at rank 9, the trainer's top ranks: the class books' ranks above them are not in Forever on the evidence there is (2026-11-20; the raids' loot, read on 2026-12-11, holds none).
- The list never casts **Soul Fire**, so **Decimation**'s Soul Fire half does nothing here; **Demonic Embrace** and **Master Summoner** only count toward the points the tree needs (the simulator finds no change without them).

**When to change it**

- In the last minute start no **Bane of Doom**: it would not land. In the last 24 seconds start no **Bane of Agony**, in the last 18 no **Corruption** and in the last 15 no **Immolate**: cast **Shadow Bolt**, then **Searing Pain** and **Death Coil** at the very end.
- A boss needs only one **Curse of the Elements** (in Classic two never stacked): if another warlock keeps it up, take the curse your raid gives you, such as **Curse of Recklessness** for the physical fighters.
- If your threat nears the tank's, stop the brand's **Searing Pain** casts first: the tooltips give them and the brand's Shadow hits high threat.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Affliction | 2 | Suppression 1, Improved Corruption 1 |
| Demonology | 31 | Demonic Embrace 2 (tier point: needed to reach Improved Sayaad), Unholy Power 5, Fel Vitality 3, Improved Sayaad 3, Demonic Sacrifice 1, Master Summoner 2 (tier point: needed to reach Decimation), Decimation 2, Demonic Brand 3, Soul Link 1, Demonic Knowledge 3, Master Demonologist 5, Demonic Pact 1 |
| Destruction | 18 | Improved Shadow Bolt 5, Bane 5, Ruin 5, Agonizing Flames 3 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-10-03 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 983 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 864 | - |
| True Pre-BiS | 983 | +13.8% over Easy Pre-BiS |
| True BiS | 1020 | +18.0% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.6.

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
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | [Brewmancer Nightcap](https://www.wowhead.com/forever/item=276877), about 1.6% less<br>Plugger Spazzring, Blackrock Depths, about 23% a run | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about the same as the 2nd<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.2% less<br>Baron Rivendare, Stratholme, about 20% a run | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about the same as the 2nd<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.0% less<br>Immol'thar, Dire Maul, about 17% a run | [The Postmaster's Tunic](https://www.wowhead.com/forever/item=13388), about 1.5% less<br>Postmaster Malown, Stratholme, about 23% a run | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.3% less<br>quest: Water of Hyjal | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.3% less<br>quest: Winterfall Activity | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about the same as the 2nd<br>dungeon, Dark Coffer, Blackrock Depths | - |
| Waist | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about 0.7% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about the same as the 2nd<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.6% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.4% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Venomvessel Ring](https://www.wowhead.com/forever/item=280015), about the same as the 2nd<br>Venomridge, The Shaper's Terrace, about 33% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.4% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Venomvessel Ring](https://www.wowhead.com/forever/item=280015), about the same as the 2nd<br>Venomridge, The Shaper's Terrace, about 33% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.8% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about the same as the 2nd<br>quest: Trolls of a Feather | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about the same as the 2nd<br>quest: Trolls of a Feather | - |
| Main hand | [Blade of the New Moon](https://www.wowhead.com/forever/item=18372), about 0.9% less<br>Immol'thar, Dire Maul, about 18% a run | [Mind Carver](https://www.wowhead.com/forever/item=18396), about the same as the 2nd<br>dungeon, Prince Tortheldrin, Dire Maul | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.2% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run<br>*May be the best:* [Depleted Eye of Influence](https://www.wowhead.com/forever/item=275630), about 0.8% less on its stats alone (its effect is not simulated) | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.1% less<br>dungeon, Baron Rivendare, Stratholme | [Felflick's Fire Flicker](https://www.wowhead.com/forever/item=275837), about the same as the 2nd<br>quest: A Revenge Now Bitter | - |

*Hit: spells 4.8% (cap 17%).*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.8.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Deathmist Mask](https://www.wowhead.com/forever/item=226909), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.3% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 0.6% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd<br>crafted, Tailoring | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 1.2% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 1.1% less<br>crafted, Tailoring | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Deathmist Wraps](https://www.wowhead.com/forever/item=226911), about 0.3% less<br>Tier 0.5 chain, sold by Deliana | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.9% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same<br>War Master Voone, Blackrock Spire, about 15% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.7% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Staff of Sorrow](https://www.wowhead.com/forever/item=280082), about the same as the 2nd<br>world drop: the auction house, rarely listed | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396), about 0.1% less<br>Skul, Stratholme, about 29% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 7% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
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
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less<br>dungeon, Magistrate Barthilas, Stratholme | [Red Mageweave Headband](https://www.wowhead.com/forever/item=10033), about 1.5% less<br>crafted, Tailoring | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.3% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 0.6% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd<br>crafted, Tailoring | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 1.2% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 1.1% less<br>crafted, Tailoring | - |
| Wrist | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about 0.9% less<br>crafted, Tailoring | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about the same as the 2nd<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about 1.2% less<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342), about 0.2% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Ghostweave Pants](https://www.wowhead.com/forever/item=14144), about 0.7% less<br>crafted, Tailoring | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same<br>War Master Voone, Blackrock Spire, about 15% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same as the 2nd<br>auction house | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.7% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Staff of Sorrow](https://www.wowhead.com/forever/item=280082), about the same as the 2nd<br>world drop: the auction house, rarely listed | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | not raced | not raced | Essence of Air, Essence of Water |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396), about 0.1% less<br>Skul, Stratholme, about 29% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 7% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 63.4. Here it differs from True Pre-BiS outside the raid slots, in Neck (Orb of the Darkmoon), Finger (Songstone of Ironforge): the True BiS make chose them with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Demonheart Skullcap](https://www.wowhead.com/forever/item=280887) *(a raid reward)* | Corrupted Helm of the Harbinger from Onyxia (Onyxia's Lair; 57%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=280882) *(a raid reward)* | Corrupted Pauldrons of the Harbinger from Kathris (Hyjal Summit; seen in 25 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Demonheart Leggings](https://www.wowhead.com/forever/item=273940) *(a raid reward)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Demonheart Boots](https://www.wowhead.com/forever/item=280889) *(a raid reward)* | Corrupted Boots of the Harbinger from Tracker Stillwind (Hyjal Summit; seen in 4 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Wand of Forgotten Wails](https://www.wowhead.com/forever/item=278226) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 10% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Deathmist Mask](https://www.wowhead.com/forever/item=226909), about 0.5% less (loses the Demonheart Raiment 4-piece bonus)<br>Tier 0.5 chain, sold by Deliana | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less (loses the Demonheart Raiment 4-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: Celebrating Good Times | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less (loses the Demonheart Raiment 4-piece bonus)<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.2% less (loses the Demonheart Raiment 4-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | *without the raids:* [Fel Cape](https://www.wowhead.com/forever/item=279269), about 0.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.5% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.9% less<br>crafted, Tailoring | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.7% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Deathmist Wraps](https://www.wowhead.com/forever/item=226911), about 0.2% less<br>Tier 0.5 chain, sold by Deliana | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.5% less<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | *without the raids:* [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same (loses the Demonheart Raiment 4-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd (loses the Demonheart Raiment 4-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | *without the raids:* [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same (loses the Demonheart Raiment 4-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd (loses the Demonheart Raiment 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.5% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Lord Valthalak's Staff of Command](https://www.wowhead.com/forever/item=22335), about 1.9% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | *without the raids:* [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 7.3% (cap 17%).*
*Set bonuses on: Demonheart Raiment (2pc), Demonheart Raiment (4pc).*
*Set bonus not simulated: Demonheart Raiment (3 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Demonheart Skullcap](https://www.wowhead.com/forever/item=280887) *(a raid reward)* | Corrupted Helm of the Harbinger from Onyxia (Onyxia's Lair; 57%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=280882) *(a raid reward)* | Corrupted Pauldrons of the Harbinger from Kathris (Hyjal Summit; seen in 25 of 39 kills), turned in to Loren Ravenlock, Hyjal, with the Mantle of The Grand Crusader and the Shattered Pauldron of Rivendare (Stratholme) | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Moonwake Bands](https://www.wowhead.com/forever/item=278210) *(a raid reward)* | Bandalar, Hyjal Summit, about 10% a kill | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Demonheart Leggings](https://www.wowhead.com/forever/item=273940) *(a raid reward)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Demonheart Boots](https://www.wowhead.com/forever/item=280889) *(a raid reward)* | Corrupted Boots of the Harbinger from Tracker Stillwind (Hyjal Summit; seen in 4 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Ancient Cornerstone Grimoire](https://www.wowhead.com/forever/item=17067) *(a raid reward)* | Onyxia, Onyxia's Lair, about 9.3% a kill | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Wand of Forgotten Wails](https://www.wowhead.com/forever/item=278226) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 10% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less (loses the Demonheart Raiment 4-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | [Felcloth Hood](https://www.wowhead.com/forever/item=14111), about 1.6% less (loses the Demonheart Raiment 4-piece bonus)<br>crafted, Tailoring | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: Celebrating Good Times | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less (loses the Demonheart Raiment 4-piece bonus)<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.2% less (loses the Demonheart Raiment 4-piece bonus)<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | *without the raids:* [Fel Cape](https://www.wowhead.com/forever/item=279269), about 0.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.5% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.9% less<br>crafted, Tailoring | - |
| Wrist | *without the raids:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.7% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.5% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about the same as the 2nd<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about 1.3% less<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | *without the raids:* [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.1% less (loses the Demonheart Raiment 4-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Leggings of Torment](https://www.wowhead.com/forever/item=22342), about the same as the 2nd (loses the Demonheart Raiment 4-piece bonus)<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Feet | *without the raids:* [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same (loses the Demonheart Raiment 4-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd (loses the Demonheart Raiment 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | - |
| Finger | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about 0.3% less<br>Onyxia's Lair, quest: Celebrating Good Times | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.5% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Lord Valthalak's Staff of Command](https://www.wowhead.com/forever/item=22335), about 1.9% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | *without the raids:* [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), not raced<br>Pusillin, Dire Maul, about 21% a run | not raced | Essence of Air, Essence of Water |
| Ranged/relic | *without the raids:* [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 10.3% (cap 17%).*
*Set bonuses on: Demonheart Raiment (2pc), Demonheart Raiment (4pc).*
*Set bonus not simulated: Demonheart Raiment (3 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*
*2 of the 5 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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)
- True Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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)
- True BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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)

</details>

> **Notes on the lists**
>
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Clutch of Andros without PvP, about 0.7% less.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The nine core items give most of the gain; the flask alone is worth about 14%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one rune each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +13.7% | 2 |
| Major Spellstone (main hand) | +21 shadow damage on your weapon; your own stone | +3.1% | 8 |
| Major Mana Potion | restores mana, once a pull | +3.1% | 20 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.9% | 14 |
| Elixir of Shadow Power | +40 shadow damage, 1 hour | +2.7% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.3% | 26 |
| Demonic Rune | restores mana (costs some health), once a pull | +2.0% | 20 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +2.0% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.9% | 14 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Major Spellstone (main hand)**: Conjure it before the raid.
  Forever lets a stone or oil and a poison, firestone or scroll sit on one weapon together (the official simulator models both), so this hand carries both.
- **Major Mana Potion**: Alchemy.
- **Greater Arcane Elixir**: Alchemy.
- **Elixir of Shadow Power**: Alchemy 250. Maria Lumere in Stormwind sells the recipe, one at a time (Wowhead Forever, read 2026-12-11).
- **Lobster Stew**: Cooking.
- **Demonic Rune**: It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked in Forever).
  Dark Rune is the one you can buy on the auction house: it does the same and shares the Demonic Rune's cooldown, so carry one of them.
- **Wizard Oil (main hand)**: Enchanting.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.8% | 14 |
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | +0.6% | 14 |

<details>
<summary>Where they come from</summary>

- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] Major Spellstone (conjure it before the raid)
- [ ] 20 × Major Mana Potion
- [ ] 14 × Greater Arcane Elixir
- [ ] 14 × Elixir of Shadow Power
- [ ] 26 × Lobster Stew
- [ ] 20 × Demonic Rune
- [ ] 8 × Wizard Oil
- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Cerebral Cortex Compound (turn-in)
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

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.

The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).

</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: +0.1% / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil and Mageblood Elixir need the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Shadow Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Mageblood Elixir, 1 Elixir of Shadow Power, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Demonic Rune.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Shadow Power, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil stays on the weapon through a death (checked in game). A sharpening stone or weightstone is counted as kept through a death (the same item enchant as an oil; not checked in game).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Demonology — Demonic Pact](../research/raid/builds/demonology-pact-raid.md) (2/31/18, 976 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warlock/60/101-0035003021220301351-0550005003-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

